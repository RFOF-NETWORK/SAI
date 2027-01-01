"""Tests für ton_proof — der echte Wallet-Besitznachweis (TonConnect-Protokoll)."""

import base64
import os
import struct
import unittest

from sai.core import ed25519, eigentuemer, ton_proof
from sai.adapters import tonviewer


def _proof_fuer(seed: bytes, timestamp: int, domain: str, payload: str) -> dict:
    """Ein vollständiges Connect-Ergebnis erzeugen — wie es eine echte Wallet liefert."""
    pub = ed25519.publikumsschluessel(seed)
    nachricht = ton_proof.nachricht_bauen(timestamp, domain, payload)
    signatur = ed25519.sign(seed, nachricht)
    return {
        "proof": {
            "timestamp": str(timestamp),
            "domain": {"value": domain, "timeBuffer": 300},
            "signature": base64.b64encode(signatur).decode("ascii"),
            "payload": payload,
        },
        "publicKey": pub.hex(),
        "address": "",
    }


class NachrichtBauenTest(unittest.TestCase):
    def test_exakte_protokollform(self):
        n = ton_proof.nachricht_bauen(1673343913, "example.com", "hallo")
        erwartung = (
            b"\xff\xffton-connect"
            + struct.pack(">I", 1673343913)
            + struct.pack(">I", 11)
            + b"example.com"
            + struct.pack(">I", 5)
            + b"hallo"
        )
        self.assertEqual(n, erwartung)
        self.assertEqual(n[:13], b"\xff\xffton-connect")

    def test_leerer_payload_und_umlaut_domain(self):
        n = ton_proof.nachricht_bauen(1, "sai.ton", "")
        self.assertEqual(
            n,
            b"\xff\xffton-connect"
            + struct.pack(">I", 1)
            + struct.pack(">I", 7)
            + b"sai.ton"
            + struct.pack(">I", 0),
        )
        n2 = ton_proof.nachricht_bauen(2, "sätzer.ton", "x")
        self.assertEqual(n2[21:21 + len("sätzer.ton".encode())], "sätzer.ton".encode())

    def test_timestamp_bereich(self):
        with self.assertRaises(ValueError):
            ton_proof.nachricht_bauen(-1, "a", "b")
        with self.assertRaises(ValueError):
            ton_proof.nachricht_bauen(1 << 32, "a", "b")


class ProofPruefenTest(unittest.TestCase):
    JETZT = 1_700_000_000

    def test_gueltiger_proof_bestand_vollstaendig(self):
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "sai-portal.ton", "sai-einloggen")
        e = ton_proof.proof_pruefen(
            daten["proof"], daten["publicKey"], jetzt=self.JETZT,
        )
        self.assertTrue(e["ok"], e["grund"])
        self.assertEqual(e["payload"], "sai-einloggen")

    def test_veraenderte_signatur_faehlt(self):
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "sai-portal.ton", "p")
        raw = bytearray(base64.b64decode(daten["proof"]["signature"]))
        raw[0] ^= 1
        daten["proof"]["signature"] = base64.b64encode(bytes(raw)).decode()
        e = ton_proof.proof_pruefen(daten["proof"], daten["publicKey"], jetzt=self.JETZT)
        self.assertFalse(e["ok"])
        self.assertIn("ed25519", e["grund"])

    def test_veraenderter_payload_faehlt(self):
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "sai-portal.ton", "p")
        daten["proof"]["payload"] = "gefaelscht"
        e = ton_proof.proof_pruefen(daten["proof"], daten["publicKey"], jetzt=self.JETZT)
        self.assertFalse(e["ok"])

    def test_fremder_schluessel_faehlt(self):
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "sai-portal.ton", "p")
        daten["publicKey"] = ed25519.publikumsschluessel(os.urandom(32)).hex()
        e = ton_proof.proof_pruefen(daten["proof"], daten["publicKey"], jetzt=self.JETZT)
        self.assertFalse(e["ok"])

    def test_zeitfenster_abgelaufen(self):
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "sai-portal.ton", "p")
        e = ton_proof.proof_pruefen(daten["proof"], daten["publicKey"], jetzt=self.JETZT + 301)
        self.assertFalse(e["ok"])
        e2 = ton_proof.proof_pruefen(
            daten["proof"], daten["publicKey"], jetzt=self.JETZT + 300,
        )
        self.assertTrue(e2["ok"], e2["grund"])

    def test_domain_bindung(self):
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "boese-seite.ton", "p")
        e = ton_proof.proof_pruefen(
            daten["proof"], daten["publicKey"],
            erwartete_domain="sai-portal.ton", jetzt=self.JETZT,
        )
        self.assertFalse(e["ok"])
        self.assertIn("Domain", e["grund"])

    def test_fehlerhafte_eingaben_nie_eine_ausnahme(self):
        e = ton_proof.proof_pruefen({}, "")
        self.assertFalse(e["ok"])
        e = ton_proof.proof_pruefen("kein dict", "")
        self.assertFalse(e["ok"])
        e = ton_proof.proof_pruefen({"timestamp": "x", "domain": "d", "signature": "AA", "payload": ""}, "zz")
        self.assertFalse(e["ok"])
        seed = os.urandom(32)
        daten = _proof_fuer(seed, self.JETZT, "d.ton", "p")
        daten["proof"]["signature"] = "###"
        e = ton_proof.proof_pruefen(daten["proof"], daten["publicKey"], jetzt=self.JETZT)
        self.assertFalse(e["ok"])
        daten["proof"]["signature"] = base64.b64encode(b"\0" * 63).decode()
        e = ton_proof.proof_pruefen(daten["proof"], daten["publicKey"], jetzt=self.JETZT)
        self.assertFalse(e["ok"])
        e = ton_proof.proof_pruefen(
            daten["proof"], "0" * 64, jetzt=self.JETZT,
        )
        self.assertFalse(e["ok"])


