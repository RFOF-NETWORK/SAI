"""Kombi-Modul menge_engine ⟷ reward_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/menge_engine.py
  sai/core/reward_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
