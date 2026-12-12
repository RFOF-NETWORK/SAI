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
  3. SELBSTHEILUNG  — bei FEHLER loest der Bot das Problem ZUERST SELBST
                      via JK-Flipflop (FF): halten = beobachten · setzen =
                      reparieren (FIX + Manifest) · ruecksetzen = neu
                      aufbauen (Autopilot + qc-Deploy) · kippen = erneut
                      laufen lassen — gebunden, paritaetisch protokolliert
  4. ABBRECHEN      — NUR NOCH FALLBACK: wenn alle vier JK-Zustaende
                      nichts loesen, wird an der Stelle abgebrochen
  5. VERBESSERN     — erweitern: Autopilot + qc-Deploy + FIX
  6. WIEDER         — der naechste Zyklus laesst wieder ALLES laufen

Lauf-Register: lauf_register.md — jede Zeile ein Befehl, der etwas zum
Laufen gebracht hat (Zeit · Befehl · Status · Dauer), Heilung kompakt
pro Zustand. Gebunden nach Speicher-Druck-Regel: MAX_ZYKLEN = 64,
MAX_TIMEOUT = 300, vier Heilzustaende je Fehler.

KEINE DAUERSCHLEIFE: Gestoppt/Abgebrochen ist an und interaktiv oder
einfach aus. Die Selbstheilung wird je fehlgeschlagenem Befehl GENAU
EINMAL durchlaufen (hoechstens 4 JK-Zustaende, keine Wiederholung der
Heilung im selben Zyklus) — danach Fallback-Abbruch und der naechste
Zyklus ist ein frischer Lauf. So gibt es immer wieder Updates, statt
sich im Heilen zu drehen.
"""

import hashlib
import os
import subprocess
import sys
import time
from typing import Dict, List, Optional, Tuple

from sai.core import abgleich as ab
from sai.core import autopilot as ap
from sai.core import multi_cli as mcli
from sai.core import quellcode as qcode

MAX_ZYKLEN = 64
"""Harte Obergrenze eines Laufs (Speicher-Druck-Regel) — endlos = erneut starten."""

MAX_TIMEOUT = 300
"""Harte Obergrenze je Befehl in Sekunden."""

MAX_HEILPULSE = 4
"""Vier JK-Zustaende je Fehler — mehr Heilung gibt es nicht (gebunden)."""

JK_HEILUNG: Tuple[Tuple[str, str], ...] = (
    ("halten", "beobachten: Befehl erneut messen (fluechtig?)"),
    ("setzen", "reparieren: FIX anwenden + Manifest erneuern"),
    ("ruecksetzen", "neu aufbauen: Autopilot + qc-Deploy (INDEX-geprueft)"),
    ("kippen", "kippen: Befehl erneut laufen lassen"),
)
"""Die vier JK-Zustaende als Heilungs-Stufen — pulsieren der Reihe nach,
jede Stufe wird sofort am fehlgeschlagenen Befehl geprueft (paritaetisch)."""

REGISTER_NAME = "lauf_register.md"

REGISTER_KOPF = """# LAUF-REGISTER — jeder Befehl, der etwas zum Laufen gebracht hat

Siehe sai/core/dauerlauf.py: durchscannen → laufen lassen → abbrechen →
verbessern/erweitern → wieder laufen lassen, und so weiter und so fort.
Jede Interaktion hat Hash und Id — verkettet ab Genesis (jede Interaktion
hat hash, also auch id; alte 5-Spalten-Zeilen bleiben als Erhaltungsheilung).

