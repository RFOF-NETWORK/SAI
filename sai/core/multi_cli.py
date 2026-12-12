"""Multi-CLI-Deployer — die EINE CI/CD deployed immer mehr eigen-CLIs.

Siehe gesendet-Nachricht (CI/CD als Multi CLI) und heilung_ci_cd.md:
aus SAI.qc (qc = QuellCode) wird pro Sektion EIN eigen-CLI deployed,
das sich selber enthaelt: Inhalt 1:1 (Erhaltungsheilung), alle vier
Optionen (wrap · unwrap · parse · unparse) in jedem CLI selbst — der
Inhalt kann sich gegenseitig in allen vier Formen anwenden — plus
JK-Takt (4 Zustaende parallel, paritaetisch) und --netz: die CLIs
vernetzen sich via cli/INDEX.json, der EINEN CI/CD-Registry.

Jedes CLI ist stdlib-only, offline, ohne Server (nie wieder
server-abhaengig). Ersetzungsheilung: nur wenn der Zielinhalt vom
Soll abweicht, wird neu deployed — sonst bleibt er unangetastet
(nie wieder anfassen). Gebundene Ausgaben (Speicher-Druck).
"""

import hashlib
import json
import os
import time
from typing import Dict, List, Tuple

from sai.core import quellcode as qc

MAX_TAKT = 64
"""Gebundene Taktanzahl im Deploy-Protokoll (Speicher-Druck-Regel)."""

_UEBER = """SAI.qc — das eigen qc-Format (qc = QuellCode).

Alles was in den .md's steht, liegt hier gewrappt 1:1 (Erhaltungsheilung:
Form bleibt, Inhalt heilt, nichts geloescht). Vier Optionen — wrap,
unwrap, parse, unparse — sind paritaetisch gegenseitig anwendbar, alle
gleich funktional. Die eine CI/CD (sai qc) deployed aus jeder Sektion
ein eigen-CLI; die CLIs vernetzen sich via cli/INDEX.json. JK-Flipflop-
Takt: halten · setzen · ruecksetzen · kippen — parallel paritaetisch,
alle vier Zustaende gleichzeitig zueinander. Stdlib-only, offline,
kein Server — nie wieder server-abhaengig."""


