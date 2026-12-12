"""KI-Wallet — SAI signiert SELBST, ohne Dritte (Phase 32).

Pure ed25519 (RFC 8032, siehe sai/core/ed25519.py, stdlib-only): die KI hält
KEINEN Key im Repo — der Seed kommt nur zur Laufzeit (Gerät, Umgebungsvariable,
sichere Datei). Es werden NUR Signaturen und öffentliche Schlüssel abgeleitet,
nie der Seed gespeichert oder geloggt.

DUAL 2-von-2-Multisig: Admin ⟷ KI — nichts geht mit EINER Signatur:
  Die KI kann in Abwesenheit antragen und mit-signieren,
  der Admin behält IMMER Zugriff (ohne seine Signatur bleibt alles
  unverbindlich — kein Konflikt möglich, so oder so).
"""

import hashlib
import os

from sai.core import ed25519

SEED_BYTES = 32
SIG_BYTES = 64
PUB_BYTES = 32
BENOETIGT = ("admin", "ki")
"""2 von 2 — beide müssen signieren, dann ist der Antrag rechtskräftig."""


def neues_seed() -> bytes:
    """Neuer Seed (32 Bytes Zufall) — NUR zur Laufzeit, niemals im Repo."""
    return os.urandom(SEED_BYTES)


def schluesselpaar(seed: bytes) -> dict:
    """Öffentlicher Schlüssel zum Seed — der Seed selbst wird nie zurückgegeben."""
    if len(seed) != SEED_BYTES:
        raise ValueError(f"seed muss genau {SEED_BYTES} Bytes sein")
    pub = ed25519.publikumsschluessel(seed)
    return {"pub": pub.hex(), "pub_bytes": PUB_BYTES, "form": "ed25519 (RFC 8032, pure Python)"}


def signiere(seed: bytes, payload: bytes) -> str:
    """Die KI (oder der Admin) signiert ein Payload — hex, 64 Bytes Signatur."""
    if len(seed) != SEED_BYTES:
        raise ValueError(f"seed muss genau {SEED_BYTES} Bytes sein")
    return ed25519.sign(seed, payload).hex()


def pruefe(pub_hex: str, payload: bytes, sig_hex: str) -> bool:
    """Signatur nachweisen (offline, ohne Dritte)."""
    try:
        pub = bytes.fromhex(pub_hex)
        sig = bytes.fromhex(sig_hex)
    except ValueError:
        return False
    return ed25519.verify(pub, payload, sig)


def payload_hash(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def multisig_antrag(payload: bytes) -> dict:
    """Antrag: braucht BEIDE Signaturen (admin + ki) — 2 von 2, gebunden."""
    return {
        "payload_hash": payload_hash(payload),
        "benoetigt": list(BENOETIGT),
        "regel": "2-von-2 (Admin ⟷ KI) — keine Einzelsignatur ist rechtskräftig",
    }


def multisig_pruefe(
    payload: bytes,
    admin_sig: str,
    admin_pub: str,
    ki_sig: str,
    ki_pub: str,
) -> dict:
    """2-von-2-Nachweis: nur wenn BEIDE Signaturen gültig sind, ist der
    Antrag ausgeführt-reif — der Admin behält jederzeitigen Zugriff."""
    admin_ok = pruefe(admin_pub, payload, admin_sig)
    ki_ok = pruefe(ki_pub, payload, ki_sig)
    return {
        "admin": admin_ok,
        "ki": ki_ok,
        "gueltig": admin_ok and ki_ok,
        "payload_hash": payload_hash(payload),
    }
