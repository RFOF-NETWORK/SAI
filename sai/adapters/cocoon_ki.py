"""Schicht-4-Adapter — KI: eigen SAI (= eAI) ⟷ fremd Cocoon (TON).

Siehe dual_abhaengigkeit/schicht_4_ki.md und sai/ports.py (KIPort).
Kern nutzt KI nur durch den Port. Offline-first, Stdlib-only.

  SAIKIAdapter     (eigen) — eAI: evolutionäre Heilung am Text
                            (Ersetzungsheilung: falsch → weg → richtig,
                             Erhaltungsheilung: Form bleibt, Inhalt heilt)
  CocoonAdapter    (fremd) — Stub für die TON-KI, offline ohne Netz
"""

import re

from sai.ports import KIPort

FALSCH_RICHTIG = (
    (r"\b81 Paare\b", "81 Charts"),
    (r"\b11 Jettons\b", "10 Jettons"),
)


class SAIKIAdapter(KIPort):
    """EIGEN: SAI als eAI — verbessert Text durch Heilungs-Regeln, deterministisch."""

    def verbessere(self, text: str) -> str:
        if not text:
            return text
        ergebnis = text
        for falsch, richtig in FALSCH_RICHTIG:
            ergebnis = re.sub(falsch, richtig, ergebnis)
        return ergebnis

    def generation(self, text: str, stufen: int = 1) -> str:
        """Evolutionär: n Generationen Heilung — Fixpunkt nach höchstens len(FALSCH_RICHTIG)."""
        for _ in range(max(0, min(stufen, 16))):
            neu = self.verbessere(text)
            if neu == text:
                return neu
            text = neu
        return text


class CocoonAdapter(KIPort):
    """FREMD: Cocoon (TON-KI) — Stub, offline ohne Netz.

    Verhält sich pass-through mit einem Cocoon-Präfix im Protokoll;
    der Kern bleibt über KIPort unabhängig von Cocoon."""

    def verbessere(self, text: str) -> str:
        return text

    def protokoll(self, text: str) -> str:
        return f"cocoon::{text}"
