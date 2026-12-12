"""Reward-Engine — KI-Rate r(t) = 9^t (exakt, Integer, kein Float).

Siehe ordner/reward_beschreibung.md und ordner/korrekturen.md:
  ZYKLUS 1: r = 81          = 9^2
  ZYKLUS 2: r = 59.049      = 9^5
  ZYKLUS 3: r = 43.046.721  = 9^8
Die APY (12,5% Basis) fällt pro Zyklus — APY↓ ist nur Systemanpassung,
nie Wertverlust (Wert↑ = Menge · Kurs · KI-Rate).
"""

from fractions import Fraction

BASIS = 9


def reward_rate(t: int) -> int:
    """KI-Rate r(t) = 9^t — exakt per Integer-Potenz, kein Float."""
    if t < 0:
        raise ValueError("t muss >= 0 sein (kein Burning, keine Negativzeit).")
    return BASIS ** t


def zyklus_rate(zyklus: int) -> int:
    """Rate eines Zykklus 1..3 nach Spec: 9^(3k-1) → 81, 59049, 43046721."""
    if zyklus not in (1, 2, 3):
        raise ValueError("Zyklus muss 1, 2 oder 3 sein (3 Zyklen, dann Tonne voll).")
    return reward_rate(3 * zyklus - 1)


def apy(zyklus: int) -> Fraction:
    """APY pro Zyklus: 12,5% · 1/Zyklus-Index — fällt, ist nur Systemanpassung."""
    if zyklus < 1:
        raise ValueError("Zyklus muss >= 1 sein.")
    return Fraction(125, 1000) / zyklus
