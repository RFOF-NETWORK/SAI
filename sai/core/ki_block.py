"""Motor-Laufblock für das serverlose CLI-Netz.

Die Potenzen werden als Basis und Exponent gespeichert: so bleiben R und M
auch bei vielen Takten exakt, ohne exponentiell große Zahlen zu materialisieren.
Die Hashkette ist ein lokales Integritätsprotokoll, kein TON- oder Signaturnachweis.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from sai.core.reward_engine import BASIS

MAX_BLOECKE = 4096
MAX_CLIS = 64
CLI_TIMEOUT = 15
GENESIS_HASH = "0" * 64
NAME = re.compile(r"[a-z0-9_]{1,64}\Z")
LAUF_ID = re.compile(r"[a-zA-Z0-9_.:-]{1,120}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")


def block_hash(block: dict) -> str:
    daten = {k: v for k, v in block.items() if k != "hash"}
    return hashlib.sha256(json.dumps(daten, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def pruefe_kette(bloecke: object) -> None:
    """Prüft Reihenfolge, Formeln, Lauf-IDs und alle Hash-Verkettungen."""
    if not isinstance(bloecke, list) or len(bloecke) > MAX_BLOECKE:
        raise ValueError("Ungültige oder zu lange Motor-Blockkette")
    vorher = GENESIS_HASH
    lauf_ids: set[str] = set()
    for t, block in enumerate(bloecke, 1):
        if not isinstance(block, dict):
            raise ValueError(f"Block {t}: ungültiges Format")
        lauf_id = block.get("lauf_id")
        clis = block.get("clis")
        if not isinstance(lauf_id, str) or not LAUF_ID.fullmatch(lauf_id) or lauf_id in lauf_ids:
            raise ValueError(f"Block {t}: ungültige oder doppelte Lauf-ID")
        lauf_ids.add(lauf_id)
        if not isinstance(clis, list) or not 1 <= len(clis) <= MAX_CLIS:
            raise ValueError(f"Block {t}: ungültige CLI-Ergebnisse")
        namen: set[str] = set()
        for cli in clis:
            if not isinstance(cli, dict) or set(cli) != {"name", "sha256", "status"}:
                raise ValueError(f"Block {t}: ungültiges CLI-Ergebnis")
            name, sha, status = cli["name"], cli["sha256"], cli["status"]
            if (not isinstance(name, str) or not NAME.fullmatch(name) or name in namen
                    or not isinstance(sha, str) or not SHA256.fullmatch(sha)
                    or not isinstance(status, str) or not (
                        status in ("OK", "HASH_FEHLER", "DATEI_FEHLT", "TIMEOUT")
                        or re.fullmatch(r"EXIT_-?[0-9]+", status))):
                raise ValueError(f"Block {t}: ungültiges CLI-Ergebnis")
            namen.add(name)
        sortiert = sorted(namen)
        start = (t * (t + 1) // 2) % len(sortiert)
        if [c["name"] for c in clis] != sortiert[start:] + sortiert[:start]:
            raise ValueError(f"Block {t}: CLI-Reihenfolge passt nicht zum Motor-Takt")
        if (set(block) != {"t", "lauf_id", "reward", "menge_u", "clis", "status", "vorher_hash", "hash"}
                or type(block["t"]) is not int or block["t"] != t
                or not isinstance(block["reward"], dict)
                or type(block["reward"].get("basis")) is not int
                or type(block["reward"].get("exponent")) is not int
                or not isinstance(block["menge_u"], dict)
                or type(block["menge_u"].get("basis")) is not int
                or type(block["menge_u"].get("exponent")) is not int
                or block["reward"] != {"basis": BASIS, "exponent": t}
                or block["menge_u"] != {"basis": BASIS, "exponent": t * (t + 1) // 2}
                or block["status"] != ("OK" if all(c["status"] == "OK" for c in clis) else "FEHLER")
                or block["vorher_hash"] != vorher or block["hash"] != block_hash(block)):
            raise ValueError(f"Block {t}: Formel, Status oder Hash fehlerhaft")
        vorher = block["hash"]


def lade_kette(pfad: Path) -> list[dict]:
    if not pfad.exists():
        return []
    with pfad.open(encoding="utf-8") as datei:
        bloecke = json.load(datei)
    pruefe_kette(bloecke)
    return bloecke


def _cli_netz(wurzel: Path, t: int) -> list[dict]:
    cli_ordner = (wurzel / "cli").resolve()
    with (cli_ordner / "INDEX.json").open(encoding="utf-8") as datei:
        index = json.load(datei)
    if not isinstance(index, dict) or not 1 <= len(index) <= MAX_CLIS:
        raise ValueError("CLI-Registry leer, ungültig oder zu groß")
    for name, metadata in sorted(index.items()):
        if (not isinstance(name, str) or not NAME.fullmatch(name) or not isinstance(metadata, dict)
                or not isinstance(metadata.get("sha256"), str) or not SHA256.fullmatch(metadata["sha256"])):
            raise ValueError(f"Ungültiger CLI-Registry-Eintrag: {name!r}")
    ergebnisse = []
    namen = sorted(index)
    start = (t * (t + 1) // 2) % len(namen)
    for name in namen[start:] + namen[:start]:
        metadata = index[name]
        sha = metadata["sha256"]
        pfad = cli_ordner / f"{name}.py"
        if not pfad.is_file() or pfad.resolve().parent != cli_ordner:
            status = "DATEI_FEHLT"
        elif hashlib.sha256(pfad.read_bytes()).hexdigest() != sha:
            status = "HASH_FEHLER"
        else:
            try:
                erg = subprocess.run([sys.executable, str(pfad), "--pruefe"], cwd=wurzel,
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                     timeout=CLI_TIMEOUT, check=False)
                status = "OK" if erg.returncode == 0 else f"EXIT_{erg.returncode}"
            except subprocess.TimeoutExpired:
                status = "TIMEOUT"
        ergebnisse.append({"name": name, "sha256": sha, "status": status})
    return ergebnisse


def lauf(wurzel: Path, lauf_id: str) -> tuple[dict, bool]:
    """Einmal pro Lauf-ID das CLI-Netz ausführen und einen Motor-Block speichern."""
    if not LAUF_ID.fullmatch(lauf_id):
        raise ValueError("Lauf-ID muss 1–120 Zeichen aus A–Z, 0–9, . _ : - enthalten")
    wurzel = Path(wurzel).resolve()
    (wurzel / "ki").mkdir(parents=True, exist_ok=True)
    sperre = wurzel / "ki" / ".motor-lock"
    try:
        sperre.mkdir()
    except FileExistsError as fehler:
        raise ValueError("Motor-Lauf bereits aktiv oder Sperre nach Abbruch verblieben") from fehler
    try:
        return _lauf_gesperrt(wurzel, lauf_id)
    finally:
        sperre.rmdir()


def _lauf_gesperrt(wurzel: Path, lauf_id: str) -> tuple[dict, bool]:
    pfad = wurzel / "ki" / "motor-bloecke.json"
    bloecke = lade_kette(pfad)
    for block in bloecke:
        if block["lauf_id"] == lauf_id:
            return block, False
    if len(bloecke) >= MAX_BLOECKE:
        raise ValueError(f"Motor-Blockkette erreicht Grenze von {MAX_BLOECKE} Blöcken")
    t = len(bloecke) + 1
    clis = _cli_netz(wurzel, t)
    block = {
        "t": t, "lauf_id": lauf_id,
        "reward": {"basis": BASIS, "exponent": t},
        "menge_u": {"basis": BASIS, "exponent": t * (t + 1) // 2},
        "clis": clis, "status": "OK" if all(c["status"] == "OK" for c in clis) else "FEHLER",
        "vorher_hash": bloecke[-1]["hash"] if bloecke else GENESIS_HASH,
    }
    block["hash"] = block_hash(block)
    bloecke.append(block)
    pruefe_kette(bloecke)
    temp_pfad = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=pfad.parent,
                                         prefix=".motor-", delete=False) as datei:
            temp_pfad = datei.name
            json.dump(bloecke, datei, ensure_ascii=False, indent=2)
            datei.write("\n")
        os.replace(temp_pfad, pfad)
    finally:
        if temp_pfad and os.path.exists(temp_pfad):
            os.unlink(temp_pfad)
    return block, True
