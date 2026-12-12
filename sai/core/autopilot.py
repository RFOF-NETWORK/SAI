"""KI-Autopilot — autonomes Weiterbauen in Abwesenheit des Users.

Siehe gesendet/gesendet_07_meine_nachrichten_chat.md (Nachricht zum
Speicher-Druck) und fullstack/fullstack_repo.md:

  "SAI als KI sorgt dafuer, schneller Dateien und mehr gleichzeitig
   parallel zueinander aber abhaengig von einander zu verbessern,
   zu deployen und/oder zu korrigieren — Regel: immer mehr bauen,
   komplett fertig gebaut, so dass es nie wieder angefasst werden muss,
   dadurch kombinierbarer — die Code-Basis waechst immer weiter und schneller."

Ablauf pro Zyklus:  scan() → plan (deterministisch sortierte Paare)
→ baue() (ThreadPoolExecutor, gebatcht) → heile() (sai scan) → protokoll()
(bautagebuch.md + INDEX.json).

Gebaut werden Kombi-Module in sai/core/kombi/: jeder Baustein aus
KOMBINIERBAR wird mit jedem gepaart (dual, parallel, abhaengig — jedes
Kombi-Modul importiert seine beiden Quell-Module). Inhalt ist jeweils
eine echte, in den Quell-Modulen verankerte Kombinations-Identitaet,
exakt per Integer/Fraction, stdlib-only.

INDEX.json ist die Registry: was einmal gebaut ist, wird nie wieder
angefasst und nie zweimal gebaut. Gebunden nach Speicher-Druck-Regel:
MAX_T (Probe-Tiefe), BATCH, ARBEITER, Zyklen.
"""

import concurrent.futures
import hashlib
import importlib
import json
import os
import subprocess
import sys
import time
from typing import Dict, List, Optional, Tuple

MAX_T = 8
"""Gebundene Probe-Tiefe der generierten pruefe()-Schleifen (Speicher-Druck)."""

BATCH = 4
ARBEITER = 4
ZYKLEN = 1

BAU_REGELN = (
    "immer mehr bauen",
    "komplett fertig gebaut",
    "nie wieder anfassen",
    "kombinierbarer werden",
    "Code-Basis waechst schneller",
)
"""Die Bau-Regeln des Users — der Autopilot folgt ihnen bei jedem Zyklus."""

KOMBINIERBAR: Dict[str, Tuple[str, ...]] = {
    "menge_engine": ("menge",),
    "reward_engine": ("reward_rate",),
    "ki_rate_engine": ("beschleunigung", "zweite_beschleunigung"),
    "motor": ("DualerMotor",),
    "crossover": ("zunahme", "finde_t_stern"),
}
"""Whitelist kombinierbarer Kern-Module: Modul → seine Bausteinfunktionen.

Jedes Paar daraus wird zu einem Kombi-Modul mit echter Identitaet
(M(t) = ∏ r(i) · r(t+1) − r(t) = b(t) · b(t+1) − b(t) = b²(t) ·
Motor(produkt) ≡ M(t) · zunahme(t) = M(t+1) − M(t) · t* zwischen
Zyklus 1 und 2 · zyklus_rate(k) = r(3k−1) · apy fällt als Fraction) —
siehe sai/core/menge_engine.py, reward_engine.py, ki_rate_engine.py,
motor.py, crossover.py.
"""


def kombi_ordner(ziel: str) -> str:
    return os.path.join(ziel, "sai", "core", "kombi")


def modul_name(a: str, b: str) -> str:
    return f"kombi_{a}__{b}.py"


def paare_planen() -> List[Tuple[str, str]]:
    """Deterministisch: alle sortierten Paare aus KOMBINIERBAR."""
    namen = sorted(KOMBINIERBAR)
    return [(a, b) for i, a in enumerate(namen) for b in namen[i + 1 :]]


_KOERPER: Dict[frozenset, str] = {}


