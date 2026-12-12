"""Coin-Regel — 8 × 12,5% = 100%. Kein Burning. Siehe ordner/coin_regel_8x12_5.md.

  SUPPLY 25% (2 × 12,5%)  ↑↑
  PRICE  25% (2 × 12,5%)  relativ
  LOCK   25% (2 × 12,5%)  ↑↑  → 12,5%A ⟷ 12,5%B abwechselnd
  PoW    12,5%            ↑↑
  PoS    12,5%            ↑↑
"""

from fractions import Fraction

ANT_EINHEIT = Fraction(125, 1000)

# 8 Slots à 12,5% → exakt 100%
SLOTS = (
    ("supply", ANT_EINHEIT),
    ("supply", ANT_EINHEIT),
    ("price", ANT_EINHEIT),
    ("price", ANT_EINHEIT),
    ("lock", ANT_EINHEIT),
    ("lock", ANT_EINHEIT),
    ("pow", ANT_EINHEIT),
    ("pos", ANT_EINHEIT),
)


def coin_anteile() -> dict:
    """Aggregierte Anteile: supply 25%, price 25%, lock 25%, pow 12,5%, pos 12,5%."""
    agg = {}
    for name, anteil in SLOTS:
        agg[name] = agg.get(name, Fraction(0)) + anteil
    return agg


def summe_ist_voll() -> bool:
    """Invarianten-Check: die 8 Slots ergeben exakt 100% — nichts verbrannt."""
    return sum(anteil for _, anteil in SLOTS) == Fraction(1)


SUMME = sum(anteil for _, anteil in SLOTS)
"""Die volle Summe aller 8 Slots — exakt 100%, nichts verbrannt."""

COIN_ANTEILE = coin_anteile()
