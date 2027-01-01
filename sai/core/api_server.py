"""HTTP-API — 1:1 nach fullstack/backend/api_endpoints.md, Stdlib (http.server).

  Bind NUR auf 127.0.0.1 (Loopback) — nie öffentlich erreichbar.
  Endpoints: /api/status · /api/chains · /api/chains/:id · /api/chains/:id/blocks ·
             /api/chains/:id/coins · /api/coins/:id · /api/coins/:id/lock ·
             POST /api/coins/:id/lock/unite · POST /api/coins/:id/rent ·
             /api/rewards · /api/rewards/pow · /api/rewards/pos ·
             /api/crossover · /api/ki · /api/ki/rate · /api/ki/acceleration ·
             /api/charts · /api/charts/single|pairs|lp · /api/genesis · /api/tonne ·
             /api/user · POST /api/user/mode · /api/tonconnect ·
             POST /api/tonconnect/proof (ton_proof offline prüfen)
  Unbekannte Pfade → 404. Bounded Body (max. 4096 Bytes).
"""

import json
from fractions import Fraction
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from sai.core.chain_manager import ChainManager
from sai.core.charts import ChartRegistry
from sai.core.coin_regel_engine import Coin, apply_coin_rule
from sai.core.crossover import finde_t_stern
from sai.core.ki_rate_engine import beschleunigung, zweite_beschleunigung
from sai.core.konstanten import TONNE, U, BASIS_APY
from sai.core.lock_manager import LockManager
from sai.core.reward_engine import apy, reward_rate

BIND_HOST = "127.0.0.1"
USER_MODI = ("BEOBACHTER", "VERMIETER")


def _fractions_obj(obj: object) -> object:
    if isinstance(obj, Fraction):
        return str(obj)
    raise TypeError(f"nicht JSON-serialisierbar: {type(obj)!r}")


def status_daten() -> dict[str, object]:
    return {
        "ki": "LÄUFT",
        "rate_t9": str(reward_rate(9)),
        "supply_pro_chain_t3": "48.427.562u",
        "supply_total_t3": f"{9 * 48427562}u",
        "chains": 9,
        "sektor_grad": 40,
    }


def chains_daten() -> list[dict[str, object]]:
    cm = ChainManager()
    return [
        {
            "id": k,
            "sektor": f"{c.sektor_start}°–{c.sektor_ende}°",
            "genesis": str(c.genesis),
            "supply_n0": str(cm.supply_chain(k, 0)),
            "bloecke": len(c.blocks),
        }
        for k, c in cm.chains.items()
    ]


def chain_blocks(k: int) -> dict[str, object]:
    c = ChainManager().chains[k]
    return {
        "chain": k,
        "sektor": f"{c.sektor_start}°–{c.sektor_ende}°",
        "bloecke": c.blocks,
    }


def chain_coins(k: int) -> dict[str, object]:
    return {"chain": k, "coins": coin_daten()}


def lock_unite(k: int) -> dict[str, object]:
    coin = Coin()
    lock = LockManager()
    apply_coin_rule(coin, Fraction(1), lock)
    return {
        "chain": k,
        "unite": "12,5%A + 12,5%B -> 25% vereint",
        "nutzbar": str(coin.vereint_lock()),
        "simulation": True,
        "durchgefuehrt": False,
    }


def coin_rent(k: int, zyklus: int) -> dict[str, object]:
    lock = LockManager()
    modus = lock.vermietung_modus(zyklus)
    return {
        "chain": k,
        "zyklus": zyklus,
        "modus": modus,
        "modus_ziel": lock.vermietung_ziel(zyklus),
        "simulation": True,
        "gestartet": False,
    }


def coin_daten() -> dict[str, object]:
    lock = LockManager()
    return {
        "split": "25% Supply · 25% Price · 2×12,5% LOCK · 12,5% PoW · 12,5% PoS",
        "lock_aktiv": lock.aktiv,
        "lock_abwechselnd": lock.ist_abwechselnd(4),
        "vermietung_modi": ("100%", "100%", "50/50"),
    }


