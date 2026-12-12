"""Motor-Blockkette und Ausführung des registrierten CLI-Netzes."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from sai.core import ki_block

ROOT = Path(__file__).resolve().parent.parent


class KIBlockTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / "cli", self.root / "cli")
        self.ledger = self.root / "ki" / "motor-bloecke.json"

    def test_lauf_formeln_verbindung_und_idempotenz(self):
        erster, neu = ki_block.lauf(self.root, "github:123")
        self.assertTrue(neu)
        self.assertEqual(erster["status"], "OK")
        self.assertEqual(erster["reward"], {"basis": 9, "exponent": 1})
        self.assertEqual(erster["menge_u"], {"basis": 9, "exponent": 1})
        self.assertEqual(len(erster["clis"]), 8)
        namen = sorted(c["name"] for c in erster["clis"])
        self.assertEqual([c["name"] for c in erster["clis"]], namen[1:] + namen[:1])
        gleicher, neu = ki_block.lauf(self.root, "github:123")
        self.assertFalse(neu)
        self.assertEqual(gleicher, erster)
        zweiter, neu = ki_block.lauf(self.root, "github:124")
        self.assertTrue(neu)
        self.assertEqual(zweiter["vorher_hash"], erster["hash"])
        self.assertEqual(zweiter["reward"], {"basis": 9, "exponent": 2})
        self.assertEqual(zweiter["menge_u"], {"basis": 9, "exponent": 3})
        self.assertEqual([c["name"] for c in zweiter["clis"]], namen[3:] + namen[:3])
        self.assertEqual(len(ki_block.lade_kette(self.ledger)), 2)

    def test_geaendertes_cli_wird_nicht_ausgefuehrt(self):
        ziel = self.root / "cli" / "kern.py"
        marker = self.root / "ausgefuehrt"
        ziel.write_text(f"open({str(marker)!r}, 'w').write('x')\n", encoding="utf-8")
        block, _ = ki_block.lauf(self.root, "test:1")
        self.assertEqual(block["status"], "FEHLER")
        self.assertEqual(next(c for c in block["clis"] if c["name"] == "kern")["status"], "HASH_FEHLER")
        self.assertFalse(marker.exists())
        self.assertEqual(ki_block.lade_kette(self.ledger)[0], block)

    def test_cli_fehler_und_timeout_werden_protokolliert(self):
        with patch("sai.core.ki_block.subprocess.run", side_effect=subprocess.TimeoutExpired("cli", 15)):
            block, _ = ki_block.lauf(self.root, "timeout")
        self.assertEqual(block["status"], "FEHLER")
        self.assertTrue(all(cli["status"] == "TIMEOUT" for cli in block["clis"]))
        ki_block.pruefe_kette([block])

    def test_cli_exitcode_wird_protokolliert(self):
        ziel = self.root / "cli" / "kern.py"
        ziel.write_text("raise SystemExit(7)\n", encoding="utf-8")
        index_pfad = self.root / "cli" / "INDEX.json"
        index = json.loads(index_pfad.read_text(encoding="utf-8"))
        index["kern"]["sha256"] = hashlib.sha256(ziel.read_bytes()).hexdigest()
        index_pfad.write_text(json.dumps(index), encoding="utf-8")
        block, _ = ki_block.lauf(self.root, "exit")
        self.assertEqual(block["status"], "FEHLER")
        self.assertEqual(next(c for c in block["clis"] if c["name"] == "kern")["status"], "EXIT_7")

    def test_manipulierte_formel_und_hashkette_werden_abgelehnt(self):
        erster, _ = ki_block.lauf(self.root, "eins")
        zweiter, _ = ki_block.lauf(self.root, "zwei")
        zweiter["menge_u"]["exponent"] = 4
        zweiter["hash"] = ki_block.block_hash(zweiter)
        self.ledger.write_text(json.dumps([erster, zweiter]), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Formel"):
            ki_block.lauf(self.root, "drei")
        self.assertEqual(len(json.loads(self.ledger.read_text())), 2)

    def test_ungueltige_registry_und_sperre_schlagen_sichtbar_fehl(self):
        (self.root / "cli" / "INDEX.json").write_text('{"../evil": {}}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Registry-Eintrag"):
            ki_block.lauf(self.root, "test")
        self.assertFalse(self.ledger.exists())
        sperre = self.root / "ki" / ".motor-lock"
        self.assertFalse(sperre.exists())
        sperre.mkdir()
        with self.assertRaisesRegex(ValueError, "Sperre"):
            ki_block.lauf(self.root, "test")
        sperre.rmdir()

    def test_cli_und_pruefung(self):
        befehl = [sys.executable, "-m", "sai", "ki-block", "--wurzel", str(self.root)]
        lauf = subprocess.run(befehl + ["--lauf-id", "cli:1"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(lauf.returncode, 0, lauf.stderr)
        self.assertIn("R=9^1", lauf.stdout)
        pruefung = subprocess.run(befehl + ["--pruefe"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(pruefung.returncode, 0, pruefung.stderr)


if __name__ == "__main__":
    unittest.main()
