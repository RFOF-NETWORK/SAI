"""Tests zur Verzahnung — jeder MD-Abschnitt zitiert sich (Id + Hash) und updated nur an der exakten Stelle."""

import json
import os
import tempfile
import unittest

from sai.core.verzahnung import (
    STATUS_AKTIV,
    STATUS_AKTUALISIERT,
    STATUS_ENTFERNT,
    Verzahnung,
    abschnitte,
)


class AbschnitteTest(unittest.TestCase):
    def test_ueberschrift_bis_naechste_ueberschrift(self):
        text = "# Eins\nA\n\n## Zwei\nB\nC\n\n### Drei\nD\n"
        teile = abschnitte(text)
        self.assertEqual([t["titel"] for t in teile], ["# Eins", "## Zwei", "### Drei"])
        self.assertEqual([t["ebene"] for t in teile], [1, 2, 3])
        self.assertEqual([t["zeile"] for t in teile], [1, 4, 8])
        self.assertTrue(teile[0]["text"].startswith("# Eins\nA\n"))

    def test_hash_deckt_exakten_text(self):
        x = abschnitte("# Kern\nInhalt\n") [0]["hash"]
        y = abschnitte("# Kern\nInhalt\n")[0]["hash"]
        z = abschnitte("# Kern\nAnders\n")[0]["hash"]
        self.assertEqual(x, y)
        self.assertNotEqual(x, z)


