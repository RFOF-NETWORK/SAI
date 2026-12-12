"""Kombi-Modul crossover ⟷ motor — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/crossover.py
  sai/core/motor.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
