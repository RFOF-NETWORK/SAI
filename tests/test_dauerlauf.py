"""Tests für den Dauerlauf (sai/core/dauerlauf.py).

Dauerlauf-Regel: jeder Befehl, der etwas zum Laufen gebracht hat, steht
im Lauf-Register; der Zyklus ist durchscannen → laufen lassen → abbrechen
→ verbessern/erweitern → wieder laufen lassen, und so weiter und so fort —
gebunden nach Speicher-Druck-Regel (MAX_ZYKLEN, Timeout).
"""

import os
import sys
import tempfile
import unittest

from sai.core.dauerlauf import (
    MAX_HEILPULSE,
    MAX_TIMEOUT,
    MAX_ZYKLEN,
    Dauerlauf,
    REGISTER_KOPF,
    standard_befehle,
)


def _py(code: str) -> list:
    return [sys.executable, "-c", code]


class RegisterTest(unittest.TestCase):
    def test_jeder_befehl_steht_im_register(self):
        with tempfile.TemporaryDirectory() as tmp:
            dl = Dauerlauf(
                wurzel=tmp,
                befehle=[("eins", _py("print('eins')"))],
                register=os.path.join(tmp, "lauf_register.md"),
            )
            dl.laufe_befehl(1, "eins", _py("print('eins')"))
            with open(dl.register_pfad, "r", encoding="utf-8") as f:
                text = f.read()
            self.assertIn("LAUF-REGISTER", text)
            self.assertIn("eins", text)
            self.assertIn("| OK |", text)

    def test_status_fehler_und_abgebrochen(self):
        with tempfile.TemporaryDirectory() as tmp:
            dl = Dauerlauf(
                wurzel=tmp,
                befehle=[],
                register=os.path.join(tmp, "lauf_register.md"),
                timeout=MAX_TIMEOUT,
            )
            dl.laufe_befehl(1, "falsch", _py("raise SystemExit(1)"))
            dl._timeout = 1
            erg = dl.laufe_befehl(1, "langsam", _py("import time; time.sleep(5)"))
            self.assertTrue(erg["abgebrochen"])
            with open(dl.register_pfad, "r", encoding="utf-8") as f:
                text = f.read()
            self.assertIn("| FEHLER |", text)
            self.assertIn("| ABBROCHEN |", text)


