"""Tests für SAI.qc (qc = QuellCode), JK-Flipflop-Takt und Multi-CLI-Deploy.

Abgleich zur gesendet-Nachricht: vier Optionen (wrap · unwrap · parse ·
unparse) roundtrip-exakt und gegenseitig anwendbar; JK-Takt mit 4
Zustaenden parallel paritaetisch; die EINE CI/CD deployed immer mehr
eigen-CLIs, die sich via cli/INDEX.json vernetzen — ohne Server.
"""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest

from sai.core import multi_cli as mcli
from sai.core import quellcode as q

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QC_PFAD = os.path.join(REPO, "SAI.qc")

QUELLEN = [
    ("kern", "kern.md"),
    ("heilung_ci_cd", "heilung_ci_cd.md"),
    ("dualer_motor", os.path.join("ordner", "dualer_motor.md")),
    ("tonne", os.path.join("ordner", "tonne.md")),
    ("crossover_t_star", os.path.join("ordner", "crossover_t_star.md")),
    ("genesis_9_chains", os.path.join("ordner", "genesis_9_chains.md")),
    ("ki_system", os.path.join("ordner", "ki_system.md")),
]


class FormatTest(unittest.TestCase):
    def test_wrap_unwrap_roundtrip_1zu1(self):
        for text in ("", "a", "a\nb\n", "äöü ß ▲ ⟷ 9^(t(t+1)/2)\n#~ SAI.QC END x ~#\n"):
            block = q.wrap("t", text)
            self.assertEqual(q.unwrap(block), text)
            self.assertIn(text, block)

    def test_wrap_name_validierung(self):
        with self.assertRaises(ValueError):
            q.wrap("", "x")
        with self.assertRaises(ValueError):
            q.wrap("mit leer", "x")

    def test_unwrap_paritaet_namen(self):
        block = q.QC_BEGIN + " a ~#\nx\n" + q.QC_END + " b ~#\n"
        with self.assertRaises(ValueError):
            q.unwrap(block)

    def test_parse_unparse_roundtrip_1zu1(self):
        qc_text = q.wrap("a", "Inhalt A\n") + q.wrap("b", "Inhalt B\nzweite Zeile\n")
        self.assertEqual(q.unparse(q.parse(qc_text)), qc_text)
        self.assertEqual(list(q.parse(qc_text)), ["a", "b"])

    def test_vier_optionen_gegenseitig_anwendbar(self):
        block = q.wrap("m", "M(t) = 9^(t(t+1)/2)\n")
        neu = q.wrap("m2", q.unwrap(block))
        self.assertEqual(q.unwrap(neu), "M(t) = 9^(t(t+1)/2)\n")
        self.assertEqual(q.unparse(q.parse(block)), block)


class JKTest(unittest.TestCase):
    def test_wahrheitstabelle(self):
        ff = q.JKFlipflop()
        self.assertEqual(ff.schritt(0, 0), 0)
        self.assertEqual(ff.schritt(1, 0), 1)
        self.assertEqual(ff.schritt(0, 1), 0)
        self.assertEqual(ff.schritt(1, 1), 1)
        self.assertEqual(ff.schritt(1, 1), 0)

    def test_vier_zustaende_parallel(self):
        netz = q.JKNetz(zellen=4)
        p1 = netz.puls()
        self.assertEqual(p1["setzen"]["q"], [1, 1, 1, 1])
        self.assertEqual(p1["ruecksetzen"]["q"], [0, 0, 0, 0])
        self.assertEqual(p1["kippen"]["q"], [1, 1, 1, 1])
        self.assertEqual(p1["halten"]["q"], [0, 0, 0, 0])
        p2 = netz.puls()
        self.assertEqual(p2["kippen"]["q"], [0, 0, 0, 0])
        self.assertEqual(p2["setzen"]["q"], [1, 1, 1, 1])
        self.assertEqual(p2["gesamt_paritaet"], p1["gesamt_paritaet"])

    def test_paritaet(self):
        self.assertEqual(q.paritaet([]), 0)
        self.assertEqual(q.paritaet([1, 1, 1]), 1)
        self.assertEqual(q.paritaet([1, 1, 0]), 0)

    def test_gebunden(self):
        with self.assertRaises(ValueError):
            q.JKNetz(zellen=0)
        with self.assertRaises(ValueError):
            q.JKNetz(zellen=65)
        with self.assertRaises(ValueError):
            q.JKNetz().takt(0)
        with self.assertRaises(ValueError):
            q.JKNetz().takt(q.MAX_PULSE + 1)


class SAIQcTest(unittest.TestCase):
    def test_sai_qc_existiert_und_rundet_1zu1(self):
        self.assertTrue(os.path.exists(QC_PFAD))
        with open(QC_PFAD, "r", encoding="utf-8") as f:
            qc_text = f.read()
        sektionen = q.parse(qc_text)
        self.assertEqual(len(sektionen), 8)
        self.assertEqual(q.unparse(sektionen), qc_text)

    def test_md_inhalte_1zu1_gewrappt(self):
        with open(QC_PFAD, "r", encoding="utf-8") as f:
            sektionen = q.parse(f.read())
        for name, pfad in QUELLEN:
            with open(os.path.join(REPO, pfad), "r", encoding="utf-8") as f:
                self.assertEqual(q.unwrap(sektionen[name]), f.read(), name)

    def test_ueber_sektion(self):
        with open(QC_PFAD, "r", encoding="utf-8") as f:
            sektionen = q.parse(f.read())
        self.assertIn("qc = QuellCode", q.unwrap(sektionen["ueber"]))
        self.assertEqual(list(sektionen)[0], "ueber")