class AdminBindungTest(unittest.TestCase):
    """Gesetz 10: nur die zwei festcodierten Owner-Admins; KI niemals."""

    def test_owner_adresse_bindet_und_ist_admin(self):
        seed = os.urandom(32)
        owner = eigentuemer.admins()[0]["adresse"]
        daten = _proof_fuer(seed, 1_700_000_000, "sai-portal.ton", "admin-login")
        daten["address"] = owner
        e = ton_proof.proof_pruefen(
            daten["proof"], daten["publicKey"], wallet_adresse=daten["address"],
            erwartete_adresse=owner, jetzt=1_700_000_000,
        )
        self.assertTrue(e["ok"], e["grund"])
        self.assertTrue(e["admin"])

    def test_fremde_adresse_faehlt_bei_binding(self):
        seed = os.urandom(32)
        owner = eigentuemer.admins()[0]["adresse"]
        daten = _proof_fuer(seed, 1_700_000_000, "sai-portal.ton", "admin-login")
        daten["address"] = "UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27"
        e = ton_proof.proof_pruefen(
            daten["proof"], daten["publicKey"], wallet_adresse=daten["address"],
            erwartete_adresse=owner, jetzt=1_700_000_000,
        )
        self.assertFalse(e["ok"])

    def test_ki_adresse_hat_niemals_admin_rechte(self):
        seed = os.urandom(32)
        ki = eigentuemer.extensionen()[0]["adresse"]
        self.assertFalse(ton_proof.ist_admin_adresse(ki))
        daten = _proof_fuer(seed, 1_700_000_000, "sai-portal.ton", "ki-login")
        daten["address"] = ki
        e = ton_proof.proof_pruefen(
            daten["proof"], daten["publicKey"], wallet_adresse=ki, jetzt=1_700_000_000,
        )
        self.assertTrue(e["ok"], e["grund"])
        self.assertFalse(e["admin"])

    def test_admin_adressen_alle_bekannt(self):
        self.assertEqual(len(eigentuemer.admins()), 2)
        for a in eigentuemer.admins():
            self.assertTrue(ton_proof.ist_admin_adresse(a["adresse"]))
        self.assertFalse(ton_proof.ist_admin_adresse(""))
        self.assertFalse(ton_proof.ist_admin_adresse("0:" + "0" * 64))


class RohformBindungTest(unittest.TestCase):
    def test_admin_adresse_in_rohform_erkannt(self):
        roh = tonviewer.rohform(eigentuemer.admins()[0]["adresse"])
        self.assertIsNotNone(roh)
        self.assertTrue(ton_proof.ist_admin_adresse(roh))

    def test_schluessel_und_signatur_helfer(self):
        pub = ed25519.publikumsschluessel(os.urandom(32))
        self.assertEqual(ton_proof.schluessel_aus_hex(pub.hex()), pub)
        self.assertIsNone(ton_proof.schluessel_aus_hex("zz"))
        self.assertIsNone(ton_proof.schluessel_aus_hex("ab" * 31))
        self.assertIsNone(ton_proof.signatur_aus_base64("###"))
        self.assertEqual(len(ton_proof.signatur_aus_base64(base64.b64encode(b"\0" * 64).decode())), 64)


if __name__ == "__main__":
    unittest.main()
