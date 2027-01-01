"""Tests zur Fertigstellung: Adapter (Schicht 3+4), API, UI, Charts, Persistenz, Tesserakt, Motor-Formeln."""

import json
import tempfile
import unittest
import urllib.request
from fractions import Fraction

from sai.ports import AuthPort, ConnectPort, KIPort
from sai.adapters.local_file import LocalFileStorage
from sai.adapters.sai_auth import SAIAuthAdapter, TelegramAuthAdapter
from sai.adapters.ton_connect import SAIConnectAdapter, TONConnectAdapter
from sai.adapters.cocoon_ki import CocoonAdapter, SAIKIAdapter
from sai.core.api_server import api_server_erzeugen
from sai.core.ui import ANSICHTEN, alle_ansichten, ansicht
from sai.core.charts import Chart, ChartRegistry
from sai.core.persistenz import laden, speichern
from sai.core.cell_cloud import CellCloudEngine
from sai.core.chain_manager import ChainManager
from sai.core.block_producer import produziere_block
from sai.core.motor import FORMELN, DualerMotor
from sai.core.tesserakt import ECKEN, KANTEN, EBENEN, kollaps_fixpunkt, zeichnen


class KetteFormelTest(unittest.TestCase):
    """Selbst-Ausfuehrfaehigkeit je Kette: C1..C9, t*, tonne waehlen ihre Formel."""

    def test_zyklen_ketten_summe(self):
        from sai.core.motor import waehle_formel_fuer_kette
        for k in (1, 2, 3):
            self.assertEqual(waehle_formel_fuer_kette(f"C{k}"), "summe")
        self.assertEqual(waehle_formel_fuer_kette("t_stern"), "summe")

    def test_umfang_ketten_produkt(self):
        from sai.core.motor import waehle_formel_fuer_kette
        for k in range(4, 10):
            self.assertEqual(waehle_formel_fuer_kette(f"C{k}"), "produkt")
        self.assertEqual(waehle_formel_fuer_kette("tonne"), "produkt")

    def test_kette_als_zahl(self):
        from sai.core.motor import waehle_formel_fuer_kette
        self.assertEqual(waehle_formel_fuer_kette(1), "summe")
        self.assertEqual(waehle_formel_fuer_kette(9), "produkt")

    def test_unbekannte_kette(self):
        from sai.core.motor import waehle_formel_fuer_kette
        with self.assertRaises(KeyError):
            waehle_formel_fuer_kette("chain_99")


class AuthAdapterTest(unittest.TestCase):
    """Schicht 3 — eigen SAI Login ⟷ fremd Telegram Login (AuthPort)."""

    def test_sai_auth_eigen(self):
        a = SAIAuthAdapter()
        self.assertIsInstance(a, AuthPort)
        with self.assertRaises(NotImplementedError):
            a.login("user", b"geheim")
        with self.assertRaises(NotImplementedError):
            a.token("user", b"geheim")
        self.assertFalse(a.ist_eingeloggt("user"))

    def test_telegram_auth_fremd(self):
        t = TelegramAuthAdapter()
        self.assertIsInstance(t, AuthPort)
        gut = b"id=42&auth_date=1700000000&hash=" + b"a" * 64
        with self.assertRaises(NotImplementedError):
            t.login("tg-user", gut)
        self.assertFalse(t.ist_eingeloggt("tg-user"))


class ConnectAdapterTest(unittest.TestCase):
    """Schicht 3 — eigen SAI Connect ⟷ fremd TON Connect (ConnectPort)."""

    def test_sai_connect_eigen(self):
        c = SAIConnectAdapter()
        self.assertIsInstance(c, ConnectPort)
        self.assertTrue(c.connect("ports/AuthPort"))
        self.assertFalse(c.connect("ohne-slash"))
        self.assertFalse(c.connect(""))

    def test_ton_connect_fremd(self):
        c = TONConnectAdapter()
        self.assertIsInstance(c, ConnectPort)
        adresse = "U" + "Q" + "A" * 46
        with self.assertRaises(NotImplementedError):
            c.connect(adresse)
        self.assertFalse(c.ist_verbunden(adresse))


class KIAdapterTest(unittest.TestCase):
    """Schicht 4 — eigen SAI (= eAI) ⟷ fremd Cocoon (KIPort)."""

    def test_sai_ki_heilt(self):
        ki = SAIKIAdapter()
        self.assertIsInstance(ki, KIPort)
        self.assertEqual(ki.verbessere("81 Paare sind 9+36+36"), "81 Charts sind 9+36+36")
        self.assertEqual(ki.generation("81 Paare · 11 Jettons"), "81 Charts · 10 Jettons")
        self.assertEqual(ki.generation("heil"), "heil")

    def test_cocoon_fremd(self):
        c = CocoonAdapter()
        self.assertIsInstance(c, KIPort)
        self.assertEqual(c.verbessere("x"), "x")
        self.assertEqual(c.protokoll("x"), "cocoon::x")


