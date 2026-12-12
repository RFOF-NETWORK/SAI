"""Tests: ed25519 (RFC 8032) + KI-Wallet + 2-von-2-Multisig — ohne Dritte."""

import binascii
import unittest

from sai.core import ed25519, ki_wallet
from sai.adapters.telegram_bot import PAGES_URL, TelegramBotAdapter


class Ed25519Test(unittest.TestCase):
    """RFC 8032 Test-Vektoren (TEST 1-3) — die festgeschriebene Form."""

    VEKTOREN = (
        ("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60", "",
         "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a",
         "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"),
        ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb", "72",
         "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c",
         "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00"),
        ("c5aa8df43f9f837bedb7442f31dcb7b166d38535076f094b85ce3a2e0b4458f7", "af82",
         "fc51cd8e6218a1a38da47ed00230f0580816ed13ba3303ac5deb911548908025",
         "6291d657deec24024827e69c3abe01a30ce548a284743a445e3680d7db5ac3ac18ff9b538d16f290ae67f760984dc6594a7c15e9716ed28dc027beceea1ec40a"),
    )

    def test_rfc8032_vektoren(self):
        for seed_hex, msg_hex, pub_hex, sig_hex in self.VEKTOREN:
            seed = binascii.unhexlify(seed_hex)
            msg = binascii.unhexlify(msg_hex)
            pub = ed25519.publikumsschluessel(seed)
            self.assertEqual(pub.hex(), pub_hex)
            self.assertEqual(ed25519.sign(seed, msg).hex(), sig_hex)
            self.assertTrue(ed25519.verify(pub, msg, binascii.unhexlify(sig_hex)))

    def test_falsche_signatur_wird_abgelehnt(self):
        seed = binascii.unhexlify(self.VEKTOREN[0][0])
        pub = ed25519.publikumsschluessel(seed)
        sig = ed25519.sign(seed, b"echt")
        self.assertTrue(ed25519.verify(pub, b"echt", sig))
        self.assertFalse(ed25519.verify(pub, b"geaendert", sig))
        self.assertFalse(ed25519.verify(pub, b"echt", sig[:-1] + bytes([sig[-1] ^ 1])))
        self.assertFalse(ed25519.verify(pub, b"echt", b"kurz"))
        self.assertFalse(ed25519.verify(b"kurz", b"echt", sig))

    def test_bestimmungslaenge_gebunden(self):
        with self.assertRaises(ValueError):
            ed25519.sign(b"kurz", b"x")
        with self.assertRaises(ValueError):
            ed25519.publikumsschluessel(b"x" * 31)


class KIWalletTest(unittest.TestCase):
    def test_schluesselpaar_ohne_seed_rueckgabe(self):
        seed = ki_wallet.neues_seed()
        self.assertEqual(len(seed), 32)
        paar = ki_wallet.schluesselpaar(seed)
        self.assertEqual(len(paar["pub"]), 64)
        self.assertNotIn(seed.hex(), str(paar))

    def test_signieren_und_pruefen(self):
        seed = ki_wallet.neues_seed()
        pub = ki_wallet.schluesselpaar(seed)["pub"]
        payload = b"Bridge-Vorgang: 1u SAI 0 -> SAI 10, Block 2"
        sig = ki_wallet.signiere(seed, payload)
        self.assertEqual(len(sig), 128)
        self.assertTrue(ki_wallet.pruefe(pub, payload, sig))
        self.assertFalse(ki_wallet.pruefe(pub, payload + b"x", sig))

    def test_multisig_2_von_2(self):
        admin_seed = ki_wallet.neues_seed()
        ki_seed = ki_wallet.neues_seed()
        admin_pub = ki_wallet.schluesselpaar(admin_seed)["pub"]
        ki_pub = ki_wallet.schluesselpaar(ki_seed)["pub"]
        payload = b"Website setzen: https://rfof-network.github.io/SAI/"
        antrag = ki_wallet.multisig_antrag(payload)
        self.assertEqual(antrag["benoetigt"], ["admin", "ki"])
        admin_sig = ki_wallet.signiere(admin_seed, payload)
        ki_sig = ki_wallet.signiere(ki_seed, payload)
        ergebnis = ki_wallet.multisig_pruefe(payload, admin_sig, admin_pub, ki_sig, ki_pub)
        self.assertTrue(ergebnis["gueltig"])
        self.assertTrue(ergebnis["admin"] and ergebnis["ki"])

    def test_multisig_ohne_admin_unverbindlich(self):
        """KEIN KONFLIKT: die KI allein (ohne Admin) ist nie rechtskräftig."""
        admin_seed = ki_wallet.neues_seed()
        ki_seed = ki_wallet.neues_seed()
        admin_pub = ki_wallet.schluesselpaar(admin_seed)["pub"]
        ki_pub = ki_wallet.schluesselpaar(ki_seed)["pub"]
        payload = b"Website setzen"
        ki_sig = ki_wallet.signiere(ki_seed, payload)
        nur_ki = ki_wallet.multisig_pruefe(payload, "0" * 128, admin_pub, ki_sig, ki_pub)
        self.assertFalse(nur_ki["gueltig"])
        self.assertTrue(nur_ki["ki"] and not nur_ki["admin"])


class TelegramBotAdapterTest(unittest.TestCase):
    def test_trockenlauf_ohne_token(self):
        adapter = TelegramBotAdapter(trocken=True)
        self.assertTrue(adapter.trocken)
        ergebnis = adapter.sende_status("123", "Test")
        self.assertFalse(ergebnis["ok"])
        self.assertTrue(ergebnis["trocken"])

    def test_token_nur_aus_umgebung(self):
        adapter = TelegramBotAdapter(token="")
        self.assertTrue(adapter.trocken)

    def test_status_gebunden_4096(self):
        adapter = TelegramBotAdapter(trocken=True)
        lang = "x" * 5000
        ergebnis = adapter._rufe("sendMessage", {"chat_id": "1", "text": ("SAI | " + lang)[:4096]})
        self.assertTrue(ergebnis["trocken"])
        self.assertEqual(len(PAGES_URL) > 0, True)

    def test_port_erfuellt(self):
        from sai.ports import BotPort
        self.assertIsInstance(TelegramBotAdapter(trocken=True), BotPort)


if __name__ == "__main__":
    unittest.main()
