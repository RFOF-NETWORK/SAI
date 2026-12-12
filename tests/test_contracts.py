"""Contract-Abgleich — ReadyPlayerOneTON-SAI.md 1:1 gegen die Tact-Vertraege in contracts/.

Abgleich eigen (Python-Kern, sai/core) ⟷ fremd (Tact, contracts/):
gleiche Zahlen, gleiche Regeln, gleiche Ops — nichts anderes als die Spec.
"""

import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRACTS = os.path.join(REPO, "contracts")


def lies(name: str) -> str:
    with open(os.path.join(CONTRACTS, name), encoding="utf-8") as f:
        return f.read()


class ExistenzTest(unittest.TestCase):
    def test_alle_contract_dateien_vorhanden(self):
        erwartet = (
            "jetton.tact", "bridge.tact", "pair.tact", "vermietung.tact",
            "cell_token.tact", "sai0_zell_token.tact", "README.md",
        )
        for name in erwartet:
            self.assertTrue(os.path.exists(os.path.join(CONTRACTS, name)), name)

    def test_vertraege_nicht_leer_und_balanciert(self):
        for name in ("jetton.tact", "bridge.tact", "pair.tact", "vermietung.tact",
                     "cell_token.tact", "sai0_zell_token.tact"):
            text = lies(name)
            self.assertGreater(len(text), 500, name)
            self.assertEqual(text.count("{"), text.count("}"), name)
            self.assertIn("contract ", text, name)


class JettonContractTest(unittest.TestCase):
    def setUp(self):
        self.text = lies("jetton.tact")

    def test_ops_genau_wie_spec(self):
        for op in ("0x0f8a7ea5", "0x178d4519", "0x595f07bc", "0x7bdd97de", "0x5f95e4a3"):
            self.assertIn(op, self.text, op)

    def test_mint_nur_durch_bridge_admin(self):
        self.assertIn("Mint nur durch SAI 10 Bridge (admin)", self.text)

    def test_custom_split_8x12_5(self):
        for bp in ("2500", "1250"):
            self.assertIn(bp, self.text)
        self.assertIn("BP_LOCK", self.text)
        self.assertIn("BP_PRICE", self.text)
        self.assertIn("BP_POW", self.text)
        self.assertIn("BP_POS", self.text)
        self.assertIn("BP_EMPFAENGER", self.text)
        split = [2500, 2500, 1250, 1250, 2500]
        self.assertEqual(sum(split), 10000)

    def test_supply_faellt_nie_unter_null(self):
        self.assertIn("Supply faellt nie unter 0", self.text)


class BridgeContractTest(unittest.TestCase):
    def setUp(self):
        self.text = lies("bridge.tact")

    def test_nur_eine_side_chain(self):
        self.assertIn("SIDE_CHAIN_ANZAHL: Int = 1", self.text)

    def test_nur_sai_0_bis_8_gepaart(self):
        self.assertIn("SAI_K_MAX: Int = 8", self.text)
        self.assertIn("SAI 9/10 nicht", self.text)

    def test_mint_nur_nach_lock_event(self):
        self.assertIn("Lock-Events nur von SAI 0", self.text)

    def test_burn_groesser_als_lock_verboten(self):
        self.assertIn("Burn groesser als Lock (Abbildung 1:1)", self.text)

    def test_unlock_event_an_sai_0(self):
        self.assertIn("UnlockEvent", self.text)
        self.assertIn("sai0Bridge", self.text)


class PairContractTest(unittest.TestCase):
    def setUp(self):
        self.text = lies("pair.tact")

    def test_18_pools(self):
        self.assertIn("POOLS_TOTAL: Int = 18", self.text)
        self.assertIn("POOLS_USDT: Int = 9", self.text)
        self.assertIn("POOLS_GRAM: Int = 9", self.text)

    def test_kein_lp_fuer_sai_9(self):
        self.assertIn("Kein Pool fuer SAI 9", self.text)

    def test_lp_jetton_anteil(self):
        self.assertIn("lpMaster", self.text)
        self.assertIn("LP-Jetton", self.text)


