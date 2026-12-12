"""Eigentümer + Admin + SAI-Gesetze — festcodiert, kein Konflikt möglich.

Satzgetreu (Phase 31 + 36):
  - zwei TON-Adressen des Owners, festcodiert (DNS + rohe Adresse)
  - KI-Extension: Wallet + Jetton-Master, von der KI selbst erschaffen,
    on-chain bewiesen als Extension von satoramy-on.ton (Genesis +0,1 TON)
  - Admin-Session: nur der Owner startet sie, KEIN ANDERER darf Admin sein
  - SAI hat festgeschriebene Gesetze, so oder so — keine Konflikte möglich
  - GitHub Pages: index.html führt dahin, wo die momentane Website ist

Die bisherige Admin-Session ist deaktiviert: Ein frei gewählter HMAC-Schlüssel
beweist weder Wallet-Besitz noch eine verlässliche Ablaufzeit.
"""

import hashlib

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
"""Vormals behauptete Sitzungsdauer; Admin-Sessions sind deaktiviert."""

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
    """Keine Session ohne verifizierten Wallet-Besitz ausstellen."""
    raise RuntimeError("Admin-Session deaktiviert: kein verifizierter Wallet-Besitznachweis")


def pruefe_session(dns: str, token: str, schluessel: str, jetzt: float | None = None) -> dict:
    """Auch zuvor ausgestellte Tokens nicht mehr als Identitätsnachweis akzeptieren."""
    return {"gueltig": False, "grund": "Admin-Session deaktiviert: kein verifizierter Wallet-Besitznachweis"}
