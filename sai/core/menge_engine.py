"""Mengen-Engine — M(t) = 9^(t(t+1)/2) (exakt, Integer, kein Float).

Der duale Motor: REWARD erzeugt Menge, Menge trägt Reward — R → M → R → M → R,
geschlossen, fertig. Menge wächst nur (kein Burning, Supply fällt nie).
"""


def menge(t: int) -> int:
    """Kumulierte Menge M(t) = 9^(t(t+1)/2) — exakt per Integer-Potenz."""
    if t < 0:
        raise ValueError("t muss >= 0 sein (kein Burning).")
    exponent = t * (t + 1) // 2
    return 9 ** exponent


def ist_monoton_wachsend(bis: int = 32) -> bool:
    """Invarianten-Check: M(t+1) > M(t) für alle t — kein Burning, nie rückwärts."""
    return all(menge(t + 1) > menge(t) for t in range(bis))
