"""Dauerlauf — jeder Befehl wird registriert und immer wieder zum Laufen gebracht.

Siehe gesendet-Nachricht (Dauerlauf-Regel) und heilung_ci_cd.md:

  "Jeder Befehl der irgendetwas also zum laufen gebracht hat soll da
   drinne stehen und es die ganze Zeit erneut zum laufen bringen:
   durchscannen dann abbrechen verbessern bearbeiten also erweitern
   dann erneut laufen lassen wieder alles gehen wieder abbrechen wieder
   verbessern erweitern und so weiter und so fort."

Zyklus (immer wieder):
  1. DURCHSCANNEN   — sai scan (Deep-Secure-Abgleich)
  2. LAUFEN LASSEN  — alle registrierten Befehle (Tests, Engines, Autopilot,
                      qc, JK-Takt, Frontend, Manifest, …) — bis alles ging
  3. ABBRECHEN      — beim ersten FEHLER wird der Lauf an der Stelle
                      abgebrochen (der Rest des Zyklus li weiter)
  4. VERBESSERN     — Ersetzungsheilung (FIX anwenden) + Autopilot
                      (erweitern, Kombi-Module) + qc-Deploy (erweitern, CLIs)
  5. WIEDER         — der naechste Zyklus laesst wieder ALLES laufen

Lauf-Register: lauf_register.md — jede Zeile ein Befehl, der etwas zum
Laufen gebracht hat (Zeit · Befehl · Status · Dauer). Gebunden nach
Speicher-Druck-Regel: MAX_ZYKLEN = 64 (endlos = immer wieder von vorn,
ein Lauf hoechstens 64 Zyklen), Timeout je Befehl.
"""

import os
import subprocess
import sys
import time
from typing import Dict, List, Optional, Tuple

from sai.core import abgleich as ab
from sai.core import autopilot as ap
from sai.core import multi_cli as mcli

MAX_ZYKLEN = 64
"""Harte Obergrenze eines Laufs (Speicher-Druck-Regel) — endlos = erneut starten."""

MAX_TIMEOUT = 300
"""Harte Obergrenze je Befehl in Sekunden."""

REGISTER_NAME = "lauf_register.md"

REGISTER_KOPF = """# LAUF-REGISTER — jeder Befehl, der etwas zum Laufen gebracht hat

Siehe sai/core/dauerlauf.py: durchscannen → laufen lassen → abbrechen →
verbessern/erweitern → wieder laufen lassen, und so weiter und so fort.

| Zeit (UTC) | Zyklus | Befehl | Status | Dauer (ms) |
|---|---|---|---|---|
"""


def _sai_argv(*teile: str) -> List[str]:
    return [sys.executable, "-m", "sai", *teile]


def standard_befehle() -> List[Tuple[str, List[str]]]:
    """Alle Befehle, die etwas zum Laufen bringen — der ganze CLI-Umfang."""
    return [
        ("tests", [sys.executable, "-m", "unittest", "discover", "-s", "tests"]),
        ("cell_cloud", _sai_argv("cellcloud", "--sperrungen", "2", "--mieten", "4")),
        ("chain_manager", _sai_argv("chains")),
        ("wert_pfad", _sai_argv("wert")),
        ("side_chain_bridge", _sai_argv("bridge")),
        ("jettons", _sai_argv("jettons")),
        ("cell_kette", _sai_argv("kette")),
        ("frontend", _sai_argv("ui", "alle")),
        ("charts", _sai_argv("charts")),
        ("tesserakt", _sai_argv("tesserakt")),
        ("autopilot_plan", _sai_argv("auto", "--trocken")),
        ("autopilot_bau", _sai_argv("auto")),
        ("qc_sektionen", _sai_argv("qc", "--trocken")),
        ("multi_cli_deploy", _sai_argv("qc")),
        ("jk_takt", _sai_argv("qc", "--puls", "4")),
        ("manifest", _sai_argv("manifest")),
    ]


