"""Chart-Datenmodell — 81 alte + 37 neue = 118 Charts.

Siehe fullstack/backend/api_endpoints.md (GET /api/charts*),
sai_0_bis_10_ton_side_chain.md (TEIL E3 Chart-Bilanz) und wert_pfad.py.

  ALT  (81 = 9²):  9 Single (SAI 1–9) + 36 Paar + 36 LP  — SAI 1–9 untereinander
  NEU  (37):       18 Paare (SAI 0–8 × USDT/GRAM) + 18 LP + 1 Single (SAI 0/USD)
  TOTAL:           118  ·  ohne SAI-0-Single: 117
"""

import json

from fractions import Fraction

ALT_SINGLE_ANZAHL = 9
ALT_PAAR_ANZAHL = 36
ALT_LP_ANZAHL = 36
ALT_TOTAL = ALT_SINGLE_ANZAHL + ALT_PAAR_ANZAHL + ALT_LP_ANZAHL
NEU_TOTAL = 37
NEU_OHNE_SAI0_SINGLE = 36
TOTAL = ALT_TOTAL + NEU_TOTAL


class Chart:
    """Ein Chart mit Typ, Paar, Quelle und Kursdaten (exakte Brüche)."""

    def __init__(self, chart_id: str, typ: str, paar: str, quelle: str) -> None:
        self.chart_id = chart_id
        self.typ = typ
        self.paar = paar
        self.quelle = quelle
        self.kurse: list[Fraction] = []

    def kurs_hinzu(self, kurs: Fraction) -> int:
        if kurs <= 0:
            raise ValueError("Kurs muss positiv sein")
        self.kurse.append(kurs)
        return len(self.kurse)

    def als_dict(self) -> dict[str, object]:
        return {
            "id": self.chart_id,
            "typ": self.typ,
            "paar": self.paar,
            "quelle": self.quelle,
            "punkte": len(self.kurse),
            "kurs_erster": str(self.kurse[0]) if self.kurse else "",
            "kurs_letzter": str(self.kurse[-1]) if self.kurse else "",
        }


def charts_alt() -> list[Chart]:
    """81 alte Charts: SAI 1–9 untereinander (Single, Paar, LP)."""
    ergebnis = [Chart(f"alt-single-{k}", "single", f"SAI {k}", "81 alt") for k in range(1, 10)]
    n = 1
    for a in range(1, 10):
        for b in range(1, 10):
            if a < b:
                ergebnis.append(Chart(f"alt-paar-{n}", "paar", f"SAI {a}/SAI {b}", "81 alt"))
                n += 1
    n = 1
    for a in range(1, 10):
        for b in range(1, 10):
            if a < b:
                ergebnis.append(Chart(f"alt-lp-{n}", "lp", f"LP(SAI {a}/SAI {b})", "81 alt"))
                n += 1
    return ergebnis


def charts_neu() -> list[Chart]:
    """37 neue Charts: 18 Paare (SAI 0–8 × USDT/GRAM) + 18 LP + 1 Single (SAI 0/USD)."""
    ergebnis = [
        Chart(f"neu-paar-{k}-{w}", "paar", f"SAI {k}/{w}", "37 neu")
        for k in range(0, 9)
        for w in ("USDT", "GRAM")
    ]
    ergebnis += [
        Chart(f"neu-lp-{k}-{w}", "lp", f"LP(SAI {k}/{w})", "37 neu")
        for k in range(0, 9)
        for w in ("USDT", "GRAM")
    ]
    ergebnis.append(Chart("neu-single-0-usd", "single", "SAI 0/USD", "37 neu"))
    return ergebnis


class ChartRegistry:
    """Das komplette Chart-Modell: 81 alt + 37 neu = 118 total."""

    def __init__(self) -> None:
        self.alt = charts_alt()
        self.neu = charts_neu()

    def alle(self) -> list[Chart]:
        return self.alt + self.neu

    def bilanz(self) -> dict[str, int]:
        return {
            "alt_single": ALT_SINGLE_ANZAHL,
            "alt_paar": ALT_PAAR_ANZAHL,
            "alt_lp": ALT_LP_ANZAHL,
            "alt": len(self.alt),
            "neu": len(self.neu),
            "neu_ohne_sai0_single": NEU_OHNE_SAI0_SINGLE,
            "total": len(self.alle()),
        }

    def filter(self, typ: str | None = None, quelle: str | None = None) -> list[Chart]:
        return [
            c
            for c in self.alle()
            if (typ is None or c.typ == typ) and (quelle is None or c.quelle == quelle)
        ]

    def als_json(self) -> str:
        return json.dumps([c.als_dict() for c in self.alle()], ensure_ascii=False, indent=1)