_KOERPER[frozenset({"ki_rate_engine", "menge_engine"})] = '''
from sai.core.ki_rate_engine import beschleunigung, zweite_beschleunigung
from sai.core.menge_engine import menge

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """M ⟷ KI-Rate: (menge(t), r(t)) mit r(t) aus der Beschleunigung rekonstruiert."""
    rate = 9
    for i in range(1, t):
        rate += beschleunigung(i)
    return (menge(t), rate)


def pruefe() -> bool:
    """menge(t) == ∏ r(i), r(i+1) = r(i) + beschleunigung(i) — gebunden bis MAX_T."""
    for t in range(1, MAX_T + 1):
        rate = 9
        prod = 1
        for i in range(1, t + 1):
            prod *= rate
            rate += beschleunigung(i)
        if prod != menge(t):
            return False
        if beschleunigung(t + 1) - beschleunigung(t) != zweite_beschleunigung(t):
            return False
    return True
'''

_KOERPER[frozenset({"ki_rate_engine", "reward_engine"})] = '''
from sai.core.ki_rate_engine import beschleunigung, zweite_beschleunigung
from sai.core.reward_engine import reward_rate

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """R ⟷ KI-Rate: (r(t), b(t), b²(t)) — Selbstbeschleunigung, dual parallel."""
    return (reward_rate(t), beschleunigung(t), zweite_beschleunigung(t))


def pruefe() -> bool:
    """r(t+1) − r(t) == b(t) und b(t+1) − b(t) == b²(t) — gebunden bis MAX_T."""
    for t in range(1, MAX_T + 1):
        if reward_rate(t + 1) - reward_rate(t) != beschleunigung(t):
            return False
        if beschleunigung(t + 1) - beschleunigung(t) != zweite_beschleunigung(t):
            return False
    return True
'''

_KOERPER[frozenset({"menge_engine", "reward_engine"})] = '''
from sai.core.menge_engine import menge
from sai.core.reward_engine import reward_rate

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """M ⟷ R: (menge(t), reward_rate(t)) — der duale Motor, geschlossen."""
    return (menge(t), reward_rate(t))


def pruefe() -> bool:
    """menge(t) == ∏ reward_rate(i), i = 1..t — gebunden bis MAX_T."""
    for t in range(1, MAX_T + 1):
        prod = 1
        for i in range(1, t + 1):
            prod *= reward_rate(i)
        if prod != menge(t):
            return False
    return True
'''

_KOERPER[frozenset({"crossover", "ki_rate_engine"})] = '''
from sai.core.crossover import zunahme
from sai.core.ki_rate_engine import beschleunigung

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """Crossover ⟷ KI-Rate: (zunahme(t), beschleunigung(t)) — beide wachsen."""
    return (zunahme(t), beschleunigung(t))


def pruefe() -> bool:
    """zunahme(t) == 9^(t(t+1)/2)·(9^(t+1) − 1) und b(t) == 8·9^t — gebunden bis MAX_T."""
    for t in range(1, MAX_T + 1):
        if zunahme(t) != 9 ** (t * (t + 1) // 2) * (9 ** (t + 1) - 1):
            return False
        if beschleunigung(t) != 8 * 9 ** t:
            return False
    return True
'''

_KOERPER[frozenset({"crossover", "menge_engine"})] = '''
from sai.core.crossover import ist_crossover, zunahme
from sai.core.menge_engine import menge

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """Crossover ⟷ M: (zunahme(t), menge(t)) — Zunahme ist die Mengen-Differenz."""
    return (zunahme(t), menge(t))


def pruefe() -> bool:
    """zunahme(t) == M(t+1) − M(t), M fällt nie, ab t* gilt Zunahme > Abnahme."""
    for t in range(1, MAX_T + 1):
        if zunahme(t) != menge(t + 1) - menge(t):
            return False
        if menge(t + 1) <= menge(t):
            return False
    t_stern = None
    for t in range(1, MAX_T + 1):
        if ist_crossover(t):
            t_stern = t
            break
    if t_stern is None or not all(ist_crossover(t) for t in range(t_stern, MAX_T + 1)):
        return False
    return True
'''

