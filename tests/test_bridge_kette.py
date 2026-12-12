"""Tests: Bridge-Kette — der erste ECHTE Bridge-Vorgang, verkettet und nachweisbar.

Satzgetreu (ReadyPlayerOneTON-SAI.md, REGEL 1–5):
  REGEL 1: Lock statt Burning  ·  REGEL 2: Rückweg nur bei bestätigtem Gegenwert
  REGEL 3: Abbildung ≡ Locks 1:1  ·  SHA-256-verkettet ab Genesis (0*64).
"""

import os
import shutil
import tempfile
import unittest
from fractions import Fraction

from sai.core.bridge_kette import BridgeKette, GENESIS_HASH, MAX_VORGAENGE
from sai.core.konstanten import U


class BridgeKetteTest(unittest.TestCase):
    def setUp(self) -> None:
        self.wurzel = tempfile.mkdtemp(prefix="bridge_kette_")
        self.addCleanup(shutil.rmtree, self.wurzel, ignore_errors=True)

    def _kette(self) -> BridgeKette:
        return BridgeKette(self.wurzel)

    def test_genesis(self):
        k = self._kette()
        bloecke = k.lade()
        self.assertEqual(len(bloecke), 1)
        self.assertEqual(bloecke[0]["nummer"], 0)
        self.assertEqual(bloecke[0]["richtung"], "genesis")
        self.assertEqual(bloecke[0]["vorher_hash"], GENESIS_HASH)
        self.assertEqual(k.pruefe(), [])

    def test_erster_echter_vorgang_out(self):
        k = self._kette()
        ergebnis = k.erster_echter_vorgang()
        self.assertTrue(ergebnis["ausgefuehrt"])
        block = ergebnis["block"]
        self.assertEqual(block["nummer"], 1)
        self.assertEqual(block["richtung"], "out")
        self.assertEqual(block["coin"], "SAI 0")
        self.assertEqual(Fraction(block["menge"]), U)
        self.assertEqual(block["vorher_hash"], k.bloecke[0]["hash"])
        self.assertEqual(k.pruefe(), [])

    def test_erster_vorgang_idempotent(self):
        k = self._kette()
        erster = k.erster_echter_vorgang()
        zweiter = k.erster_echter_vorgang()
        self.assertFalse(zweiter["ausgefuehrt"])
        self.assertEqual(zweiter["grund"], "erster Vorgang existiert bereits")
        self.assertEqual(k.lade(), [k.bloecke[0], erster["block"]])
        self.assertEqual(k.pruefe(), [])

    def test_regel_2_in_nur_nach_out(self):
        k = self._kette()
        k.lade()
        k.vorgang_out(3, Fraction(5))
        with self.assertRaises(ValueError):
            k.vorgang_in(3, Fraction(10))
        k.vorgang_in(3, Fraction(5))
        self.assertEqual(k.pruefe(), [])
        self.assertTrue(k.status()["treu"])
        self.assertEqual(Fraction(k.bloecke[-1]["locked"]), Fraction(0))

    def test_verkettung_ueber_mehrere_vorgaenge(self):
        k = self._kette()
        k.lade()
        k.vorgang_out(0, U)
        k.vorgang_out(1, Fraction(2) * U)
        k.vorgang_in(0, U)
        k.vorgang_out(8, Fraction(9) * U)
        bloecke = k.bloecke
        self.assertEqual([b["nummer"] for b in bloecke], list(range(5)))
        for nr in range(1, len(bloecke)):
            self.assertEqual(bloecke[nr]["vorher_hash"], bloecke[nr - 1]["hash"])
        self.assertEqual(k.pruefe(), [])
        status = k.status()
        self.assertEqual(status["vorgaenge"], 4)
        self.assertTrue(status["treu"])
        self.assertEqual(Fraction(status["locked"]), Fraction(11) * U)

    def test_hash_nachweisbar_ausserhalb_von_github(self):
        k = self._kette()
        k.erster_echter_vorgang()
        pfad = os.path.join(self.wurzel, "bridge", "REGISTER.json")
        self.assertTrue(os.path.exists(pfad))
        k2 = BridgeKette(self.wurzel)
        self.assertEqual(k2.pruefe(), [])
        self.assertEqual(k2.status()["spitze"], k.bloecke[-1]["hash"])

    def test_regel_3_verletzt_wird_gemeldet(self):
        k = self._kette()
        k.lade()
        k.vorgang_out(2, U)
        k.bridge._abbildung[2] = Fraction(7)
        befunde = k.pruefe()
        self.assertTrue(any("REGEL 3" in f for f in befunde))

    def test_kette_ist_gebunden(self):
        k = self._kette()
        k.lade()
        while len(k.bloecke) < MAX_VORGAENGE:
            k._haenge_an("out", 0, Fraction(1, 44))
        with self.assertRaises(ValueError):
            k._haenge_an("out", 0, Fraction(1, 44))


if __name__ == "__main__":
    unittest.main()
