"""Schicht-3-Adapter — Tonviewer: eigen SAI-Abgleich ⟷ fremd TON-Viewer/TON-API.

SAI scannt die Kette selbst, ohne Dritte: reines HTTPS+JSON (stdlib urllib)
gegen die öffentliche TON-API (tonapi.io) — wer/was ist on-chain, existiert
es bereits, gehört es zu uns (festcodierte OWNER), ist es schon durch den
Owner erschaffen? Der Tonviewer-Link (tonviewer.com) bleibt als Tiefe drin.

Ohne Netz: TROCKENLAUF (ok=False, trocken=True) — wie beim Bot, nichts
erfunden, nichts gelogen. Die Zuordnung zu uns läuft offline über
sai/core/eigentuemer.py (OWNER) und braucht KEIN Netz.
"""

import base64
import binascii
import json
import os
import urllib.request

from sai.core.eigentuemer import OWNER
from sai.ports import TonViewerPort

API_KONTO = "https://tonapi.io/v2/accounts/{adresse}"
API_DNS = "https://tonapi.io/v2/dns/{domain}"
VIEWER_URL = "https://tonviewer.com/{adresse}"
TIMEOUT_S = 10
NANO = 10**9
"""1 TON = 10^9 NanoTON (gebunden)."""


def _crc16_xmodem(daten: bytes, crc: int = 0) -> int:
    for b in daten:
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def rohform(adresse: str) -> str | None:
    """User-friendly (48 Zeichen, base64url) → 'workchain:hex', CRC-geprüft.

    Offline-Beweis: die festcodierte Adresse und die on-chain-Rohform sind
    dieselbe, ohne dass irgendeine dritte Partei fragen muss.
    """
    a = (adresse or "").strip()
    if len(a) != 48:
        return None
    try:
        roh = base64.urlsafe_b64decode(a + "=" * (-len(a) % 4))
    except (ValueError, binascii.Error):
        return None
    if len(roh) != 36:
        return None
    nutzdaten, pruef = roh[:34], roh[34:]
    if _crc16_xmodem(nutzdaten) != int.from_bytes(pruef, "big"):
        return None
    workchain = int.from_bytes(nutzdaten[1:2], "big", signed=True)
    return f"{workchain}:{nutzdaten[2:34].hex()}"


def tonviewer_url(adresse: str) -> str:
    """Der Tiefe-Link: jede Adresse im TON-Viewer ansehbar."""
    return VIEWER_URL.format(adresse=adresse)


def gehoert_zu_uns(adresse: str) -> bool:
    """Ist die Adresse eine der festcodierten Owner-Adressen (offline, so oder so)?"""
    return any(e["adresse"] == adresse for e in OWNER)


def adresse_fuer_dns(domain: str) -> str | None:
    """Festcodierte Adresse für eine Owner-DNS — offline, ohne Netz."""
    for e in OWNER:
        if e["dns"] == domain:
            return e["adresse"]
    return None


class TonViewerAdapter(TonViewerPort):
    """FREMD: TON-API (tonapi.io) — stdlib-only, Trockenlauf ohne Netz."""

    def __init__(self, trocken: bool = False) -> None:
        self.trocken = trocken or os.environ.get("TONVIEWER_TROCKEN") == "1"

    def _rufe(self, url: str) -> dict | None:
        if self.trocken:
            return None
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_S) as antwort:
                return json.load(antwort)
        except Exception:
            return None

    def scan(self, adresse: str) -> dict:
        """Eine Adresse abscannen: existiert on-chain, was ist es, wem gehört der Weg."""
        roh = self._rufe(API_KONTO.format(adresse=adresse))
        if roh is None:
            return {
                "ok": False,
                "trocken": True,
                "adresse": adresse,
                "gehoert_zu_uns": gehoert_zu_uns(adresse),
                "viewer": tonviewer_url(adresse),
                "beschreibung": "kein Netz oder TROCKENLAUF — Abgleich nur offline (Zuordnung zu uns steht fest)",
            }
        vertrag = roh.get("contract") or {}
        return {
            "ok": True,
            "trocken": False,
            "adresse": adresse,
            "status": roh.get("status", "unbekannt"),
            "existiert": roh.get("status") == "active",
            "vertrag_typ": vertrag.get("type", "wallet"),
            "deploybar": vertrag.get("deployable", False),
            "schnittstellen": roh.get("interfaces", []),
            "balance_ton": round(int(roh.get("balance", 0)) / NANO, 6),
            "letzte_aktivitaet": roh.get("last_activity"),
            "gehoert_zu_uns": gehoert_zu_uns(adresse),
            "durch_owner_erschaffen": gehoert_zu_uns(adresse) and roh.get("status") == "active",
            "viewer": tonviewer_url(adresse),
        }

    def loese_dns(self, domain: str) -> dict:
        """DNS auflösen und gegen die festcodierte Owner-Adresse abgleichen."""
        soll = adresse_fuer_dns(domain)
        roh = self._rufe(API_DNS.format(domain=domain))
        if roh is None:
            return {
                "ok": False,
                "trocken": True,
                "domain": domain,
                "festcodiert": soll,
                "viewer": tonviewer_url(soll) if soll else None,
                "beschreibung": "kein Netz oder TROCKENLAUF — festcodierte Adresse bleibt die Wahrheit",
            }
        wallet = (roh.get("wallet") or {}).get("address")
        item = roh.get("item") or {}
        nft = item.get("address")
        besitzer = (item.get("owner") or {}).get("address")
        verankert = bool(
            soll
            and rohform(soll) is not None
            and (rohform(soll) == besitzer or rohform(soll) == wallet)
        )
        return {
            "ok": True,
            "trocken": False,
            "domain": domain,
            "on_chain": wallet or besitzer,
            "dns_nft": nft,
            "nft_owner": besitzer,
            "festcodiert": soll,
            "verankert": verankert,
            "ablauf": roh.get("expiring_at"),
            "viewer": tonviewer_url(soll) if soll else tonviewer_url(besitzer or nft or ""),
        }

    def pruefe_owner(self) -> list[dict]:
        """Beide Owner: DNS-Verankerung + on-chain-Scan — wer gehört zu uns, was existiert schon."""
        ergebnisse = []
        for e in OWNER:
            eintrag = {
                "dns": e["dns"],
                "rolle": e["rolle"],
                "dns_abgleich": self.loese_dns(e["dns"]),
                "konto": self.scan(e["adresse"]),
            }
            ergebnisse.append(eintrag)
        return ergebnisse