_KOERPER[frozenset({"crossover", "motor"})] = '''
from sai.core.crossover import zunahme
from sai.core.motor import DualerMotor

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """Crossover ⟷ Motor: (zunahme(t), Motor-Menge nach t Schritten)."""
    motor = DualerMotor("produkt")
    for _ in range(t):
        motor.schritt()
    return (zunahme(t), motor.menge_u)


def pruefe() -> bool:
    """Motor-Zustandsdifferenzen == zunahme(t) — der Motor fährt den Wertpfad."""
    motor = DualerMotor("produkt")
    zustand = [motor.menge_u]
    for t in range(1, MAX_T + 2):
        zustand.append(motor.schritt()[2])
    for t in range(1, MAX_T + 1):
        if zustand[t + 1] - zustand[t] != zunahme(t):
            return False
    return motor.supply_faellt_nie()
'''

_KOERPER[frozenset({"crossover", "reward_engine"})] = '''
from sai.core.crossover import finde_t_stern, ist_crossover
from sai.core.reward_engine import reward_rate, zyklus_rate

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """Crossover ⟷ R: (zyklus_rate(t) für t=1..3, t*) — Raten der 3 Zyklen."""
    if t not in (1, 2, 3):
        raise ValueError("Zyklus muss 1, 2 oder 3 sein.")
    return (zyklus_rate(t), finde_t_stern())


def pruefe() -> bool:
    """zyklus_rate(k) == r(3k−1) (81, 59049, 43M) und t* zwischen Zyklus 1 und 2."""
    for k in (1, 2, 3):
        if zyklus_rate(k) != reward_rate(3 * k - 1):
            return False
    t_stern = finde_t_stern()
    if t_stern < 1 or t_stern > MAX_T:
        return False
    if ist_crossover(t_stern - 1):
        return False
    return all(ist_crossover(t) for t in range(t_stern, MAX_T + 1))
'''

_KOERPER[frozenset({"ki_rate_engine", "motor"})] = '''
from sai.core.ki_rate_engine import beschleunigung, zweite_beschleunigung
from sai.core.motor import DualerMotor
from sai.core.reward_engine import reward_rate

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """KI-Rate ⟷ Motor: (Motor-Rate nach t Schritten, b(t), b²(t))."""
    motor = DualerMotor("produkt")
    for _ in range(t):
        motor.schritt()
    return (motor.t, motor._gesichte[-1][1], beschleunigung(t), zweite_beschleunigung(t))


def pruefe() -> bool:
    """Motor-Rate == r(t), Raten-Differenz == b(t), b-Differenz == b²(t)."""
    motor = DualerMotor("produkt")
    raten = [0]
    for _ in range(MAX_T + 1):
        raten.append(motor.schritt()[1])
    for t in range(1, MAX_T + 1):
        if raten[t] != reward_rate(t):
            return False
        if raten[t + 1] - raten[t] != beschleunigung(t):
            return False
        if beschleunigung(t + 1) - beschleunigung(t) != zweite_beschleunigung(t):
            return False
    return True
'''

_KOERPER[frozenset({"menge_engine", "motor"})] = '''
from sai.core.menge_engine import menge
from sai.core.motor import DualerMotor

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """M ⟷ Motor: (menge(t), Motor produkt, Motor summe) — beide Formeln fahren."""
    p = DualerMotor("produkt")
    s = DualerMotor("summe")
    for _ in range(t):
        p.schritt()
        s.schritt()
    return (menge(t), p.menge_u, s.menge_u)


def pruefe() -> bool:
    """Motor produkt == M(t), Motor summe == 9 + Σ 9^i — kein Burning, beide heil."""
    p = DualerMotor("produkt")
    s = DualerMotor("summe")
    for t in range(1, MAX_T + 1):
        p.schritt()
        s.schritt()
        if p.menge_u != menge(t):
            return False
        if s.menge_u != 9 + sum(9 ** i for i in range(1, t + 1)):
            return False
    return p.supply_faellt_nie() and s.supply_faellt_nie()
'''

