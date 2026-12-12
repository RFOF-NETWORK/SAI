"""Schicht-3-Adapter — Connect: eigen SAI Connect ⟷ fremd TON Connect.

Siehe dual_abhaengigkeit/schicht_3_login_connect.md und sai/ports.py (ConnectPort).
Kern kennt nur den Port. Offline-Stub, Stdlib-only.
"""

from sai.ports import ConnectPort


class SAIConnectAdapter(ConnectPort):
    """EIGEN: SAI Connect — verbindet SAI-interne Ziele (Port/Adapter-Namen)."""

    def __init__(self) -> None:
        self._verbunden: set[str] = set()

    def connect(self, ziel: str) -> bool:
        if not ziel or "/" not in ziel:
            return False
        self._verbunden.add(ziel)
        return True

    def ist_verbunden(self, ziel: str) -> bool:
        return ziel in self._verbunden


class TONConnectAdapter(ConnectPort):
    """Nicht implementierter Python-Port; die Wallet-UI läuft im Browser."""

    def connect(self, ziel: str) -> bool:
        raise NotImplementedError("TON Connect ist im Python-Adapter nicht implementiert")

    def ist_verbunden(self, ziel: str) -> bool:
        return False
