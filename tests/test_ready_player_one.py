"""Tests zu ReadyPlayerOneTON-SAI.md — Side Chain (SAI 10), Jettons (TEP-74), Cell-Kette."""

import unittest
from fractions import Fraction

from sai.core.side_chain import (
    BLEIBT_AUF_SAI_0,
    GEHT_UEBER_SAI_10,
    LP_NEU_ANZAHL,
    NUR_EINE_SIDE_CHAIN,
    Bridge,
)
from sai.core.jettons import (
    CUSTOM_SPLIT,
    DECIMALS,
    SAI_10_IST_KEIN_JETTON,
    JettonMaster,
    jettons_bauen,
    lp_jettons,
)
from sai.core.cell_kette import (
    ANWENDUNGS_WEGE,
    MAX_STUFE,
    ROLLEN,
    ZUSTAND_EINGEFROREN,
    ZUSTAND_FREI,
    ZUSTAND_LOCKED,
    ZUSTAND_VERMIETET,
    CellKette,
    Zelle,
)


class SideChainTest(unittest.TestCase):
    """Part 1 — Side Chain Logik (Bridge-Regeln 1–5)."""

    def test_nur_eine_side_chain(self):
        self.assertEqual(NUR_EINE_SIDE_CHAIN, 1)

    def test_regel_1_lock_nicht_burn(self):
        b = Bridge()
        menge = Fraction(100)
        b.bridge_out(1, menge)
        self.assertEqual(b.locks(1), menge)
        self.assertEqual(b.abbildung(1), menge)
        self.assertTrue(b.ist_abbildung_treu())

    def test_regel_2_unlock_nur_nach_bestaetigung(self):
        b = Bridge()
        menge = Fraction(50)
        b.bridge_out(2, menge)
        b.bridge_in(2, menge)
        self.assertEqual(b.locks(2), Fraction(0))
        self.assertEqual(b.abbildung(2), Fraction(0))
        with self.assertRaises(ValueError):
            b.bridge_in(2, Fraction(1))

    def test_regel_3_abbildung_1_zu_1(self):
        b = Bridge()
        b.bridge_out(0, Fraction(7))
        b.bridge_out(9, Fraction(3))
        self.assertEqual(b.abbildung_gesamt(), b.locked_gesamt())
        b.bridge_in(0, Fraction(7))
        self.assertTrue(b.ist_abbildung_treu())

    def test_bridge_kann_sich_nicht_selbst_abbilden(self):
        b = Bridge()
        with self.assertRaises(ValueError):
            b.bridge_out(10, Fraction(1))

    def test_regel_5_18_neue_paare(self):
        b = Bridge()
        paare = b.paare_neu()
        self.assertEqual(len(paare), 18)
        self.assertEqual({k for k, _ in paare}, {f"SAI {k}" for k in range(0, 9)})
        self.assertEqual(set(b.nicht_gepaart()), {9, 10})

    def test_lp_neu_18(self):
        self.assertEqual(LP_NEU_ANZAHL, 18)

    def test_teil_g_aufteilung(self):
        self.assertIn("KI-Rate r(t) = 9^t", BLEIBT_AUF_SAI_0)
        self.assertIn("18 neue LP-Token", GEHT_UEBER_SAI_10)
        self.assertEqual(len(BLEIBT_AUF_SAI_0), 9)
        self.assertEqual(len(GEHT_UEBER_SAI_10), 5)

    def test_status(self):
        b = Bridge()
        b.bridge_out(3, Fraction(5))
        s = b.status()
        self.assertEqual(s["side_chains"], 1)
        self.assertTrue(s["abbildung_treu"])
        self.assertEqual(s["paare_neu"], 18)


class JettonsTest(unittest.TestCase):
    """Part 2 — Jettons (TEP-74)."""

    def test_10_jettons_sai_0_bis_9(self):
        jettons = jettons_bauen()
        self.assertEqual(len(jettons), 10)
        self.assertEqual([j.symbol for j in jettons], [f"SAI{k}" for k in range(10)])

    def test_sai_10_kein_jetton(self):
        self.assertTrue(SAI_10_IST_KEIN_JETTON)

    def test_decimals_9(self):
        jettons = jettons_bauen()
        self.assertTrue(all(j.decimals == DECIMALS for j in jettons))

    def test_mint_nur_durch_bridge_1_zu_1(self):
        master = jettons_bauen()[1]
        master.mint("user", Fraction(42))
        self.assertEqual(master.total_supply, Fraction(42))
        self.assertEqual(master.wallet("user").balance, Fraction(42))
        fremd = JettonMaster("Fremd", "FREM", admin="wer anders")
        with self.assertRaises(ValueError):
            fremd.mint("user", Fraction(1))
        with self.assertRaises(ValueError):
            master.mint("user", Fraction(0))

    def test_transfer_standard(self):
        master = jettons_bauen()[0]
        master.mint("a", Fraction(10))
        master.wallet("a").transfer("b", Fraction(4))
        self.assertEqual(master.wallet("a").balance, Fraction(6))
        self.assertEqual(master.wallet("b").balance, Fraction(4))
        with self.assertRaises(ValueError):
            master.wallet("a").transfer("b", Fraction(99))

    def test_transfer_custom_8x12_5(self):
        master = jettons_bauen()[2]
        master.mint("a", Fraction(100))
        teile = master.wallet("a").transfer_custom("b", Fraction(100))
        self.assertEqual(sum(teile.values()), Fraction(100))
        self.assertEqual(teile["LOCK-Wallet"], Fraction(25))
        self.assertEqual(teile["PRICE-Pool"], Fraction(25))
        self.assertEqual(teile["PoW-Pool"], Fraction(25, 2))
        self.assertEqual(teile["PoS-Pool"], Fraction(25, 2))
        self.assertEqual(teile["Empfänger"], Fraction(25))
        self.assertEqual(master.wallet("LOCK-Wallet").balance, Fraction(25))
        self.assertEqual(master.wallet("b").balance, Fraction(25))

    def test_burn_nur_user_gegen_unlock(self):
        master = jettons_bauen()[5]
        master.mint("user", Fraction(20))
        master.wallet("user").burn(Fraction(20))
        self.assertEqual(master.total_supply, Fraction(0))
        with self.assertRaises(ValueError):
            master.wallet("user").burn(Fraction(1))

    def test_18_lp_jettons_nur_sai_0_bis_8(self):
        lps = lp_jettons()
        flat = [x for paar in lps for x in paar]
        self.assertEqual(len(lps), 9)
        self.assertEqual(len(flat), 18)
        self.assertEqual(len([f for f in flat if "SAI 9" in f]), 0)
        self.assertEqual(flat[0], "LP(SAI 0/USDT)")