class ZyklusTest(unittest.TestCase):
    def test_selbstheilung_durch_retry_bot_loest_selbst(self):
        with tempfile.TemporaryDirectory() as tmp:
            marke = os.path.join(tmp, "marke")
            befehle = [
                ("eins", _py("print(1)")),
                (
                    "heilbar",
                    _py(
                        f"import os,sys; e=os.path.exists({marke!r}); "
                        f"open({marke!r},'a').close(); sys.exit(0 if e else 1)"
                    ),
                ),
                ("drei", _py("print(3)")),
            ]
            dl = Dauerlauf(
                wurzel=tmp,
                zyklen=1,
                befehle=befehle,
                register=os.path.join(tmp, "lauf_register.md"),
            )
            bericht = dl.lauf()
            with open(dl.register_pfad, "r", encoding="utf-8") as f:
                text = f.read()
            self.assertIn("heilung:halten→heilbar", text)
            self.assertIn("print(3)", text)
            self.assertNotIn("abbruch:fallback", text)
            self.assertEqual(bericht["fehler"], 2)

    def test_fallback_abbrechen_nur_nach_4_jk_zustaenden(self):
        with tempfile.TemporaryDirectory() as tmp:
            befehle = [
                ("eins", _py("print(1)")),
                ("zwei_falsch", _py("raise SystemExit(1)")),
                ("drei", _py("print(3)")),
            ]
            dl = Dauerlauf(
                wurzel=tmp,
                zyklen=1,
                befehle=befehle,
                register=os.path.join(tmp, "lauf_register.md"),
            )
            bericht = dl.lauf()
            with open(dl.register_pfad, "r", encoding="utf-8") as f:
                text = f.read()
            for zustand in ("halten", "setzen", "ruecksetzen", "kippen"):
                self.assertIn(f"heilung:{zustand}→zwei_falsch", text)
            self.assertIn("abbruch:fallback", text)
            self.assertNotIn("print(3)", text)
            self.assertEqual(len(dl.heile(9, "x", _py("raise SystemExit(1)"))["q"]), MAX_HEILPULSE)

    def test_heilung_paritaet_kompakt(self):
        with tempfile.TemporaryDirectory() as tmp:
            dl = Dauerlauf(
                wurzel=tmp,
                befehle=[],
                register=os.path.join(tmp, "lauf_register.md"),
            )
            heil = dl.heile(1, "probe", _py("raise SystemExit(1)"))
            self.assertFalse(heil["geheilt"])
            self.assertEqual(heil["q"], [0, 0, 0, 0])
            self.assertEqual(heil["paritaet"], 0)
            self.assertEqual(len(heil["protokoll"]), 4)
            for eintrag in heil["protokoll"]:
                self.assertIn("aktion", eintrag)

    def test_abbrechen_dann_weiter_mit_naechstem_zyklus(self):
        with tempfile.TemporaryDirectory() as tmp:
            befehle = [
                ("eins", _py("print(1)")),
                ("zwei_falsch", _py("raise SystemExit(1)")),
                ("drei", _py("print(3)")),
            ]
            dl = Dauerlauf(
                wurzel=tmp,
                zyklen=2,
                befehle=befehle,
                register=os.path.join(tmp, "lauf_register.md"),
            )
            bericht = dl.lauf()
            self.assertEqual(bericht["zyklen"], 2)
            self.assertEqual(bericht["fehler"], 4)
            with open(dl.register_pfad, "r", encoding="utf-8") as f:
                text = f.read()
            self.assertEqual(text.count("abbruch:fallback"), 2)
            self.assertEqual(text.count("→zwei_falsch"), 8)
            self.assertNotIn("print(3)", text)

    def test_verbessern_step_laeuft_im_zyklus(self):
        with tempfile.TemporaryDirectory() as tmp:
            dl = Dauerlauf(
                wurzel=tmp,
                zyklen=1,
                befehle=[("nichts", _py("pass"))],
                register=os.path.join(tmp, "lauf_register.md"),
            )
            bericht = dl.lauf()
            self.assertEqual(len(bericht["verbessert"]["kombi"]), 10)
            self.assertTrue(
                os.path.exists(os.path.join(tmp, "sai", "core", "kombi", "INDEX.json"))
            )

    def test_verbessern_ist_idempotent_nie_wieder_anfassen(self):
        with tempfile.TemporaryDirectory() as tmp:
            dl = Dauerlauf(
                wurzel=tmp,
                zyklen=2,
                befehle=[("nichts", _py("pass"))],
                register=os.path.join(tmp, "lauf_register.md"),
            )
            bericht = dl.lauf()
            self.assertEqual(len(bericht["verbessert"]["kombi"]), 10)
            self.assertEqual(len(bericht["verbessert"]["clis"]), 0)


class BindungTest(unittest.TestCase):
    def test_max_zyklen_gebunden(self):
        with tempfile.TemporaryDirectory() as tmp:
            dl = Dauerlauf(
                wurzel=tmp,
                zyklen=10_000,
                befehle=[("nichts", _py("pass"))],
                register=os.path.join(tmp, "lauf_register.md"),
            )
            self.assertLessEqual(dl._zyklen, MAX_ZYKLEN)
            dl_endlos = Dauerlauf(
                wurzel=tmp,
                endlos=True,
                befehle=[("nichts", _py("pass"))],
                register=os.path.join(tmp, "lauf_register.md"),
            )
            self.assertEqual(dl_endlos._zyklen, MAX_ZYKLEN)

    def test_timeout_gebunden(self):
        with self.assertRaises(ValueError):
            Dauerlauf(timeout=0)
        with self.assertRaises(ValueError):
            Dauerlauf(timeout=MAX_TIMEOUT + 1)

    def test_standard_befehle_vollstaendig(self):
        namen = [name for name, _ in standard_befehle()]
        self.assertEqual(
            namen,
            [
                "tests",
                "cell_cloud",
                "chain_manager",
                "wert_pfad",
                "side_chain_bridge",
                "historie",
                "jettons",
                "cell_kette",
                "frontend",
                "charts",
                "tesserakt",
                "autopilot_plan",
                "autopilot_bau",
                "qc_sektionen",
                "multi_cli_deploy",
                "jk_takt",
                "manifest",
            ],
        )
        self.assertEqual(REGISTER_KOPF.count("|"), 12)


if __name__ == "__main__":
    unittest.main()
