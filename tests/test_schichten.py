"""Tests für das Schichten-Modell (sai/core/schichten.py).

Abgleich gegen dual_abhaengigkeit/schichten_uebersicht.md und die fünf
schicht_*.md-Dateien: 5 Schichten, jede eigen ⟷ fremd, Port dazwischen,
Adapter pro Fremd-Seite, Schicht 2 und 5 gefüllt (nacharbeiten → erledigt).
"""

import unittest

from sai.core.schichten import (
    DIREKT,
    EIGEN,
    FREMD,
    MAX_EINTRAGE,
    Schicht,
    SchichtenWerk,
    alle_schichten,
)


class SchichtenTest(unittest.TestCase):
    def setUp(self):
        self.werk = SchichtenWerk()

    def test_fuenf_schichten_mit_namen(self):
        namen = [self.werk.schicht(n).name for n in range(1, 6)]
        self.assertEqual(
            namen,
            ["Codesprachen", "Funktionen", "Login / Connect", "KI", "Erfinder / Urheber"],
        )

    def test_ports_satzgetreu(self):
        ports = [self.werk.schicht(n).port for n in range(1, 6)]
        self.assertEqual(
            ports,
            ["CodePort", "FunktionsPort", "AuthPort / ConnectPort", "KIPort", "UrheberPort"],
        )

    def test_schicht_1_codesprachen(self):
        s = self.werk.schicht(1)
        self.assertEqual(s.eigen, ("SAI (Super Autonomous Intelligence)",))
        self.assertEqual(s.fremd, ("CSS", "FunC", "HTML", "Python", "Tact", "Tolk"))
        self.assertEqual(s.durchreiche("Python"), ("CodePort", "PythonAdapter"))
        self.assertEqual(s.durchreiche("Tact"), ("CodePort", "TactAdapter"))

    def test_schicht_2_funktionen_gefuellt(self):
        s = self.werk.schicht(2)
        self.assertEqual(len(s.eigen), 11)
        self.assertEqual(len(s.fremd), 8)
        self.assertIn("genesis_start()", s.eigen)
        self.assertIn("apy_anpassung()", s.eigen)
        self.assertIn("ton_connect_session()", s.fremd)
        self.assertIn("crypto_sign()", s.fremd)
        self.assertEqual(
            s.durchreiche("telegram_auth()"),
            ("FunktionsPort", "TelegramAuthAdapter"),
        )

    def test_schicht_3_login_connect(self):
        s = self.werk.schicht(3)
        self.assertEqual(s.eigen, ("SAI Connect", "SAI Login"))
        self.assertEqual(s.fremd, ("TON Connect", "Telegram Login"))
        self.assertEqual(
            s.durchreiche("Telegram Login"),
            ("AuthPort / ConnectPort", "TelegramAuthAdapter"),
        )
        self.assertEqual(
            s.durchreiche("TON Connect"),
            ("AuthPort / ConnectPort", "TONConnectAdapter"),
        )
        self.assertEqual(s.adapter_fuer("SAI Login"), "SAIAuthAdapter")

    def test_schicht_4_ki(self):
        s = self.werk.schicht(4)
        self.assertEqual(s.eigen, ("SAI (= eAI)",))
        self.assertEqual(s.fremd, ("Cocoon (TON)",))
        self.assertEqual(s.durchreiche("Cocoon (TON)"), ("KIPort", "CocoonAdapter"))
        self.assertEqual(s.adapter_fuer("SAI (= eAI)"), "SAIKIAdapter")

    def test_schicht_5_erfinder_urheber(self):
        s = self.werk.schicht(5)
        self.assertEqual(len(s.eigen), 14)
        self.assertEqual(len(s.fremd), 8)
        self.assertIn("Dualer Motor R ⟷ M", s.eigen)
        self.assertIn("Heilung ≡ CI/CD-Pipeline", s.eigen)
        self.assertEqual(s.durchreiche("TON"), ("UrheberPort", "UrheberVermerk"))
        self.assertEqual(s._fremd["HTML · CSS"][1], "W3C / Berners-Lee")

    def test_alle_schichten_gefuellt_kein_nacharbeiten(self):
        self.assertEqual(self.werk.nacharbeiten(), ())
        for s in alle_schichten():
            self.assertTrue(s.voll(), f"Schicht {s.nummer} nicht gefüllt")

    def test_durchreiche_unbekannt_gibt_nichts(self):
        self.assertIsNone(self.werk.durchreiche(1, "Fortran"))
        self.assertIsNone(self.werk.durchreiche(9, "Python"))
        self.assertIsNone(self.werk.durchreiche(4, "SAI"))

    def test_registriere_idempotent_gebunden(self):
        s = self.werk.schicht(1)
        anzahl = len(s.fremd)
        self.assertFalse(s.registriere(FREMD, "Python", "PythonAdapter"))
        self.assertEqual(len(s.fremd), anzahl)
        self.assertTrue(s.registriere(FREMD, "Solidity", "SolidityAdapter"))
        self.assertEqual(len(s.fremd), anzahl + 1)
        eigen = self.werk.schicht(4)
        for i in range(MAX_EINTRAGE):
            eigen.registriere(EIGEN, f"eigen_{i}")
        self.assertFalse(eigen.registriere(EIGEN, "ueberlauf"))

    def test_pruefe_heil_und_verletzung(self):
        self.assertEqual(self.werk.pruefe(), [])
        self.assertTrue(self.werk.puls()["heil"])
        self.werk.schicht(3)._fremd["Telegram Login"] = ("", "Telegram")
        verletzungen = self.werk.pruefe()
        self.assertEqual(len(verletzungen), 1)
        self.assertIn("Schicht 3", verletzungen[0])
        self.assertIn("Telegram Login", verletzungen[0])
        puls = self.werk.puls()
        self.assertFalse(puls["heil"])
        self.assertFalse(puls["schichten"][3])
        self.assertTrue(puls["schichten"][1])

    def test_registrierte_fremd_ohne_adapter_wird_gemeldet(self):
        self.werk.registriere(1, FREMD, "Rust")
        verletzungen = self.werk.pruefe()
        self.assertTrue(any("Rust" in v for v in verletzungen))
        self.assertFalse(self.werk.puls()["heil"])

    def test_als_dict_und_uebersicht(self):
        daten = self.werk.als_dict()
        self.assertEqual(len(daten), 5)
        self.assertTrue(daten["5"]["voll"])
        self.assertEqual(daten["4"]["fremd"], ["Cocoon (TON)"])
        text = self.werk.uebersicht()
        for begriff in ("Codesprachen", "Funktionen", "Login / Connect", "KI",
                        "Erfinder / Urheber", "Port dazwischen", "SAI"):
            self.assertIn(begriff, text)
        self.assertIn("Alle 5 Schichten gefüllt", text)

    def test_eigen_ohne_angabe_bekommt_direkt(self):
        s = Schicht(9, "Test", "TestPort")
        s.registriere(EIGEN, "eins")
        self.assertEqual(s.adapter_fuer("eins"), DIREKT)


if __name__ == "__main__":
    unittest.main()
