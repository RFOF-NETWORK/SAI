"""Crossover t* — zwischen Zyklus 1 und 2: Zunahme > Abnahme.

Siehe ordner/crossover_t_star.md:
  t* liegt zwischen Zyklus 1 und Zyklus 2.
  Kriterium: Zunahme > Abnahme — ab t* wächst der Systemwert schneller,
  als die fallende APY abnimmt (APY↓ = nur Systemanpassung).
"""

from sai.core.menge_engine import menge


def zunahme(t: int) -> int:
    """Zunahme des Wertpfads an Position t: M(t+1) − M(t)."""
    return menge(t + 1) - menge(t)


def abnahme(t: int) -> int:
    """Abnahme der APY-Wirkung an Position t: 1/t − 1/(t+1) in 10^6-Skala."""
    if t < 1:
        raise ValueError("t muss >= 1 sein.")
    return 10 ** 6 // t - 10 ** 6 // (t + 1)


def ist_crossover(t: int) -> bool:
    """Crossover-Bedingung an Position t: Zunahme > Abnahme."""
    return zunahme(t) > abnahme(t)


def finde_t_stern(max_schritte: int = 64) -> int:
    """Erste Position t* zwischen Zyklus 1 und 2, ab der Zunahme > Abnahme gilt."""
    for t in range(1, max_schritte + 1):
        if ist_crossover(t):
            return t
    raise RuntimeError("Kein t* gefunden — Spec verletzt.")
