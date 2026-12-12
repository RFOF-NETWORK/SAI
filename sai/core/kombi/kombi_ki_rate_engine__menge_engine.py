"""Kombi-Modul ki_rate_engine ⟷ menge_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/ki_rate_engine.py
  sai/core/menge_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