def _cli_text(name: str, block: str, inhalt: str) -> str:
    kopf = (
        f'"""SAI Multi-CLI: {name} — autonom deployed via die EINE CI/CD (sai qc).\n'
        "\n"
        "Quelle: SAI.qc (qc = QuellCode), Sektion " + name + " — Inhalt 1:1\n"
        "(Erhaltungsheilung: Form bleibt, Inhalt heilt, nichts geloescht).\n"
        "Vier Optionen gegenseitig anwendbar, alle gleich funktional:\n"
        "  wrap · unwrap · parse · unparse (roundtrip-exakt)\n"
        "JK-Takt: halten · setzen · ruecksetzen · kippen — parallel paritaetisch.\n"
        "Netz: cli/INDEX.json — die eine CI/CD-Registry, kein Server.\n"
        '"""\n'
    )
    koerper = (
        "import argparse\n"
        "import json\n"
        "import os\n"
        "\n"
        f"QC_BEGIN = \"#~ SAI.QC BEGIN\"\n"
        f"QC_END = \"#~ SAI.QC END\"\n"
        f"NAME = {name!r}\n"
        f"QC_BLOCK = {block!r}\n"
        f"INHALT = {inhalt!r}\n"
        "JK_ZUSTAENDE = {\"halten\": (0, 0), \"setzen\": (1, 0), \"ruecksetzen\": (0, 1), \"kippen\": (1, 1)}\n"
        "\n"
        "\n"
        "def wrap(text):\n"
        f"    return \"{{}} {{}} ~#\\n{{}}\\n{{}} {{}} ~#\\n\".format(QC_BEGIN, NAME, text, QC_END, NAME)\n"
        "\n"
        "\n"
        "def unwrap(block):\n"
        "    zeilen = block.splitlines()\n"
        "    b = next(i for i, z in enumerate(zeilen) if z.startswith(QC_BEGIN))\n"
        "    name = zeilen[b].split()[3]\n"
        "    e = next(i for i, z in enumerate(zeilen) if i > b and z.startswith(QC_END) and z.split()[3] == name)\n"
        "    return \"\\n\".join(zeilen[b + 1:e])\n"
        "\n"
        "\n"
        "def parse(text):\n"
        "    sektionen = {}\n"
        "    offen = None\n"
        "    for zeile in text.splitlines():\n"
        "        if zeile.startswith(QC_BEGIN):\n"
        "            offen = (zeile.split()[3], [zeile])\n"
        "        elif zeile.startswith(QC_END) and offen is not None:\n"
        "            name = zeile.split()[3]\n"
        "            if name == offen[0]:\n"
        "                sektionen[name] = \"\\n\".join(offen[1] + [zeile]) + \"\\n\"\n"
        "                offen = None\n"
        "        elif offen is not None:\n"
        "            offen[1].append(zeile)\n"
        "    return sektionen\n"
        "\n"
        "\n"
        "def unparse(sektionen):\n"
        "    return \"\".join(sektionen.values())\n"
        "\n"
        "\n"
        "def paritaet(bits):\n"
        "    p = 0\n"
        "    for b in bits:\n"
        "        p ^= b & 1\n"
        "    return p\n"
        "\n"
        "\n"
        "def puls(zellen=8):\n"
        "    baenke = {name: [0] * zellen for name in JK_ZUSTAENDE}\n"
        "    erg = {}\n"
        "    for name, (j, k) in JK_ZUSTAENDE.items():\n"
        "        bank = baenke[name]\n"
        "        for i, q in enumerate(bank):\n"
        "            if j and k:\n"
        "                bank[i] = q ^ 1\n"
        "            elif j:\n"
        "                bank[i] = 1\n"
        "            elif k:\n"
        "                bank[i] = 0\n"
        "        erg[name] = {\"j\": j, \"k\": k, \"q\": list(bank), \"paritaet\": paritaet(bank)}\n"
        "    erg[\"gesamt_paritaet\"] = paritaet([q for bank in baenke.values() for q in bank])\n"
        "    return erg\n"
        "\n"
        "\n"
        "def pruefe():\n"
        "    return (\n"
        "        unwrap(QC_BLOCK) == INHALT\n"
        "        and unwrap(wrap(INHALT)) == INHALT\n"
        "        and wrap(unwrap(QC_BLOCK)) == QC_BLOCK\n"
        "        and unparse(parse(QC_BLOCK)) == QC_BLOCK\n"
        "        and parse(QC_BLOCK) == {NAME: QC_BLOCK}\n"
        "    )\n"
        "\n"
        "\n"
        "def netz():\n"
        "    pfad = os.path.join(os.path.dirname(os.path.abspath(__file__)), \"INDEX.json\")\n"
        "    if not os.path.exists(pfad):\n"
        "        return [NAME]\n"
        "    with open(pfad, \"r\", encoding=\"utf-8\") as f:\n"
        "        return sorted(json.load(f))\n"
        "\n"
        "\n"
        "def main(argv=None):\n"
        "    p = argparse.ArgumentParser(description=f\"SAI Multi-CLI {NAME} (qc = QuellCode)\")\n"
        "    p.add_argument(\"--ausgabe\", action=\"store_true\", help=\"die eine geheilte Ausgabe (Inhalt 1:1)\")\n"
        "    p.add_argument(\"--gewrappt\", action=\"store_true\", help=\"der qc-Block (gewrappt)\")\n"
        "    p.add_argument(\"--pruefe\", action=\"store_true\", help=\"vier Optionen + Inhalt pruefen\")\n"
        "    p.add_argument(\"--puls\", type=int, default=0, help=\"JK-Takt: 1..64 Pulse, 4 Zustaende parallel\")\n"
        "    p.add_argument(\"--zellen\", type=int, default=8, help=\"JK-Zellen pro Bank (1..64)\")\n"
        "    p.add_argument(\"--netz\", action=\"store_true\", help=\"vernetzte CLIs aus INDEX.json\")\n"
        "    a = p.parse_args(argv)\n"
        "    if a.puls:\n"
        "        if a.puls < 1 or a.puls > 64 or a.zellen < 1 or a.zellen > 64:\n"
        "            print(\"Gebunden: puls 1..64, zellen 1..64 (Speicher-Druck).\")\n"
        "            return 1\n"
        "        erg = None\n"
        "        for _ in range(a.puls):\n"
        "            erg = puls(a.zellen)\n"
        "        for name in (\"halten\", \"setzen\", \"ruecksetzen\", \"kippen\"):\n"
        "            z = erg[name]\n"
        "            print(f\"{name:12} j={z['j']} k={z['k']} q={''.join(map(str, z['q']))} paritaet={z['paritaet']}\")\n"
        "        print(f\"gesamt_paritaet={erg['gesamt_paritaet']}\")\n"
        "        return 0\n"
        "    if a.gewrappt:\n"
        "        print(QC_BLOCK, end=\"\")\n"
        "        return 0\n"
        "    if a.pruefe:\n"
        "        print(\"heil\" if pruefe() else \"FEHLER\")\n"
        "        return 0 if pruefe() else 1\n"
        "    if a.netz:\n"
        "        for name in netz():\n"
        "            print(name)\n"
        "        return 0\n"
        "    print(INHALT, end=\"\")\n"
        "    return 0\n"
        "\n"
        "\n"
        "if __name__ == \"__main__\":\n"
        "    raise SystemExit(main())\n"
    )
    return kopf + koerper


