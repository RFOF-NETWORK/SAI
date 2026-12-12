"""Side-Chain-Logik — SAI 0 ⟷ SAI 10, 1:1 nach ReadyPlayerOneTON-SAI.md, Part 1 (TEIL A–H).

  SAI 0  = Root · Blockchain aller Blockchains · Wahrheit
  SAI 10 = die EINE Side Chain auf TON · Brücke + Paarungswelt

Bridge-Regeln (TEIL B2):
  REGEL 1: Jede Bewegung SAI 0 → SAI 10 wird auf SAI 0 GELOCKT
           (nie verbrannt, nie verloren, immer rückholbar)
  REGEL 2: Jede Bewegung SAI 10 → SAI 0 gibt das LOCK auf SAI 0 erst frei,
           wenn SAI 10 den Gegenwert bestätigt
  REGEL 3: SAI 10 hat KEINEN eigenen Supply — reine ABBILDUNG der gelockten Coins
  REGEL 4: SAI 9 und SAI 10 werden NICHT mit USDT/GRAM gepaart
  REGEL 5: Nur SAI 0–8 werden gepaart → 9 Coins × 2 Währungen = 18 neue Paare

TEIL G: KI-Rate · Supply · Genesis · PoW · PoS · LOCK 2×12,5% · 3 Zyklen ·
        Crossover t* · 81 alte Charts · 9 Sektoren bleiben auf SAI 0.
        18 Paare · 18 LP · USDT-Doku · Cloud-Vermietung · 1 Single-Chart (SAI 0/USD)
        gehen über SAI 10.

Exakte Brüche (Fraction), kein Float. Kein Burning. Wahrheit bleibt SAI 0.
"""

from fractions import Fraction

NUR_EINE_SIDE_CHAIN = 1
"""NUR EINE Side Chain (TEIL A2): SAI 10."""

SEITE_ROOT = 0
SEITE_BRIDGE = 10

GEPAART_VON = tuple(range(0, 9))
"""REGEL 5: Nur SAI 0–8 werden gepaart."""

NICHT_GEPAART = (9, 10)
"""REGEL 4: SAI 9 und SAI 10 werden NICHT mit USDT/GRAM gepaart."""

WAEHRUNGEN = ("USDT", "GRAM")

PAARE_NEU_ANZAHL = len(GEPAART_VON) * len(WAEHRUNGEN)
"""18 neue Paare."""

LP_NEU_ANZAHL = PAARE_NEU_ANZAHL
"""18 neue LP-Token (TEIL E2)."""

BLEIBT_AUF_SAI_0 = (
    "KI-Rate r(t) = 9^t",
    "Supply superexponentiell A(t) = u·9^(t(t+1)/2)",
    "Genesis 1u pro Chain",
    "PoW-Mining (Hash < Target)",
    "PoS-Staking (12,5% @ u)",
    "LOCK 2×12,5% abwechselnd",
    "3 Zyklen und Crossover t*",
    "81 alte Charts (SAI 1–9 untereinander)",
    "Die 9 Sektoren à 40°",
)
"""TEIL G: bleibt auf SAI 0 (Wahrheit)."""

GEHT_UEBER_SAI_10 = (
    "18 neue Paare (SAI 0–8 × USDT/GRAM)",
    "18 neue LP-Token",
    "USDT-Dokumentation des LOCK-Werts",
    "Vermietung des Cloud-Speichers (nach Vereinigung auf SAI 0)",
    "1 neuer Single-Chart (SAI 0/USD)",
)
"""TEIL G: geht über SAI 10 (Sichtbarkeit auf TON)."""


class Bridge:
    """Die eine Bridge SAI 0 ⟷ SAI 10 (TEIL B1: nur in eine Richtung pro Vorgang).

    Jeder Vorgang startet auf SAI 0, wird auf SAI 10 abgebildet und kommt über
    SAI 10 zurück. Kein direkter Zugriff SAI 0 → TON, kein direkter TON → SAI 0.
    """

    def __init__(self) -> None:
        self._locks: dict[int, Fraction] = {}
        self._abbildung: dict[int, Fraction] = {}
        self._vorgaenge = 0

    @property
    def vorgaenge(self) -> int:
        return self._vorgaenge

    def locks(self, k: int) -> Fraction:
        return self._locks.get(k, Fraction(0))

    def abbildung(self, k: int) -> Fraction:
        return self._abbildung.get(k, Fraction(0))

    def locked_gesamt(self) -> Fraction:
        return sum(self._locks.values(), Fraction(0))

    def abbildung_gesamt(self) -> Fraction:
        return sum(self._abbildung.values(), Fraction(0))

    def bridge_out(self, k: int, menge: Fraction) -> Fraction:
        """REGEL 1 + 3: SAI 0 → SAI 10. Menge wird auf SAI 0 GELOCKT (nicht verbrannt),
        1:1 als Abbild auf SAI 10 gespiegelt. SAI 10 selbst kann nicht abgebildet werden."""
        if k == SEITE_BRIDGE:
            raise ValueError("SAI 10 ist die Brücke selbst — sie kann sich nicht selbst abbilden")
        if k not in range(0, 10):
            raise ValueError("nur SAI 0–9 leben auf SAI 0")
        if menge <= 0:
            raise ValueError("Menge muss positiv sein")
        self._locks[k] = self.locks(k) + menge
        self._abbildung[k] = self.abbildung(k) + menge
        self._vorgaenge += 1
        return self.locks(k)

    def bridge_in(self, k: int, menge: Fraction) -> Fraction:
        """REGEL 2: SAI 10 → SAI 0. Nur wenn SAI 10 den Gegenwert bestätigt
        (Abbildung deckt die Menge), wird das LOCK auf SAI 0 freigegeben."""
        if menge <= 0:
            raise ValueError("Menge muss positiv sein")
        if self.abbildung(k) < menge:
            raise ValueError("Rückweg abgelehnt: SAI 10 bestätigt den Gegenwert nicht")
        self._abbildung[k] = self.abbildung(k) - menge
        self._locks[k] = self.locks(k) - menge
        self._vorgaenge += 1
        return self.locks(k)

    def ist_abbildung_treu(self) -> bool:
        """REGEL 3: Abbildung ≡ gelockte Menge (1:1), zu jedem Zeitpunkt."""
        return self.abbildung_gesamt() == self.locked_gesamt() and all(
            self.abbildung(k) == self.locks(k) for k in range(0, 10)
        )

    def paare_neu(self) -> list[tuple[str, str]]:
        """REGEL 5: die 18 neuen Paare, nur SAI 0–8 × USDT/GRAM (TEIL E1)."""
        return [(f"SAI {k}", w) for k in GEPAART_VON for w in WAEHRUNGEN]

    def nicht_gepaart(self) -> tuple[int, ...]:
        """REGEL 4: SAI 9 (nur in alten 36 Paaren) und SAI 10 (ist die Brücke)."""
        return NICHT_GEPAART

    def status(self) -> dict[str, object]:
        return {
            "side_chains": NUR_EINE_SIDE_CHAIN,
            "vorgaenge": self._vorgaenge,
            "locked_gesamt": self.locked_gesamt(),
            "abbildung_gesamt": self.abbildung_gesamt(),
            "abbildung_treu": self.ist_abbildung_treu(),
            "paare_neu": len(self.paare_neu()),
            "nicht_gepaart": NICHT_GEPAART,
        }
