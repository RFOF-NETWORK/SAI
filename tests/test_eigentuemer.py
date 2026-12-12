"""Tests: Eigentümer + Admin + SAI-Gesetze — festcodiert, kein Konflikt möglich."""

import unittest

from sai.core.eigentuemer import (
    ADMIN_SESSION_DAUER_S,
    GESETZE,
    OWNER,
    PRIMAERER_ADMIN,
    admins,
    gesetze_hashes,
    ist_admin,
    pruefe_gesetze,
    pruefe_session,
    start_session,
)


class EigentuemerTest(unittest.TestCase):
    def test_zwei_adressen_festcodiert(self):
        self.assertEqual(len(OWNER), 2)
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

    def test_nur_owner_ist_admin(self):
        self.assertEqual(len(admins()), 2)
        self.assertTrue(ist_admin("satoramy-on.ton"))
        self.assertTrue(ist_admin("rfof-network-on.ton"))
        self.assertFalse(ist_admin("fremd-on.ton"))

    def test_gesetze_festgeschrieben(self):
        self.assertEqual(len(GESETZE), 12)
        self.assertEqual(pruefe_gesetze(), [])
        self.assertEqual(len(gesetze_hashes()), 12)
        self.assertNotEqual(
            gesetze_hashes()["gesetz_1_u"],
            gesetze_hashes()["gesetz_2_kein_burning"],
        )

    def test_session_nur_fuer_admin(self):
        with self.assertRaises(ValueError):
            start_session("fremd-on.ton", "geheim")
        with self.assertRaises(ValueError):
            start_session("satoramy-on.ton", "")
        session = start_session("satoramy-on.ton", "geheim")
        self.assertEqual(session["dns"], "satoramy-on.ton")
        self.assertEqual(len(session["token"]), 64)

    def test_session_pruefen(self):
        session = start_session("rfof-network-on.ton", "schluessel")
        ok = pruefe_session("rfof-network-on.ton", session["token"], "schluessel")
        self.assertTrue(ok["gueltig"])
        self.assertEqual(ok["rolle"], "admin")
        falsch = pruefe_session("rfof-network-on.ton", "0" * 64, "schluessel")
        self.assertFalse(falsch["gueltig"])
        fremd = pruefe_session("fremd-on.ton", session["token"], "schluessel")
        self.assertFalse(fremd["gueltig"])
        self.assertIn("KEIN ANDERER", fremd["grund"])

    def test_token_gebunden_an_dns_und_gesetze(self):
        s1 = start_session("satoramy-on.ton", "geheim")
        s2 = start_session("rfof-network-on.ton", "geheim")
        self.assertNotEqual(s1["token"], s2["token"])
        self.assertNotEqual(s1["gesetze_hash"], "")
        self.assertEqual(ADMIN_SESSION_DAUER_S, 12 * 3600)
        abgelaufen = pruefe_session(
            "satoramy-on.ton", s1["token"], "geheim", jetzt=ADMIN_SESSION_DAUER_S + 1
        )
        self.assertFalse(abgelaufen["gueltig"])


if __name__ == "__main__":
    unittest.main()
