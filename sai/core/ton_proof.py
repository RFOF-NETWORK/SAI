"""ton_proof — Wallet-Besitznachweis nach dem TonConnect-Protokoll, offline geprüft.

Das TonConnect-Protokoll (docs.ton.org, TON Connect 2) lässt eine Wallet eine
ed25519-Signatur über eine kanonische Nachricht mitgeben. Diese Signatur ist der
einzige Nachweis, der den Besitz des privaten Schlüssels wirklich beweist —
keine Adresse, kein Token, kein frei gewählter HMAC (darum ist die alte
Admin-Session deaktiviert).

Die kanonische Nachricht (exakt nach Protokoll, Big-Endian 32-Bit-Felder):

    0xffff || b"ton-connect" || BE32(timestamp) || BE32(len(domain)) || domain
             || BE32(len(payload)) || payload

SAI prüft das vollständig offline, mit dem eigenen reinen Python-ed25519
(sai/core/ed25519.py) — keine dritte Partei, kein Netz, keine Abhängigkeit.

Ehrlich gezogene Grenze (steht so auch im dApp-Text):
  - Die Verknüpfung öffentlicher Schlüssel ⟷ Wallet-Adresse erzeugt die Wallet
    selbst (StateInit des Wallet-Contracts). Ihre Offline-Nachrechnung bräuchte
    eine vollständige TON-BoC-Serialisierung; das ist hier NICHT implementiert.
    Geprüft wird daher: Signatur ⟷ öffentlicher Schlüssel (Beweis des
    Schlüsselbesitzes) und Adresse ⟷ festcodierte Owner-Adresse (Bindung).
  - Der Zeit-Check folgt dem Protokoll: timestamp muss im Zeitfenster liegen
    (domain.timeBuffer, Standard 300 Sekunden).

Gesetz 10 bleibt intakt: nur die zwei festcodierten Owner-Adressen mit
rolle "admin" können Admin sein; die KI-Extension (rolle ki/ki_jetton) hat
KEINE Admin-Rechte — auch nicht mit gültigem ton_proof.
"""

import base64
import binascii
import struct
import time

from sai.core import ed25519
from sai.adapters import tonviewer
from sai.core import eigentuemer

PRAEFIX = b"\xff\xffton-connect"
"""Kanonischer Protokoll-Präfix der ton_proof-Nachricht."""

STANDARD_ZEITFENSTER_S = 300
"""domain.timeBuffer des Protokolls: tolerated Abweichung in Sekunden."""


def nachricht_bauen(timestamp: int, domain: str, payload: str) -> bytes:
    """Die exakte TonConnect-Nachricht, über die die Wallet signiert."""
    d = (domain or "").encode("utf-8")
    p = (payload or "").encode("utf-8")
    if timestamp < 0 or timestamp > 0xFFFFFFFF:
        raise ValueError("timestamp muss eine nichtnegative 32-Bit-Zahl sein")
    if len(d) > 0xFFFFFFFF or len(p) > 0xFFFFFFFF:
        raise ValueError("domain/payload zu lang für das 32-Bit-Protokollfeld")
    return (
        PRAEFIX
        + struct.pack(">I", timestamp)
        + struct.pack(">I", len(d))
        + d
        + struct.pack(">I", len(p))
        + p
    )


def schluessel_aus_hex(hex_text: str) -> bytes | None:
    """Hex-öffentlicher Schlüssel (WalletInfo.publicKey) → 32 Bytes, sonst None."""
    try:
        b = bytes.fromhex((hex_text or "").strip())
    except ValueError:
        return None
    return b if len(b) == 32 else None


def signatur_aus_base64(text: str) -> bytes | None:
    """Base64-Signatur des ton_proof → 64 Bytes, sonst None."""
    try:
        b = base64.b64decode((text or "").strip())
    except (ValueError, binascii.Error):
        return None
    return b if len(b) == 64 else None


