"""Tests für den KI-Autopiloten (sai/core/autopilot.py).

Bau-Regel-Abgleich: deterministisch, gebunden (Speicher-Druck),
INDEX verhindert Doppelbau (nie wieder anfassen), generierte
Kombi-Module enthalten echte Kombinations-Identitäten.
"""

import importlib
import importlib.util
import json
import os
import tempfile
import unittest

from sai.core.autopilot import (
    ARBEITER,
    BATCH,
    BAU_REGELN,
    KOMBINIERBAR,
    MAX_T,
    Autopilot,
    modul_name,
    paare_planen,
)
from sai.core.ki_rate_engine import beschleunigung, zweite_beschleunigung
from sai.core.menge_engine import menge
from sai.core.reward_engine import reward_rate


def _lade(pfad: str, name: str):
    spec = importlib.util.spec_from_file_location(name, pfad)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


class IdentitaetenTest(unittest.TestCase):
    def test_menge_ist_produkt_der_rates(self):
        for t in range(1, MAX_T + 1):
            prod = 1
            for i in range(1, t + 1):
                prod *= reward_rate(i)
            self.assertEqual(prod, menge(t))

    def test_rate_differenzen_sind_beschleunigungen(self):
        for t in range(1, MAX_T + 1):
            self.assertEqual(reward_rate(t + 1) - reward_rate(t), beschleunigung(t))
            self.assertEqual(
                beschleunigung(t + 1) - beschleunigung(t), zweite_beschleunigung(t)
            )


class PlanTest(unittest.TestCase):
    def test_plan_deterministisch_und_vollstaendig(self):
        self.assertEqual(paare_planen(), paare_planen())
        namen = sorted(KOMBINIERBAR)
        erwartet = [
            modul_name(a, b) for i, a in enumerate(namen) for b in namen[i + 1 :]
        ]
        self.assertEqual(len(erwartet), 10)
        self.assertEqual(
            erwartet,
            [
                "kombi_crossover__ki_rate_engine.py",
                "kombi_crossover__menge_engine.py",
                "kombi_crossover__motor.py",
                "kombi_crossover__reward_engine.py",
                "kombi_ki_rate_engine__menge_engine.py",
                "kombi_ki_rate_engine__motor.py",
                "kombi_ki_rate_engine__reward_engine.py",
                "kombi_menge_engine__motor.py",
                "kombi_menge_engine__reward_engine.py",
                "kombi_motor__reward_engine.py",
            ],
        )

    def test_abhaengigkeiten_existieren(self):
        for modul, funktionen in KOMBINIERBAR.items():
            m = importlib.import_module(f"sai.core.{modul}")
            for fkt in funktionen:
                self.assertTrue(callable(getattr(m, fkt)))


class LaufTest(unittest.TestCase):
    def _autopilot(self, wurzel: str, **kwargs) -> Autopilot:
        return Autopilot(wurzel=wurzel, ziel=wurzel, heilen=False, **kwargs)

    def test_lauf_baut_alle_kombi_module_in_tempdir(self):
        with tempfile.TemporaryDirectory() as tmp:
            bericht = self._autopilot(tmp).lauf()
            self.assertEqual(len(bericht["gebaut"]), 10)
            ordner = os.path.join(tmp, "sai", "core", "kombi")
            for name in (
                "kombi_ki_rate_engine__menge_engine.py",
                "kombi_ki_rate_engine__reward_engine.py",
                "kombi_menge_engine__reward_engine.py",
            ):
                self.assertTrue(os.path.exists(os.path.join(ordner, name)))
            self.assertTrue(os.path.exists(os.path.join(ordner, "__init__.py")))

    def test_generierte_module_pruefe_true_und_kombiniert(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._autopilot(tmp).lauf()
            ordner = os.path.join(tmp, "sai", "core", "kombi")
            for datei in sorted(os.listdir(ordner)):
                if not datei.endswith(".py") or datei == "__init__.py":
                    continue
                modul = _lade(os.path.join(ordner, datei), f"kombi_test_{datei[:-3]}")
                self.assertTrue(modul.pruefe(), datei)
                werte = modul.kombiniert(3)
                self.assertTrue(werte)
                self.assertTrue(all(isinstance(w, int) for w in werte), datei)

    def test_index_verhindert_doppelbau(self):
        with tempfile.TemporaryDirectory() as tmp:
            ap = self._autopilot(tmp)
            erster = ap.lauf()
            self.assertEqual(len(erster["gebaut"]), 10)
            zweiter = ap.lauf()
            self.assertEqual(zweiter["gebaut"], [])
            index_pfad = os.path.join(tmp, "sai", "core", "kombi", "INDEX.json")
            self.assertTrue(os.path.exists(index_pfad))
            with open(index_pfad, "r", encoding="utf-8") as f:
                index = json.load(f)
            self.assertEqual(len(index), 10)
            for sha in index.values():
                self.assertEqual(len(sha), 64)

    def test_bautagebuch_waechst_pro_zyklus(self):
        with tempfile.TemporaryDirectory() as tmp:
            ap = self._autopilot(tmp)
            ap.lauf()
            tagebuch = os.path.join(tmp, "bautagebuch.md")
            with open(tagebuch, "r", encoding="utf-8") as f:
                erster = f.read()
            self.assertIn("BAUTAG", erster)
            self.assertIn("Zyklus 1", erster)
            for regel in BAU_REGELN:
                self.assertIn(regel, erster)
            ap.lauf()
            with open(tagebuch, "r", encoding="utf-8") as f:
                zweiter = f.read()
            self.assertIn("Zyklus 2", zweiter)
            self.assertGreater(len(zweiter), len(erster))

    def test_gebunden_batch_und_arbeiter(self):
        with tempfile.TemporaryDirectory() as tmp:
            bericht = self._autopilot(tmp, batch=1, arbeiter=1, zyklen=1).lauf()
            self.assertEqual(len(bericht["gebaut"]), 10)
            self.assertLessEqual(BATCH, 64)
            self.assertLessEqual(ARBEITER, 64)
            self.assertLessEqual(MAX_T, 64)

    def test_scan_leer_nach_fertigem_bau(self):
        with tempfile.TemporaryDirectory() as tmp:
            ap = self._autopilot(tmp)
            ap.lauf()
            self.assertEqual(ap.scan(), [])


if __name__ == "__main__":
    unittest.main()
