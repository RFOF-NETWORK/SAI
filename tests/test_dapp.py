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

    def test_keine_token_eingabe(self):
        self.assertNotIn('id="admToken"', self.html)
        self.assertNotIn("fetch(\"https://", self.html.replace("https://tonapi.io", "TONAPI"))

    def test_keine_md_renderings(self):
        for md in ("README.md", "umsetzung.md", "kern.md"):
            self.assertNotIn(f'fetch("{md}"', self.html)

    def test_system_funktionen_bleiben_erhalten(self):
        for funktion in ("motorT", "coinBalken", "genesisKetten", "bridgeBloecke", "tvErgebnis"):
            self.assertIn(funktion, self.html)


class ConnectGateTest(unittest.TestCase):
    """TonConnect-Verbindung ist keine Authentifizierung."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX.read_text(encoding="utf-8")
        cls.skript = re.search(r"<script>(.*)</script>", cls.html, re.S).group(1)

    def test_gate_vorhanden_app_gesperrt(self):
        self.assertIn('id="gate"', self.html)
        self.assertIn('id="app" hidden', self.html)
        self.assertNotIn('id="gateAdresse"', self.html)
        self.assertIn('id="gateVerbinden"', self.html)

    def test_verbindung_ueber_tonconnect(self):
        self.assertIn('src="vendor/tonconnect-ui.min.js"', self.html)
        self.assertIn("new TON_CONNECT_UI.TonConnectUI", self.skript)
        self.assertIn("tonConnect.openModal()", self.skript)
        self.assertIn("tonConnect.onStatusChange(walletStatus", self.skript)
        self.assertNotIn('SPEICHER_SCHLUESSEL = "sai_wallet"', self.skript)
        self.assertIn("startLive();", self.skript)

    def test_admin_anmeldung_deaktiviert(self):
        self.assertIn("Admin-Anmeldung deaktiviert", self.html)
        self.assertNotIn('id="admPruefen"', self.html)
        self.assertNotIn("lokal freigeschaltet", self.skript)

    def test_verbindung_fordert_ton_proof_an(self):
        self.assertIn("setConnectRequestParameters", self.skript)
        self.assertIn("{ tonProof: \"sai-portal-\"", self.skript)

    def test_ton_proof_export_fuer_cli_pruefer(self):
        self.assertIn('id="proofKnopf"', self.html)
        self.assertIn("function proofDatenErzeugen()", self.skript)
        self.assertIn("sai tonconnect --proof-pruefe sai_ton_proof.json", self.skript)
        for schluessel in ("proof:", "publicKey:", "address:", "erwarteteDomain:"):
            self.assertIn(schluessel, self.skript)
        self.assertIn("keinen ton_proof", self.skript)

    def test_admin_rollen_getrennt(self):
        self.assertIn('rolle: "admin"', self.skript)
        self.assertIn('rolle: "ki"', self.skript)
        self.assertIn('rolle: "ki_jetton"', self.skript)
        self.assertIn('o.rolle === "admin"', self.skript)

    def test_ki_adressen_festcodiert(self):
        self.assertIn("UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27", self.html)
        self.assertIn("0:b0bf4d2a1d74d079c07c03bab43422920071fb587cffeda40288f8cfad091cdb", self.html)
        self.assertIn("Herkunft und Deployment nicht verifiziert", self.html)
        self.assertIn("TON-Viewer-Scan über TonAPI", self.html)

    def test_spam_anker_in_dapp(self):
        self.assertIn("0:077f69b0", self.skript)
        self.assertIn("spamPruefe", self.skript)
        self.assertIn("coneticnews-on-telegram7.ton", self.skript)

    def test_websites_nur_im_footer_kein_abschnitt_mehr(self):
        self.assertNotIn("Momentane Website(s)", self.html)
        self.assertIn('<a href="README.md">README.md</a>', self.html)
        self.assertIn('<a href="ReadyPlayerOneTON-SAI.md">ReadyPlayerOneTON-SAI.md</a>', self.html)

    def test_widerstand_bleibt_erhalten(self):
        self.assertIn("app.keeperwallet.com/r/TB8UBJJH", self.html)

    def test_nichts_geloescht_heilung(self):
        for anker in ("motorT", "coinBalken", "genesisKetten", "bridgeBloecke", "tvErgebnis",
                      "gesetz_1_u", "gesetz_10_admin", "gesetz_12_motor", "TB8UBJJH"):
            self.assertIn(anker, self.html)


if __name__ == "__main__":
    unittest.main()
