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
    GENESIS_HASH,
    MAX_HEILPULSE,
    MAX_TIMEOUT,
    MAX_ZYKLEN,
    Dauerlauf,
    REGISTER_KOPF,
    interaktions_hash,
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


class InteraktionTest(unittest.TestCase):
    def test_jede_interaktion_hat_hash_und_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            register = os.path.join(tmp, "lauf_register.md")
            dl = Dauerlauf(wurzel=tmp, befehle=[("eins", _py("print('eins')"))], register=register)
            dl.laufe_befehl(1, "eins", _py("print('eins')"))
            zeilen = [z for z in open(register, encoding="utf-8").read().splitlines() if z.startswith("|")]
            daten = [z for z in zeilen if not z.startswith("| Zeit") and not z.startswith("|---")]
            teile = daten[0].strip("|").split("|")
            self.assertEqual(len(teile), 7)
            inter_id, inter_hash = teile[-2].strip(), teile[-1].strip()
            self.assertTrue(inter_id.startswith("i-") and len(inter_id) == 14)
            self.assertEqual(len(inter_hash), 64)
            name = teile[2].strip().split(" (`", 1)[0]
            kern = teile[2].strip().split("(`", 1)[-1].rsplit("`)", 1)[0]
            soll = interaktions_hash(GENESIS_HASH, teile[0].strip(), int(teile[1]), name, kern, teile[3].strip(), int(teile[4]))
            self.assertEqual(inter_hash, soll)
            self.assertEqual(dl.pruefe_register(), [])

    def test_interaktions_kette_verkettet_ab_genesis(self):
        with tempfile.TemporaryDirectory() as tmp:
            register = os.path.join(tmp, "lauf_register.md")
            dl = Dauerlauf(wurzel=tmp, befehle=[("eins", _py("print('eins')")), ("zwei", _py("print('zwei')"))], register=register)
            dl.laufe_befehl(1, "eins", _py("print('eins')"))
            dl.laufe_befehl(1, "zwei", _py("print('zwei')"))
            hashes = [
                z.strip().strip("|").split("|")[-1].strip()
                for z in open(register, encoding="utf-8")
                if z.startswith("|") and not z.startswith("| Zeit") and not z.startswith("|---")
            ]
            self.assertEqual(len(hashes), 2)
            self.assertNotEqual(hashes[0], hashes[1])
            self.assertEqual(dl.pruefe_register(), [])

    def test_kette_laeuft_ueber_prozesse_weiter(self):
        with tempfile.TemporaryDirectory() as tmp:
            register = os.path.join(tmp, "lauf_register.md")
            eins = Dauerlauf(wurzel=tmp, befehle=[], register=register)
            eins.laufe_befehl(1, "eins", _py("print('eins')"))
            zweites = Dauerlauf(wurzel=tmp, befehle=[], register=register)
            zweites.laufe_befehl(1, "zwei", _py("print('zwei')"))
            self.assertEqual(zweites.pruefe_register(), [])

    def test_veraenderte_zeile_wird_gemeldet(self):
        with tempfile.TemporaryDirectory() as tmp:
            register = os.path.join(tmp, "lauf_register.md")
            dl = Dauerlauf(wurzel=tmp, befehle=[], register=register)
            dl.laufe_befehl(1, "eins", _py("print('eins')"))
            text = open(register, encoding="utf-8").read().replace("| OK |", "| FEHLER |", 1)
            open(register, "w", encoding="utf-8").write(text)
            fehler = dl.pruefe_register()
            self.assertEqual(len(fehler), 1)
            self.assertIn("Hash falsch", fehler[0])

    def test_alte_zeilen_bleiben_erhalten_und_werden_uebergangen(self):
        with tempfile.TemporaryDirectory() as tmp:
            register = os.path.join(tmp, "lauf_register.md")
            legacy = "| 2025-01-01T00:00:00Z | 1 | alt | OK | 5 |\n"
            with open(register, "w", encoding="utf-8") as f:
                f.write(REGISTER_KOPF + legacy)
            dl = Dauerlauf(wurzel=tmp, befehle=[], register=register)
            dl.laufe_befehl(1, "neu", _py("print('neu')"))
            text = open(register, encoding="utf-8").read()
            self.assertIn(legacy, text)
            self.assertEqual(dl.pruefe_register(), [])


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
                "bridge_kette",
                "eigentuemer",
                "telegram_bot",
                "tonviewer",
                "historie",
                "verzahnung",
                "seiten_status",
                "jettons",
                "cell_kette",
                "frontend",
                "charts",
                "tesserakt",
                "autopilot_plan",
                "autopilot_bau",
                "qc_sektionen",
                "qc_papier_roh",
                "multi_cli_deploy",
                "jk_takt",
                "manifest",
            ],
        )
        self.assertEqual(REGISTER_KOPF.count("|"), 16)


if __name__ == "__main__":
    unittest.main()
