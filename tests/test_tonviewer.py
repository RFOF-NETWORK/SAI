"""Tests für den TON-Viewer-Adapter — alles offline (TROCKENLAUF, kein Netz nötig)."""

import unittest

from sai.adapters.tonviewer import (
    TonViewerAdapter,
    adresse_fuer_dns,
    gehoert_zu_uns,
    rohform,
    tonviewer_url,
)
from sai.core.eigentuemer import OWNER
from sai.ports import TonViewerPort


class RohFormTest(unittest.TestCase):
    def test_owner_adressen_crc_gueltig(self):
        for e in OWNER:
            roh = rohform(e["adresse"])
            self.assertIsNotNone(roh, e["dns"])
            self.assertRegex(roh, r"^0:[0-9a-f]{64}$")

    def test_falsche_adresse_ergibt_none(self):
        self.assertIsNone(rohform(""))
        self.assertIsNone(rohform("zu-kurz"))
        self.assertIsNone(rohform("UQDk-1Gqc4YIC22LTAAZLxomhkyp-V52B0yaeHgmk3t9LliX"))


class ZuordnungTest(unittest.TestCase):
    def test_owner_gehört_zu_uns(self):
        for e in OWNER:
            self.assertTrue(gehoert_zu_uns(e["adresse"]))

    def test_fremde_gehört_nicht_zu_uns(self):
        self.assertFalse(gehoert_zu_uns("U" + "A" * 47))

    def test_dns_verweist_auf_festcodierte_adresse(self):
        for e in OWNER:
            self.assertEqual(adresse_fuer_dns(e["dns"]), e["adresse"])
        self.assertIsNone(adresse_fuer_dns("fremd.ton"))

    def test_viewer_url(self):
        self.assertTrue(tonviewer_url(OWNER[0]["adresse"]).startswith("https://tonviewer.com/"))


class TrockenlaufTest(unittest.TestCase):
    def test_ist_tonviewer_port(self):
        self.assertIsInstance(TonViewerAdapter(trocken=True), TonViewerPort)

    def test_scan_trocken_lügt_nicht(self):
        a = TonViewerAdapter(trocken=True)
        e = a.scan(OWNER[0]["adresse"])
        self.assertFalse(e["ok"])
        self.assertTrue(e["trocken"])
        self.assertTrue(e["gehoert_zu_uns"])
        self.assertIn("viewer", e)

    def test_dns_trocken_behält_festcodierte_wahrheit(self):
        a = TonViewerAdapter(trocken=True)
        e = a.loese_dns(OWNER[1]["dns"])
        self.assertFalse(e["ok"])
        self.assertEqual(e["festcodiert"], OWNER[1]["adresse"])

    def test_pruefe_owner_trocken_vollständig(self):
        a = TonViewerAdapter(trocken=True)
        ergebnisse = a.pruefe_owner()
        self.assertEqual(len(ergebnisse), len(OWNER))
        for e, o in zip(ergebnisse, OWNER):
            self.assertEqual(e["dns"], o["dns"])
            self.assertEqual(e["rolle"], o["rolle"])
            self.assertFalse(e["dns_abgleich"]["ok"])
            self.assertFalse(e["konto"]["ok"])


if __name__ == "__main__":
    unittest.main()
