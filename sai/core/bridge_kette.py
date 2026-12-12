"""Bridge-Kette — der erste ECHTE Bridge-Vorgang, verkettet und nachweisbar.

Satzgetreu (ReadyPlayerOneTON-SAI.md, REGEL 1–5):
  REGEL 1: jede Bewegung SAI 0 → SAI 10 wird auf SAI 0 GELOCKT (nie verbrannt)
  REGEL 2: Rückweg erst, wenn SAI 10 den Gegenwert bestätigt
  REGEL 3: SAI 10 hat KEINEN eigenen Supply — reine 1:1-Abbildung der Locks
  REGEL 4: SAI 9 und SAI 10 werden nicht gepaart
  REGEL 5: nur SAI 0–8 werden gepaart (18 Paare)

Die Kette lebt in bridge/REGISTER.json — außerhalb von GitHub nachweisbar,
SHA-256-verkettet ab Genesis (nummer 0, "Genesis — 0 Vorgänge"), dual
verschränkt mit den Historie-Ketten: der Vorgang läuft auf SAI 0 (Lock) und
wird auf SAI 10 abgebildet, gleichzeitig, parallel.
"""

import hashlib
import json
import os
from datetime import datetime, timezone
from fractions import Fraction

from sai.core import U
from sai.core.side_chain import Bridge

REGISTER_ORDNER = "bridge"
REGISTER_DATEI = "REGISTER.json"
MAX_VORGAENGE = 4096
GENESIS_HASH = "0" * 64


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


class BridgeKette:
    """Die eine Bridge SAI 0 ⟷ SAI 10 als KETTE — jeder Vorgang ein Block."""

    def __init__(self, wurzel: str = ".") -> None:
        self.wurzel = wurzel
        self.pfad = os.path.join(wurzel, REGISTER_ORDNER, REGISTER_DATEI)
        self.bridge = Bridge()
        self.bloecke: list[dict] = []

    def lade(self) -> list[dict]:
        if os.path.exists(self.pfad):
            with open(self.pfad, encoding="utf-8") as d:
                daten = json.load(d)
            self.bloecke = daten.get("bloecke", [])
        elif not self.bloecke:
            self.bloecke = [self._genesis()]
        return self.bloecke

    def _genesis(self) -> dict:
        block = {
            "nummer": 0,
            "zeit": "-",
            "richtung": "genesis",
            "coin": "SAI 10",
            "menge": "0",
            "vorgaenge": 0,
            "locked": "0",
            "abbildung": "0",
            "vorher_hash": GENESIS_HASH,
        }
        block["hash"] = _sha({k: v for k, v in block.items() if k != "hash"})
        return block

    def _speichere(self) -> None:
        os.makedirs(os.path.join(self.wurzel, REGISTER_ORDNER), exist_ok=True)
        with open(self.pfad, "w", encoding="utf-8") as d:
            json.dump({"bloecke": self.bloecke}, d, ensure_ascii=False, indent=1, sort_keys=True)

    def _haenge_an(self, richtung: str, coin: int, menge: Fraction) -> dict:
        if len(self.bloecke) >= MAX_VORGAENGE:
            raise ValueError(f"Kette voll (MAX_VORGAENGE={MAX_VORGAENGE})")
        vorher = self.bloecke[-1]
        block = {
            "nummer": vorher["nummer"] + 1,
            "zeit": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "richtung": richtung,
            "coin": f"SAI {coin}",
            "menge": str(menge),
            "vorgaenge": self.bridge.vorgaenge,
            "locked": str(self.bridge.locked_gesamt()),
            "abbildung": str(self.bridge.abbildung_gesamt()),
            "vorher_hash": vorher["hash"],
        }
        block["hash"] = _sha({k: v for k, v in block.items() if k != "hash"})
        self.bloecke.append(block)
        return block

    def vorgang_out(self, coin: int, menge: Fraction) -> dict:
        """REGEL 1 + 3: Lock auf SAI 0, 1:1-Abbildung auf SAI 10 — als Block."""
        self.lade()
        self.bridge.bridge_out(coin, menge)
        return self._haenge_an("out", coin, menge)

    def vorgang_in(self, coin: int, menge: Fraction) -> dict:
        """REGEL 2: Rückweg nur bei bestätigtem Gegenwert — als Block."""
        self.lade()
        self.bridge.bridge_in(coin, menge)
        return self._haenge_an("in", coin, menge)

    def pruefe(self) -> list[str]:
        """Verkettung + REGEL 3 (Abbildung ≡ Locks 1:1) — Nachweis."""
        fehler: list[str] = []
        self.lade()
        if self.bloecke[0]["vorher_hash"] != GENESIS_HASH:
            fehler.append("Kette beginnt nicht an der Genesis (0*64)")
        for nr, block in enumerate(self.bloecke):
            if block["nummer"] != nr:
                fehler.append(f"Block {nr}: Nummer {block['nummer']} falsch")
            ohne = {k: v for k, v in block.items() if k != "hash"}
            if _sha(ohne) != block["hash"]:
                fehler.append(f"Block {nr}: Hash falsch")
            if nr and block["vorher_hash"] != self.bloecke[nr - 1]["hash"]:
                fehler.append(f"Block {nr}: Verkettung gebrochen")
        if not self.bridge.ist_abbildung_treu():
            fehler.append("REGEL 3 verletzt: Abbildung ≠ Locks")
        return fehler

    def status(self) -> dict:
        self.lade()
        locks: dict[int, Fraction] = {}
        abbildung: dict[int, Fraction] = {}
        for block in self.bloecke[1:]:
            coin = int(block["coin"].split()[1])
            menge = Fraction(block["menge"])
            if block["richtung"] == "out":
                locks[coin] = locks.get(coin, Fraction(0)) + menge
                abbildung[coin] = abbildung.get(coin, Fraction(0)) + menge
            elif block["richtung"] == "in":
                abbildung[coin] = abbildung.get(coin, Fraction(0)) - menge
                locks[coin] = locks.get(coin, Fraction(0)) - menge
        treu = all(abbildung.get(c, Fraction(0)) == locks.get(c, Fraction(0)) for c in range(0, 10))
        return {
            "vorgaenge": len(self.bloecke) - 1,
            "locked": sum(locks.values(), Fraction(0)),
            "abbildung": sum(abbildung.values(), Fraction(0)),
            "treu": treu,
            "spitze": self.bloecke[-1]["hash"],
        }

    def erster_echter_vorgang(self) -> dict:
        """Der ERSTE echte Bridge-Vorgang: 1u SAI 0 (Genesis-Menge) wird auf
        SAI 0 gelockt und 1:1 auf SAI 10 abgebildet (REGEL 1 + 3) — idempotent:
        läuft nur, wenn die Kette noch bei Genesis steht."""
        self.lade()
        if len(self.bloecke) > 1:
            return {"ausgefuehrt": False, "grund": "erster Vorgang existiert bereits", "status": self.status()}
        block = self.vorgang_out(0, U)
        self._speichere()
        return {"ausgefuehrt": True, "block": block, "status": self.status()}
