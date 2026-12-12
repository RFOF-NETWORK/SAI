"""Tests zum Seiten-Status — SAI 0, Blockhoehen, Werte je Coin/Chain/LP in Euro."""

import json
import os
import tempfile
import unittest
from fractions import Fraction

from sai.core.seiten import (
    COIN_DER_CHAIN,
    LP_ANZAHL,
    NICHT_GEPAART,
    REFERENZ_USDT_EUR,
    bericht,
    drucke,
    readme_aktualisieren,
    wert_kette,
)

from sai.core import U


class WertKetteTest(unittest.TestCase):
    def test_genesis_block_0_hat_supply_1u(self):
        wert = wert_kette(0)
        self.assertEqual(wert["block"], 0)
        self.assertEqual(wert["supply_u"], U)

    def test_supply_exakt_plus_1_pro_block(self):
        wert = wert_kette(23)
        self.assertEqual(wert["block"], 23)
        self.assertEqual(wert["supply_u"], 24 * U)

    def test_usdt_ist_lock_25_prozent(self):
        wert = wert_kette(3)
        self.assertEqual(wert["usdt"], 4 * U * Fraction(25, 100))

    def test_eur_skaliert_mit_referenzkurs(self):
        wert = wert_kette(3)
        self.assertEqual(wert["eur"], wert["usdt"] * Fraction(92, 100))
        self.assertEqual(wert["eur"], wert["usdt"] * REFERENZ_USDT_EUR)


class BerichtTest(unittest.TestCase):
    def setUp(self):
        self.basis = tempfile.mkdtemp()

    def test_fallback_ohne_historie_genesis(self):
        b = bericht(self.basis)
        self.assertFalse(b["sai0_laeuft"])
        self.assertEqual(len(b["ketten"]), 9)
        self.assertTrue(all(k["block"] == 0 for k in b["ketten"]))
        self.assertEqual(b["side_chains"], ["ton", "github"])
        self.assertIn("GENESIS", drucke(b))

    def test_echte_historie_laesst_sai0_laufen(self):
        self.assertEqual(bericht(".").get("sai0_laeuft"), True)

    def test_ketten_c1_bis_c9_mit_coins_sai_0_bis_8(self):
        b = bericht(self.basis)
        self.assertEqual([k["chain"] for k in b["ketten"]], [f"C{k}" for k in range(1, 10)])
        self.assertEqual([k["coin"] for k in b["ketten"]], [f"SAI {i}" for i in range(0, 9)])
        self.assertEqual(COIN_DER_CHAIN[1], "SAI 0")
        self.assertEqual(COIN_DER_CHAIN[9], "SAI 8")

    def test_lps_18_und_nicht_gepaart(self):
        b = bericht(self.basis)
        self.assertEqual(b["lps"], LP_ANZAHL)
        self.assertEqual(b["lps"], 18)
        self.assertEqual(len(b["lp_liste"]), 18)
        self.assertIn("LP(SAI 0/USDT)", b["lp_liste"])
        self.assertIn("LP(SAI 8/GRAM)", b["lp_liste"])
        self.assertEqual(b["nicht_gepaart"], ["SAI 9", "SAI 10"])

    def test_sai10_dual_verschränkt_ton_und_github(self):
        b = bericht(self.basis)
        self.assertIn("TON", b["sai10"]["ton"])
        self.assertIn("GitHub", b["sai10"]["github"])
        self.assertIn("kein Markt-Feed", b["referenz"]["hinweis"])

    def test_eur_kurs_konfigurierbar(self):
        b = bericht(self.basis, usdt_eur=Fraction(1))
        kette = b["ketten"][0]
        self.assertEqual(kette["eur"], kette["usdt"])

    def test_drucke_enthält_wesentliche_zeilen(self):
        b = bericht(".")
        text = drucke(b)
        self.assertIn("LÄUFT", text)
        self.assertIn("SAI 0", text)
        self.assertIn("LP(SAI 0/USDT)", text)
        self.assertIn("Referenz", text)
        self.assertIn("SAI 10", text)
        self.assertIn("GESAMT", text)


