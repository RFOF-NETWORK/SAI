"""Schicht-3-Adapter — Bot: eigen SAI ⟷ fremd Telegram Bot (BotFather-Bot).

Der Bot-API-Aufruf ist reines HTTPS+JSON (stdlib urllib) — SAI nutzt den Bot
OHNE Dritte und ohne Server: Token kommt NUR aus der Umgebung
(TELEGRAM_BOT_TOKEN), niemals ins Repo, niemals in Logs.

Admin-Zugriff bleibt immer: der Bot gehört dem Telegram-Account des Admins —
BotFather /revoke macht den Token sofort ungültig (Aus-Schalter, so oder so).
Ohne Token: TROCKENLAUF (nichts gesendet, ok=False, trocken=True).
"""

import json
import os
import urllib.request

from sai.ports import BotPort

API_URL = "https://api.telegram.org/bot{token}/{methode}"
PAGES_URL = "https://rfof-network.github.io/SAI/"
MAX_NACHRICHT = 4096
"""Telegram-Limit, gebunden."""
TIMEOUT_S = 10

BEFEHLE = (
    {"command": "status", "description": "SAI-Status: Ketten, Bloecke, Dauerlauf"},
    {"command": "owner", "description": "Eigentümer + Gesetze (festcodiert)"},
    {"command": "website", "description": "Die momentane Website öffnen"},
)


class TelegramBotAdapter(BotPort):
    """FREMD: Telegram Bot-API — stdlib-only, Token nur aus der Umgebung."""

    def __init__(self, token: str | None = None, trocken: bool = False) -> None:
        self._token = token if token is not None else os.environ.get("TELEGRAM_BOT_TOKEN", "")
        self.trocken = trocken or not self._token

    def _rufe(self, methode: str, daten: dict) -> dict:
        if self.trocken:
            return {"ok": False, "trocken": True, "beschreibung": "kein Token — TROCKENLAUF (nichts gesendet)"}
        req = urllib.request.Request(
            API_URL.format(token=self._token, methode=methode),
            data=json.dumps(daten).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as antwort:
            return json.load(antwort)

    def sende_status(self, chat_id: str, text: str) -> dict:
        """SAI-Status an den Admin — gebunden an 4096 Zeichen, Prefix 'SAI'."""
        text = ("SAI | " + text)[:MAX_NACHRICHT]
        return self._rufe("sendMessage", {"chat_id": chat_id, "text": text})

    def setze_menu_button(self, web_app_url: str = PAGES_URL) -> dict:
        """Menu-Button des Bots auf die momentane Website (GitHub Pages)."""
        return self._rufe(
            "setChatMenuButton",
            {"menu_button": {"text": "SAI öffnen", "type": "web_app", "web_app": {"url": web_app_url}}},
        )

    def setze_befehle(self) -> dict:
        """Bot-Befehle registrieren (status, owner, website)."""
        return self._rufe("setMyCommands", {"commands": list(BEFEHLE)})
