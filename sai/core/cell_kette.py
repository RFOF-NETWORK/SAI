"""Cell-Kette — Haltung · Anwendung · Vermietung · Remieten · Revermiete,
1:1 nach ReadyPlayerOneTON-SAI.md, Part 3 (TEIL A–I) und Part 4 (SAI 0 ROOT version).

TEIL H (Hierarchie / Kette):
  Max. 4 Stufen (0–4) · jede Stufe nimmt Marge · Eigentum bleibt bei Stufe 1 (Halter)
  · Nutzungsrecht wandert nach unten.
  STUFE 0: SAI 0 (Root) — Cell erschaffen (PoW/PoS), Token gemintet, gehört Miner/Staker
  STUFE 1: HALTER (Eigentümer) — nutzen oder vermieten, zahlt Storage-Fee
  STUFE 2: MIETER — mietet, nutzt oder remietet
  STUFE 3: SUB-MIETER — mietet, nutzt oder revermietet
  STUFE 4: SUB-SUB-MIETER — nur Nutzung, Ende der Kette

TEIL C (Haltung): Zustände FREI → LOCKED → VERMIETET, EINGEFROREN bei fehlender
Storage-Fee. TEIL D (Anwendung): PoW-Mining · PoS-Staking · Speicher-Erschaffung;
Cell wird belegt, bleibt Eigentum. TEIL E (Vermietung): Modi 100% | 100% | 50/50,
LOCK bleibt permanent, kein Burning, nach Mietvertrag zurück zum Halter.

Exakte Brüche (Fraction), kein Float.
"""

from fractions import Fraction

from sai.core.lock_manager import VERMIETUNG_MODI

MAX_STUFE = 4
"""TEIL H1: Stufen 0–4, Stufe 4 = Ende der Kette (nur Nutzung)."""

ROLLEN = ("SAI 0 (Root)", "HALTER", "MIETER", "SUB-MIETER", "SUB-SUB-MIETER")

ZUSTAND_FREI = "FREI"
ZUSTAND_LOCKED = "LOCKED"
ZUSTAND_VERMIETET = "VERMIETET"
ZUSTAND_EINGEFROREN = "EINGEFROREN"
"""TEIL C2: Cell-Zustände."""

UEBERGAENGE = {
    (ZUSTAND_FREI, ZUSTAND_LOCKED): "LOCK vereint zu 25%",
    (ZUSTAND_LOCKED, ZUSTAND_FREI): "LOCK aufgelöst",
    (ZUSTAND_LOCKED, ZUSTAND_VERMIETET): "vermietet",
    (ZUSTAND_VERMIETET, ZUSTAND_LOCKED): "Mietvertrag endet",
    (ZUSTAND_FREI, ZUSTAND_EINGEFROREN): "Storage-Fee fehlt",
    (ZUSTAND_LOCKED, ZUSTAND_EINGEFROREN): "Storage-Fee fehlt",
    (ZUSTAND_EINGEFROREN, ZUSTAND_FREI): "Storage-Fee nachgezahlt",
}
"""TEIL C2: erlaubte Übergänge."""

ANWENDUNGS_WEGE = ("PoW-Mining auf eigenen Cells", "PoS-Staking auf eigenen Cells", "Speicher-Erschaffung")
"""TEIL D1: drei Anwendungs-Wege."""


class Zelle:
    """Eine Cell mit Haltungs-Zustand (TEIL C2) — Übergänge nur entlang der erlaubten Kanten."""

    def __init__(self, eigentuemer: str = "Halter") -> None:
        self.eigentuemer = eigentuemer
        self.zustand = ZUSTAND_FREI
        self.belegt = False

    def uebergang(self, ziel: str) -> str:
        if (self.zustand, ziel) not in UEBERGAENGE:
            raise ValueError(f"Übergang {self.zustand} → {ziel} ist nicht erlaubt")
        self.zustand = ziel
        return self.zustand

    def einfrieren(self) -> str:
        return self.uebergang(ZUSTAND_EINGEFROREN)

    def anwendung(self, weg: str) -> bool:
        """TEIL D: Cell wird für die Dauer der Anwendung belegt, bleibt Eigentum."""
        if weg not in ANWENDUNGS_WEGE:
            raise ValueError("unbekannter Anwendungs-Weg")
        if self.zustand == ZUSTAND_EINGEFROREN:
            raise ValueError("eingefrorene Cell ist nicht nutzbar")
        self.belegt = True
        return self.belegt

    def anwendung_ende(self) -> bool:
        self.belegt = False
        return self.belegt