class ReadmeLiveTest(unittest.TestCase):
    """LIVE-BLÖCKE: README-Matrix, GESAMT-Zeile und Grafik folgen den echten Ketten."""

    README = """# T

| Ebene | Chain(s) | Coin(s) | Block (jetzt) | Supply | LPs | Zustand |
|-------|----------|---------|---------------|--------|-----|---------|
| SAI 0 | C1 | SAI 0 | 4 | 5u | LP | LÄUFT |
| SAI 0 | C2 | SAI 1 | 4 | 5u | LP | LÄUFT |
| SAI 0 | C3 | SAI 2 | 0 | 1u | LP | LÄUFT |
| SAI 0 | C4 | SAI 3 | 0 | 1u | LP | LÄUFT |
| SAI 0 | C5 | SAI 4 | 0 | 1u | LP | LÄUFT |
| SAI 0 | C6 | SAI 5 | 0 | 1u | LP | LÄUFT |
| SAI 0 | C7 | SAI 6 | 0 | 1u | LP | LÄUFT |
| SAI 0 | C8 | SAI 7 | 0 | 1u | LP | LÄUFT |
| SAI 0 | C9 | SAI 8 | 0 | 1u | LP | LÄUFT |

**GESAMT (SAI 0–8): 8 Blöcke · 16u · USDT 2,50e-44 · EUR 2,30e-44** · nicht gepaart.

```text
  C1 SAI 0 │████ 4
  C2 SAI 1 │████ 4
  C3 SAI 2 │ 0
  C4 SAI 3 │ 0
  C5 SAI 4 │ 0
  C6 SAI 5 │ 0
  C7 SAI 6 │ 0
  C8 SAI 7 │ 0
  C9 SAI 8 │ 0
           └──────────────────────────────
            9 Genesis (1u) + -1 Änderungs-/Neu-Blöcke = 8
```
"""

    def setUp(self):
        self.basis = tempfile.mkdtemp()
        with open(os.path.join(self.basis, "README.md"), "w", encoding="utf-8") as d:
            d.write(self.README)
        index = {
            "side_chains": ["ton", "github"],
            "ketten": {
                "C1": {"coin": "SAI 0", "bloecke": 7, "spitze": "a" * 64},
                "C2": {"coin": "SAI 1", "bloecke": 3, "spitze": "b" * 64},
                "C3": {"coin": "SAI 2", "bloecke": 0, "spitze": "-"},
                "C4": {"coin": "SAI 3", "bloecke": 0, "spitze": "-"},
                "C5": {"coin": "SAI 4", "bloecke": 0, "spitze": "-"},
                "C6": {"coin": "SAI 5", "bloecke": 0, "spitze": "-"},
                "C7": {"coin": "SAI 6", "bloecke": 0, "spitze": "-"},
                "C8": {"coin": "SAI 7", "bloecke": 0, "spitze": "-"},
                "C9": {"coin": "SAI 8", "bloecke": 0, "spitze": "-"},
            },
        }
        os.makedirs(os.path.join(self.basis, "historie"))
        with open(os.path.join(self.basis, "historie", "INDEX.json"), "w", encoding="utf-8") as d:
            json.dump(index, d)

    def test_blockzahlen_folgen_den_ketten(self):
        live = readme_aktualisieren(self.basis)
        self.assertTrue(live["aktualisiert"])
        self.assertEqual(live["bloecke"]["C1"], 7)
        text = open(os.path.join(self.basis, "README.md"), encoding="utf-8").read()
        self.assertIn("| SAI 0 | C1 | SAI 0 | 7 | 8u |", text)
        self.assertIn("| SAI 0 | C2 | SAI 1 | 3 | 4u |", text)
        self.assertIn("**GESAMT (SAI 0–8): 10 Blöcke · 19u ·", text)
        self.assertIn("│███████ 7", text)
        self.assertIn("│███ 3", text)
        self.assertIn("+ 1 Änderungs-/Neu-Blöcke = 10", text)

    def test_idempotent(self):
        readme_aktualisieren(self.basis)
        nochmal = readme_aktualisieren(self.basis)
        self.assertFalse(nochmal["aktualisiert"])

    def test_ohne_readme_neutral(self):
        import shutil
        leer = tempfile.mkdtemp()
        self.assertEqual(readme_aktualisieren(leer), {"aktualisiert": False, "grund": "kein README"})

    def test_zuletzt_verankert_zeile(self):
        kette = [{"nummer": 0, "zeit": "2026-12-12T14:00:00Z", "hash": "a" * 64},
                 {"nummer": 1, "zeit": "2026-12-12T15:48:14Z", "hash": "b" * 64}]
        with open(os.path.join(self.basis, "historie", "kette_C1.json"), "w", encoding="utf-8") as d:
            json.dump(kette, d)
        live = readme_aktualisieren(self.basis)
        self.assertEqual(live["verankert"], "2026-12-12T15:48:14Z")
        text = open(os.path.join(self.basis, "README.md"), encoding="utf-8").read()
        self.assertIn("**Zuletzt verankert:** 2026-12-12T15:48:14Z (UTC)", text)
        self.assertIn("echte Block-Zeit aus C1\u2013C9", text)
        nochmal = readme_aktualisieren(self.basis)
        self.assertFalse(nochmal["aktualisiert"])
        text2 = open(os.path.join(self.basis, "README.md"), encoding="utf-8").read()
        self.assertEqual(text2.count("**Zuletzt verankert:**"), 1)

    def test_verankert_zeile_wird_nur_aktualisiert(self):
        kette = [{"nummer": 0, "zeit": "2026-12-12T14:00:00Z", "hash": "a" * 64},
                 {"nummer": 1, "zeit": "2026-12-12T16:30:00Z", "hash": "b" * 64}]
        with open(os.path.join(self.basis, "historie", "kette_C1.json"), "w", encoding="utf-8") as d:
            json.dump(kette, d)
        readme_aktualisieren(self.basis)
        kette[1]["zeit"] = "2026-12-12T17:00:00Z"
        with open(os.path.join(self.basis, "historie", "kette_C1.json"), "w", encoding="utf-8") as d:
            json.dump(kette, d)
        readme_aktualisieren(self.basis)
        text = open(os.path.join(self.basis, "README.md"), encoding="utf-8").read()
        self.assertIn("**Zuletzt verankert:** 2026-12-12T17:00:00Z (UTC)", text)
        self.assertEqual(text.count("**Zuletzt verankert:**"), 1)


if __name__ == "__main__":
    unittest.main()
