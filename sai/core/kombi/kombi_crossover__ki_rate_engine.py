"""Kombi-Modul crossover ⟷ ki_rate_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/crossover.py
  sai/core/ki_rate_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