class DeployTest(unittest.TestCase):
    def test_deploy_baut_alle_clis_und_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "cli")
            gebaut, index = mcli.deploye(QC_PFAD, ziel)
            self.assertEqual(len(gebaut), 8)
            self.assertEqual(len(index), 8)
            for name in index:
                self.assertTrue(os.path.exists(os.path.join(ziel, f"{name}.py")))
            self.assertTrue(os.path.exists(os.path.join(ziel, "INDEX.json")))

    def test_deploy_nie_wieder_anfassen(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "cli")
            erster, _ = mcli.deploye(QC_PFAD, ziel)
            zweiter, _ = mcli.deploye(QC_PFAD, ziel)
            self.assertEqual(zweiter, [])
            self.assertEqual(len(erster), 8)

    def test_generiertes_cli_pruefe_heil(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "cli")
            mcli.deploye(QC_PFAD, ziel)
            pfad = os.path.join(ziel, "tonne.py")
            spec = importlib.util.spec_from_file_location("tonne_cli", pfad)
            modul = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modul)
            self.assertTrue(modul.pruefe())
            self.assertIn("Tonne", modul.INHALT)
            self.assertEqual(modul.wrap(modul.unwrap(modul.QC_BLOCK)), modul.QC_BLOCK)
            self.assertEqual(modul.unparse(modul.parse(modul.QC_BLOCK)), modul.QC_BLOCK)

    def test_generiertes_cli_ausgabe_und_puls(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "cli")
            mcli.deploye(QC_PFAD, ziel)
            pfad = os.path.join(ziel, "tonne.py")
            erg = subprocess.run(
                [sys.executable, pfad, "--ausgabe"],
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(erg.returncode, 0)
            self.assertIn("TONNE", erg.stdout)
            erg = subprocess.run(
                [sys.executable, pfad, "--puls", "2", "--zellen", "4"],
                capture_output=True, text=True, timeout=30,
            )
            self.assertIn("gesamt_paritaet", erg.stdout)
            self.assertIn("kippen", erg.stdout)

    def test_netz_ohne_server(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "cli")
            mcli.deploye(QC_PFAD, ziel)
            pfad = os.path.join(ziel, "kern.py")
            erg = subprocess.run(
                [sys.executable, pfad, "--netz"],
                capture_output=True, text=True, timeout=30,
            )
            namen = erg.stdout.split()
            self.assertEqual(len(namen), 8)
            self.assertIn("kern", namen)

    def test_tagebuch_eintrag(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "cli")
            gebaut, _ = mcli.deploye(QC_PFAD, ziel)
            pfad = mcli.tagebuch(ziel, gebaut, "SAI.qc")
            self.assertTrue(pfad.startswith(tmp))
            with open(pfad, "r", encoding="utf-8") as f:
                text = f.read()
            self.assertIn("Multi-CLI-Deploy", text)
            self.assertIn("Deployed: 8 eigen-CLI(s)", text)


class PapierRohTest(unittest.TestCase):
    """PAPIER ROH: alle .md 1:1 durch die vier Optionen — nichts verändert."""

    def setUp(self):
        self.basis = tempfile.mkdtemp()

    def test_rundreise_byte_identisch(self):
        with open(os.path.join(self.basis, "a.md"), "w", encoding="utf-8") as d:
            d.write("# Titel\n\n```text\n#~ SAI.QC BEGIN fake ~#\n```\nInhalt.\n")
        os.makedirs(os.path.join(self.basis, "ordner"))
        with open(os.path.join(self.basis, "ordner", "b.md"), "w", encoding="utf-8") as d:
            d.write("Zeile 1\n|---|\nLetzte Zeile ohne Umbruch")
        pr = q.papier_roh(self.basis)
        self.assertTrue(pr["heil"])
        self.assertEqual(pr["fehler"], [])
        self.assertEqual(pr["dateien"], 2)
        with open(os.path.join(self.basis, "a.md"), encoding="utf-8") as d:
            self.assertEqual(d.read(), "# Titel\n\n```text\n#~ SAI.QC BEGIN fake ~#\n```\nInhalt.\n")

    def test_leerer_ordner_ist_heil(self):
        pr = q.papier_roh(self.basis)
        self.assertTrue(pr["heil"])
        self.assertEqual(pr["dateien"], 0)

    def test_echtes_repo_papier_roh(self):
        pr = q.papier_roh(".")
        self.assertTrue(pr["heil"], pr["fehler"])
        self.assertGreater(pr["dateien"], 50)


if __name__ == "__main__":
    unittest.main()