class Dauerlauf:
    """Der immer-wieder-Lauf: durchscannen · laufen · abbrechen · verbessern · wieder."""

    def __init__(
        self,
        wurzel: str = ".",
        zyklen: int = 1,
        endlos: bool = False,
        timeout: int = 120,
        befehle: Optional[List[Tuple[str, List[str]]]] = None,
        register: Optional[str] = None,
    ) -> None:
        if timeout < 1 or timeout > MAX_TIMEOUT:
            raise ValueError(f"Timeout muss 1..{MAX_TIMEOUT} sein (gebundener Speicher).")
        self._wurzel = wurzel
        self._zyklen = MAX_ZYKLEN if endlos else max(1, min(zyklen, MAX_ZYKLEN))
        self._endlos = endlos
        self._timeout = timeout
        self._befehle = standard_befehle() if befehle is None else list(befehle)
        self._register = register if register is not None else os.path.join(wurzel, REGISTER_NAME)

    @property
    def register_pfad(self) -> str:
        return self._register

    def _registriere(self, zyklus: int, name: str, argv: List[str], status: str, dauer_ms: int) -> None:
        if not os.path.exists(self._register):
            with open(self._register, "w", encoding="utf-8") as f:
                f.write(REGISTER_KOPF)
        zeit = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        befehl = " ".join(argv[3:]) if argv[:3] == [sys.executable, "-m", "sai"] else " ".join(argv)
        with open(self._register, "a", encoding="utf-8") as f:
            f.write(f"| {zeit} | {zyklus} | {name} (`{befehl}`) | {status} | {dauer_ms} |\n")

    def laufe_befehl(self, zyklus: int, name: str, argv: List[str]) -> Dict[str, object]:
        """Einen Befehl laufen lassen und ihn registrieren — immer."""
        start = time.monotonic()
        abgebrochen = False
        rueckgabe = 0
        try:
            erg = subprocess.run(
                argv, cwd=self._wurzel, capture_output=True, text=True, timeout=self._timeout
            )
            rueckgabe = erg.returncode
        except subprocess.TimeoutExpired:
            rueckgabe = -1
            abgebrochen = True
        dauer_ms = int((time.monotonic() - start) * 1000)
        status = "ABBROCHEN" if abgebrochen else ("OK" if rueckgabe == 0 else "FEHLER")
        self._registriere(zyklus, name, argv, status, dauer_ms)
        return {
            "name": name,
            "rueckgabe": rueckgabe,
            "abgebrochen": abgebrochen,
            "dauer_ms": dauer_ms,
            "status": status,
        }

    def verbessere(self) -> Dict[str, object]:
        """Verbessern · bearbeiten · erweitern: FIX + Autopilot + qc-Deploy."""
        fixes = ab.heile_zaune(self._wurzel, anwenden=True)
        gebaut_kombi = ap.Autopilot(wurzel=self._wurzel, heilen=False).lauf()["gebaut"]
        gebaut_clis: List[str] = []
        qc_pfad = os.path.join(self._wurzel, "SAI.qc")
        if os.path.exists(qc_pfad):
            gebaut_clis, _ = mcli.deploye(qc_pfad, os.path.join(self._wurzel, "cli"))
            if gebaut_clis:
                mcli.tagebuch(os.path.join(self._wurzel, "cli"), gebaut_clis, "SAI.qc")
        return {"fixes": fixes, "kombi": gebaut_kombi, "clis": gebaut_clis}

    def zyklus(self, nr: int) -> Tuple[List[Dict[str, object]], Dict[str, object]]:
        """Durchscannen → laufen lassen → abbrechen → verbessern → (wieder)."""
        ergebnisse = [self.laufe_befehl(nr, "durchscannen", _sai_argv("scan"))]
        for name, argv in self._befehle:
            erg = self.laufe_befehl(nr, name, argv)
            ergebnisse.append(erg)
            if erg["rueckgabe"] != 0 or erg["abgebrochen"]:
                break
        verbessert = self.verbessere()
        return ergebnisse, verbessert

    def lauf(self) -> Dict[str, object]:
        """Die ganze Zeit erneut zum Laufen bringen — gebunden auf MAX_ZYKLEN."""
        bericht: Dict[str, object] = {
            "zyklen": 0,
            "befehle": 0,
            "fehler": 0,
            "verbessert": {"fixes": [], "kombi": [], "clis": []},
            "endlos": self._endlos,
        }
        for nr in range(1, self._zyklen + 1):
            ergebnisse, verbessert = self.zyklus(nr)
            bericht["zyklen"] = nr
            bericht["befehle"] = bericht["befehle"] + len(ergebnisse)
            for erg in ergebnisse:
                if erg["rueckgabe"] != 0 or erg["abgebrochen"]:
                    bericht["fehler"] = bericht["fehler"] + 1
            for schluessel in ("fixes", "kombi", "clis"):
                bericht["verbessert"][schluessel] = (
                    bericht["verbessert"][schluessel] + verbessert[schluessel]
                )
        return bericht
