"""Schicht-3-Adapter — Auth: eigen SAI Login ⟷ fremd Telegram Login.

Siehe dual_abhaengigkeit/schicht_3_login_connect.md und sai/ports.py (AuthPort).
Kern kennt nur den Port. Adapter pro Fremd-Seite. Offline-first, Stdlib-only.

Beide Login-Adapter sind nicht implementiert und duerfen keine Identitaet
als authentifiziert ausgeben.
"""

from sai.ports import AuthPort


class SAIAuthAdapter(AuthPort):
    """Platzhalter ohne Identitaetspruefung."""

    def __init__(self, schluessel: bytes | None = None) -> None:
        pass

    def login(self, identitaet: str, geheimnis: bytes) -> bool:
        raise NotImplementedError("SAI-Login ist nicht implementiert.")

    def token(self, identitaet: str, geheimnis: bytes) -> str:
        raise NotImplementedError("SAI-Login ist nicht implementiert.")

    def ist_eingeloggt(self, identitaet: str) -> bool:
        return False

    def logout(self, identitaet: str) -> bool:
        return True


class TelegramAuthAdapter(AuthPort):
    """Platzhalter ohne Telegram-Signaturpruefung."""

    def login(self, identitaet: str, geheimnis: bytes) -> bool:
        raise NotImplementedError("Telegram-Login ist nicht implementiert.")

    def ist_eingeloggt(self, identitaet: str) -> bool:
        return False