class ApiServerTest(unittest.TestCase):
    """HTTP-API nach fullstack/backend/api_endpoints.md — nur Loopback."""

    @classmethod
    def setUpClass(cls):
        cls.server = api_server_erzeugen()
        cls.thread_url = f"http://127.0.0.1:{cls.server.server_address[1]}"
        import threading

        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def _get(self, pfad: str):
        with urllib.request.urlopen(self.thread_url + pfad, timeout=5) as antwort:
            return antwort.status, json.loads(antwort.read().decode())

    def _post(self, pfad: str, daten: dict):
        anfrage = urllib.request.Request(
            self.thread_url + pfad,
            data=json.dumps(daten).encode(),
            method="POST",
        )
        with urllib.request.urlopen(anfrage, timeout=5) as antwort:
            return antwort.status, json.loads(antwort.read().decode())

    def test_status_chains_ki(self):
        code, daten = self._get("/api/status")
        self.assertEqual(code, 200)
        self.assertEqual(daten["chains"], 9)
        code, chains = self._get("/api/chains")
        self.assertEqual(code, 200)
        self.assertEqual(len(chains), 9)
        code, chain3 = self._get("/api/chains/3")
        self.assertEqual(code, 200)
        self.assertIn("80°", chain3["sektor"])
        code, ki = self._get("/api/ki")
        self.assertEqual(code, 200)
        self.assertEqual(ki["rate"], "9^t")

    def test_chain_blocks_und_coins(self):
        code, blocks = self._get("/api/chains/1/blocks")
        self.assertEqual(code, 200)
        self.assertEqual(blocks["chain"], 1)
        self.assertGreaterEqual(len(blocks["bloecke"]), 1)
        self.assertTrue(blocks["bloecke"][0]["genesis"])
        code, coins = self._get("/api/chains/1/coins")
        self.assertEqual(code, 200)
        self.assertIn("25% Supply", coins["coins"]["split"])

    def test_lock_unite_und_rent(self):
        code, unite = self._post("/api/coins/1/lock/unite", {})
        self.assertEqual(code, 200)
        self.assertEqual(unite["nutzbar"], "1/4")
        self.assertTrue(unite["simulation"])
        self.assertFalse(unite["durchgefuehrt"])
        code, rent = self._post("/api/coins/1/rent", {"zyklus": 1})
        self.assertEqual(code, 200)
        self.assertEqual(rent["modus"], "100%")
        self.assertEqual(rent["modus_ziel"], "reward")
        self.assertTrue(rent["simulation"])
        self.assertFalse(rent["gestartet"])
        code, rent2 = self._post("/api/coins/1/rent", {"zyklus": 2})
        self.assertEqual(code, 200)
        self.assertEqual(rent2["modus"], "100%")
        self.assertEqual(rent2["modus_ziel"], "speicher")
        code, rent3 = self._post("/api/coins/2/rent", {"zyklus": 3})
        self.assertEqual(code, 200)
        self.assertEqual(rent3["modus"], "50/50")
        self.assertEqual(rent3["modus_ziel"], "reward_und_speicher")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self._post("/api/coins/1/rent", {"zyklus": 4})
        self.assertEqual(ctx.exception.code, 400)
        code, acc = self._get("/api/ki/acceleration")
        self.assertEqual(code, 200)
        self.assertEqual(acc["erste"], str(8 * 9**9))

    def test_rewards_crossover_charts(self):
        code, r = self._get("/api/rewards")
        self.assertEqual(code, 200)
        self.assertEqual(r["crossover_t_stern"], 2)
        code, charts = self._get("/api/charts")
        self.assertEqual(code, 200)
        self.assertEqual(charts["total"], 118)
        code, singles = self._get("/api/charts/single")
        self.assertEqual(code, 200)
        self.assertEqual(len(singles), 10)
        code, lp = self._get("/api/charts/lp")
        self.assertEqual(code, 200)
        self.assertEqual(len(lp), 54)

    def test_tonne_genesis_user_mode(self):
        code, tonne = self._get("/api/tonne")
        self.assertEqual(code, 200)
        self.assertEqual(tonne["tonne"], "9")
        code, genesis = self._get("/api/genesis")
        self.assertEqual(len(genesis), 9)
        code, user = self._post("/api/user/mode", {"modus": "VERMIETER"})
        self.assertEqual(code, 200)
        self.assertEqual(user["modus"], "VERMIETER")
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self._post("/api/user/mode", {"modus": "HACKER"})
        self.assertEqual(cm.exception.code, 400)

    def test_tonconnect_info(self):
        code, daten = self._get("/api/tonconnect")
        self.assertEqual(code, 200)
        self.assertIn("POST /api/tonconnect/proof", daten["endpoint"])

    def test_tonconnect_proof_gueltig(self):
        import base64
        import os
        import time
        from sai.core import ed25519
        from sai.core import ton_proof
        seed = os.urandom(32)
        pub = ed25519.publikumsschluessel(seed)
        ts = int(time.time())
        nachricht = ton_proof.nachricht_bauen(ts, "sai-portal.ton", "api-test")
        code, daten = self._post("/api/tonconnect/proof", {
            "proof": {
                "timestamp": str(ts),
                "domain": {"value": "sai-portal.ton"},
                "signature": base64.b64encode(ed25519.sign(seed, nachricht)).decode(),
                "payload": "api-test",
            },
            "publicKey": pub.hex(),
            "address": "",
            "erwarteteDomain": "sai-portal.ton",
        })
        self.assertEqual(code, 200)
        self.assertTrue(daten["ok"], daten["grund"])

    def test_tonconnect_proof_gefaelscht(self):
        import base64
        import os
        import time
        from sai.core import ed25519
        from sai.core import ton_proof
        seed = os.urandom(32)
        pub = ed25519.publikumsschluessel(seed)
        ts = int(time.time())
        nachricht = ton_proof.nachricht_bauen(ts, "sai-portal.ton", "api-test")
        code, daten = self._post("/api/tonconnect/proof", {
            "proof": {
                "timestamp": str(ts),
                "domain": {"value": "sai-portal.ton"},
                "signature": base64.b64encode(ed25519.sign(seed, nachricht)).decode(),
                "payload": "GEFAELSCHT",
            },
            "publicKey": pub.hex(),
        })
        self.assertEqual(code, 200)
        self.assertFalse(daten["ok"])

    def test_tonconnect_proof_ungueltiges_json(self):
        anfrage = urllib.request.Request(
            self.thread_url + "/api/tonconnect/proof",
            data=b"kein json",
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(anfrage, timeout=5)
        self.assertEqual(cm.exception.code, 400)

    def test_unbekannter_pfad_404(self):
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self._get("/api/geheim")
        self.assertEqual(cm.exception.code, 404)

    def test_nur_loopback(self):
        from sai.core.api_server import BIND_HOST

        self.assertEqual(BIND_HOST, "127.0.0.1")


class UiTest(unittest.TestCase):
    """Die 9 Frontend-Specs als Renderer."""

    def test_neun_ansichten(self):
        self.assertEqual(len(ANSICHTEN), 9)
        for name in ANSICHTEN:
            zeilen = ansicht(name)
            self.assertTrue(zeilen[0].startswith("┌"))
            self.assertTrue(zeilen[-1].startswith("└"))

    def test_alle_ansichten_text(self):
        text = alle_ansichten()
        self.assertIn("DASHBOARD", text)
        self.assertIn("UX FLOWS", text)
        self.assertIn("118", text)

    def test_unbekannte_ansicht(self):
        with self.assertRaises(ValueError):
            ansicht("gibts-nicht")


class ChartsTest(unittest.TestCase):
    """Chart-Datenmodell: 81 alt + 37 neu = 118."""

    def test_bilanz(self):
        r = ChartRegistry()
        b = r.bilanz()
        self.assertEqual(b["alt"], 81)
        self.assertEqual(b["neu"], 37)
        self.assertEqual(b["total"], 118)
        self.assertEqual(b["neu_ohne_sai0_single"], 36)

    def test_filter_und_kurse(self):
        r = ChartRegistry()
        self.assertEqual(len(r.filter(typ="single", quelle="81 alt")), 9)
        c = Chart("x", "paar", "SAI 1/USDT", "37 neu")
        c.kurs_hinzu(Fraction(1, 2))
        c.kurs_hinzu(Fraction(3, 2))
        d = c.als_dict()
        self.assertEqual(d["kurs_letzter"], "3/2")
        with self.assertRaises(ValueError):
            c.kurs_hinzu(Fraction(0))

    def test_json_export(self):
        r = ChartRegistry()
        daten = json.loads(r.als_json())
        self.assertEqual(len(daten), 118)


class PersistenzTest(unittest.TestCase):
    """Cell-Cloud-Zustand 1:1 über den StoragePort sichern und laden."""

    def test_kreislauf(self):
        with tempfile.TemporaryDirectory() as wurzel:
            storage = LocalFileStorage(wurzel)
            engine = CellCloudEngine()
            for _ in range(3):
                engine.sperrung()
            engine.miete("user", 18)
            cm = ChainManager()
            cm.chains[1].blocks.append(produziere_block(1, 1, "1.0", 1, "zelle"))
            speichern(engine, cm, storage, "z.json")
            engine2, cm2 = laden(storage, "z.json")
            self.assertEqual(engine2.pool, engine.pool)
            self.assertEqual(engine2.sperrungen, 3)
            self.assertEqual(engine2.eigen("user"), engine.eigen("user"))
            self.assertEqual(len(cm2.chains[1].blocks), len(cm.chains[1].blocks))

    def test_eigentum_faellt_nie_nach_laden(self):
        with tempfile.TemporaryDirectory() as wurzel:
            storage = LocalFileStorage(wurzel)
            engine = CellCloudEngine()
            engine.sperrung()
            engine.miete("u", 9)
            vorher = engine.eigen("u")
            speichern(engine, ChainManager(), storage)
            engine2, _ = laden(storage)
            self.assertEqual(engine2.eigen("u"), vorher)


class MotorFormelTest(unittest.TestCase):
    """Beide Spec-Formeln erhalten: Σ9^t und u·9^(t(t+1)/2) in u."""

    def test_formeln_erhalten(self):
        self.assertEqual(FORMELN, ("summe", "produkt"))

    def test_summe_ist_standard(self):
        m = DualerMotor()
        self.assertEqual(m.formel, "summe")
        m.laufe(3)
        self.assertEqual(m.menge_u, 9 + 9 + 81 + 729)
        self.assertTrue(m.supply_faellt_nie())

    def test_produktformel(self):
        m = DualerMotor(formel="produkt")
        m.laufe(3)
        self.assertEqual(m.menge_u, 9 ** 6)
        self.assertTrue(m.supply_faellt_nie())

    def test_unbekannte_formel(self):
        with self.assertRaises(ValueError):
            DualerMotor(formel="etwas anderes")


class FormelSelbstwahlTest(unittest.TestCase):
    """Selbst-Ausführfähigkeit ohne User: der Kontext wählt die Formel (deterministisch)."""

    def test_zyklen_kontext_waehlt_summe(self):
        from sai.core.motor import waehle_formel
        self.assertEqual(waehle_formel("zyklen"), "summe")
        self.assertEqual(waehle_formel("Kompakt"), "summe")

    def test_menge_kontext_waehlt_produkt(self):
        from sai.core.motor import waehle_formel
        self.assertEqual(waehle_formel("menge"), "produkt")
        self.assertEqual(waehle_formel("superexponentiell"), "produkt")

    def test_unbekannter_kontext_und_bindung(self):
        from sai.core.motor import MAX_KONTEXT, waehle_formel
        with self.assertRaises(KeyError):
            waehle_formel("etwas anderes")
        with self.assertRaises(ValueError):
            waehle_formel("x" * (MAX_KONTEXT + 1))

    def test_motor_laeuft_mit_gewaehlter_formel_ohne_user(self):
        from sai.core.motor import waehle_formel
        m = DualerMotor(formel=waehle_formel("supply"))
        m.laufe(2)
        self.assertEqual(m.menge_u, 9 ** 3)
        self.assertTrue(m.supply_faellt_nie())


class TesseraktTest(unittest.TestCase):
    """Tesserakt 4D nach ordner/dimensionen.md."""

    def test_struktur(self):
        self.assertEqual(len(ECKEN), 16)
        self.assertEqual(len(KANTEN), 32)
        self.assertEqual(EBENEN, ("xy", "xz", "xt", "yz", "yt", "zt"))
        self.assertEqual(kollaps_fixpunkt(), "4D = 5D & 5D = 3D → Fixpunkt: 4D (Tesserakt)")

    def test_zeichnen_gebunden(self):
        bild = zeichnen({"xt": 0.5, "zt": 0.3})
        zeilen = bild.split("\n")
        self.assertEqual(len(zeilen), 17)
        self.assertTrue(all(len(z) == 33 for z in zeilen))

    def test_rotation_rotationssymmetrisch_deterministisch(self):
        self.assertEqual(zeichnen({"xy": 0.7}), zeichnen({"xy": 0.7}))
        with self.assertRaises(ValueError):
            zeichnen({"ww": 1.0})


if __name__ == "__main__":
    unittest.main()
