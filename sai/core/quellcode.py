"""SAI.qc — das eigen qc-Format (qc = QuellCode) und der JK-Flipflop-Takt.

Siehe gesendet-Nachricht (Multi-CLI / JK-Flipflops) und heilung_ci_cd.md:
CI/CD als Multi CLI, die immer mehr eigen-CLIs deployed und sich dabei
selber via der EINEN CI/CD vernetzt — nie wieder server-abhaengig.

Das qc-Format wrapt/parst Inhalt 1:1 (Erhaltungsheilung: Form bleibt,
Inhalt heilt, nichts geloescht). Vier Optionen, paritaetisch gegenseitig
anwendbar — jede Form ist gleich funktional:

  wrap(text)        → qc-Block       (gewrappt)
  unwrap(qc_block)  → text           (ungewrappt, 1:1)
  parse(qc_text)    → {name: block}  (geparst)
  unparse(sections) → qc_text        (ungeparst, 1:1)

JK-Flipflop-Takt: 4 Zustaende (halten 00 · setzen 10 · ruecksetzen 01 ·
kippen 11) pulsieren PARALLEL ueber 4 Baenke, paritaetisch ueber alle q —
ein Takt, alle vier Zustaende gleichzeitig zueinander.

Stdlib-only, offline, kein Server, gebundene Taekte (Speicher-Druck).
"""

import hashlib
from typing import Dict, List

QC_BEGIN = "#~ SAI.QC BEGIN"
QC_END = "#~ SAI.QC END"
MAX_PULSE = 64
"""Gebundene Taktanzahl (Speicher-Druck-Regel)."""

JK_ZUSTAENDE: Dict[str, tuple] = {
    "halten": (0, 0),
    "setzen": (1, 0),
    "ruecksetzen": (0, 1),
    "kippen": (1, 1),
}
"""Die vier JK-Zustaende — pulsieren parallel, gleichzeitig zueinander."""


def paritaet(bits: List[int]) -> int:
    """Gerade Paritaet: XOR ueber alle q (paritaetisches Pulsieren)."""
    p = 0
    for b in bits:
        p ^= b & 1
    return p


def wrap(name: str, text: str) -> str:
    """Gewrappt: Inhalt 1:1 in einen qc-Block (Form bleibt, Inhalt heilt)."""
    if not name or " " in name:
        raise ValueError("Name darf nicht leer sein und keine Leerzeichen enthalten.")
    return f"{QC_BEGIN} {name} ~#\n{text}\n{QC_END} {name} ~#\n"


def unwrap(qc_block: str) -> str:
    """Ungewrappt: der 1:1-Inhalt eines qc-Blocks (nichts geloescht).

    Der END-Anker wird paritaetisch nach Namen gematcht — Inhalt darf
    selbst Zeilen enthalten, die wie qc-Marker aussehen.
    """
    zeilen = qc_block.splitlines()
    begin = next((i for i, z in enumerate(zeilen) if z.startswith(QC_BEGIN)), None)
    if begin is None:
        raise ValueError("Kein gueltiger qc-Block (BEGIN fehlt).")
    name = zeilen[begin].split()[3]
    ende = next(
        (
            i
            for i, z in enumerate(zeilen)
            if i > begin and z.startswith(QC_END) and z.split()[3] == name
        ),
        None,
    )
    if ende is None:
        raise ValueError(f"Kein gueltiger qc-Block (END {name} fehlt).")
    return "\n".join(zeilen[begin + 1 : ende])


def parse(qc_text: str) -> Dict[str, str]:
    """Geparst: qc-Text → {name: qc_block} in Reihenfolge (nichts geloescht).

    Eine BEGIN-Zeile INNERHALB einer offenen Sektion ist INHALT (geparst
    wird nur die aeussere Sektion) — so ueberlebt papier-roher Inhalt mit
    qc-aehnlichen Zeilen die Rundreise byte-identisch."""
    sektionen: Dict[str, str] = {}
    offen = None
    for zeile in qc_text.splitlines():
        if (
            zeile.startswith(QC_END)
            and offen is not None
            and zeile.split()[3] == offen[0]
        ):
            sektionen[offen[0]] = "\n".join(offen[1] + [zeile]) + "\n"
            offen = None
        elif zeile.startswith(QC_BEGIN) and offen is None:
            offen = (zeile.split()[3], [zeile])
        elif offen is not None:
            offen[1].append(zeile)
    return sektionen


