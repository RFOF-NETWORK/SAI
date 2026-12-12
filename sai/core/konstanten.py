"""Konstanten — die vom USER gesetzten Größen (siehe ordner/kleinste_einheit_u.md, genesis_9_chains.md)."""
from fractions import Fraction

U = Fraction(1, 10 ** 44)
"""Die kleinste Einheit u = 10^-44 (exakt, kein Float-Rundungsfehler)."""

CHAINS = 9
"""9 Chains."""

SEKTOR_GRAD = Fraction(360, CHAINS)
"""Jede Chain übernimmt 40° — 9 × 40° = 360°, der Zirkel schließt sich."""

GENESIS_PRO_CHAIN = U
"""Genesis: 1u pro Chain (Block 0)."""

GENESIS_TOTAL = GENESIS_PRO_CHAIN * CHAINS
"""9u ≡ 1 Tonne ≡ 1 Genesis-Ganzes."""

TONNE = GENESIS_TOTAL * 10 ** 44
"""1 Tonne = 9u, in u-Anteilen: 9."""

BASIS_APY = Fraction(125, 1000)
"""12,5% — die Basis-Rate der Coin-Regel."""

KEIN_BURNING = True
"""Es wird nie verbrannt. Supply wächst nur, fällt nie."""

assert CHAINS * SEKTOR_GRAD == 360
assert TONNE == 9
