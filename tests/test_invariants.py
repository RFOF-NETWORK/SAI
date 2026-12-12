"""Invarianten-Tests — jede Prüfung kommt aus den .md-Quellen des USERs.

81 Charts = 9+36+36 · LOCK 2×12,5% abwechselnd · Split 25% → 12,5% PoW + 12,5% PoS
u = 10^-44 · kein Burning · v ⊥ t · 9 × 40° ≡ 360° · 9u ≡ 1 Tonne · r = 9^t · M = 9^(t(t+1)/2)
"""

import os
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sai.core import (
    U, CHAINS, SEKTOR_GRAD, TONNE, BASIS_APY,
    reward_rate, menge, DualerMotor, CYCLE_DATA,
    LockManager, finde_t_stern,
)
from sai.core import coin_regel as cr
from sai.core import abgleich as ab
from sai.core import vault as vt


class KernInvarianteTests(unittest.TestCase):
    def test_u_exakt(self):
        self.assertEqual(U, Fraction(1, 10 ** 44))

    def test_9_chains_360_grad(self):
        self.assertEqual(CHAINS, 9)
        self.assertEqual(CHAINS * SEKTOR_GRAD, 360)

    def test_tonne(self):
        self.assertEqual(TONNE, 9)
        self.assertEqual(U * CHAINS * 10 ** 44, 9)

    def test_basis_apy(self):
        self.assertEqual(BASIS_APY, Fraction(125, 1000))

    def test_reward_zyklenwerte(self):
        self.assertEqual(reward_rate(2), 81)
        self.assertEqual(reward_rate(5), 59049)
        self.assertEqual(reward_rate(8), 43046721)
        self.assertEqual(CYCLE_DATA[1][1], 81)
        self.assertEqual(CYCLE_DATA[2][1], 59049)
        self.assertEqual(CYCLE_DATA[3][1], 43046721)

    def test_menge_formel(self):
        self.assertEqual(menge(0), 1)
        self.assertEqual(menge(1), 9)
        self.assertEqual(menge(2), 9 ** 3)
        self.assertEqual(menge(5), 9 ** 15)

    def test_coin_regel_8x12_5(self):
        self.assertEqual(len(cr.SLOTS), 8)
        self.assertTrue(all(a == Fraction(125, 1000) for _, a in cr.SLOTS))
        self.assertTrue(cr.summe_ist_voll())
        anteile = cr.coin_anteile()
        self.assertEqual(anteile["supply"], Fraction(25, 100))
        self.assertEqual(anteile["price"], Fraction(25, 100))
        self.assertEqual(anteile["lock"], Fraction(25, 100))
        self.assertEqual(anteile["pow"], Fraction(125, 1000))
        self.assertEqual(anteile["pos"], Fraction(125, 1000))

    def test_lock_abwechselnd(self):
        manager = LockManager()
        self.assertEqual(manager.aktiv, "A")
        folge = [manager.naechster_block() for _ in range(8)]
        self.assertEqual(folge, ["B", "A", "B", "A", "B", "A", "B", "A"])
        self.assertTrue(LockManager().ist_abwechselnd(64))
        self.assertEqual(manager.vermietung_modus(1), "100%")
        self.assertEqual(manager.vermietung_modus(2), "100%")
        self.assertEqual(manager.vermietung_modus(3), "50/50")

    def test_kein_burning_motor(self):
        motor = DualerMotor()
        motor.laufe(16)
        self.assertTrue(motor.supply_faellt_nie())
        erwartet = 9 + sum(reward_rate(t) for t in range(1, 17))
        self.assertEqual(motor.menge_u, erwartet)
        werte = [g[2] for g in motor._gesichte]
        self.assertEqual(werte, sorted(werte))

    def test_crossover_zwischen_zyklus_1_und_2(self):
        t_stern = finde_t_stern()
        self.assertTrue(1 < t_stern < 92, f"t*={t_stern} muss zwischen Zyklus 1 und 2 liegen")


class VaultTests(unittest.TestCase):
    def test_privat_rundreise(self):
        schluessel = vt.neuer_schluessel()
        daten = b"SAI: privat fuer mich, versiegelt fuer andere."
        siegel = vt.versiegle_privat(daten, schluessel)
        self.assertNotEqual(siegel, daten)
        self.assertEqual(len(siegel), len(daten))
        self.assertEqual(vt.oeffne_privat(siegel, schluessel), daten)
        self.assertNotEqual(vt.oeffne_privat(siegel, b"falsch"), daten)

    def test_oeffentlich_maskiert_rundreise(self):
        daten = b"SAI: oeffentlich maskiert, unangreifbar, aber gleich faehig."
        maske = vt.maskiere_oeffentlich(daten)
        self.assertNotEqual(maske, daten)
        self.assertEqual(len(maske), len(daten))
        self.assertEqual(vt.demaskiere_oeffentlich(maske), daten)
        self.assertTrue(vt.rundreise_ok(daten, b"owner-schluessel"))


class AbgleichTests(unittest.TestCase):
    REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def test_zaune_balanciert(self):
        self.assertTrue(ab.zaune_balanciert("a\n```text\nx\n```\nb"))
        self.assertFalse(ab.zaune_balanciert("a\n```text\nx\n"))

    def test_lint_ganzes_repo(self):
        self.assertEqual(ab.lint_markdown(self.REPO), [], "Es gibt unbalancierte ```-Zäune")

    def test_spec_invarianten_in_quellen(self):
        self.assertEqual(ab.test_invarianten(self.REPO), [])

    def test_inventar_gebatcht_parallel(self):
        inv = ab.inventar(self.REPO)
        self.assertGreater(len(inv), 0)
        self.assertIn("kern.md", inv)

    def test_gesendet_1zu1_wenn_manifest(self):
        probleme = ab.pruefe_gesendet_archiv(self.REPO)
        self.assertEqual(probleme, [])


if __name__ == "__main__":
    unittest.main()
