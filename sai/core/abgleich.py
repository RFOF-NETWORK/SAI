"""Deep-Secure-Abgleichs-Scanning — gebatcht und parallel, gegen Speicher-Druck.

Siehe heilung_ci_cd.md (BUILD/LINT/TEST/FIX/KEEP/PACKAGE) und die USER-Regel:
  SAI verbessert/corrigiert/deployt Dateien schneller, mehr, gleichzeitig parallel
  zueinander aber abhängig voneinander — gebaut wird immer mehr, komplett fertig,
  so dass es nie wieder angefasst werden muss, und dadurch kombinierbarer wird.

Pipeline:
  INVENTAR : SHA-256 über alle Dateien — gebatcht (BATCH), parallel (Threads)
  LINT     : Markdown-Zäune balanciert (Erhaltungsheilung: Form prüfen)
  TEST     : Spec-Invarianten in den .md-Quellen vorhanden (81 Charts, LOCK,
             u = 10^-44, kein Burning, 8×12,5%)
  1:1      : gesendet/-Archiv unverändert (Wörtlichkeits-Prüfung gegen MANIFEST)
  FIX      : Ersetzungsheilung — falsch → weg → richtig (nur mit --anwenden)
  KEEP     : Erhaltungsheilung — Form bleibt, Inhalt heilt (Nichts wird gelöscht)
"""

import hashlib
import os
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, Iterable, List

from sai.adapters.local_file import LocalFileStorage

BATCH = 64
THREADS = 8
MAX_DATEI_BYTES = 8 * 1024 * 1024
IGNORE = (".git/", "__pycache__/", ".pyc")

SPEC_INVARIANTEN = (
    ("9 + 36 + 36", "ordner/81_charts.md"),
    ("10^-44", "ordner/kleinste_einheit_u.md"),
    ("LOCK", "ordner/coin_regel_8x12_5.md"),
    ("Burning", "kern.md"),
    ("12,5", "ordner/coin_regel_8x12_5.md"),
)


def _ist_datei(rel_pfad: str) -> bool:
    return not any(teil in rel_pfad for teil in IGNORE)


def _hash_eintrag(eintrag):
    pfad, absolut = eintrag
    return pfad, _hash_datei(absolut)


def _hash_datei(pfad: str) -> int:
    try:
        groesse = os.path.getsize(pfad)
        if groesse > MAX_DATEI_BYTES:
            h = hashlib.sha256()
            with open(pfad, "rb") as datei:
                for stueck in iter(lambda: datei.read(BATCH * 1024), b""):
                    h.update(stueck)
            return hash((h.hexdigest(), groesse))
        with open(pfad, "rb") as datei:
            return hash((hashlib.sha256(datei.read()).hexdigest(), groesse))
    except OSError:
        return hash(("<lesfehler>", -1))


def inventar(wurzel: str = ".", threads: int = THREADS, batch: int = BATCH) -> Dict[str, int]:
    """SHA-256-Inventar aller Dateien — gebatcht, parallel, gebundener Speicher.

    Threads sind hier richtig: Hashen wartet auf I/O (Disk), nicht auf CPU.
    Batches halten die Speicher-Spitze konstant, egal wie groß das Repo wird.
    """
    storage = LocalFileStorage(wurzel)
    pfade = [p for p in storage.liste(".") if _ist_datei(p)]
    ergebnis: Dict[str, int] = {}
    absolut = [os.path.join(wurzel, p) for p in pfade]
    with ThreadPoolExecutor(max_workers=threads) as pool:
        for start in range(0, len(absolut), batch):
            stueck = list(zip(pfade[start:start + batch], absolut[start:start + batch]))
            for pfad, wert in pool.map(_hash_eintrag, stueck):
                ergebnis[pfad] = wert
    return ergebnis


def zaune_balanciert(text: str) -> bool:
    """LINT: alle ```-Zeilen wirken als Paar — kein verwaister Zaun (Form heil)."""
    anzahl = sum(1 for zeile in text.splitlines() if zeile.strip().startswith("```"))
    return anzahl % 2 == 0


def lint_markdown(wurzel: str = ".") -> List[str]:
    """Alle .md-Dateien auf Zaub-Fehlern prüfen — gebatcht, ohne alles zu halten."""
    fehler: List[str] = []
    storage = LocalFileStorage(wurzel)
    md = [p for p in storage.liste(".") if p.endswith(".md") and _ist_datei(p)]
    for start in range(0, len(md), BATCH):
        for pfad in md[start:start + BATCH]:
            try:
                text = storage.lies(pfad).decode("utf-8", errors="replace")
            except OSError:
                fehler.append(f"{pfad}: nicht lesbar")
                continue
            if not zaune_balanciert(text):
                fehler.append(f"{pfad}: unbalancierte ```-Zäune")
    return fehler


