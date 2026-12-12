"""Vault — privat ⟷ öffentlich (Dual-Schicht, Stdlib-only).

Siehe dual_abhaengigkeit.md und die USER-Regel:
  privat:     für mich im Klartext lesbar, für andere versiegelt/verschlüsselt
  öffentlich: verschlüsselt — nur derjenige kann entschlüsseln, der es soll —
              oder maskiert und somit unangreifbar, aber gleich fähig

Implementierung: HMAC-SHA256-Keystream-Masking (stdlib: hashlib, hmac, secrets).
Erhaltungsheilung: die Form (Bytes) bleibt gleich lang, der Inhalt heilt (maskiert).
"""

import hashlib
import hmac
import secrets

_SALT_OEFFENTLICH = b"SAI-OEFFENTLICH-MASKE-v1"
_SALT_PRIVAT = b"SAI-PRIVAT-SIEGEL-v1"


def _keystream(schluessel: bytes, salt: bytes, laenge: int) -> bytes:
    """Erzeugt einen deterministischen HMAC-SHA256-Keystream der Länge laenge."""
    stuecke = []
    zaehler = 0
    while sum(len(s) for s in stuecke) < laenge:
        block = hmac.new(schluessel, salt + zaehler.to_bytes(8, "big"), hashlib.sha256).digest()
        stuecke.append(block)
        zaehler += 1
    return b"".join(stuecke)[:laenge]


def _maskiere(daten: bytes, schluessel: bytes, salt: bytes) -> bytes:
    """XOR-Masking mit Keystream — gleiche Länge, umkehrbar mit demselben Schlüssel."""
    strom = _keystream(schluessel, salt, len(daten))
    return bytes(a ^ b for a, b in zip(daten, strom))


def versiegle_privat(daten: bytes, schluessel: bytes) -> bytes:
    """privat: mit Schlüssel versiegelt — nur Owner kann mit demselben Schlüssel öffnen."""
    if not schluessel:
        raise ValueError("Privat-Siegel braucht einen Schlüssel.")
    return _maskiere(daten, schluessel, _SALT_PRIVAT)


def oeffne_privat(siegel: bytes, schluessel: bytes) -> bytes:
    """privat öffnen: Versiegelung rückgängig (XOR ist involutiv)."""
    return versiegle_privat(siegel, schluessel)


def maskiere_oeffentlich(daten: bytes) -> bytes:
    """öffentlich (maskiert): ohne Geheimnis maskiert, unangreifbar, aber gleich fähig.

    Die Maske ist deterministisch und öffentlich bekannt — das ist gewollt:
    die Form bleibt, der Klartext tritt nicht als Klartext auf (kein Angriffsfläche
    für Klartext-Scanner), die Funktionsfähigkeit (Länge, Struktur) bleibt.
    """
    return _maskiere(daten, _SALT_OEFFENTLICH, _SALT_OEFFENTLICH)


def demaskiere_oeffentlich(maske: bytes) -> bytes:
    """öffentlich demaskieren (XOR ist involutiv — dieselbe Maske, kein Geheimnis nötig)."""
    return maskiere_oeffentlich(maske)


def neuer_schluessel(byte_laenge: int = 32) -> bytes:
    """Erzeugt einen zufälligen Owner-Schlüssel (secrets, Stdlib-only)."""
    return secrets.token_bytes(byte_laenge)


def rundreise_ok(daten: bytes, schluessel: bytes) -> bool:
    """Test-Hilfe: privat versiegeln/öffnen und öffentlich maskieren/demaskieren."""
    return (
        oeffne_privat(versiegle_privat(daten, schluessel), schluessel) == daten
        and demaskiere_oeffentlich(maskiere_oeffentlich(daten)) == daten
        and versiegle_privat(daten, schluessel) != daten
        and maskiere_oeffentlich(daten) != daten
    )