class CellKetteTest(unittest.TestCase):
    """Part 3/4 — Cell-Token, Haltung, Anwendung, Vermietung, Remieten, Revermiete."""

    def test_max_4_stufen(self):
        k = CellKette("DU", storage_fee_pro_tag=Fraction(10))
        self.assertEqual(k.stufe, 1)
        self.assertEqual(k.vermieten("Mieter", Fraction(100), Fraction(30)), 2)
        self.assertEqual(k.remieten("Sub", Fraction(150), Fraction(20)), 3)
        self.assertEqual(k.revermiete("SubSub", Fraction(200), Fraction(10)), 4)
        with self.assertRaises(ValueError):
            k.remieten("Noch einer", Fraction(300), Fraction(5))
        self.assertEqual(k.stufe, MAX_STUFE)

    def test_eigentum_bleibt_stufe_1(self):
        k = CellKette("DU")
        k.vermieten("Mieter", Fraction(100), Fraction(30))
        k.remieten("Sub", Fraction(150), Fraction(20))
        self.assertEqual(k.eigentuemer, "DU")
        zeilen = k.wer_bekommt_was()
        self.assertTrue(zeilen[0]["eigentum"])
        self.assertFalse(any(z["eigentum"] for z in zeilen[1:]))

    def test_teil_h3_wer_bekommt_was(self):
        k = CellKette("DU", storage_fee_pro_tag=Fraction(10))
        k.vermieten("Mieter", Fraction(100), Fraction(30))
        k.remieten("Sub", Fraction(150), Fraction(20))
        k.revermiete("SubSub", Fraction(200), Fraction(10))
        z = k.wer_bekommt_was()
        self.assertEqual(z[0]["netto"], Fraction(2700))
        self.assertEqual(z[1]["netto"], Fraction(1000))
        self.assertEqual(z[3]["netto"], Fraction(-2000))
        self.assertTrue(z[3]["nutzung"])

    def test_revermiete_marge_500(self):
        k = CellKette("DU", storage_fee_pro_tag=Fraction(10))
        k.vermieten("Mieter", Fraction(100), Fraction(30))
        k.remieten("Sub", Fraction(150), Fraction(20))
        k.revermiete("SubSub", Fraction(200), Fraction(10))
        z = k.wer_bekommt_was()
        self.assertEqual(z[2]["netto"], Fraction(500))

    def test_haltungs_zustaende(self):
        z = Zelle("DU")
        self.assertEqual(z.zustand, ZUSTAND_FREI)
        z.uebergang(ZUSTAND_LOCKED)
        z.uebergang(ZUSTAND_VERMIETET)
        self.assertEqual(z.zustand, ZUSTAND_VERMIETET)
        z.uebergang(ZUSTAND_LOCKED)
        z.uebergang(ZUSTAND_FREI)
        with self.assertRaises(ValueError):
            z.uebergang(ZUSTAND_VERMIETET)
        z.einfrieren()
        self.assertEqual(z.zustand, ZUSTAND_EINGEFROREN)
        with self.assertRaises(ValueError):
            z.anwendung(ANWENDUNGS_WEGE[0])

    def test_anwendung_belegt_eigentum_bleibt(self):
        k = CellKette("DU")
        self.assertTrue(k.zelle.anwendung(ANWENDUNGS_WEGE[1]))
        self.assertTrue(k.zelle.belegt)
        self.assertEqual(k.eigentuemer, "DU")
        self.assertFalse(k.zelle.anwendung_ende())

    def test_vermietete_cell_zurueck_zum_halter(self):
        k = CellKette("DU")
        k.vermieten("Mieter", Fraction(100), Fraction(30))
        self.assertEqual(k.zelle.zustand, ZUSTAND_VERMIETET)
        k.mietende()
        self.assertEqual(k.zelle.zustand, ZUSTAND_FREI)
        self.assertEqual(len(k._mieten), 0)

    def test_vermietung_modi(self):
        k = CellKette("DU")
        self.assertEqual(k.vermietungs_modus(1), "100%")
        self.assertEqual(k.vermietungs_modus(2), "100%")
        self.assertEqual(k.vermietungs_modus(3), "50/50")
        self.assertEqual(k.vermietungs_modus(4), "100%")

    def test_ohne_vermietung_keine_abrechnung(self):
        k = CellKette("DU")
        with self.assertRaises(ValueError):
            k.wer_bekommt_was()
        with self.assertRaises(ValueError):
            k.remieten("Sub", Fraction(100), Fraction(5))

    def test_rolle_namen(self):
        self.assertEqual(ROLLEN[0], "SAI 0 (Root)")
        self.assertEqual(ROLLEN[4], "SUB-SUB-MIETER")


if __name__ == "__main__":
    unittest.main()
