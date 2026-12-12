"""Schicht-3-Adapter — Auth: eigen SAI Login ⟷ fremd Telegram Login.

Siehe dual_abhaengigkeit/schicht_3_login_connect.md und sai/ports.py (AuthPort).
Kern kennt nur den Port. Adapter pro Fremd-Seite. Offline-first, Stdlib-only.

  SAIAuthAdapter      (eigen) — HMAC-SHA256-Token, salt-basiert, offline
  TelegramAuthAdapter (fremd) — Stub: verifiziert Telegram-Login-Datenstruktur
"""

import hashlib
import hmac
import secrets

from sai.ports import AuthPort

TOKEN_STELLEN = 32
TELEGRAM_FELDER = ("id", "auth_date", "hash")


class SAIAuthAdapter(AuthPort):
    """EIGEN: SAI Login — offline, HMAC-SHA256, kein Fremd-Bezug."""

    def __init__(self, schluessel: bytes | None = None) -> None:
        self._schluessel = schluessel or secrets.token_bytes(32)
        self._eingeloggt: set[str] = set()

    def login(self, identitaet: str, geheimnis: bytes) -> bool:
        token = self.token(identitaet, geheimnis)
        if token:
            self._eingeloggt.add(identitaet)
        return bool(token)

    def token(self, identitaet: str, geheimnis: bytes) -> str:
        if not identitaet or not geheimnis:
            return ""
        mac = hmac.new(self._schluessel, identitaet.encode() + b"|" + geheimnis, hashlib.sha256)
        return mac.hexdigest()[:TOKEN_STELLEN]

    def ist_eingeloggt(self, identitaet: str) -> bool:
        return identitaet in self._eingeloggt

    def logout(self, identitaet: str) -> bool:
        self._eingeloggt.discard(identitaet)
        return True


class TelegramAuthAdapter(AuthPort):
    """FREMD: Telegram Login — verifiziert die Telegram-Datenstruktur (Felder + Hash).

    Offline-Stub: prüft, dass alle Telegram-Felder vorhanden sind und der
    Hash-Feld einen 64-stelligen Hex-Wert enthält. Der Kern bleibt über
    AuthPort unabhängig von Telegram."""

    def __init__(self) -> None:
        self._eingeloggt: set[str] = set()

    def login(self, identitaet: str, geheimnis: bytes) -> bool:
        daten = geheimnis.decode("utf-8", errors="replace") if geheimnis else ""
        teile = dict(f.split("=", 1) for f in daten.split("&") if "=" in f)
        ok = all(f in teile for f in TELEGRAM_FELDER) and len(teile.get("hash", "")) == 64
        if ok:
            self._eingeloggt.add(identitaet)
        return ok

    def ist_eingeloggt(self, identitaet: str) -> bool:
        return identitaet in self._eingeloggt