def test_invarianten(wurzel: str = ".") -> List[str]:
    """TEST: Spec-Invarianten müssen in den .md-Quellen auffindbar sein."""
    fehlt: List[str] = []
    storage = LocalFileStorage(wurzel)
    for begriff, ziel in SPEC_INVARIANTEN:
        pfad = os.path.join(wurzel, ziel)
        try:
            with open(pfad, "rb") as datei:
                text = datei.read().decode("utf-8", errors="replace")
        except OSError:
            fehlt.append(f"{ziel}: fehlt (Invarianten-Träger nicht gefunden)")
            continue
        if begriff not in text:
            fehlt.append(f"{ziel}: '{begriff}' nicht gefunden")
    return fehlt


def pruefe_gesendet_archiv(wurzel: str = ".", manifest: str = "gesendet/MANIFEST.sha256") -> List[str]:
    """1:1-Prüfung: gesendet/-Dateien müssen byte-identisch zum Manifest sein."""
    probleme: List[str] = []
    manifest_pfad = os.path.join(wurzel, manifest)
    if not os.path.exists(manifest_pfad):
        return probleme
    with open(manifest_pfad, "r", encoding="utf-8") as datei:
        zeilen = [z.strip() for z in datei if z.strip()]
    for zeile in zeilen:
        teile = zeile.split(None, 1)
        if len(teile) != 2:
            continue
        erwartet, rel_pfad = teile[0], teile[1].lstrip("*").strip()
        voll = os.path.join(wurzel, rel_pfad)
        if not os.path.exists(voll):
            probleme.append(f"{rel_pfad}: fehlt (nichts wird je gelöscht!)")
            continue
        h = hashlib.sha256()
        with open(voll, "rb") as datei:
            for stueck in iter(lambda: datei.read(BATCH * 1024), b""):
                h.update(stueck)
        if h.hexdigest() != erwartet:
            probleme.append(f"{rel_pfad}: 1:1 verletzt (Bytes geändert)")
    return probleme


def schreibe_manifest(wurzel: str = ".", manifest: str = "gesendet/MANIFEST.sha256") -> int:
    """Erzeugt/aktualisiert das 1:1-Manifest über gesendet/ (einmalig bauen, fertig)."""
    haupt = os.path.join(wurzel, "gesendet")
    zeilen: List[str] = []
    if os.path.isdir(haupt):
        for name in sorted(os.listdir(haupt)):
            pfad = os.path.join(haupt, name)
            if not os.path.isfile(pfad) or name == os.path.basename(manifest):
                continue
            h = hashlib.sha256()
            with open(pfad, "rb") as datei:
                for stueck in iter(lambda: datei.read(BATCH * 1024), b""):
                    h.update(stueck)
            zeilen.append(f"{h.hexdigest()}  gesendet/{name}")
    storage = LocalFileStorage(wurzel)
    storage.schreibe(manifest, ("\n".join(zeilen) + "\n").encode("utf-8"))
    return len(zeilen)


def abgleich(wurzel: str = ".") -> Dict[str, object]:
    """Der ganze Deep-Secure-Abgleich: Inventar + LINT + TEST + 1:1 — ein Bericht."""
    return {
        "inventar": len(inventar(wurzel)),
        "lint": lint_markdown(wurzel),
        "test": test_invarianten(wurzel),
        "gesendet_1zu1": pruefe_gesendet_archiv(wurzel),
    }


def heile_zaune(wurzel: str = ".", anwenden: bool = False) -> List[str]:
    """FIX (Ersetzungsheilung) — Standard: Trockenlauf. Mit anwenden=True wird repariert."""
    storage = LocalFileStorage(wurzel)
    plan: List[str] = []
    md = [p for p in storage.liste(".") if p.endswith(".md") and _ist_datei(p)]
    for start in range(0, len(md), BATCH):
        for pfad in md[start:start + BATCH]:
            text = storage.lies(pfad).decode("utf-8", errors="replace")
            if zaune_balanciert(text):
                continue
            plan.append(pfad)
            if anwenden:
                geheilt = text.rstrip("\n") + "\n```text\n```\n"
                storage.schreibe(pfad, geheilt.encode("utf-8"))
    return plan
