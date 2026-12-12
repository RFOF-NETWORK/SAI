"""Kombi-Modul ki_rate_engine ⟷ reward_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/ki_rate_engine.py
  sai/core/reward_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
