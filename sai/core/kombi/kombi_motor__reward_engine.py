"""Kombi-Modul motor ⟷ reward_engine — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/motor.py
  sai/core/reward_engine.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
