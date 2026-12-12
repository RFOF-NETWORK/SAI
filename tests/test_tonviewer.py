"""Tests für den TON-Viewer-Adapter — alles offline (TROCKENLAUF, kein Netz nötig)."""

import unittest

from sai.adapters.tonviewer import (
    FAKE_DNS,
    SPAM_LISTE,
    TonViewerAdapter,
    adresse_fuer_dns,
    gehoert_zu_uns,
    rohform,
    spam_anker,
    spam_pruefe,
    tonviewer_url,
)
from sai.core.eigentuemer import OWNER
from sai.ports import TonViewerPort


class RohFormTest(unittest.TestCase):
    def test_owner_adressen_crc_gueltig(self):
        for e in OWNER:
            if len(e["adresse"]) == 48:
                roh = rohform(e["adresse"])
                self.assertIsNotNone(roh, e["dns"] or e["rolle"])
                self.assertRegex(roh, r"^0:[0-9a-f]{64}$")
            else:
                self.assertRegex(e["adresse"], r"^0:[0-9a-f]{64}$", e["rolle"])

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
            if e["dns"]:
                self.assertEqual(adresse_fuer_dns(e["dns"]), e["adresse"])
            else:
                self.assertIsNone(adresse_fuer_dns(e["dns"]))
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


class KIExtensionTest(unittest.TestCase):
    KI_WALLET = "UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27"
    JETTON = "0:b0bf4d2a1d74d079c07c03bab43422920071fb587cffeda40288f8cfad091cdb"

    def test_ki_wallet_crc_und_zuordnung(self):
        roh = rohform(self.KI_WALLET)
        self.assertIsNotNone(roh)
        self.assertEqual(roh, "0:60f50d645017dee6946082e0793365f3092c70699d2721745ca2f95e7a1f904a")
        self.assertTrue(gehoert_zu_uns(self.KI_WALLET))
        self.assertTrue(gehoert_zu_uns(roh))

    def test_ki_jetton_rohform_zuordnung(self):
        self.assertTrue(gehoert_zu_uns(self.JETTON))

    def test_admins_bleiben_genau_zwei(self):
        from sai.core.eigentuemer import admins
        self.assertEqual(len(admins()), 2)


class SpamTest(unittest.TestCase):
    def test_anker_hash_verankert_deterministisch(self):
        a1 = spam_anker()
        a2 = spam_anker()
        self.assertEqual(a1, a2)
        self.assertRegex(a1, r"^[0-9a-f]{64}$")

    def test_spam_liste_vollstaendig(self):
        self.assertEqual(len(SPAM_LISTE), 15)
        praefixe = [e["praefix"] for e in SPAM_LISTE]
        self.assertEqual(len(set(praefixe)), len(praefixe))
        for e in SPAM_LISTE:
            self.assertRegex(e["praefix"], r"^0:[0-9a-f]{8}$")
            self.assertTrue(e["name"])
        self.assertEqual(FAKE_DNS, "coneticnews-on-telegram7.ton")

    def test_spam_erkannt_rohform(self):
        treffer = spam_pruefe("0:077f69b0" + "0" * 56)
        self.assertIsNotNone(treffer)
        self.assertEqual(treffer["name"], "CyberNode VIP")
        treffer = spam_pruefe("0:8e17f34c" + "1" * 56)
        self.assertEqual(treffer["name"], "omgton.cc")

    def test_spam_nicht_bei_uns(self):
        for e in OWNER:
            self.assertIsNone(spam_pruefe(e["adresse"]))
        self.assertIsNone(spam_pruefe("0:" + "f" * 64))
        self.assertIsNone(spam_pruefe(""))
        self.assertIsNone(spam_pruefe("kurz"))

    def test_scan_trocken_flaggt_spam(self):
        a = TonViewerAdapter(trocken=True)
        e = a.scan("0:077f69b0" + "0" * 56)
        self.assertTrue(e["spam"])
        self.assertEqual(e["spam_grund"], "CyberNode VIP")
        o = a.scan(OWNER[0]["adresse"])
        self.assertFalse(o["spam"])
        self.assertEqual(o["spam_grund"], "")


if __name__ == "__main__":
    unittest.main()