def rewards_daten() -> dict[str, object]:
    return {
        "pow": [str(reward_rate(t)) for t in range(1, 8)],
        "pos_apy_zyklus1": str(apy(1)),
        "basis_apy": str(BASIS_APY),
        "crossover_t_stern": finde_t_stern(),
    }


def ki_daten() -> dict[str, object]:
    return {
        "rate": "9^t",
        "beschleunigung_t9": str(beschleunigung(9)),
        "zweite_beschleunigung_t9": str(zweite_beschleunigung(9)),
    }


class SaiApiHandler(BaseHTTPRequestHandler):
    """Nur Loopback. GET-Endpoints + POST /api/user/mode + POST /api/tonconnect/proof."""

    server_version = "SAI/1"

    def log_message(self, fmt: str, *args: object) -> None:
        pass

    def _senden(self, code: int, daten: object) -> None:
        body = json.dumps(daten, ensure_ascii=False, default=_fractions_obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        pfad = self.path.split("?")[0].rstrip("/") or "/"
        teile = [t for t in pfad.split("/") if t]
        registry = ChartRegistry()
        if teile == ["api", "status"]:
            self._senden(200, status_daten())
        elif teile == ["api", "chains"]:
            self._senden(200, chains_daten())
        elif (
            len(teile) == 3 and teile[:2] == ["api", "chains"] and teile[2].isdigit() and 1 <= int(teile[2]) <= 9
        ):
            self._senden(200, chains_daten()[int(teile[2]) - 1])
        elif len(teile) == 4 and teile[:2] == ["api", "chains"] and teile[2].isdigit() and teile[3] == "blocks":
            self._senden(200, chain_blocks(int(teile[2])))
        elif len(teile) == 4 and teile[:2] == ["api", "chains"] and teile[2].isdigit() and teile[3] == "coins":
            self._senden(200, chain_coins(int(teile[2])))
        elif len(teile) == 3 and teile[:2] == ["api", "coins"] and teile[2].isdigit():
            self._senden(200, coin_daten() | {"id": int(teile[2])})
        elif len(teile) == 4 and teile[:2] == ["api", "coins"] and teile[3] == "lock":
            self._senden(200, coin_daten())
        elif teile == ["api", "rewards"]:
            self._senden(200, rewards_daten())
        elif teile == ["api", "rewards", "pow"]:
            self._senden(200, {"formel": "1u·9^t", "werte": [str(reward_rate(t)) for t in range(1, 8)]})
        elif teile == ["api", "rewards", "pos"]:
            self._senden(200, {"formel": "APY @ u = 12,5%", "apy_zyklus1": str(apy(1))})
        elif teile == ["api", "crossover"]:
            self._senden(200, {"t_stern": finde_t_stern(), "regel": "Zunahme > Abnahme"})
        elif teile == ["api", "ki"]:
            self._senden(200, ki_daten())
        elif teile == ["api", "ki", "rate"]:
            self._senden(200, {"formel": "r(t) = 9^t", "t9": str(reward_rate(9))})
        elif teile == ["api", "ki", "acceleration"]:
            self._senden(200, {"erste": str(beschleunigung(9)), "zweite": str(zweite_beschleunigung(9))})
        elif teile == ["api", "charts"]:
            self._senden(200, registry.bilanz())
        elif teile == ["api", "charts", "single"]:
            self._senden(200, [c.als_dict() for c in registry.filter(typ="single")])
        elif teile == ["api", "charts", "pairs"]:
            self._senden(200, [c.als_dict() for c in registry.filter(typ="paar")])
        elif teile == ["api", "charts", "lp"]:
            self._senden(200, [c.als_dict() for c in registry.filter(typ="lp")])
        elif teile == ["api", "genesis"]:
            self._senden(200, [{"chain": k, "genesis": "1u"} for k in range(1, 10)])
        elif teile == ["api", "tonne"]:
            self._senden(200, {"tonne": str(TONNE), "regel": "9u = 1 Tonne = 1 Genesis-Ganzes", "u": str(U)})
        elif teile == ["api", "tonconnect"]:
            self._senden(200, {
                "endpoint": "POST /api/tonconnect/proof",
                "beschreibung": "ton_proof nach dem TonConnect-Protokoll offline prüfen (sai/core/ton_proof.py)",
                "koerper": {"proof": "{timestamp, domain, signature, payload}", "publicKey": "hex",
                            "address": "verbundene Adresse", "erwarteteAdresse": "optional",
                            "erwarteteDomain": "optional"},
            })
        elif teile == ["api", "user"]:
            self._senden(200, {"modus": getattr(self.server, "user_modus", USER_MODI[0]), "modi": USER_MODI})
        else:
            self._senden(404, {"fehler": f"unbekannter Pfad: {pfad}"})

    def do_POST(self) -> None:
        pfad = self.path.split("?")[0].rstrip("/")
        teile = [t for t in pfad.split("/") if t]
        if teile == ["api", "user", "mode"]:
            laenge = min(int(self.headers.get("Content-Length", "0") or 0), 4096)
            try:
                anfrage = json.loads(self.rfile.read(laenge) or b"{}")
            except json.JSONDecodeError:
                self._senden(400, {"fehler": "ungültiges JSON"})
                return
            modus = str(anfrage.get("modus", "")).upper()
            if modus not in USER_MODI:
                self._senden(400, {"fehler": f"Modus muss einer von {USER_MODI} sein"})
                return
            self.server.user_modus = modus
            self._senden(200, {"modus": modus, "ok": True})
        elif teile == ["api", "tonconnect", "proof"]:
            laenge = min(int(self.headers.get("Content-Length", "0") or 0), 4096)
            try:
                anfrage = json.loads(self.rfile.read(laenge) or b"{}")
            except json.JSONDecodeError:
                self._senden(400, {"fehler": "ungültiges JSON"})
                return
            from sai.core import ton_proof as tp
            ergebnis = tp.proof_pruefen(
                anfrage.get("proof", {}),
                str(anfrage.get("publicKey", "")),
                wallet_adresse=str(anfrage.get("address", "")),
                erwartete_adresse=str(anfrage.get("erwarteteAdresse", "")),
                erwartete_domain=str(anfrage.get("erwarteteDomain", "")),
            )
            self._senden(200, ergebnis)
        elif len(teile) == 5 and teile[:2] == ["api", "coins"] and teile[2].isdigit() and teile[3] == "lock" and teile[4] == "unite":
            self._senden(200, lock_unite(int(teile[2])))
        elif len(teile) == 4 and teile[:2] == ["api", "coins"] and teile[2].isdigit() and teile[3] == "rent":
            laenge = min(int(self.headers.get("Content-Length", "0") or 0), 4096)
            try:
                anfrage = json.loads(self.rfile.read(laenge) or b"{}")
            except json.JSONDecodeError:
                self._senden(400, {"fehler": "ungültiges JSON"})
                return
            try:
                zyklus = int(anfrage.get("zyklus", 1))
                self._senden(200, coin_rent(int(teile[2]), zyklus))
            except (TypeError, ValueError):
                self._senden(400, {"fehler": "zyklus muss 1, 2 oder 3 sein"})
        else:
            self._senden(404, {"fehler": f"unbekannter Pfad: {pfad}"})


def api_server_erzeugen(host: str = BIND_HOST, port: int = 0) -> ThreadingHTTPServer:
    """Loopback-Server auf freiem Port (port=0). NIE an 0.0.0.0 binden."""
    server = ThreadingHTTPServer((host, port), SaiApiHandler)
    server.user_modus = USER_MODI[0]
    return server
