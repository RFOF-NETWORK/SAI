"""Chain-Manager — Root 360° + 9 Chains, Sektor-Routing, Supply-Formeln.

Siehe fullstack/backend/chain_manager.md (1:1 umgesetzt):

  INIT:    root = Chain(360°); chains[k] = Chain(sektor=[(k-1)·40°, k·40°))
           chains[k].genesis = Block(0, reward=1u, rate=1); chains[k].supply = 1u
  ROUTING: Chain(θ) = floor(θ / 40°) + 1
  SUPPLY:  Supply(C_k, n) = (n+1) · u      Supply_total(n) = 9 · (n+1) · u
  RATE:    r(t) = 9^t                      r'(t) = 9^t · ln 9
  REGELN:  9 · 40° ≡ 360° ≡ 1 RICHTUNG · Chains(d) = 9^d (Rekursion)
           Genesis je Chain = 1u · 9u ≡ 1 Genesis-Ganzes ≡ 1 Tonne
"""

from fractions import Fraction
from typing import Dict, List

from sai.core.konstanten import U, CHAINS, SEKTOR_GRAD
from sai.core.crossover import finde_t_stern


class Chain:
    """Eine Chain mit Sektor [(k-1)·40°, k·40°), Genesis 1u, Supply (n+1)·u."""

    def __init__(self, k: int) -> None:
        self.k = k
        self.sektor_start = (k - 1) * SEKTOR_GRAD
        self.sektor_ende = k * SEKTOR_GRAD
        self.genesis = U
        self.supply = U
        self.block_count = 1
        self.blocks: List[dict] = [{"height": 0, "reward": U, "rate": 1, "genesis": True}]

    def ist_genesis_voll(self) -> bool:
        return self.supply >= self.genesis and self.genesis == U


class ChainManager:
    """1 Blockchain aller Chains: ROOT (360°) + 9 Child-Chains (je 40°)."""

    def __init__(self) -> None:
        self.root_sektor = Fraction(360)
        self.chains: Dict[int, Chain] = {k: Chain(k) for k in range(1, CHAINS + 1)}
        self.t = 0
        self.crossover_passed = False

    def route(self, theta: Fraction) -> int:
        """Chain(θ) = floor(θ / 40°) + 1 — θ ∈ [0°, 360°) → Chain 1..9."""
        if theta < 0 or theta >= 360:
            raise ValueError("θ muss in [0°, 360°) liegen (Root deckt 360° ab).")
        return int(theta // SEKTOR_GRAD) + 1

    def supply_chain(self, k: int, n: int) -> Fraction:
        """Supply(C_k, n) = (n+1) · u — n Blöcke produziert (Genesis = Block 0)."""
        if k not in self.chains:
            raise ValueError("Chain k muss 1..9 sein.")
        if n < 0:
            raise ValueError("n (Blockhöhe) kann nie negativ sein — kein Burning.")
        return (n + 1) * U

    def supply_total(self, n: int) -> Fraction:
        """Supply_total(n) = 9 · (n+1) · u."""
        return CHAINS * self.supply_chain(1, n)

    def chains_rekursion(self, tiefe: int) -> int:
        """Chains(d) = 9^d — die Rekursion der Richtungen."""
        if tiefe < 0 or tiefe > 16:
            raise ValueError("Tiefe 0..16 (gebunden).")
        return CHAINS ** tiefe

    def pruefe_crossover(self) -> bool:
        """t* zwischen Zyklus 1 und 2 — Zunahme > Abnahme."""
        self.crossover_passed = finde_t_stern() > 0
        return self.crossover_passed

    def status(self) -> dict:
        return {
            "root": "360°",
            "chains": CHAINS,
            "sektoren": [(k, f"{self.chains[k].sektor_start}°", f"{self.chains[k].sektor_ende}°") for k in self.chains],
            "t": self.t,
            "total_supply_genesis": self.supply_total(0),
            "crossover_passed": self.crossover_passed,
        }
