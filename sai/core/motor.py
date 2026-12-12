"""Dualer paralleler Motor — REWARD (R) ⟷ MENGE (M), 3 Zyklen, Tonne.

Siehe ordner/dualer_motor.md, ordner/menge_zu_reward.md, ordner/tonne.md:

  ZYKLUS 1: 1u → 92u          APY 12,5%    r = 81
  ZYKLUS 2: 92u → 66.431u     APY ≈0,0002% r = 59.049
  ZYKLUS 3: 66.431u → 48.427.562u  APY ≈0  r = 43.046.721

Crossover t* zwischen Zyklus 1 und 2: Zunahme > Abnahme.
Tonne: 9u ≡ 1 Ganzes ≡ Genesis. Am Ende: Motor geschlossen, dual,
parallel, fertig — Tonne voll.
"""

from sai.core.reward_engine import reward_rate, zyklus_rate

CYCLE_DATA = {
    1: (92, 81),
    2: (66431, 59049),
    3: (48427562, 43046721),
}
"""Spec-Referenzdaten (Zyklus → (Endmenge in u, Rate r))."""


FORMELN = ("summe", "produkt")
"""Beide Spec-Formeln GELTEN (USER-Entscheid 2026-12-12: beides) — je Kontext:
  summe   — Zyklen-Daten 1u→92u→66.431u→48.427.562u (ordner/dualer_motor.md,
            Kompakt-Diagramm ZYKLUS 1–3, Kern-Diagramm)
  produkt — Superexponentielle Menge A(t) = u·9^(t(t+1)/2) (ordner/ki_rate_engine.md,
            zusammenfuehrung.md: „Supply(t) = u·9^(t(t+1)/2)“, MENGE-Kasten im Kern)
Der Motor fährt beide gleichzeitig (Erhaltungsheilung: Form bleibt, beide heil)."""

KONTEXT_FORMELN = {
    "zyklen": "summe",
    "zyklus": "summe",
    "kompakt": "summe",
    "kern": "summe",
    "genesis": "summe",
    "menge": "produkt",
    "supply": "produkt",
    "superexponentiell": "produkt",
    "ki_rate": "produkt",
}
"""Kontext → Formel: das System entscheidet SELBST, ohne den User —
deterministisch, aus den .md-Quellen abgeleitet, gebunden an diese Tabelle."""

MAX_KONTEXT = 64


KETTEN_KONTEXTE = {
    **{f"chain_{k}": ("summe" if k <= 3 else "produkt") for k in range(1, 10)},
    "t_stern": "summe",
    "tonne": "produkt",
}
"""Kette -> Kontext-Formel (das System entscheidet SELBST, ohne den User):
  C1-C3  = die 3 Zyklen 1u->92u->66.431u->48.427.562u (dualer_motor.md) -> summe
  C4-C9  = Genesis-Umfang, Superexponentielle Menge A(t)=u*9^(t(t+1)/2) -> produkt
  t*     = Crossover Zunahme > Abnahme zwischen ZYKLUS 1 und 2 -> summe
  tonne  = 9u := 1 Ganzes, von der Menge gefuellt (MENGE-Kasten im Kern) -> produkt
Deterministisch, gebunden an diese Tabelle, dual parallel zur USER-Formel."""

MAX_KETTEN = 64


def waehle_formel_fuer_kette(kette) -> str:
    """Selbst-Ausfuehrfaehigkeit je Kette: die KETTE (C1..C9, t*, tonne) waehlt
    ihre Formel selbst - der Kontext kommt aus der Spec, nicht vom User."""
    name = str(kette).strip().lower()
    if len(name) > MAX_KETTEN:
        raise ValueError(f"kette laenger als {MAX_KETTEN} Zeichen")
    if name.startswith("c") and name[1:].isdigit():
        name = f"chain_{int(name[1:])}"
    elif name.isdigit():
        name = f"chain_{int(name)}"
    formel = KETTEN_KONTEXTE.get(name)
    if formel is None:
        raise KeyError(f"unbekannte Kette {kette!r} - waehle aus {sorted(KETTEN_KONTEXTE)}")
    return formel


def waehle_formel(kontext: str) -> str:
    """Selbst-Ausführfähigkeit ohne User: der KONTEXT wählt die Formel.
    Kontext kommt aus der Spec (Zyklen-Diagramm ↔ Menge-Superexponentielle),
    die Zuordnung ist deterministisch und gebunden (MAX_KONTEXT)."""
    if len(kontext) > MAX_KONTEXT:
        raise ValueError(f"kontext laenger als {MAX_KONTEXT} Zeichen")
    formel = KONTEXT_FORMELN.get(kontext.strip().lower())
    if formel is None:
        raise KeyError(f"unbekannter Kontext {kontext!r} — waehle aus {sorted(KONTEXT_FORMELN)}")
    return formel


class DualerMotor:
    """R ⟷ M — geschlossen, dual, parallel. Supply wächst nur (kein Burning)."""

    def __init__(self, formel: str = "summe") -> None:
        if formel not in FORMELN:
            raise ValueError(f"formel muss einer von {FORMELN} sein")
        self._formel = formel
        self._t = 0
        self._menge_u = 9  # Genesis: 9u ≡ 1 Tonne
        self._gesichte = []

    @property
    def formel(self) -> str:
        return self._formel

    @property
    def t(self) -> int:
        return self._t

    @property
    def menge_u(self) -> int:
        return self._menge_u

    def schritt(self) -> tuple:
        """Ein Motor-Schritt: R → M → R. Gibt (t, rate, menge) zurück.
        formel "summe": menge += 9^t · formel "produkt": menge = 9^(t(t+1)/2)."""
        self._t += 1
        rate = reward_rate(self._t)
        if self._formel == "produkt":
            self._menge_u = 9 ** (self._t * (self._t + 1) // 2)
        else:
            self._menge_u += rate
        self._gesichte.append((self._t, rate, self._menge_u))
        return (self._t, rate, self._menge_u)

    def laufe(self, schritte: int) -> list:
        """Begrenzte, gebatchte Motor-Fahrt (Speicher-Druck: nie unbegrenzt)."""
        if schritte < 0 or schritte > 4096:
            raise ValueError("Batch-Größe muss 0..4096 sein (gebundener Speicher).")
        ergebnis = []
        for _ in range(schritte):
            ergebnis.append(self.schritt())
        return ergebnis

    def supply_faellt_nie(self) -> bool:
        """Invarianten-Check: kein Burning — Menge fällt nie."""
        for i in range(1, len(self._gesichte)):
            if self._gesichte[i][2] < self._gesichte[i - 1][2]:
                return False
        return True


def zyklus_endmengen() -> dict:
    """Endmengen der 3 Zyklen laut Spec — als Referenzdaten geprüft."""
    return {k: v[0] for k, v in CYCLE_DATA.items()}


def zyklus_raten() -> dict:
    """Raten der 3 Zyklen: 81, 59.049, 43.046.721 — motorisch erzeugt."""
    return {k: zyklus_rate(k) for k in (1, 2, 3)}
