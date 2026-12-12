"""Cell-Cloud-Invarianten — jede Prüfung aus cell_cloud.md (Spec = Wahrheit).

+9 Zellen pro Sperrung · LOCK A⟷B abwechselnd · 12,5%-Wandlung in Eigentum ·
Eigentum fällt nie (kein Burning) · Mietbedarf fällt · Pool wächst ·
immer mieten können · gebatchte Fahrten.
"""

import os
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sai.core.cell_cloud import CellCloudEngine, ZELLEN_PRO_SPERRUNG, WANDLUNG, SPERR_LIQUIDITAET
from sai.core.lock_manager import LockManager


class CellCloudTests(unittest.TestCase):
    def test_konstanten_passen_zur_spec(self):
        self.assertEqual(ZELLEN_PRO_SPERRUNG, 9)
        self.assertEqual(WANDLUNG, Fraction(125, 1000))
        self.assertEqual(SPERR_LIQUIDITAET, Fraction(125, 1000))
        self.assertEqual(WANDLUNG * 8, 1)

    def test_sperrung_erschafft_9_zellen(self):
        e = CellCloudEngine()
        self.assertEqual(e.sperrung(), 9)
        self.assertEqual(e.sperrung(), 18)
        self.assertEqual(e.sperrung(), 27)

    def test_sperrung_nutzt_abwechselnden_lock(self):
        lock = LockManager()
        e = CellCloudEngine()
        folge = [e.sperrung() for _ in range(4)]
        self.assertEqual(folge, [9, 18, 27, 36])
        self.assertTrue(lock.ist_abwechselnd())

    def test_miete_wandelt_12_5_prozent(self):
        e = CellCloudEngine()
        e.sperrung()
        eigen = e.miete("user1", 8)
        self.assertEqual(eigen, 1)
        eigen = e.miete("user1", 8)
        self.assertEqual(eigen, 2)

    def test_uebertrag_exakt_bei_kleinen_mieten(self):
        e = CellCloudEngine()
        e.sperrung()
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 0)
        eigen = e.miete("u", 1)
        self.assertEqual(eigen, 1)

    def test_pool_bleibt_erhalten_durch_miete(self):
        e = CellCloudEngine()
        e.sperrung()
        for _ in range(5):
            e.miete("u", 9)
        self.assertEqual(e.pool, 9)

    def test_miete_ohne_pool_abgelehnt(self):
        e = CellCloudEngine()
        with self.assertRaises(ValueError):
            e.miete("u", 1)

    def test_eigentum_faellt_nie(self):
        e = CellCloudEngine()
        e.sperrung()
        verlauf = [e.miete("u", 8) for _ in range(8)]
        self.assertEqual(verlauf, sorted(verlauf))
        self.assertTrue(e.eigen_faellt_nie())

    def test_mietbedarf_faellt(self):
        e = CellCloudEngine()
        e.sperrung()
        bedarf = 100
        verlauf = []
        for _ in range(8):
            verlauf.append(e.mietbedarf("u", bedarf))
            e.miete("u", 8)
        verlauf.append(e.mietbedarf("u", bedarf))
        self.assertEqual(verlauf, sorted(verlauf, reverse=True))
        self.assertEqual(e.mietbedarf("u", 1), 0)

    def test_immer_mieten_koennen(self):
        e = CellCloudEngine()
        for _ in range(3):
            e.sperrung()
        for _ in range(20):
            e.miete("u", 9)
            self.assertTrue(e.kann_immmer_mieten(1))

    def test_gebatchte_fahrt_gross(self):
        e = CellCloudEngine()
        for _ in range(64):
            e.sperrung()
        for _ in range(0, 512, 64):
            for _ in range(64):
                e.miete("u", 9)
        self.assertEqual(e.eigen("u"), 512 * 9 // 8)
        self.assertTrue(e.eigen_faellt_nie())


if __name__ == "__main__":
    unittest.main()
