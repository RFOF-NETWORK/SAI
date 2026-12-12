"""Kombi-Modul ki_rate_engine ⟷ motor — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/ki_rate_engine.py
  sai/core/motor.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
