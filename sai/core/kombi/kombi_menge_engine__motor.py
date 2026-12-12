"""Kombi-Modul menge_engine ⟷ motor — autonom gebaut vom SAI-KI-Autopiloten.

Quellen (satzgetreu kombiniert):
  sai/core/menge_engine.py
  sai/core/motor.py

Bau-Regel (User, siehe gesendet/gesendet_07_meine_nachrichten_chat.md):
  immer mehr bauen · komplett fertig gebaut · nie wieder anfassen ·
  kombinierbarer werden · Code-Basis wächst schneller.
Eingetragen in INDEX.json — der Autopilot baut dieses Modul nie zweimal.
"""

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
