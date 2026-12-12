"""Schicht-3-Adapter — Connect: eigen SAI Connect ⟷ fremd TON Connect.

Siehe dual_abhaengigkeit/schicht_3_login_connect.md und sai/ports.py (ConnectPort).
Kern kennt nur den Port. Offline-Stub, Stdlib-only.
"""

import re

from sai.ports import ConnectPort

TON_ADRESSE = re.compile(r"^[A-Za-z0-9_-]{48}$")
"""TON-Adressform (base64-URL-safe, 48 Zeichen) — grobe Offline-Prüfung."""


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
    """FREMD: TON Connect — verbindet TON-Wallets über ihre Adresse.

    Offline-Stub: akzeptiert nur gültig geformte TON-Adressen.
    Der Kern bleibt über ConnectPort unabhängig von TON."""

    def __init__(self) -> None:
        self._verbunden: set[str] = set()

    def connect(self, ziel: str) -> bool:
        if not TON_ADRESSE.match(ziel or ""):
            return False
        self._verbunden.add(ziel)
        return True

    def ist_verbunden(self, ziel: str) -> bool:
        return ziel in self._verbunden