| Zeit (UTC) | Zyklus | Befehl | Status | Dauer (ms) | Id | Hash |
|---|---|---|---|---|---|---|
"""

GENESIS_HASH = "0" * 64
"""Die Interaktions-Kette beginnt wie jede History an der Genesis (0*64)."""


def interaktions_hash(vorher_hash: str, zeit: str, zyklus: int, name: str, befehl: str, status: str, dauer_ms: int) -> str:
    roh = f"{vorher_hash}|{zeit}|{zyklus}|{name}|{befehl}|{status}|{dauer_ms}".encode("utf-8")
    return hashlib.sha256(roh).hexdigest()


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
        ("bridge_kette", _sai_argv("bridgekette")),
        ("eigentuemer", _sai_argv("owner")),
        ("telegram_bot", _sai_argv("bot", "--trocken")),
        ("tonviewer", _sai_argv("tonviewer", "--trocken")),
        ("historie", _sai_argv("historie")),
        ("verzahnung", _sai_argv("verzahnung")),
        ("seiten_status", _sai_argv("seiten")),
        ("jettons", _sai_argv("jettons")),
        ("cell_kette", _sai_argv("kette")),
        ("frontend", _sai_argv("ui", "alle")),
        ("charts", _sai_argv("charts")),
        ("tesserakt", _sai_argv("tesserakt")),
        ("autopilot_plan", _sai_argv("auto", "--trocken")),
        ("autopilot_bau", _sai_argv("auto")),
        ("qc_sektionen", _sai_argv("qc", "--trocken")),
        ("qc_papier_roh", _sai_argv("qc", "--papier-roh")),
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
        self._vorher_hash = self._letzter_register_hash()

    def _letzter_register_hash(self) -> str:
        if not os.path.exists(self._register):
            return GENESIS_HASH
        letzter = GENESIS_HASH
        with open(self._register, "r", encoding="utf-8") as f:
            for zeile in f:
                teile = zeile.strip().strip("|").split("|")
                if len(teile) == 7 and teile[1].strip().isdigit() and len(teile[-1].strip()) == 64:
                    letzter = teile[-1].strip()
        return letzter

    @property
    def register_pfad(self) -> str:
        return self._register

    def _registriere(self, zyklus: int, name: str, argv: List[str], status: str, dauer_ms: int) -> None:
        if not os.path.exists(self._register):
            with open(self._register, "w", encoding="utf-8") as f:
                f.write(REGISTER_KOPF)
        zeit = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        befehl = " ".join(argv[3:]) if argv[:3] == [sys.executable, "-m", "sai"] else " ".join(argv)
        inter_hash = interaktions_hash(self._vorher_hash, zeit, zyklus, name, befehl, status, dauer_ms)
        inter_id = "i-" + inter_hash[:12]
        with open(self._register, "a", encoding="utf-8") as f:
            f.write(f"| {zeit} | {zyklus} | {name} (`{befehl}`) | {status} | {dauer_ms} | {inter_id} | {inter_hash} |\n")
        self._vorher_hash = inter_hash

    def pruefe_register(self) -> List[str]:
        """Interaktions-Kette nachweisen: jede Id/Hash-Zeile verkettet ab Genesis."""
        fehler: List[str] = []
        vorher: str | None = None
        nr = 0
        with open(self._register, "r", encoding="utf-8") as f:
            for zeile in f:
                teile = zeile.strip().strip("|").split("|")
                if len(teile) != 7 or not teile[1].strip().isdigit():
                    continue
                nr += 1
                zeit, zyklus, befehl, status, dauer, inter_id, inter_hash = (t.strip() for t in teile)
                name = befehl.split(" (`", 1)[0]
                kern = befehl.split("(`", 1)[-1].rsplit("`)", 1)[0]
                soll = interaktions_hash(vorher or GENESIS_HASH, zeit, int(zyklus), name, kern, status, int(dauer))
                if inter_hash != soll:
                    fehler.append(f"Interaktion {nr} ({inter_id}): Hash falsch")
                vorher = inter_hash
        return fehler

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

    def heile(self, zyklus: int, name: str, argv: List[str]) -> Dict[str, object]:
        """JK-FF-Selbstheilung: die vier Zustaende loesen das Problem, was loesbar ist.

        Je Zustand: Mittel anwenden, dann den fehlgeschlagenen Befehl sofort
        wieder laufen lassen (paritaetisch geprueft, kompakt registriert).
        Geheilt → Zyklus li normal weiter. Erst wenn ALLE VIER Zustaende
        nichts loesen, gibt der Aufrufer als FALLBACK ab.

        Keine Dauerschleife: GENAU EIN Durchlauf, hoechstens MAX_HEILPULSE
        Zustaende, keine Wiederholung der Heilung im selben Zyklus.
        """
        protokoll: List[Dict[str, object]] = []
        q_bits: List[int] = []
        for zustand, aktion in JK_HEILUNG[:MAX_HEILPULSE]:
            if zustand == "setzen":
                ab.heile_zaune(self._wurzel, anwenden=True)
                self.laufe_befehl(zyklus, f"heilung:setzen:manifest", _sai_argv("manifest"))
            elif zustand == "ruecksetzen":
                ap.Autopilot(wurzel=self._wurzel, heilen=False).lauf()
                qc_pfad = os.path.join(self._wurzel, "SAI.qc")
                if os.path.exists(qc_pfad):
                    mcli.deploye(qc_pfad, os.path.join(self._wurzel, "cli"))
            probe = self.laufe_befehl(zyklus, f"heilung:{zustand}→{name}", argv)
            geheilt = probe["rueckgabe"] == 0 and not probe["abgebrochen"]
            q_bits.append(1 if geheilt else 0)
            protokoll.append(
                {"zustand": zustand, "aktion": aktion, "geheilt": geheilt}
            )
            if geheilt:
                return {
                    "geheilt": True,
                    "zustand": zustand,
                    "q": q_bits,
                    "paritaet": qcode.paritaet(q_bits),
                    "protokoll": protokoll,
                }
        return {
            "geheilt": False,
            "zustand": None,
            "q": q_bits,
            "paritaet": qcode.paritaet(q_bits),
            "protokoll": protokoll,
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
        """Durchscannen → laufen lassen → SELBSTHEILUNG via JK-FF → FALLBACK: abbrechen → verbessern."""
        ergebnisse = [self.laufe_befehl(nr, "durchscannen", _sai_argv("scan"))]
        for name, argv in self._befehle:
            erg = self.laufe_befehl(nr, name, argv)
            ergebnisse.append(erg)
            if erg["rueckgabe"] != 0 or erg["abgebrochen"]:
                heil = self.heile(nr, name, argv)
                if heil["geheilt"]:
                    continue
                self._registriere(
                    nr,
                    f"abbruch:fallback ({name} unloesbar nach 4 JK-Zustaenden, q={heil['q']}, P={heil['paritaet']})",
                    argv,
                    "FEHLER",
                    0,
                )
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
