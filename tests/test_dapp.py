"""Tests für die dApp (index.html) — Sicht-Garantie: USER ⟷ ADMIN (dual, parallel)."""

import pathlib
import re
import unittest

INDEX = pathlib.Path(__file__).resolve().parent.parent / "index.html"


class SichtGarantieTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX.read_text(encoding="utf-8")

    def test_sicht_schalter_vorhanden(self):
        self.assertIn('id="sichtKnopf"', self.html)
        self.assertIn("Sicht: USER", self.html)

    def test_start_ist_immer_user_sicht(self):
        self.assertIn('sichtSetzen("USER")', self.html)
        self.assertIn('var sicht = "USER";', self.html)

    def test_admin_wird_entfernt_nicht_nur_versteckt(self):
        self.assertIn("removeChild(adminBereich)", self.html)
        self.assertNotIn('<section data-admin="1" style="display:none"', self.html)

    def test_admin_bereich_markiert(self):
        self.assertIn('<section data-admin="1">', self.html)
        self.assertIn("data-admin-anchor", self.html)

    def test_admin_funktionen_nur_im_admin_bereich(self):
        m = re.search(r'<section data-admin="1">.*?</section>', self.html, re.S)
        self.assertIsNotNone(m)
        admin = m.group(0)
        for funktion in ("admin --start", "bridgekette", "TELEGRAM_BOT_TOKEN", "2-von-2-Multisig"):
            self.assertIn(funktion, admin)

    def test_user_sicht_ohne_admin_funktionen(self):
        user_bereich = re.sub(r'<section data-admin="1">.*?</section>', "", self.html, flags=re.S)
        self.assertNotIn("admin --start", user_bereich)
        self.assertNotIn("bridgekette", user_bereich)
        self.assertNotIn("TELEGRAM_BOT_TOKEN", user_bereich)

    def test_token_wird_nie_gesendet(self):
        self.assertIn("bleibt nur lokal, wird nie gesendet", self.html)
        self.assertNotIn("fetch(\"https://", self.html.replace("https://tonapi.io", "TONAPI"))

    def test_keine_md_renderings(self):
        for md in ("README.md", "umsetzung.md", "kern.md"):
            self.assertNotIn(f'fetch("{md}"', self.html)

    def test_system_funktionen_bleiben_erhalten(self):
        for funktion in ("motorT", "coinBalken", "genesisKetten", "bridgeBloecke", "tvErgebnis"):
            self.assertIn(funktion, self.html)


if __name__ == "__main__":
    unittest.main()
