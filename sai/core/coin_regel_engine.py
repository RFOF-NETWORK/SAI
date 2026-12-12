"""Coin-Regel-Engine — applyCoinRule(coin, tx), 1:1 nach fullstack/backend/coin_regel_engine.md.

  coin.supply += tx.amount · 0,25
  coin.price   = f(coin.price, tx, coin.supply)   // relativ
  coin.lockA  += tx.amount · 0,125   // aktiv
  coin.lockB  += tx.amount · 0,125   // wartend
  coin.pow    += tx.amount · 0,125
  coin.pos    += tx.amount · 0,125

  REGELN: Kein Burning · LOCK permanent (nie entnommen) · PRICE relativ ·
          SUPPLY monoton steigend · LOCK 12,5%A ⟷ 12,5%B abwechselnd ·
          Vereinigung zu 25% = nutzbar (verkaufen oder vermieten)
  SPLIT:  25% → 12,5% PoW + 12,5% PoS

Exakte Brüche (Fraction), keine Floats. LOCK-Aktivität über LockManager.
"""

from fractions import Fraction

from sai.core.lock_manager import LockManager

ANTEIL_SUPPLY = Fraction(25, 100)
ANTEIL_PRICE = Fraction(25, 100)
ANTEIL_LOCK = Fraction(125, 1000)
ANTEIL_POW = Fraction(125, 1000)
ANTEIL_POS = Fraction(125, 1000)


class Coin:
    """State eines Coins — alle Zähler monoton wachsend, nichts verbrannt."""

    def __init__(self) -> None:
        self.supply = Fraction(0)
        self.price = Fraction(1)
        self.lock_a = Fraction(0)
        self.lock_b = Fraction(0)
        self.pow = Fraction(0)
        self.pos = Fraction(0)
        self.tx_zaehler = 0

    def vereint_lock(self) -> Fraction:
        """Beide LOCK zu 25% vereint → nutzbar (verkaufen ODER vermieten)."""
        return self.lock_a + self.lock_b

    def faellt_nie(self) -> bool:
        """Kein Burning: kein Zähler negativ (Ist-Zustand heil)."""
        return min(self.supply, self.lock_a, self.lock_b, self.pow, self.pos) >= 0


def price_relativ(price_alt: Fraction, tx_menge: Fraction, supply: Fraction) -> Fraction:
    """PRICE relativ zum letzten Stand: × (1 + tx/supply) — nur Bewegung, kein Absolutwert."""
    if supply <= 0:
        return price_alt
    return price_alt * (1 + tx_menge / supply)


def apply_coin_rule(coin: Coin, tx_menge: Fraction, lock: LockManager) -> Coin:
    """applyCoinRule(coin, tx) — die 8×12,5%-Verteilung pro Transaktion.

    tx_menge wird zu 100% verteilt: 25% supply + 25% price(bewertet) +
    12,5% lockA + 12,5% lockB + 12,5% pow + 12,5% pos. Nichts verbrannt.
    """
    if tx_menge <= 0:
        raise ValueError("Transaktionsmenge muss > 0 sein.")
    coin.supply += tx_menge * ANTEIL_SUPPLY
    coin.price = price_relativ(coin.price, tx_menge, coin.supply)
    if lock.aktiv == LockManager.SEITE_A:
        coin.lock_a += tx_menge * ANTEIL_LOCK
    else:
        coin.lock_b += tx_menge * ANTEIL_LOCK
    coin.pow += tx_menge * ANTEIL_POW
    coin.pos += tx_menge * ANTEIL_POS
    coin.tx_zaehler += 1
    lock.naechster_block()
    return coin