_KOERPER[frozenset({"motor", "reward_engine"})] = '''
from fractions import Fraction

from sai.core.motor import DualerMotor
from sai.core.reward_engine import apy, reward_rate, zyklus_rate

MAX_T = 8


def kombiniert(t: int) -> tuple:
    """Motor ⟷ R: (Motor-Rate nach t Schritten, reward_rate(t)) — R ⟷ M ⟷ R."""
    motor = DualerMotor("produkt")
    for _ in range(t):
        motor.schritt()
    return (motor._gesichte[-1][1], reward_rate(t))


def pruefe() -> bool:
    """Motor-Rate == r(t), zyklus_rate(k) == r(3k−1), APY fällt als exakte Fraction."""
    motor = DualerMotor("produkt")
    for t in range(1, MAX_T + 1):
        if motor.schritt()[1] != reward_rate(t):
            return False
    for k in (1, 2, 3):
        if zyklus_rate(k) != reward_rate(3 * k - 1):
            return False
    if apy(1) != Fraction(125, 1000):
        return False
    return apy(1) > apy(2) > apy(3)
'''

_INIT_TEXT = '"""Kombi-Module — autonom vom SAI-KI-Autopiloten gebaut.\n\nRegistry: INDEX.json (nie zweimal bauen, nie wieder anfassen).\nSiehe sai/core/autopilot.py und bautagebuch.md.\n"""\n'


def modul_text(a: str, b: str) -> str:
    kopf = (
        f'"""Kombi-Modul {a} ⟷ {b} — autonom gebaut vom SAI-KI-Autopiloten.\n'
        "\n"
        "Quellen (satzgetreu kombiniert):\n"
        f"  sai/core/{a}.py\n"
        f"  sai/core/{b}.py\n"
        "\n"
        "Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):\n"
        "  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·\n"
        "  kombinierbarer werden · Code-Basis wächst schneller.\n"
        "Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.\n"
        '"""\n'
    )
    return kopf + _KOERPER[frozenset({a, b})]