class CellKette:
    """Die Miet-Kette einer Cell von Stufe 1 (Halter) bis max. Stufe 4.

    Buchführung nach TEIL H3 / TEIL F2 / TEIL G2:
      Halter:   netto = rate[0]·tage[0] − storage_fee·tage[0]
      Stufe i:  netto = (rate[i] − rate[i−1]) · tage[i]
      Stufe 4:  netto = −rate[3]·tage[3] (bezahlt, dafür Nutzung)
    """

    def __init__(self, halter: str = "Halter", storage_fee_pro_tag: Fraction = Fraction(0)) -> None:
        self.halter = halter
        self.storage_fee_pro_tag = storage_fee_pro_tag
        self._mieten: list[tuple[str, Fraction, Fraction]] = []
        self.zelle = Zelle(halter)

    @property
    def stufe(self) -> int:
        return 1 + len(self._mieten)

    @property
    def eigentuemer(self) -> str:
        return self.halter

    def vermieten(self, mieter: str, miete_pro_tag: Fraction, tage: Fraction) -> int:
        """Stufe 2 (MIETER). Die Zelle wechselt FREI/LOCKED → VERMIETET."""
        if self._mieten:
            raise ValueError("Vermieten ist nur ab Stufe 1 möglich — weiter unten: remieten")
        return self._weitvermieten(mieter, miete_pro_tag, tage)

    def remieten(self, sub_mieter: str, miete_pro_tag: Fraction, tage: Fraction) -> int:
        """TEIL F (Remieten): Stufe 2 → 3."""
        if self.stufe != 2:
            raise ValueError("Remieten nur vom MIETER (Stufe 2)")
        return self._weitvermieten(sub_mieter, miete_pro_tag, tage)

    def revermiete(self, sub_sub_mieter: str, miete_pro_tag: Fraction, tage: Fraction) -> int:
        """TEIL G (Revermiete): Stufe 3 → 4. Stufe 4 ist das Ende der Kette."""
        if self.stufe != 3:
            raise ValueError("Revermiete nur vom SUB-MIETER (Stufe 3)")
        return self._weitvermieten(sub_sub_mieter, miete_pro_tag, tage)

    def _weitvermieten(self, wer: str, miete_pro_tag: Fraction, tage: Fraction) -> int:
        if self.stufe >= MAX_STUFE:
            raise ValueError("Ende der Kette: max. 4 Stufen (0–4)")
        if miete_pro_tag <= 0 or tage <= 0:
            raise ValueError("Miete und Laufzeit müssen positiv sein")
        self._mieten.append((wer, miete_pro_tag, tage))
        if self.zelle.zustand in (ZUSTAND_FREI, ZUSTAND_LOCKED):
            self.zelle.uebergang(ZUSTAND_LOCKED)
            self.zelle.uebergang(ZUSTAND_VERMIETET)
        return self.stufe

    def mietende(self) -> None:
        """TEIL E2: nach Mietvertrag — Cell zurück zum Eigentümer (Stufe 1), Kette leer."""
        if self.zelle.zustand == ZUSTAND_VERMIETET:
            self.zelle.uebergang(ZUSTAND_LOCKED)
            self.zelle.uebergang(ZUSTAND_FREI)
        self._mieten.clear()

    def wer_bekommt_was(self) -> list[dict[str, object]]:
        """TEIL H3: Abrechnung pro Stufe (Eigentum, Einnahme, Ausgabe, Netto, Nutzung).

        Miete i = (wer, rate, tage): der Mieter auf Stufe i+2 zahlt rate·tage nach oben.
        Einnahme eines Mieters = Miete der Stufe darunter (Weitervermietung);
        Ausgabe an die Stufe darüber = eigene rate × Tage der Weitervermietung;
        Stufe 4 (Ende der Kette): nur Nutzung, Netto = −rate·tage."""
        if not self._mieten:
            raise ValueError("keine aktive Vermietung")
        zeilen: list[dict[str, object]] = []
        erst_rate, erst_tage = self._mieten[0][1], self._mieten[0][2]
        storage = self.storage_fee_pro_tag * erst_tage
        zeilen.append({
            "stufe": 1,
            "rolle": ROLLEN[1],
            "wer": self.halter,
            "eigentum": True,
            "einnahme": erst_rate * erst_tage,
            "ausgabe": storage,
            "netto": erst_rate * erst_tage - storage,
            "nutzung": False,
        })
        for i, (wer, rate, tage) in enumerate(self._mieten):
            stufe = i + 2
            letzte = i == len(self._mieten) - 1
            if letzte:
                einnahme = Fraction(0)
                ausgabe = rate * tage
            else:
                _, rate_unten, tage_unten = self._mieten[i + 1]
                einnahme = rate_unten * tage_unten
                ausgabe = rate * tage_unten
            zeilen.append({
                "stufe": stufe,
                "rolle": ROLLEN[stufe],
                "wer": wer,
                "eigentum": False,
                "einnahme": einnahme,
                "ausgabe": ausgabe,
                "netto": einnahme - ausgabe,
                "nutzung": True,
            })
        return zeilen

    def vermietungs_modus(self, zyklus: int) -> str:
        """TEIL E2: Modi 100% | 100% | 50/50 (Spec-Reihenfolge, wie LockManager)."""
        return VERMIETUNG_MODI[(zyklus - 1) % len(VERMIETUNG_MODI)]
