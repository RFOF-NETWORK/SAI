"""Ports — die Grenze zwischen KERN (eigen) und FREMD (Adapter).

Siehe dual_abhaengigkeit.md und dual_abhaengigkeit/schichten_uebersicht.md:
  Der Kern importiert NUR Ports, nie die Fremd-Implementierung.
  Adapter pro Fremd-Seite. Dual: eigen ⟷ fremd, parallel.
  Schicht 3: AuthPort / ConnectPort. Schicht 4: KIPort.
  Storage: StoragePort (eigen: lokal/offline-first, fremd: Cloud).
"""

from abc import ABC, abstractmethod
from typing import Iterable


class StoragePort(ABC):
    """Schicht 2/Storage: Dateien lesen/schreiben — eigen lokal, fremd via Adapter."""

    @abstractmethod
    def lies(self, pfad: str) -> bytes:
        ...

    @abstractmethod
    def schreibe(self, pfad: str, daten: bytes) -> None:
        ...

    @abstractmethod
    def liste(self, wurzel: str = ".") -> Iterable[str]:
        ...


class AuthPort(ABC):
    """Schicht 3: Login — eigen: SAI Login, fremd: Telegram Login (Adapter)."""

    @abstractmethod
    def login(self, identitaet: str, geheimnis: bytes) -> bool:
        ...


class ConnectPort(ABC):
    """Schicht 3: Connect — eigen: SAI Connect, fremd: TON Connect (Adapter)."""

    @abstractmethod
    def connect(self, ziel: str) -> bool:
        ...


class KIPort(ABC):
    """Schicht 4: KI — eigen: SAI (= eAI), fremd: Cocoon (TON) via Adapter."""

    @abstractmethod
    def verbessere(self, text: str) -> str:
        ...


class BotPort(ABC):
    """Schicht 3: Bot — eigen: SAI-Bot-Kern, fremd: Telegram Bot (BotFather-Bot) via Adapter."""

    @abstractmethod
    def sende_status(self, chat_id: str, text: str) -> dict:
        ...

    @abstractmethod
    def setze_menu_button(self, web_app_url: str) -> dict:
        ...


class TonViewerPort(ABC):
    """Schicht 3: Tonviewer — eigen: SAI-Abgleich, fremd: TON-Viewer/API via Adapter."""

    @abstractmethod
    def scan(self, adresse: str) -> dict:
        ...
