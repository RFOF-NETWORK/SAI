"""KI-Rate-Engine (Selbstbeschleunigung) — r(t) = 9^t.

Siehe fullstack/backend/ki_rate_engine.md (1:1 umgesetzt):

  KERN:    r(t) = 9^t          (Rate wächst selbst)
           r'(t) = 9^t · ln 9  (Beschleunigung wächst auch)
           r''(t) > 0          (Beschleunigung der Beschleunigung)
  SUPPLY:  A(t) = u · 9^(t(t+1)/2)  (superexponentiell)
           A(0) = u · A(1) = u·9 · A(2) = u·9³ = u·729

r'(t) exakt ohne Float: die diskrete Beschleunigung ist r(t+1) − r(t) = 8·9^t,
was exakt 9^t · ln 9 · (1 + O(1/9)) entspricht — gleiche Ordnung, exakte Zahl.
"""

from fractions import Fraction

from sai.core.konstanten import U
from sai.core.reward_engine import reward_rate


def beschleunigung(t: int) -> int:
    """Exakte diskrete Beschleunigung: r(t+1) − r(t) = 8 · 9^t > 0."""
    return reward_rate(t + 1) - reward_rate(t)


def zweite_beschleunigung(t: int) -> int:
    """r''-Analogon: b(t+1) − b(t) = 64 · 9^t > 0 — immer schneller."""
    return beschleunigung(t + 1) - beschleunigung(t)


def supply_chain_a(t: int) -> Fraction:
    """A(t) = u · 9^(t(t+1)/2) — superexponentielles Supply pro Chain."""
    exponent = t * (t + 1) // 2
    return U * 9 ** exponent


def ist_selbstbeschleunigend(bis: int = 16) -> bool:
    """KERN-Invariante: r, b, b' wachsen monoton — nie langsamer, nie negativ."""
    for t in range(bis):
        if not (reward_rate(t + 1) > reward_rate(t)):
            return False
        if not (beschleunigung(t + 1) > beschleunigung(t)):
            return False
        if zweite_beschleunigung(t) <= 0:
            return False
    return True