def ist_admin_adresse(adresse: str) -> bool:
    """Nur die zwei festcodierten Owner-Admins (Gesetz 10) — KI niemals."""
    roh = tonviewer.rohform(adresse) or (adresse or "").strip().lower()
    for e in eigentuemer.admins():
        if e["adresse"] == adresse or roh == tonviewer.rohform(e["adresse"]) or (
            roh and e["adresse"].lower() == roh
        ):
            return True
    return False


def proof_pruefen(
    proof: dict,
    pub_schluessel: str,
    wallet_adresse: str = "",
    erwartete_adresse: str = "",
    erwartete_domain: str = "",
    jetzt: int | None = None,
    zeitfenster_s: int = STANDARD_ZEITFENSTER_S,
) -> dict:
    """TonConnect ton_proof vollständig offline prüfen.

    proof: das proof-Objekt aus dem Connect-Ergebnis (timestamp, domain,
    signature, payload). pub_schluessel: WalletInfo.publicKey (hex).
    wallet_adresse: die verbundene Adresse (Bindung an Erwartung).
    Ergebnis: {"ok", "grund", "adresse", "admin", "payload"} — ok True nur,
    wenn JEDE Prüfung bestanden hat; False niemals eine Ausnahme.
    """
    adresse = tonviewer.rohform(wallet_adresse) or (wallet_adresse or "").strip().lower()
    basis = {"ok": False, "grund": "", "adresse": adresse, "admin": False, "payload": ""}
    if not isinstance(proof, dict):
        basis["grund"] = "proof ist kein Objekt"
        return basis
    if not isinstance(proof.get("domain"), (dict, str)):
        basis["grund"] = "proof.domain fehlt"
        return basis
    domain = proof["domain"].get("value", "") if isinstance(proof["domain"], dict) else proof["domain"]
    try:
        timestamp = int(proof.get("timestamp", ""))
    except (TypeError, ValueError):
        basis["grund"] = "proof.timestamp fehlt oder ist keine Zahl"
        return basis
    payload = proof.get("payload", "")
    if not isinstance(payload, str):
        basis["grund"] = "proof.payload ist kein Text"
        return basis
    sig = signatur_aus_base64(str(proof.get("signature", "")))
    pub = schluessel_aus_hex(pub_schluessel)
    if sig is None:
        basis["grund"] = "Signatur fehlt oder ist nicht 64 Bytes (base64)"
        return basis
    if pub is None:
        basis["grund"] = "öffentlicher Schlüssel fehlt oder ist nicht 32 Bytes (hex)"
        return basis

    # Zeitfenster nach Protokoll (domain.timeBuffer)
    referenz = int(time.time()) if jetzt is None else int(jetzt)
    if abs(referenz - timestamp) > zeitfenster_s:
        basis["grund"] = f"timestamp liegt außerhalb des Zeitfensters ({zeitfenster_s}s)"
        return basis

    # Erwartete Domain (die, für die das Backend den Proof gefordert hat)
    if erwartete_domain and domain != erwartete_domain:
        basis["grund"] = f"Domain {domain!r} passt nicht zur erwarteten {erwartete_domain!r}"
        return basis

    try:
        nachricht = nachricht_bauen(timestamp, domain, payload)
    except ValueError as e:
        basis["grund"] = str(e)
        return basis
    if not ed25519.verify(pub, nachricht, sig):
        basis["grund"] = "ed25519-Signatur ungültig — der Besitz des Schlüssels ist nicht bewiesen"
        return basis

    # Adress-Bindung: verbundene Adresse ⟷ erwartete festcodierte Adresse
    if erwartete_adresse:
        soll = tonviewer.rohform(erwartete_adresse) or erwartete_adresse.strip().lower()
        if adresse != soll:
            basis["grund"] = "verbundene Adresse ist nicht die erwartete Adresse"
            return basis

    basis["ok"] = True
    basis["grund"] = "ton_proof gültig — Schlüsselbesitz offline bewiesen"
    basis["payload"] = payload
    basis["admin"] = bool(adresse and ist_admin_adresse(adresse))
    return basis
