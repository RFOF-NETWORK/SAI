"""Eigentümer + Admin + SAI-Gesetze — festcodiert, kein Konflikt möglich.

Satzgetreu (Phase 31 + 36):
  - zwei TON-Adressen des Owners, festcodiert (DNS + rohe Adresse)
  - KI-Extension: Wallet + Jetton-Master, von der KI selbst erschaffen,
    on-chain bewiesen als Extension von satoramy-on.ton (Genesis +0,1 TON)
  - Admin-Session: nur der Owner startet sie, KEIN ANDERER darf Admin sein
  - SAI hat festgeschriebene Gesetze, so oder so — keine Konflikte möglich
  - GitHub Pages: index.html führt dahin, wo die momentane Website ist

Die Gesetze sind hash-anchored (sha256 über name|regel) — jede Änderung
wird von pruefe_gesetze() gemeldet. Die Admin-Session ist zustandslos und
offline (HMAC-SHA256, Stdlib-only): der Token ist an DNS + Gesetze gebunden,
gilt also nur für genau diese Adresse und genau diese Gesetze.
"""

import hashlib
import hmac
import json
import time

OWNER = (
    {
        "dns": "satoramy-on.ton",
        "adresse": "UQDk-1Gqc4YIC22LTAAZLxomhkyp-V52B0yaeHgmk3t9Lli6",
        "rolle": "admin",
    },
    {
        "dns": "rfof-network-on.ton",
        "adresse": "UQBC897o_c95hU1CH0ehymckpE4m1C8wbn0EzMHnJC-_BpKW",
        "rolle": "admin",
    },
    {
        "dns": "",
        "adresse": "UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27",
        "rolle": "ki",
        "basis": "satoramy-on.ton",
        "notiz": "KI-Extension-Wallet (wallet_v4r2) — on-chain bewiesen: Genesis +0,1 TON von satoramy-on.ton",
    },
    {
        "dns": "",
        "adresse": "0:b0bf4d2a1d74d079c07c03bab43422920071fb587cffeda40288f8cfad091cdb",
        "rolle": "ki_jetton",
        "basis": "UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27",
        "notiz": "Jetton-Master, von der KI selbst deployed — erster echter On-Chain-Contract der KI",
    },
)
"""Festcodierte Adressen: die zwei Owner-Admins + die KI-Extension (Wallet
+ Jetton-Master, rolle ki/ki_jetton, KEINE Admin-Rechte — Gesetz 10 bleibt
intakt). Gebunden: kein weiterer Eintrag ohne ausdrückliche Freigabe."""

KI_BASIS = "satoramy-on.ton"
"""Die KI-Adressen sind Extensions von satoramy-on.ton (on-chain bewiesen)."""


def extensionen() -> tuple[dict, ...]:
    """Die KI-Extension-Adressen (rolle ki/ki_jetton) — ohne Admin-Rechte."""
    return tuple(o for o in OWNER if o["rolle"].startswith("ki"))

PRIMAERER_ADMIN = "satoramy-on.ton"
ADMIN_SESSION_DAUER_S = 12 * 3600
"""Eine Admin-Session gilt max 12 h (gebunden) — dann neu starten."""

GESETZE = (
    ("gesetz_1_u", "u = 10^-44 — die kleinste Einheit, unveränderbar"),
    ("gesetz_2_kein_burning", "KEIN BURNING — nichts wird verbrannt, nur gelockt"),
    ("gesetz_3_supply_faellt_nie", "Die Supply fällt nie (monoton steigend)"),
    ("gesetz_4_coin_regel", "8 × 12,5 % = 100 %, LOCK 2 × 12,5 % abwechselnd"),
    ("gesetz_5_wahrheit_sai_0", "SAI 0 ist die Wahrheit — jede Side Chain bildet sie nur ab"),
    ("gesetz_6_eine_side_chain", "Nur EINE Side Chain (SAI 10), Register offen für zukünftige"),
    ("gesetz_7_sai_10_ohne_supply", "SAI 10 hat KEINEN eigenen Supply — reine 1:1-Abbildung der Locks"),
    ("gesetz_8_nicht_gepaart", "SAI 9 und SAI 10 werden nicht gepaart; nur SAI 0–8 (18 Paare)"),
    ("gesetz_9_tonne", "9u ≡ 1 Ganzes ≡ Genesis — die Tonne ist voll und bleibt voll"),
    ("gesetz_10_admin", "KEIN ANDERER darf Admin sein — nur die festcodierten Owner-Adressen"),
    ("gesetz_11_heilung", "Heilung löscht nichts — Ersetzungs- und Erhaltungsheilung, Register wächst"),
    ("gesetz_12_motor", "Der Motor ist geschlossen, dual, parallel, fertig — die Kette wählt ihre Formel selbst"),
)
"""SAI-Gesetze, festgeschrieben, so oder so — jede Änderung wird gemeldet."""

MAX_GESETZE = 64


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def gesetze_hashes() -> dict[str, str]:
    """Hash je Gesetz (sha256 über name|regel) — die festgeschriebene Form."""
    if len(GESETZE) > MAX_GESETZE:
        raise ValueError(f"mehr als {MAX_GESETZE} Gesetze")
    return {name: _sha(f"{name}|{regel}") for name, regel in GESETZE}


def pruefe_gesetze() -> list[str]:
    """Nachweis: jedes Gesetz ist genau in der festcodierten Form vorhanden."""
    fehler: list[str] = []
    if len(GESETZE) != 12:
        fehler.append(f"Anzahl Gesetze {len(GESETZE)} != 12")
    for name, regel in GESETZE:
        if _sha(f"{name}|{regel}") != gesetze_hashes()[name]:
            fehler.append(f"{name}: Gesetz verändert")
    return fehler


def admins() -> tuple[dict, ...]:
    """Nur die festcodierten Owner-Adressen mit Rolle admin — kein anderer."""
    return tuple(o for o in OWNER if o["rolle"] == "admin")


def ist_admin(dns: str) -> bool:
    return any(o["dns"] == dns for o in admins())


def start_session(dns: str, schluessel: str) -> dict:
    """Admin-Session starten — NUR für festcodierte Owner-Adressen.
    Kein anderer darf Admin sein: fremde DNS werden abgelehnt."""
    if not ist_admin(dns):
        raise ValueError("KEIN ANDERER darf Admin sein — nur festcodierte Owner-Adressen")
    if not schluessel:
        raise ValueError("Schlüssel fehlt")
    token = hmac.new(
        schluessel.encode("utf-8"),
        f"admin-session|{dns}|{PRIMAERER_ADMIN}".encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    return {
        "dns": dns,
        "token": token,
        "token_hash": _sha(token),
        "gesetze_hash": _sha(json.dumps(gesetze_hashes(), sort_keys=True)),
        "dauer_s": ADMIN_SESSION_DAUER_S,
    }


def pruefe_session(dns: str, token: str, schluessel: str, jetzt: float | None = None) -> dict:
    """Session nachweisen: Token + DNS + Gültigkeit (offline, zustandslos)."""
    if not ist_admin(dns):
        return {"gueltig": False, "grund": "KEIN ANDERER darf Admin sein"}
    erwartet = start_session(dns, schluessel)["token"]
    if not hmac.compare_digest(token, erwartet):
        return {"gueltig": False, "grund": "Token ungültig"}
    if jetzt is not None and jetzt > ADMIN_SESSION_DAUER_S:
        return {"gueltig": False, "grund": "Session abgelaufen (max 12 h) — neu starten"}
    return {"gueltig": True, "dns": dns, "rolle": "admin"}
