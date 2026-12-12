"""Kombi-Modul crossover ⟷ menge_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/crossover.py
  sai/core/menge_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
