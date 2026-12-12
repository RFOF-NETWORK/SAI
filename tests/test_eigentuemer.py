"""Tests: Eigentümer + Admin + SAI-Gesetze — festcodiert, kein Konflikt möglich."""

import subprocess
import sys
import unittest

from sai.core.eigentuemer import (
    GESETZE,
    KI_BASIS,
    OWNER,
    PRIMAERER_ADMIN,
    admins,
    extensionen,
    gesetze_hashes,
    ist_admin,
    pruefe_gesetze,
    pruefe_session,
    start_session,
)


class EigentuemerTest(unittest.TestCase):
    def test_vier_adressen_festcodiert(self):
        self.assertEqual(len(OWNER), 4)
        self.assertEqual(OWNER[0]["dns"], "satoramy-on.ton")
        self.assertEqual(
            OWNER[0]["adresse"],
            "UQDk-1Gqc4YIC22LTAAZLxomhkyp-V52B0yaeHgmk3t9Lli6",
        )
        self.assertEqual(OWNER[1]["dns"], "rfof-network-on.ton")
        self.assertEqual(
            OWNER[1]["adresse"],
            "UQBC897o_c95hU1CH0ehymckpE4m1C8wbn0EzMHnJC-_BpKW",
        )
        self.assertEqual(PRIMAERER_ADMIN, "satoramy-on.ton")
        self.assertEqual(OWNER[2]["rolle"], "ki")
        self.assertEqual(OWNER[2]["adresse"], "UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27")
        self.assertEqual(OWNER[2]["basis"], "satoramy-on.ton")
        self.assertEqual(OWNER[3]["rolle"], "ki_jetton")
        self.assertRegex(OWNER[3]["adresse"], r"^0:[0-9a-f]{64}$")
        self.assertEqual(OWNER[3]["basis"], "UQBg9Q1kUBfe5pRgguB5M2XzCSxwaZ0nIXRcovleeh-QSv27")

    def test_nur_owner_ist_admin(self):
        self.assertEqual(len(admins()), 2)
        self.assertTrue(ist_admin("satoramy-on.ton"))
        self.assertTrue(ist_admin("rfof-network-on.ton"))
        self.assertFalse(ist_admin("fremd-on.ton"))
        self.assertFalse(ist_admin(""))
        for e in OWNER:
            if e["rolle"] != "admin":
                self.assertFalse(ist_admin(e["dns"]))

    def test_gesetze_festgeschrieben(self):
        self.assertEqual(len(GESETZE), 12)
        self.assertEqual(pruefe_gesetze(), [])
        self.assertEqual(len(gesetze_hashes()), 12)
        self.assertNotEqual(
            gesetze_hashes()["gesetz_1_u"],
            gesetze_hashes()["gesetz_2_kein_burning"],
        )

    def test_session_ohne_wallet_nachweis_deaktiviert(self):
        for dns in ("satoramy-on.ton", "rfof-network-on.ton", "fremd-on.ton"):
            with self.subTest(dns=dns):
                with self.assertRaisesRegex(RuntimeError, "deaktiviert"):
                    start_session(dns, "selbstgewaehlt")
                for zeit in (None, 0, 100000):
                    ergebnis = pruefe_session(dns, "0" * 64, "selbstgewaehlt", jetzt=zeit)
                    self.assertFalse(ergebnis["gueltig"])
                    self.assertIn("deaktiviert", ergebnis["grund"])

    def test_cli_meldet_keinen_admin_zugriff(self):
        for option in ("--start", "--pruefe"):
            ergebnis = subprocess.run(
                [sys.executable, "-m", "sai", "admin", option, "--dns", "satoramy-on.ton",
                 "--schluessel", "beliebig", "--token", "0" * 64],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(ergebnis.returncode, 0)
            self.assertIn("deaktiviert", ergebnis.stdout)
            self.assertNotIn("Admin-Zugriff bestätigt", ergebnis.stdout)


    def test_extensionen_ohne_admin_rechte(self):
        ext = extensionen()
        self.assertEqual(len(ext), 2)
        self.assertEqual({e["rolle"] for e in ext}, {"ki", "ki_jetton"})
        for e in ext:
            self.assertIn("nicht verifiziert", e["notiz"])
            self.assertTrue(all(e["adresse"] != a["adresse"] for a in admins()))
            self.assertNotIn(e["adresse"], [a["adresse"] for a in admins()])
        self.assertEqual(KI_BASIS, "satoramy-on.ton")


if __name__ == "__main__":
    unittest.main()
