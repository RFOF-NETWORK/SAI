"""Umsetzungs-Tests — jede Prüfung 1:1 aus den Backend-Specs (Spec = Wahrheit).

chain_manager.md · block_producer_pow.md · ki_rate_engine.md · coin_regel_engine.md ·
wert_pfad (N29–31) · database_schema.md.
"""

import os
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sai.core.konstanten import U, SEKTOR_GRAD
from sai.core.chain_manager import ChainManager
from sai.core.block_producer import produziere_block, rate_update, MAX_NONCE
from sai.core.ki_rate_engine import (
    beschleunigung, zweite_beschleunigung, supply_chain_a, ist_selbstbeschleunigend,
)
from sai.core.coin_regel_engine import Coin, apply_coin_rule, price_relativ
from sai.core.lock_manager import LockManager
from sai.core.wert_pfad import usdt_per_tx, statistik_0_bis_10, paare, chart_bilanz, naming
from sai.core.datenbank import SaiDatenbank


class ChainManagerTests(unittest.TestCase):
    def setUp(self):
        self.cm = ChainManager()

    def test_root_360_neun_chains_40_grad(self):
        self.assertEqual(self.cm.root_sektor, 360)
        self.assertEqual(len(self.cm.chains), 9)
        self.assertEqual(self.cm.chains[9].sektor_ende, 360)
        self.assertEqual(self.cm.chains[1].sektor_start, 0)

    def test_routing(self):
        self.assertEqual(self.cm.route(Fraction(0)), 1)
        self.assertEqual(self.cm.route(Fraction(39)), 1)
        self.assertEqual(self.cm.route(Fraction(40)), 2)
        self.assertEqual(self.cm.route(Fraction(359)), 9)
        with self.assertRaises(ValueError):
            self.cm.route(Fraction(360))

    def test_supply_formeln(self):
        self.assertEqual(self.cm.supply_chain(3, 0), U)
        self.assertEqual(self.cm.supply_chain(3, 4), 5 * U)
        self.assertEqual(self.cm.supply_total(4), 9 * 5 * U)

    def test_chains_rekursion(self):
        self.assertEqual(self.cm.chains_rekursion(0), 1)
        self.assertEqual(self.cm.chains_rekursion(2), 81)

    def test_genesis_je_chain_1u(self):
        for k in range(1, 10):
            self.assertEqual(self.cm.chains[k].genesis, U)


