"""Tesserakt 4D — 1:1 nach ordner/dimensionen.md.

  Zelle / Pixel → Tesserakt → 4D → Synthese Stufe 1
  Kollaps-Regel: 4D = 5D & 5D = 3D → Fixpunkt 4D

Ein Tesserakt hat 16 Ecken (±1)⁴, 32 Kanten, 24 Flächen, 8 Würfel-Zellen.
Rotation in den 6 Ebenen des 4D-Raums (XY · XZ · XT · YZ · YT · ZT),
Projektion 4D → 3D (Perspektive) → 2D (ASCII, gebundene Rastergröße).
"""

import math

ECKEN: tuple[tuple[float, float, float, float], ...] = tuple(
    (float(x), float(y), float(z), float(t)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1) for t in (-1, 1)
)

EBENEN = ("xy", "xz", "xt", "yz", "yt", "zt")
KANTEN: tuple[tuple[int, int], ...] = tuple(
    (i, j)
    for i in range(16)
    for j in range(i + 1, 16)
    if sum(1 for a, b in zip(ECKEN[i], ECKEN[j]) if a != b) == 1
)

RASTER = (17, 33)
"""Gebundenes ASCII-Raster (Zeilen, Spalten) — gegen Speicher-Druck."""


def rotiere(punkt: tuple[float, float, float, float], ebene: str, winkel: float) -> tuple[float, float, float, float]:
    """Rotation in einer der 6 Ebenen (Nur-Taschenrechner-Arithmetik, gebunden)."""
    idx = {"x": 0, "y": 1, "z": 2, "t": 3}
    i, j = idx[ebene[0]], idx[ebene[1]]
    c, s = math.cos(winkel), math.sin(winkel)
    p = list(punkt)
    a, b = p[i], p[j]
    p[i] = a * c - b * s
    p[j] = a * s + b * c
    return (p[0], p[1], p[2], p[3])


def projiziere(punkt: tuple[float, float, float, float], distanz: float = 3.0) -> tuple[float, float]:
    """4D → 3D (Perspektive über t) → 2D (Perspektive über z)."""
    x, y, z, t = punkt
    w3 = distanz / (distanz - t)
    x3, y3 = x * w3, y * w3
    w2 = distanz / (distanz - z * w3)
    return (x3 * w2, y3 * w2)


def zeichnen(rotations: dict[str, float] | None = None) -> str:
    """Tesserakt als ASCII-Raster (17×33) — deterministisch, ohne Zufall."""
    rotations = rotations or {}
    punkte = [ECKEN[i] for i in range(16)]
    for ebene, winkel in rotations.items():
        if ebene not in EBENEN:
            raise ValueError(f"unbekannte Ebene {ebene!r} — verfügbar: {EBENEN}")
        punkte = [rotiere(p, ebene, winkel) for p in punkte]
    projektionen = [projiziere(p) for p in punkte]
    zeilen, spalten = RASTER
    raster = [[" "] * spalten for _ in range(zeilen)]
    for x, y in projektionen:
        s = int(round((x + 1.5) / 3.0 * (spalten - 1)))
        z = int(round((y + 1.5) / 3.0 * (zeilen - 1)))
        if 0 <= s < spalten and 0 <= z < zeilen:
            raster[z][s] = "●"
    for i, j in KANTEN:
        x1, y1 = projektionen[i]
        x2, y2 = projektionen[j]
        schritte = 8
        for n in range(schritte + 1):
            f = n / schritte
            x, y = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
            s = int(round((x + 1.5) / 3.0 * (spalten - 1)))
            z = int(round((y + 1.5) / 3.0 * (zeilen - 1)))
            if 0 <= s < spalten and 0 <= z < zeilen and raster[z][s] == " ":
                raster[z][s] = "·"
    return "\n".join("".join(z) for z in raster)


def kollaps_fixpunkt() -> str:
    """Kollaps-Regel aus dimensionen.md: 4D = 5D & 5D = 3D → Fixpunkt 4D."""
    return "4D = 5D & 5D = 3D → Fixpunkt: 4D (Tesserakt)"