def deploye(qc_pfad: str, ziel_ordner: str) -> Tuple[List[str], Dict[str, Dict[str, str]]]:
    """Die EINE CI/CD: SAI.qc parsen → pro Sektion ein eigen-CLI deployen.

    Ersetzungsheilung nur bei Abweichung (falsch → weg → richtig), sonst
    bleibt die Datei unangetastet (nie wieder anfassen). Registry: INDEX.json.
    """
    with open(qc_pfad, "r", encoding="utf-8") as f:
        sektionen = qc.parse(f.read())
    os.makedirs(ziel_ordner, exist_ok=True)
    index_pfad = os.path.join(ziel_ordner, "INDEX.json")
    index: Dict[str, Dict[str, str]] = {}
    if os.path.exists(index_pfad):
        with open(index_pfad, "r", encoding="utf-8") as f:
            index = json.load(f)

    gebaut: List[str] = []
    for name, block in sektionen.items():
        text = _cli_text(name, block, qc.unwrap(block))
        sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
        pfad = os.path.join(ziel_ordner, f"{name}.py")
        if os.path.exists(pfad):
            with open(pfad, "r", encoding="utf-8") as f:
                ist = f.read()
            if ist == text:
                continue
            os.remove(pfad)
        with open(pfad, "w", encoding="utf-8") as f:
            f.write(text)
        index[name] = {"sha256": sha, "quelle": qc_pfad}
        gebaut.append(name)

    with open(index_pfad, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, sort_keys=True)
        f.write("\n")
    return sorted(gebaut), index


def tagebuch(ziel_ordner: str, gebaut: List[str], qc_pfad: str) -> str:
    """Multi-CLI-Bautag an bautagebuch.md (die eine CI/CD protokolliert)."""
    tagebuch_pfad = os.path.join(os.path.dirname(ziel_ordner) or ".", "bautagebuch.md")
    zeilen = [
        f"## BAUTAG {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} — Multi-CLI-Deploy",
        f"- Quelle: {qc_pfad} (qc = QuellCode, vier Optionen, JK-Takt)",
        f"- Deployed: {len(gebaut)} eigen-CLI(s), stdlib-only, offline, kein Server",
    ]
    for name in gebaut:
        zeilen.append(f"  - {ziel_ordner}/{name}.py")
    zeilen.append("- Netz: cli/INDEX.json — die eine CI/CD-Registry (nie wieder server-abhaengig)")
    with open(tagebuch_pfad, "a", encoding="utf-8") as f:
        f.write("\n".join(zeilen) + "\n")
    return tagebuch_pfad