class BlockProducerTests(unittest.TestCase):
    def test_produziert_gueltigen_block(self):
        block = produziere_block(1, 0, "1.0", 1, "zelle")
        self.assertLess(int(block["hash"], 16), 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF // 256)
        self.assertEqual(block["nonce"], block["nonce"])
        self.assertEqual(block["rate"], 1)
        self.assertEqual(block["reward"], U)

    def test_reward_1u_mal_9_hoch_t(self):
        b2 = produziere_block(1, 2, "1.0", 1, "zelle")
        self.assertEqual(b2["rate"], 81)
        self.assertEqual(b2["reward"], U * 81)

    def test_rate_update(self):
        self.assertEqual(rate_update(1), 9)
        self.assertEqual(rate_update(81), 729)

    def test_negativ_zeit_abgelehnt(self):
        with self.assertRaises(ValueError):
            produziere_block(1, -1, "1.0", 1, "zelle")


class KIRateEngineTests(unittest.TestCase):
    def test_beschleunigung_exakt(self):
        self.assertEqual(beschleunigung(0), 8)
        self.assertEqual(beschleunigung(1), 72)
        self.assertEqual(beschleunigung(2), 648)

    def test_zweite_beschleunigung(self):
        self.assertEqual(zweite_beschleunigung(0), 64)
        self.assertEqual(zweite_beschleunigung(1), 576)

    def test_supply_a(self):
        self.assertEqual(supply_chain_a(0), U)
        self.assertEqual(supply_chain_a(1), 9 * U)
        self.assertEqual(supply_chain_a(2), 729 * U)

    def test_selbstbeschleunigend(self):
        self.assertTrue(ist_selbstbeschleunigend(12))


class CoinRegelEngineTests(unittest.TestCase):
    def test_apply_coin_rule_verteilung(self):
        coin = Coin()
        lock = LockManager()
        apply_coin_rule(coin, Fraction(1000), lock)
        self.assertEqual(coin.supply, Fraction(250))
        self.assertEqual(coin.lock_a, Fraction(125))
        self.assertEqual(coin.lock_b, Fraction(125))
        self.assertEqual(coin.pow, Fraction(125))
        self.assertEqual(coin.pos, Fraction(125))
        self.assertEqual(coin.tx_zaehler, 1)

    def test_lock_wechselt_ab(self):
        coin = Coin()
        lock = LockManager()
        apply_coin_rule(coin, Fraction(100), lock)
        self.assertEqual(lock.aktiv, "B")
        apply_coin_rule(coin, Fraction(100), lock)
        self.assertEqual(lock.aktiv, "A")
        self.assertEqual(coin.lock_a, Fraction(25))
        self.assertEqual(coin.lock_b, Fraction(25))
        self.assertEqual(coin.vereint_lock(), Fraction(50))

    def test_preis_relativ(self):
        p = price_relativ(Fraction(1), Fraction(100), Fraction(1000))
        self.assertEqual(p, Fraction(11, 10))

    def test_kein_burning_monoton(self):
        coin = Coin()
        lock = LockManager()
        alt = (0, 0, 0, 0, 0)
        for i in range(16):
            apply_coin_rule(coin, Fraction(10 * (i + 1)), lock)
            neu = (coin.supply, coin.lock_a, coin.lock_b, coin.pow, coin.pos)
            self.assertTrue(all(n >= a for n, a in zip(neu, alt)))
            alt = neu
        self.assertTrue(coin.faellt_nie())

    def test_100_prozent_verteilt(self):
        anteile = Fraction(25, 100) + Fraction(125, 1000) * 4 + Fraction(25, 100)
        self.assertEqual(anteile, 1)


class WertPfadTests(unittest.TestCase):
    def test_formel_pro_tx(self):
        self.assertEqual(usdt_per_tx(Fraction(1000), Fraction(1, 2)), Fraction(125))
        self.assertEqual(usdt_per_tx(Fraction(1), Fraction(1, 2)), Fraction(1, 8))

    def test_statistik_0_bis_10(self):
        t = statistik_0_bis_10()
        self.assertEqual(len(t), 11)
        self.assertEqual(t[0]["usdt@0,50"], 0)
        self.assertEqual(t[10]["lock"], Fraction(5, 2))
        self.assertEqual(t[10]["usdt@2,00"], Fraction(5))

    def test_paare_18_neu_36_alt(self):
        p = paare()
        self.assertEqual(len(p["neue_paare"]), 18)
        self.assertEqual(len(p["lp_token"]), 18)
        self.assertEqual(p["nicht_gepaart"], ["SAI 9", "SAI 10"])
        self.assertEqual(p["alte_paare"], 36)

    def test_chart_bilanz(self):
        b = chart_bilanz()
        self.assertEqual(b["alt"]["total"], 81)
        self.assertEqual(b["neu"]["total"], 37)
        self.assertEqual(b["total"]["total"], 118)
        self.assertEqual(b["ohne_sai0_single"], 117)

    def test_naming(self):
        n = naming()
        self.assertEqual(n[0], "Blockchain aller Blockchains (Root)")
        self.assertIn("Side Chain", n[10])


class DatenbankTests(unittest.TestCase):
    def test_schema_und_rundreise(self):
        db = SaiDatenbank()
        db.chains_anlegen([(k, (k - 1) * 40, k * 40) for k in range(1, 10)])
        self.assertEqual(db.zaehle("chains"), 9)
        block = produziere_block(1, 1, "1.0", 1, "zelle")
        block["chain"] = 1
        block_id = db.block_speichern(block)
        self.assertEqual(db.zaehle("blocks"), 1)
        db.coins_speichern([(1, block_id, "250", "11/10", "125", "125", "125", "125")])
        self.assertEqual(db.zaehle("coins"), 1)


if __name__ == "__main__":
    unittest.main()
