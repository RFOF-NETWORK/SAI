"""LOCK-Manager — 12,5% A ⟷ 12,5% B, abwechselnd (2×12,5%).

Siehe ordner/coin_regel_8x12_5.md:
  LOCK: 12,5%A ⟷ 12,5%B (abwechselnd)
  vereint 25% = vermietbarer Cloud-Speicher
  Vermietung: 100% | 100% | 50/50
"""

BLOCKS_PER_WECHSEL = 1

VERMIETUNG_MODI = ("100%", "100%", "50/50")
"""Vermietungs-Modus pro Zyklus (Spec-Reihenfolge)."""

VERMIETUNG_ZIELE = ("reward", "speicher", "reward_und_speicher")
"""Bedeutung der Modi in derselben Reihenfolge wie VERMIETUNG_MODI."""


class LockManager:
    """Zustandsautomat: A und B wechseln sich blockweise ab, niemals beide gleichzeitig."""

    SEITE_A = "A"
    SEITE_B = "B"

    def __init__(self) -> None:
        self._aktiv = self.SEITE_A
        self._block = 0

    @property
    def aktiv(self) -> str:
        return self._aktiv

    @property
    def block(self) -> int:
        return self._block

    def naechster_block(self) -> str:
        """Ein Block wird produziert; danach wechselt LOCK A ⟷ B (abwechselnd)."""
        self._block += 1
        self._aktiv = self.SEITE_B if self._aktiv == self.SEITE_A else self.SEITE_A
        return self._aktiv

    def ist_abwechselnd(self, laenge: int = 8) -> bool:
        """Invarianten-Check über laenge Blöcke: strikt A/B/A/B …"""
        manager = LockManager()
        zustand = [manager.aktiv]
        for _ in range(laenge):
            zustand.append(manager.naechster_block())
        return all(zustand[i] != zustand[i + 1] for i in range(len(zustand) - 1))

    def vermietung_modus(self, zyklus: int) -> str:
        """Vermietungs-Modus des LOCK-Speichers pro Zyklus: 100% | 100% | 50/50."""
        if zyklus not in (1, 2, 3):
            raise ValueError("Zyklus muss 1, 2 oder 3 sein.")
        return VERMIETUNG_MODI[zyklus - 1]

    def vermietung_ziel(self, zyklus: int) -> str:
        self.vermietung_modus(zyklus)
        return VERMIETUNG_ZIELE[zyklus - 1]