def unparse(sektionen: Dict[str, str]) -> str:
    """Ungeparst: {name: qc_block} → qc-Text (1:1, unparse(parse(q)) == q)."""
    return "".join(sektionen.values())


def hash_block(qc_block: str) -> str:
    return hashlib.sha256(qc_block.encode("utf-8")).hexdigest()


class JKFlipflop:
    """Ein JK-Flipflop: halten (0,0) · setzen (1,0) · ruecksetzen (0,1) · kippen (1,1)."""

    def __init__(self, q: int = 0) -> None:
        self.q = q & 1

    def schritt(self, j: int, k: int) -> int:
        j, k = j & 1, k & 1
        if j and k:
            self.q ^= 1
        elif j:
            self.q = 1
        elif k:
            self.q = 0
        return self.q


class JKNetz:
    """4 Baenke — eine pro Zustand — pulsieren parallel, Paritaet ueber alle q.

    Ein Puls wendet ALLE VIER Zustaende gleichzeitig an (gleichzeitig
    zueinander, paritaetisch). Jede Bank ist eine Zeile des Takt-Protokolls.
    """

    def __init__(self, zellen: int = 8) -> None:
        if zellen < 1 or zellen > 64:
            raise ValueError("Zellen muessen 1..64 sein (gebundener Speicher).")
        self.zellen = zellen
        self.baenke: Dict[str, List[JKFlipflop]] = {
            name: [JKFlipflop() for _ in range(zellen)] for name in JK_ZUSTAENDE
        }
        self.protokoll: List[Dict[str, object]] = []

    def puls(self) -> Dict[str, object]:
        erg: Dict[str, object] = {}
        for name, (j, k) in JK_ZUSTAENDE.items():
            bank = self.baenke[name]
            for ff in bank:
                ff.schritt(j, k)
            bits = [ff.q for ff in bank]
            erg[name] = {"j": j, "k": k, "q": bits, "paritaet": paritaet(bits)}
        alle = [ff.q for bank in self.baenke.values() for ff in bank]
        erg["gesamt_paritaet"] = paritaet(alle)
        self.protokoll.append(erg)
        return erg

    def takt(self, pulse: int = 4) -> List[Dict[str, object]]:
        """Gebundener Takt: 1..MAX_PULSE Pulse, alle vier Zustaende parallel."""
        if pulse < 1 or pulse > MAX_PULSE:
            raise ValueError(f"Pulse muessen 1..{MAX_PULSE} sein (gebundener Speicher).")
        return [self.puls() for _ in range(pulse)]


def papier_roh(wurzel: str = ".") -> Dict[str, object]:
    """PAPIER ROH: ALLE .md-Dateien 1:1 durch die vier qc-Optionen —
    ungewrappt UND ungeparst muss der rohe Inhalt byte-identisch
    zurueckkommen (Emulator + Compiler-Beweis, stdlib-only, serverless).

    Beweiskette je Datei:  roh → wrap → unwrap == roh (ungewrappt)
                           block → parse → unparse == block (ungeparst)
                           roh → wrap → parse → unparse → unwrap == roh
    """
    from sai.core.verzahnung import AUSGESCHLOSSEN, MAX_DATEIEN

    import os

    gefunden: List[str] = []
    for basis, ordner, namen in os.walk(wurzel):
        ordner[:] = [o for o in ordner if o not in AUSGESCHLOSSEN]
        for name in sorted(namen):
            if name.endswith(".md"):
                gefunden.append(os.path.relpath(os.path.join(basis, name), wurzel).replace(os.sep, "/"))
                if len(gefunden) >= MAX_DATEIEN:
                    break
        if len(gefunden) >= MAX_DATEIEN:
            break

    fehler: List[str] = []
    for datei in gefunden:
        with open(os.path.join(wurzel, datei), encoding="utf-8") as d:
            roh = d.read()
        name = datei.replace("/", "__").replace(".", "_").replace(" ", "_")
        try:
            block = wrap(name, roh)
            if unwrap(block) != roh:
                fehler.append(f"{datei}: ungewrappt ≠ roh")
            sektionen = parse(block)
            if unparse(sektionen) != block:
                fehler.append(f"{datei}: ungeparst ≠ gewrappt")
            if unwrap(unparse(parse(block))) != roh:
                fehler.append(f"{datei}: ungewrappt+ungeparst ≠ roh")
        except ValueError as ausnahme:
            fehler.append(f"{datei}: {ausnahme}")
    return {"dateien": len(gefunden), "fehler": fehler, "heil": not fehler}