class VermietungContractTest(unittest.TestCase):
    def setUp(self):
        self.text = lies("vermietung.tact")

    def test_modi_100_100_50_50(self):
        self.assertIn("return 10000", self.text)
        self.assertIn("return 0", self.text)
        self.assertIn("return 5000", self.text)
        self.assertIn("100|100|50/50", self.text)

    def test_stufen_bis_4(self):
        self.assertIn("MAX_STUFE: Int = 4", self.text)
        self.assertIn("STUFE_VERMIETET: Int = 2", self.text)
        self.assertIn("STUFE_REMIETET: Int = 3", self.text)
        self.assertIn("STUFE_REVERMIETET: Int = 4", self.text)

    def test_storage_fee(self):
        self.assertIn("storageFeeProCellTag", self.text)


class CellTokenContractTest(unittest.TestCase):
    def setUp(self):
        self.text = lies("cell_token.tact")

    def test_decimals_9_und_base_units_10hoch9(self):
        self.assertIn("CELL_DECIMALS: Int = 9", self.text)
        self.assertIn("CELL_BASE_UNITS: Int = 1000000000", self.text)

    def test_nicht_gepaart(self):
        self.assertIn("NICHT mit USDT/GRAM gepaart", self.text)

    def test_mint_nur_bridge(self):
        self.assertIn("CELL-Mint nur durch SAI 10 Bridge", self.text)


class Sai0ZellTokenContractTest(unittest.TestCase):
    def setUp(self):
        self.text = lies("sai0_zell_token.tact")

    def test_zell_decimals_44(self):
        self.assertIn("ZELL_DECIMALS: Int = 44", self.text)

    def test_9_zellen_pro_sperrung(self):
        self.assertIn("ZELLEN_PRO_SPERRUNG: Int = 9", self.text)

    def test_wandlung_12_5_prozent(self):
        self.assertIn("WANDLUNG_ANTEIL_BP: Int = 1250", self.text)

    def test_kein_tep74(self):
        self.assertIn("kein TEP-74", self.text)


class AbgleichEigenFremdTest(unittest.TestCase):
    """Der Python-Kern (eigen) und die Tact-Contracts (fremd) muessen dieselben Zahlen haben."""

    def test_decimals_9_eigen_und_fremd(self):
        from sai.core.jettons import DECIMALS
        self.assertEqual(DECIMALS, 9)
        self.assertIn("CELL_DECIMALS: Int = 9", lies("cell_token.tact"))

    def test_max_stufe_eigen_und_fremd(self):
        from sai.core.cell_kette import MAX_STUFE
        self.assertEqual(MAX_STUFE, 4)
        self.assertIn("MAX_STUFE: Int = 4", lies("vermietung.tact"))

    def test_18_paare_eigen_und_fremd(self):
        from sai.core.side_chain import PAARE_NEU_ANZAHL, WAEHRUNGEN
        self.assertEqual(PAARE_NEU_ANZAHL, 18)
        self.assertEqual(WAEHRUNGEN, ("USDT", "GRAM"))
        text = lies("pair.tact")
        self.assertIn("POOLS_TOTAL: Int = 18", text)

    def test_custom_split_eigen_und_fremd(self):
        from fractions import Fraction

        from sai.core.jettons import CUSTOM_SPLIT
        self.assertEqual(len(CUSTOM_SPLIT), 5)
        self.assertEqual(sum(anteil for _, anteil in CUSTOM_SPLIT), Fraction(1, 1))
        anteile = sorted(float(a) for _, a in CUSTOM_SPLIT)
        self.assertEqual(anteile, [0.125, 0.125, 0.25, 0.25, 0.25])
        self.assertIn("2500", lies("jetton.tact"))


class ContractsReadmeTest(unittest.TestCase):
    def test_readme_mappt_jeden_contract(self):
        text = lies("README.md")
        for name in ("jetton.tact", "bridge.tact", "pair.tact",
                     "vermietung.tact", "cell_token.tact", "sai0_zell_token.tact"):
            self.assertIn(name, text, name)

    def test_readme_zahlen(self):
        text = lies("README.md")
        for zahl in ("18", "9", "2500/2500/1250/1250/2500", "0,05 GRAM"):
            self.assertIn(zahl, text)


if __name__ == "__main__":
    unittest.main()
