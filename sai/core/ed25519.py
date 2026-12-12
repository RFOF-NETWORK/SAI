"""ed25519 in reinem Python (RFC 8032) — stdlib-only, keine Dritten, keine Abhängigkeiten.

Die Grundlage dafür, dass SAI SELBST TON-Transaktionen und Admin-Multiplikatur
signieren kann — auf jedem Gerät (Windows CMD, Termux, überall mit Python),
offline, ohne Bibliothek, ohne Server.

  sign(seed, nachricht) -> 64-Byte-Signatur
  verify(pub, nachricht, signatur) -> bool
  publikumsschluessel(seed) -> 32-Byte-Öffentlicher Schlüssel

Deterministisch (RFC 8032), gebunden (NUR 32-Byte-Seeds, 32-Byte-Keys,
64-Byte-Signaturen). Langsam in reinem Python — aber SAI braucht pro Vorgang
nur EINE Signatur, und es fällt nie.
"""

import hashlib

P = 2**255 - 19
L = 2**252 + 27742317777372353535851937790883648493

_d = (-121665 * pow(121666, P - 2, P)) % P
_I = pow(2, (P - 1) // 4, P)


def _sha512(daten: bytes) -> bytes:
    return hashlib.sha512(daten).digest()


def _inv(x: int) -> int:
    return pow(x, P - 2, P)


def _xrecover(y: int) -> int:
    xx = (y * y - 1) * _inv(_d * y * y + 1)
    x = pow(xx, (P + 3) // 8, P)
    if (x * x - xx) % P != 0:
        x = x * _I % P
    if x % 2 != 0:
        x = P - x
    return x


_By = 4 * _inv(5) % P
_Bx = _xrecover(_By)
_BASIS = (_Bx, _By, 1, _Bx * _By % P)
_IDENTITAET = (0, 1, 1, 0)


def _edwards_add(P1: tuple, P2: tuple) -> tuple:
    x1, y1, z1, t1 = P1
    x2, y2, z2, t2 = P2
    a = (y1 - x1) * (y2 - x2) % P
    b = (y1 + x1) * (y2 + x2) % P
    c = 2 * t1 * t2 * _d % P
    dd = 2 * z1 * z2 % P
    e = b - a
    f = dd - c
    g = dd + c
    h = b + a
    return (e * f % P, g * h % P, f * g % P, e * h % P)


def _scalarmult(punkt: tuple, n: int) -> tuple:
    q = _IDENTITAET
    while n > 0:
        if n & 1:
            q = _edwards_add(q, punkt)
        punkt = _edwards_add(punkt, punkt)
        n >>= 1
    return q


def _komprimiere(punkt: tuple) -> bytes:
    x, y, z, _ = punkt
    zi = _inv(z)
    x = x * zi % P
    y = y * zi % P
    return int.to_bytes(y | ((x & 1) << 255), 32, "little")


def _dekomprimiere(daten: bytes) -> tuple:
    y = int.from_bytes(daten, "little")
    vorzeichen = y >> 255
    y &= (1 << 255) - 1
    if y >= P:
        raise ValueError("y ausserhalb des Koerpers")
    x = _xrecover(y)
    if x & 1 != vorzeichen:
        x = P - x
    if x == 0 and vorzeichen:
        raise ValueError("ungueltiger Punkt")
    return (x, y, 1, x * y % P)


def _punkt_gleich(P1: tuple, P2: tuple) -> bool:
    x1, y1, z1, _ = P1
    x2, y2, z2, _ = P2
    return (x1 * z2 - x2 * z1) % P == 0 and (y1 * z2 - y2 * z1) % P == 0


def _klemmen(b: bytes) -> int:
    a = int.from_bytes(b, "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a


def _pruefe_laenge(daten: bytes, soll: int, name: str) -> None:
    if len(daten) != soll:
        raise ValueError(f"{name} muss genau {soll} Bytes sein")


def publikumsschluessel(seed: bytes) -> bytes:
    """Der öffentliche Schlüssel zum Seed (RFC 8032)."""
    _pruefe_laenge(seed, 32, "seed")
    h = _sha512(seed)
    return _komprimiere(_scalarmult(_BASIS, _klemmen(h[:32])))


def sign(seed: bytes, nachricht: bytes) -> bytes:
    """RFC 8032 ed25519-Signatur — deterministisch, 64 Bytes."""
    _pruefe_laenge(seed, 32, "seed")
    h = _sha512(seed)
    a = _klemmen(h[:32])
    praefix = h[32:]
    oeffentlich = _komprimiere(_scalarmult(_BASIS, a))
    r = int.from_bytes(_sha512(praefix + nachricht), "little") % L
    R = _komprimiere(_scalarmult(_BASIS, r))
    k = int.from_bytes(_sha512(R + oeffentlich + nachricht), "little") % L
    s = (r + k * a) % L
    return R + int.to_bytes(s, 32, "little")


def verify(pub: bytes, nachricht: bytes, signatur: bytes) -> bool:
    """RFC 8032 Prüfung — False bei jeder Ungültigkeit, niemals eine Ausnahme."""
    try:
        _pruefe_laenge(pub, 32, "pub")
        _pruefe_laenge(signatur, 64, "signatur")
        A = _dekomprimiere(pub)
        R = _dekomprimiere(signatur[:32])
        s = int.from_bytes(signatur[32:], "little")
        if s >= L:
            return False
        k = int.from_bytes(_sha512(signatur[:32] + pub + nachricht), "little") % L
        links = _scalarmult(_BASIS, s)
        rechts = _edwards_add(R, _scalarmult(A, k))
        return _punkt_gleich(links, rechts)
    except (ValueError, TypeError):
        return False
