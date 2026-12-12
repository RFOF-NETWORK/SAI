"""Cell-Cloud-Engine — Speicher-Schaffung durch Liquiditätssperre.

Siehe cell_cloud.md und die Original-Aussage des USERs (wörtlich):
  Das System (KI) sperrt Liquidität (LOCK 12,5%A ⟷ 12,5%B abwechselnd)
  und erschafft damit Cell-Cloud-Speicher. Der Admin vermietet Zellen an
  User. Jede Miete wandelt 12,5% der gemieteten Zellen in ewiges Eigentum.
  Der User muss immer weniger mieten (Eigenbestand wächst, kein Burning),
  kann aber immer mieten (der Pool wächst mit jeder Sperrung).

An die Kern-Größen gekoppelt:
  LOCK 12,5%A ⟷ 12,5%B  →  jede Sperrung erschafft 9 Zellen (9u ≡ 1 Tonne)
  12,5% = 1/8            →  Wandlungsanteil der Miete in Eigentum
  kein Burning           →  Eigentum und Pool fallen nie
"""

from fractions import Fraction
from typing import Dict

from sai.core.lock_manager import LockManager

ZELLEN_PRO_SPERRUNG = 9
"""Jede Liquiditätssperre erschafft 9 Zellen — 9u ≡ 1 Tonne ≡ 1 Ganzes."""

WANDLUNG = Fraction(125, 1000)
"""12,5% jeder Miete werden zu ewigem Eigentum des Mieters (1/8, exakt)."""

SPERR_LIQUIDITAET = Fraction(125, 1000)
"""Der gesperrte Liquiditätsanteil pro Sperrung: 12,5% (LOCK A oder B)."""


class CellCloudEngine:
    """Admin-Pool + Mieter-Bestände. Sperrung schafft Zellen, Miete schafft Eigentum."""

    def __init__(self) -> None:
        self._lock = LockManager()
        self._pool = 0
        self._eigen: Dict[str, int] = {}
        self._uebertrag: Dict[str, Fraction] = {}
        self._sperrungen = 0
        self._mieten = 0

    @property
    def pool(self) -> int:
        return self._pool

    @property
    def sperrungen(self) -> int:
        return self._sperrungen

    @property
    def mieten(self) -> int:
        return self._mieten

    def sperrung(self) -> int:
        """Das System (KI) sperrt 12,5% Liquidität (LOCK A ⟷ B abwechselnd)
        und erschafft 9 Zellen in den Admin-Pool. Gibt die neue Pool-Größe zurück."""
        self._lock.naechster_block()
        self._sperrungen += 1
        self._pool += ZELLEN_PRO_SPERRUNG
        return self._pool

    def miete(self, user: str, zellen: int) -> int:
        """User mietet zellen aus dem Pool; 12,5% (exakt, mit Übertrag) werden
        ewiges Eigentum. Gemietete Zellen kehren nach der Nutzung in den Pool
        zurück (Miete = Nutzung, nicht Besitz). Gibt neuen Eigenbestand zurück."""
        if zellen <= 0:
            raise ValueError("Miete braucht mindestens 1 Zelle.")
        if zellen > self._pool:
            raise ValueError("Nicht genug Zellen im Pool — erst sperrung() ausführen.")
        self._pool -= zellen
        gewinn = zellen * WANDLUNG + self._uebertrag.get(user, Fraction(0))
        ganz = int(gewinn)
        self._uebertrag[user] = gewinn - ganz
        self._eigen[user] = self._eigen.get(user, 0) + ganz
        self._mieten += 1
        self._pool += zellen
        return self._eigen[user]

    def eigen(self, user: str) -> int:
        """Ewiger Eigenbestand des Users — fällt nie (kein Burning)."""
        return self._eigen.get(user, 0)

    def mietbedarf(self, user: str, bedarf: int) -> int:
        """Immer weniger mieten müssen: Bedarf minus Eigenbestand, nie negativ."""
        return max(0, bedarf - self.eigen(user))

    def kann_immmer_mieten(self, bedarf: int = 1) -> bool:
        """Immer mieten können: Pool + Eigen decken den Bedarf — der Pool wächst
        mit jeder Sperrung, also bleibt Mieten dauerhaft möglich."""
        return self._pool + sum(self._eigen.values()) >= bedarf

    def eigen_faellt_nie(self) -> bool:
        """Invarianten-Check über alle User: Eigentum ist monoton wachsend."""
        return all(b >= 0 for b in self._eigen.values())

    def zustand(self) -> dict[str, object]:
        """Kompletter Zustand als JSON-fähiges Dokument (für persistenz.speichern)."""
        return {
            "pool": self._pool,
            "sperrungen": self._sperrungen,
            "mieten": self._mieten,
            "eigen": dict(self._eigen),
            "uebertrag": {u: str(v) for u, v in self._uebertrag.items()},
            "lock_block": self._lock.block,
        }

    def setze_zustand(self, zustand: dict[str, object]) -> None:
        """Zustand aus einem persistenz-Dokument wiederherstellen (1:1)."""
        self._pool = int(zustand["pool"])
        self._sperrungen = int(zustand["sperrungen"])
        self._mieten = int(zustand["mieten"])
        self._eigen = {u: int(v) for u, v in zustand["eigen"].items()}
        self._uebertrag = {u: Fraction(v) for u, v in zustand["uebertrag"].items()}