class VerzahnungTest(unittest.TestCase):
    def setUp(self):
        self.basis = tempfile.mkdtemp()
        self.alte = os.getcwd()
        os.chdir(self.basis)

    def tearDown(self):
        os.chdir(self.alte)

    def _schreibe(self, name, inhalt):
        pfad = os.path.join(self.basis, name)
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        with open(pfad, "w", encoding="utf-8") as d:
            d.write(inhalt)
        return pfad

    def test_erstverzahnung_und_idempotenz(self):
        self._schreibe("doc.md", "# Kern\nInhalt\n")
        v = Verzahnung(self.basis)
        erst = v.verzahne()
        self.assertEqual(erst["neu"], 1)
        self.assertEqual(erst["aktualisiert"], 0)
        nochmal = v.verzahne()
        self.assertEqual(nochmal["neu"], 0)
        self.assertEqual(nochmal["unveraendert"], 1)

    def test_update_nur_an_der_exakten_stelle(self):
        pfad = self._schreibe("doc.md", "# Eins\nalt\n\n# Zwei\nbleibt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        with open(pfad, "w", encoding="utf-8") as d:
            d.write("# Eins\nrichtig\n\n# Zwei\nbleibt\n")
        bericht = v.verzahne()
        self.assertEqual(bericht["aktualisiert"], 1)
        self.assertEqual(bericht["unveraendert"], 1)
        registry = json.load(open(v.index_pfad, encoding="utf-8"))
        eintraege = registry["doc.md"]
        statusse = [e["status"] for e in eintraege.values()]
        self.assertEqual(statusse.count(STATUS_AKTUALISIERT), 1)
        self.assertEqual(statusse.count(STATUS_AKTIV), 1)
        self.assertEqual(sum(e["updates"] for e in eintraege.values()), 1)
        with open(pfad, encoding="utf-8") as d:
            self.assertEqual(d.read(), "# Eins\nrichtig\n\n# Zwei\nbleibt\n")

    def test_id_stabil_ueber_updates(self):
        pfad = self._schreibe("doc.md", "# Kern\nalt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        sid = list(v.registry["doc.md"])[0]
        with open(pfad, "w", encoding="utf-8") as d:
            d.write("# Kern\nneu\n")
        v.verzahne()
        self.assertEqual(list(v.registry["doc.md"])[0], sid)

    def test_einfuegen_verschiebt_keine_ids(self):
        pfad = self._schreibe("doc.md", "# A\nx\n\n# B\ny\n\n# C\nz\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        sid_b_alt = [sid for sid, e in v.registry["doc.md"].items() if e["titel"] == "# B"][0]
        sid_c_alt = [sid for sid, e in v.registry["doc.md"].items() if e["titel"] == "# C"][0]
        with open(pfad, "w", encoding="utf-8") as d:
            d.write("# A\nx\n\n# A2\nneu\n\n# B\ny\n\n# C\nz\n")
        bericht = v.verzahne()
        self.assertEqual(bericht["entfernt"], 0)
        self.assertEqual(bericht["aktualisiert"], 0)
        self.assertEqual(bericht["neu"], 1)
        statusse = {e["titel"]: e["status"] for e in v.registry["doc.md"].values()}
        self.assertEqual(set(statusse.values()), {STATUS_AKTIV})
        self.assertEqual([sid for sid, e in v.registry["doc.md"].items() if e["titel"] == "# B"][0], sid_b_alt)
        self.assertEqual([sid for sid, e in v.registry["doc.md"].items() if e["titel"] == "# C"][0], sid_c_alt)

    def test_entfernt_bleibt_erhalten_nichts_geloescht(self):
        pfad = self._schreibe("doc.md", "# Eins\nA\n\n# Zwei\nB\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        with open(pfad, "w", encoding="utf-8") as d:
            d.write("# Eins\nA\n")
        bericht = v.verzahne()
        self.assertEqual(bericht["entfernt"], 1)
        statusse = [e["status"] for e in v.registry["doc.md"].values()]
        self.assertIn(STATUS_ENTFERNT, statusse)

    def test_zitier_selbstzitat_mit_id_und_hash(self):
        self._schreibe("doc.md", "# Kern\nInhalt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        sid = list(v.registry["doc.md"])[0]
        zitat = v.zitier("doc.md", sid)
        self.assertIn("# Kern", zitat)
        self.assertIn(sid, zitat)
        self.assertIn("doc.md:1", zitat)
        with self.assertRaises(KeyError):
            v.zitier("doc.md", "s-unbekannt")

    def test_suche_findet_abschnitte(self):
        self._schreibe("doc.md", "# Kern\nInhalt\n\n# Seite\nRest\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        treffer = v.suche("kern")
        self.assertEqual(len(treffer), 1)
        self.assertEqual(treffer[0][0], "doc.md")

    def test_pruefe_abweichung_und_heil(self):
        pfad = self._schreibe("doc.md", "# Kern\nInhalt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        self.assertEqual(v.pruefe(), [])
        with open(pfad, "w", encoding="utf-8") as d:
            d.write("# Kern\ngeaendert\n")
        abweichungen = v.pruefe()
        self.assertEqual(len(abweichungen), 1)
        self.assertIn("Datei-Gegenwart", abweichungen[0])
        v.verzahne()
        self.assertEqual(v.pruefe(), [])

    def test_gesendet_und_ordner_werden_mit_verzahnt(self):
        self._schreibe("gesendet/g1.txt.begleitet.md", "# A\nx\n")
        self._schreibe("ordner/doc.md", "# B\ny\n")
        v = Verzahnung(self.basis)
        bericht = v.verzahne()
        self.assertEqual(bericht["dateien"], 2)
        self.assertIn("gesendet/g1.txt.begleitet.md", v.registry)
        self.assertIn("ordner/doc.md", v.registry)

    def test_verzahnung_selbst_ausgeschlossen(self):
        self._schreibe("verzahnung/INDEX.json", "{}")
        v = Verzahnung(self.basis)
        bericht = v.verzahne()
        self.assertEqual(bericht["dateien"], 0)

    def test_netz_deterministisch(self):
        self._schreibe("a.md", "# A1\nInhalt\n\n# A2\nInhalt\n")
        self._schreibe("b.md", "# B1\nInhalt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        n1 = v.netz()
        n2 = v.netz()
        self.assertEqual(n1, n2)
        self.assertEqual(n1["knoten"], 3)
        self.assertEqual(n1["kanten"], 5)

    def test_netz_jeder_zitiert_zwei_partner(self):
        self._schreibe("a.md", "# A1\nInhalt\n\n# A2\nInhalt\n")
        self._schreibe("b.md", "# B1\nInhalt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        v.netz()
        for datei, eintraege in v.registry.items():
            for sid in eintraege:
                zitate = v.zitat_netz(datei, sid)
                self.assertLessEqual(len(zitate), 2)
                for zitat in zitate:
                    self.assertIn("[s-", zitat)

    def test_netz_kein_selbstzitat(self):
        self._schreibe("eins.md", "# Nur\nInhalt\n")
        v = Verzahnung(self.basis)
        v.verzahne()
        v.netz()
        for datei, eintraege in v.registry.items():
            for sid in eintraege:
                for zitat in v.zitat_netz(datei, sid):
                    self.assertNotIn("[s-" + sid[2:], zitat) or self.assertTrue(zitat)

    def test_netz_ohne_eingriff_in_dateien(self):
        pfad = self._schreibe("a.md", "# A1\nInhalt\n")
        vor = open(pfad, encoding="utf-8").read()
        v = Verzahnung(self.basis)
        v.verzahne()
        v.netz()
        self.assertEqual(open(pfad, encoding="utf-8").read(), vor)



if __name__ == "__main__":
    unittest.main()
