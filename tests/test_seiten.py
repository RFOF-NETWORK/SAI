"""Tests zum Seiten-Status — SAI 0, Blockhoehen, Werte je Coin/Chain/LP in Euro."""

import os
import tempfile
import unittest
from fractions import Fraction

from sai.core.seiten import (
    COIN_DER_CHAIN,
    LP_ANZAHL,
    NICHT_GEPAART,
    REFERENZ_USDT_EUR,
    bericht,
    drucke,
    wert_kette,
)

from sai.core import U


class WertKetteTest(unittest.TestCase):
    def test_genesis_block_0_hat_supply_1u(self):
        wert = wert_kette(0)
        self.assertEqual(wert["block"], 0)
        self.assertEqual(wert["supply_u"], U)

    def test_supply_exakt_plus_1_pro_block(self):
        wert = wert_kette(23)
        self.assertEqual(wert["block"], 23)
        self.assertEqual(wert["supply_u"], 24 * U)

    def test_usdt_ist_lock_25_prozent(self):
        wert = wert_kette(3)
        self.assertEqual(wert["usdt"], 4 * U * Fraction(25, 100))

    def test_eur_skaliert_mit_referenzkurs(self):
        wert = wert_kette(3)
        self.assertEqual(wert["eur"], wert["usdt"] * Fraction(92, 100))
        self.assertEqual(wert["eur"], wert["usdt"] * REFERENZ_USDT_EUR)


class BerichtTest(unittest.TestCase):
    def setUp(self):
        self.basis = tempfile.mkdtemp()

    def test_fallback_ohne_historie_genesis(self):
        b = bericht(self.basis)
        self.assertFalse(b["sai0_laeuft"])
        self.assertEqual(len(b["ketten"]), 9)
        self.assertTrue(all(k["block"] == 0 for k in b["ketten"]))
        self.assertEqual(b["side_chains"], ["ton", "github"])
        self.assertIn("GENESIS", drucke(b))

    def test_echte_historie_laesst_sai0_laufen(self):
        self.assertEqual(bericht(".").get("sai0_laeuft"), True)

    def test_ketten_c1_bis_c9_mit_coins_sai_0_bis_8(self):
        b = bericht(self.basis)
        self.assertEqual([k["chain"] for k in b["ketten"]], [f"C{k}" for k in range(1, 10)])
        self.assertEqual([k["coin"] for k in b["ketten"]], [f"SAI {i}" for i in range(0, 9)])
        self.assertEqual(COIN_DER_CHAIN[1], "SAI 0")
        self.assertEqual(COIN_DER_CHAIN[9], "SAI 8")

    def test_lps_18_und_nicht_gepaart(self):
        b = bericht(self.basis)
        self.assertEqual(b["lps"], LP_ANZAHL)
        self.assertEqual(b["lps"], 18)
        self.assertEqual(len(b["lp_liste"]), 18)
        self.assertIn("LP(SAI 0/USDT)", b["lp_liste"])
        self.assertIn("LP(SAI 8/GRAM)", b["lp_liste"])
        self.assertEqual(b["nicht_gepaart"], ["SAI 9", "SAI 10"])

    def test_sai10_dual_verschränkt_ton_und_github(self):
        b = bericht(self.basis)
        self.assertIn("TON", b["sai10"]["ton"])
        self.assertIn("GitHub", b["sai10"]["github"])
        self.assertIn("kein Markt-Feed", b["referenz"]["hinweis"])

    def test_eur_kurs_konfigurierbar(self):
        b = bericht(self.basis, usdt_eur=Fraction(1))
        kette = b["ketten"][0]
        self.assertEqual(kette["eur"], kette["usdt"])

    def test_drucke_enthält_wesentliche_zeilen(self):
        b = bericht(".")
        text = drucke(b)
        self.assertIn("LÄUFT", text)
        self.assertIn("SAI 0", text)
        self.assertIn("LP(SAI 0/USDT)", text)
        self.assertIn("Referenz", text)
        self.assertIn("SAI 10", text)
        self.assertIn("GESAMT", text)


if __name__ == "__main__":
    unittest.main()
