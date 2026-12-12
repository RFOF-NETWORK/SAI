"""Kombi-Modul crossover ⟷ reward_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/crossover.py
  sai/core/reward_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