class Autopilot:
    """Der Algorithmus, der in Abwesenheit des Users weitercodiert."""

    def __init__(
        self,
        wurzel: str = ".",
        ziel: Optional[str] = None,
        zyklen: int = ZYKLEN,
        batch: int = BATCH,
        arbeiter: int = ARBEITER,
        heilen: bool = True,
    ) -> None:
        self._wurzel = wurzel
        self._ziel = ziel if ziel is not None else wurzel
        self._zyklen = max(1, zyklen)
        self._batch = max(1, batch)
        self._arbeiter = max(1, arbeiter)
        self._heilen = heilen

    @property
    def ordner(self) -> str:
        return kombi_ordner(self._ziel)

    def _index_pfad(self) -> str:
        return os.path.join(self.ordner, "INDEX.json")

    def _tagebuch_pfad(self) -> str:
        return os.path.join(self._ziel, "bautagebuch.md")

    def _index_laden(self) -> Dict[str, str]:
        if os.path.exists(self._index_pfad()):
            with open(self._index_pfad(), "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def _index_speichern(self, index: Dict[str, str]) -> None:
        with open(self._index_pfad(), "w", encoding="utf-8") as f:
            json.dump(index, f, indent=2, sort_keys=True)
            f.write("\n")

    def scan(self) -> List[Tuple[str, str]]:
        """Abhaengigkeit pruefen (Quell-Module + Bausteinfunktionen existieren),
        dann deterministischer Plan: noch nicht in INDEX eingetragene Paare."""
        for modul, funktionen in sorted(KOMBINIERBAR.items()):
            m = importlib.import_module(f"sai.core.{modul}")
            for fkt in funktionen:
                if not callable(getattr(m, fkt, None)):
                    raise AttributeError(f"sai.core.{modul}.{fkt} fehlt — Abhaengigkeit verletzt.")
        index = self._index_laden()
        return [p for p in paare_planen() if modul_name(*p) not in index]

    def baue(self, paare: List[Tuple[str, str]]) -> List[str]:
        """Parallel (Arbeiter), gebatcht (Speicher-Druck): Kombi-Module schreiben."""
        os.makedirs(self.ordner, exist_ok=True)
        init_pfad = os.path.join(self.ordner, "__init__.py")
        if not os.path.exists(init_pfad):
            with open(init_pfad, "w", encoding="utf-8") as f:
                f.write(_INIT_TEXT)

        def _eins(paar: Tuple[str, str]) -> Tuple[str, bool]:
            a, b = paar
            name = modul_name(a, b)
            pfad = os.path.join(self.ordner, name)
            if os.path.exists(pfad):
                return name, False
            with open(pfad, "w", encoding="utf-8") as f:
                f.write(modul_text(a, b))
            return name, True

        gebaut: List[str] = []
        for start in range(0, len(paare), self._batch):
            stapel = paare[start : start + self._batch]
            with concurrent.futures.ThreadPoolExecutor(max_workers=self._arbeiter) as pool:
                for name, neu in pool.map(_eins, stapel):
                    if neu:
                        gebaut.append(name)
        return sorted(gebaut)

    def heile(self) -> Dict[str, object]:
        """Erhaltungs-/Ersetzungsheilung: sai scan laesst den Bestand heilen."""
        if not self._heilen:
            return {"uebersprungen": True, "heil": None}
        try:
            erg = subprocess.run(
                [sys.executable, "-m", "sai", "scan", "--wurzel", self._wurzel],
                cwd=self._wurzel,
                capture_output=True,
                text=True,
                timeout=120,
            )
            return {"rueckgabe": erg.returncode, "heil": erg.returncode == 0}
        except subprocess.TimeoutExpired:
            return {"rueckgabe": -1, "heil": False}

    def protokoll(
        self,
        zyklus: int,
        geplant: int,
        gebaut: List[str],
        heil: Dict[str, object],
    ) -> None:
        """INDEX-Registry fuehren (nie wieder anfassen) + bautagebuch.md append."""
        index = self._index_laden()
        for name in sorted(set(gebaut)):
            pfad = os.path.join(self.ordner, name)
            if os.path.exists(pfad):
                with open(pfad, "rb") as f:
                    index[name] = hashlib.sha256(f.read()).hexdigest()
        self._index_speichern(index)

        zeilen = [
            f"## BAUTAG {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} — Zyklus {zyklus}",
            f"- Geplant: {geplant} Kombination(en) (deterministisch sortiert)",
            f"- Gebaut: {len(gebaut)} Modul(e) parallel (batch={self._batch}, arbeiter={self._arbeiter})",
        ]
        for name in gebaut:
            zeilen.append(f"  - sai/core/kombi/{name}")
        heil_text = "uebersprungen" if heil.get("uebersprungen") else ("heil" if heil.get("heil") else "FEHLER")
        zeilen.append(f"- Geheilt: sai scan → {heil_text}")
        zeilen.append("- Bau-Regel: " + " · ".join(BAU_REGELN))
        with open(self._tagebuch_pfad(), "a", encoding="utf-8") as f:
            f.write("\n".join(zeilen) + "\n")

    def _tagebuch_zyklen(self) -> int:
        if not os.path.exists(self._tagebuch_pfad()):
            return 0
        with open(self._tagebuch_pfad(), "r", encoding="utf-8") as f:
            return f.read().count("## BAUTAG")

    def lauf(self) -> Dict[str, object]:
        """Ein voller Autopilot-Lauf: zyklen × (scan → baue → heile → protokoll)."""
        bericht: Dict[str, object] = {
            "zyklen": self._zyklen,
            "gebaut": [],
            "bauregeln": BAU_REGELN,
        }
        basis = self._tagebuch_zyklen()
        for nr in range(1, self._zyklen + 1):
            paare = self.scan()
            gebaut = self.baue(paare) if paare else []
            heil = self.heile()
            self.protokoll(basis + nr, len(paare), gebaut, heil)
            bericht["gebaut"].extend(gebaut)
            if not paare:
                break
        return bericht
