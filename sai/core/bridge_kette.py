"""Lokale Bridge-Simulation als hashverkettetes Register; keine On-chain-Transaktionen.

Satzgetreu (ReadyPlayerOneTON-SAI.md, REGEL 1–5):
  REGEL 1: jede Bewegung SAI 0 → SAI 10 wird auf SAI 0 GELOCKT (nie verbrannt)
  REGEL 2: Rückweg erst, wenn SAI 10 den Gegenwert bestätigt
  REGEL 3: SAI 10 hat KEINEN eigenen Supply — reine 1:1-Abbildung der Locks
  REGEL 4: SAI 9 und SAI 10 werden nicht gepaart
  REGEL 5: nur SAI 0–8 werden gepaart (18 Paare)

Das lokale Register `bridge/REGISTER.json` ist ab Genesis SHA-256-verkettet.
Die Einträge simulieren Locks und Abbildungen; sie belegen weder Transaktionen
auf TON noch einen tatsächlichen Gegenwert oder eine externe Bestätigung.
"""

import hashlib
import json
import os
import tempfile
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
        self._datei_hash: str | None = None

    def lade(self) -> list[dict]:
        if self.bloecke:
            return self.bloecke
        if os.path.exists(self.pfad):
            with open(self.pfad, "rb") as d:
                roh = d.read()
            daten = json.loads(roh)
            if not isinstance(daten, dict):
                raise ValueError("Bridge-Register ist kein Objekt")
            bloecke = daten.get("bloecke")
            datei_hash = hashlib.sha256(roh).hexdigest()
        else:
            bloecke = [self._genesis()]
            datei_hash = None
        bridge = self._replay(bloecke)
        self.bloecke = bloecke
        self.bridge = bridge
        self._datei_hash = datei_hash
        return self.bloecke

    def _replay(self, bloecke: object) -> Bridge:
        if not isinstance(bloecke, list) or not bloecke or len(bloecke) > MAX_VORGAENGE:
            raise ValueError("Bridge-Register hat eine ungültige Blockliste")
        if bloecke[0] != self._genesis():
            raise ValueError("Bridge-Genesis ist ungültig")
        bridge = Bridge()
        for nr, block in enumerate(bloecke[1:], 1):
            try:
                if not isinstance(block, dict):
                    raise ValueError("Block ist kein Objekt")
                if block["nummer"] != nr or block["vorher_hash"] != bloecke[nr - 1]["hash"]:
                    raise ValueError("Nummer oder Verkettung falsch")
                if block["hash"] != _sha({k: v for k, v in block.items() if k != "hash"}):
                    raise ValueError("Hash falsch")
                coin_text = block["coin"]
                if not isinstance(coin_text, str) or coin_text not in tuple(f"SAI {k}" for k in range(10)):
                    raise ValueError("Coin ungültig")
                coin = int(coin_text[4:])
                menge = Fraction(block["menge"])
                if block["richtung"] == "out":
                    bridge.bridge_out(coin, menge)
                elif block["richtung"] == "in":
                    bridge.bridge_in(coin, menge)
                else:
                    raise ValueError("Richtung ungültig")
                if (block["vorgaenge"] != bridge.vorgaenge or
                        Fraction(block["locked"]) != bridge.locked_gesamt() or
                        Fraction(block["abbildung"]) != bridge.abbildung_gesamt()):
                    raise ValueError("Gespeicherter Zustand stimmt nicht mit den Vorgängen überein")
            except (KeyError, TypeError, ValueError, ArithmeticError) as fehler:
                raise ValueError(f"Bridge-Block {nr}: {fehler}") from fehler
        return bridge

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
        fehler = self.pruefe()
        if fehler:
            raise ValueError("; ".join(fehler))
        ordner = os.path.join(self.wurzel, REGISTER_ORDNER)
        os.makedirs(ordner, exist_ok=True)
        sperre = os.path.join(ordner, ".bridge-lock")
        try:
            os.mkdir(sperre)
        except FileExistsError as fehler_sperre:
            raise ValueError("Bridge-Register gesperrt oder Sperre nach Abbruch verblieben") from fehler_sperre
        temp_pfad = None
        try:
            try:
                with open(self.pfad, "rb") as datei:
                    aktuell = hashlib.sha256(datei.read()).hexdigest()
            except FileNotFoundError:
                aktuell = None
            if aktuell != self._datei_hash:
                raise ValueError("Bridge-Register wurde zwischenzeitlich geändert; Vorgang nicht gespeichert")
            roh = json.dumps({"bloecke": self.bloecke}, ensure_ascii=False, indent=1, sort_keys=True).encode("utf-8")
            with tempfile.NamedTemporaryFile(dir=ordner, prefix=".bridge-", delete=False) as datei:
                temp_pfad = datei.name
                datei.write(roh)
            os.replace(temp_pfad, self.pfad)
            self._datei_hash = hashlib.sha256(roh).hexdigest()
        finally:
            if temp_pfad and os.path.exists(temp_pfad):
                os.unlink(temp_pfad)
            os.rmdir(sperre)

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
        if len(self.bloecke) >= MAX_VORGAENGE:
            raise ValueError(f"Kette voll (MAX_VORGAENGE={MAX_VORGAENGE})")
        fehler = self.pruefe()
        if fehler:
            raise ValueError("; ".join(fehler))
        self.bridge.bridge_out(coin, menge)
        return self._haenge_an("out", coin, menge)

    def vorgang_in(self, coin: int, menge: Fraction) -> dict:
        """REGEL 2: Rückweg nur bei bestätigtem Gegenwert — als Block."""
        self.lade()
        if len(self.bloecke) >= MAX_VORGAENGE:
            raise ValueError(f"Kette voll (MAX_VORGAENGE={MAX_VORGAENGE})")
        fehler = self.pruefe()
        if fehler:
            raise ValueError("; ".join(fehler))
        self.bridge.bridge_in(coin, menge)
        return self._haenge_an("in", coin, menge)

    def pruefe(self) -> list[str]:
        """Verkettung + REGEL 3 (Abbildung ≡ Locks 1:1) — Nachweis."""
        fehler: list[str] = []
        try:
            replay = self._replay(self.lade())
        except (ValueError, OSError) as fehler_laden:
            return [str(fehler_laden)]
        if not self.bridge.ist_abbildung_treu():
            fehler.append("REGEL 3 verletzt: Abbildung ≠ Locks")
        if (self.bridge.vorgaenge != replay.vorgaenge or
                any(self.bridge.locks(k) != replay.locks(k) or
                    self.bridge.abbildung(k) != replay.abbildung(k) for k in range(10))):
            fehler.append("Bridge-Zustand stimmt nicht mit dem Register überein")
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
        """Erster simulierter Bridge-Vorgang: 1u SAI 0 (Genesis-Menge) wird auf
        SAI 0 gelockt und 1:1 auf SAI 10 abgebildet (REGEL 1 + 3) — idempotent:
        läuft nur, wenn die Kette noch bei Genesis steht."""
        self.lade()
        if len(self.bloecke) > 1:
            return {"ausgefuehrt": False, "grund": "erster Vorgang existiert bereits", "status": self.status()}
        block = self.vorgang_out(0, U)
        self._speichere()
        return {"ausgefuehrt": True, "block": block, "status": self.status()}
