"""Tests für die Historie-Kette (sai/core/historie.py).

Satzgetreu: jede Datei und jede Veränderung → Block in die Chain des jeweiligen
Coins, nachweisbar/historisch, außerhalb von GitHub, dual parallel
(TON-SideChain ⟷ GitHub-SideChain, gleichzeitig).
"""

import hashlib
import json
import os
import tempfile
import unittest

from sai.core.historie import (
    ART_AENDERUNG,
    ART_ENTFERNT,
    ART_GENESIS,
    ART_NEU,
    COIN_DER_CHAIN,
    MAX_BLOECKE_PRO_KETTE,
    MAX_DATEIEN,
    MAX_SIDE_CHAINS,
    SIDE_CHAINS,
    Historie,
    chain_von,
    ordner_hash,
)


class ZuordnungTest(unittest.TestCase):
    def test_deterministisch_bereich(self):
        for pfad in ("sai/core/motor.py", "README.md", "ordner/tonne.md", "a/b/c/d.txt"):
            self.assertTrue(1 <= chain_von(pfad) <= 9)
        self.assertEqual(chain_von("sai/core/motor.py"), chain_von("sai/core/motor.py"))

    def test_neun_chains_neun_coins_sai_0_bis_8(self):
        self.assertEqual(COIN_DER_CHAIN[1], "SAI 0")
        self.assertEqual(COIN_DER_CHAIN[9], "SAI 8")
        self.assertEqual(len(set(COIN_DER_CHAIN.values())), 9)


class KetteTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.wurzel = self.tmp.name
        self.h = Historie(self.wurzel)

    def tearDown(self):
        self.tmp.cleanup()

    def _schreibe(self, name, inhalt):
        pfad = os.path.join(self.wurzel, name)
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        with open(pfad, "w", encoding="utf-8") as d:
            d.write(inhalt)
        return pfad

    def test_genesis_je_chain_1u(self):
        ketten = self.h.lade()
        self.assertEqual(len(ketten), 9)
        for kette, bloecke in ketten.items():
            genesis = bloecke[0]
            self.assertEqual(genesis["art"], ART_GENESIS)
            self.assertEqual(genesis["wert"], "1u")
            self.assertEqual(genesis["nummer"], 0)
            self.assertEqual(genesis["coin"], COIN_DER_CHAIN[kette])

    def test_neue_datei_bekommt_block_in_ihrer_chain(self):
        self._schreibe("sai/core/motor.py", "inhalt eins\n")
        bericht = self.h.historisiere()
        self.assertEqual(bericht["neu"], 1)
        bloecke = self.h.historie_datei("sai/core/motor.py")
        self.assertEqual(len(bloecke), 1)
        block = bloecke[0]
        self.assertEqual(block["art"], ART_NEU)
        self.assertEqual(block["coin"], COIN_DER_CHAIN[chain_von("sai/core/motor.py")])
        self.assertNotEqual(block["neu"], "0" * 64)

    def test_idempotent_ohne_aenderung_kein_block(self):
        self._schreibe("datei.md", "x\n")
        erster = self.h.historisiere()
        zweiter = self.h.historisiere()
        self.assertEqual(erster["bloecke"], 1)
        self.assertEqual(zweiter["bloecke"], 0)
        self.assertEqual(zweiter["unveraendert"], 1)

    def test_veraenderung_mit_vorher_nachher(self):
        pfad = self._schreibe("doc.md", "alt\n")
        self.h.historisiere()
        with open(pfad, "w", encoding="utf-8") as d:
            d.write("richtig\n")
        bericht = self.h.historisiere()
        self.assertEqual(bericht["veraendert"], 1)
        bloecke = self.h.historie_datei("doc.md")
        self.assertEqual(len(bloecke), 2)
        self.assertEqual(bloecke[1]["art"], ART_AENDERUNG)
        self.assertEqual(bloecke[1]["vorher"], bloecke[0]["neu"])
        self.assertNotEqual(bloecke[1]["vorher"], bloecke[1]["neu"])

    def test_entfernt_und_nichts_geloescht(self):
        pfad = self._schreibe("weg.md", "inhalt\n")
        self.h.historisiere()
        os.remove(pfad)
        bericht = self.h.historisiere()
        self.assertEqual(bericht["entfernt"], 1)
        bloecke = self.h.historie_datei("weg.md")
        self.assertEqual(len(bloecke), 2)
        self.assertEqual(bloecke[1]["art"], ART_ENTFERNT)
        self.assertIn("weg.md", self.h.letzer_stand())

    def test_verkettung_und_pruefe_heil(self):
        self._schreibe("a.txt", "1\n")
        self._schreibe("b.txt", "2\n")
        self.h.historisiere()
        self._schreibe("a.txt", "3\n")
        self.h.historisiere()
        self.assertEqual(self.h.pruefe(), [])
        for bloecke in self.h.lade().values():
            for frueher, spaeter in zip(bloecke, bloecke[1:]):
                self.assertEqual(spaeter["vorher_hash"], frueher["hash"])

    def test_gebrochene_verkettung_wird_gemeldet(self):
        self._schreibe("a.txt", "1\n")
        self.h.historisiere()
        self.h.lade()
        kette = chain_von("a.txt")
        self.h._geladen[kette][1]["vorher_hash"] = "f" * 64
        fehler = self.h.pruefe()
        self.assertTrue(any("Verkettung gebrochen" in f for f in fehler))

    def test_gegenwart_ungleich_block_wird_gemeldet(self):
        pfad = self._schreibe("a.txt", "1\n")
        self.h.historisiere()
        with open(pfad, "a", encoding="utf-8") as d:
            d.write("heimlich\n")
        fehler = self.h.pruefe()
        self.assertTrue(any("Gegenwart" in f for f in fehler))


class OrdnerHashTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.wurzel = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def _schreibe(self, name, inhalt):
        pfad = os.path.join(self.wurzel, name)
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        with open(pfad, "w", encoding="utf-8") as d:
            d.write(inhalt)

    def test_jeder_ordner_hat_hash_deterministisch(self):
        self._schreibe("a/b/x.txt", "1\n")
        self._schreibe("a/y.txt", "2\n")
        erster = ordner_hash(self.wurzel)
        zweiter = ordner_hash(self.wurzel)
        self.assertEqual(erster, zweiter)
        self.assertEqual(len(erster), 64)
        self.assertNotEqual(erster, ordner_hash(os.path.join(self.wurzel, "a")))

    def test_ordner_hash_aendert_sich_mit_inhalt(self):
        pfad = os.path.join(self.wurzel, "a")
        os.makedirs(pfad)
        vorbere = ordner_hash(pfad)
        with open(os.path.join(pfad, "x.txt"), "w", encoding="utf-8") as d:
            d.write("1\n")
        danach = ordner_hash(pfad)
        self.assertNotEqual(vorbere, danach)
        leer = hashlib.sha256(b"").hexdigest()
        self.assertEqual(vorbere, leer)

    def test_index_fuehrt_alle_ordner_mit_hash(self):
        self._schreibe("ordner_a/x.txt", "1\n")
        self._schreibe("ordner_a/tief/y.txt", "2\n")
        h = Historie(self.wurzel)
        h.historisiere()
        index = json.load(open(h.index_pfad(), encoding="utf-8"))
        ordner = index["ordner"]
        self.assertIn(".", ordner)
        self.assertIn("ordner_a", ordner)
        self.assertIn("ordner_a/tief", ordner)
        self.assertEqual(ordner["ordner_a/tief"], ordner_hash(os.path.join(self.wurzel, "ordner_a/tief")))
        self.assertEqual(ordner["."], ordner_hash(self.wurzel))
        self.assertEqual(h.pruefe(), [])

    def test_veraenderter_ordner_wird_gemeldet(self):
        self._schreibe("o/x.txt", "1\n")
        h = Historie(self.wurzel)
        h.historisiere()
        with open(os.path.join(self.wurzel, "o/x.txt"), "w", encoding="utf-8") as d:
            d.write("2\n")
        fehler = h.pruefe()
        self.assertTrue(any("o" in f and "Hash falsch" in f for f in fehler))

    def test_historie_selbst_ausgeschlossen(self):
        self._schreibe("x.txt", "1\n")
        h = Historie(self.wurzel)
        h.historisiere()
        ordner = json.load(open(h.index_pfad(), encoding="utf-8"))["ordner"]
        self.assertNotIn("historie", ordner)


class DualParallelTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.wurzel = self.tmp.name
        self.h = Historie(self.wurzel)

    def tearDown(self):
        self.tmp.cleanup()

    def test_seiten_ton_und_github_gleichzeitig(self):
        self.assertEqual(SIDE_CHAINS, ("ton", "github"))
        with open(os.path.join(self.wurzel, "x.md"), "w", encoding="utf-8") as d:
            d.write("dual\n")
        self.h.historisiere()
        block = self.h.historie_datei("x.md")[0]
        self.assertEqual(set(block["seiten"]), {"ton", "github"})
        self.assertEqual(block["seiten"]["ton"], "SAI 10")
        self.assertEqual(block["seiten"]["github"], "SAI 10")

    def test_zukuenftige_side_chain_ab_jetzt_parallel(self):
        self.assertTrue(self.h.registriere_side_chain("eth_l2"))
        self.assertFalse(self.h.registriere_side_chain("eth_l2"))
        with open(os.path.join(self.wurzel, "y.md"), "w", encoding="utf-8") as d:
            d.write("drei\n")
        self.h.historisiere()
        block = self.h.historie_datei("y.md")[0]
        self.assertEqual(set(block["seiten"]), {"ton", "github", "eth_l2"})
        self.h.lade()
        self.assertIn("eth_l2", self.h.side_chains)

    def test_register_gebunden(self):
        for i in range(MAX_SIDE_CHAINS - len(self.h.side_chains)):
            self.assertTrue(self.h.registriere_side_chain(f"k{i:02d}"))
        self.assertFalse(self.h.registriere_side_chain("ueberlauf"))
        self.assertFalse(self.h.registriere_side_chain(""))

    def test_persistenz_ueber_neue_instanz(self):
        with open(os.path.join(self.wurzel, "z.md"), "w", encoding="utf-8") as d:
            d.write("bleibt\n")
        self.h.historisiere()
        neu = Historie(self.wurzel)
        self.assertEqual(neu.pruefe(), [])
        self.assertEqual(len(neu.historie_datei("z.md")), 1)

    def test_dateien_gebunden(self):
        self.assertLess(MAX_DATEIEN, 100000)
        self.assertLess(MAX_BLOECKE_PRO_KETTE, 100000)


if __name__ == "__main__":
    unittest.main()
