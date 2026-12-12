"""Historie-Kette — jede Datei und jede Veränderung als Block in der Chain ihres Coins.

Satzgetreu: „jede Datei und Veränderung einer Datei in die Blöcke der Chains
der jeweiligen Coins einbauen, die betroffen sind von ihrem jeweiligen Code —
deren Veränderungen nachweisbar bzw. historisch, außerhalb von GitHub, eben in SAI."

  · Zuordnung: Chain(pfad) = (int(sha256(pfad),16) % 9) + 1 → C1..C9, Coin SAI 0..8
    (deterministisch, wie ChainManager.route(θ) = ⌊θ/40°⌋ + 1)
  · Jede Kette beginnt mit Genesis-Block: 1u pro Chain (genesis_9_chains.md)
  · Block = {nummer, zeit, datei, coin, art, vorher, neu, vorher_hash, hash, seiten}
    hash = sha256 über den Block ohne hash; vorher_hash = Hash des Vorgänger-Blocks
  · DUAL PARALLEL: jeder Block trägt ALLE Side Chains gleichzeitig —
    TON (SAI 10 auf TON) ⟷ GitHub (SAI 10 als GitHub-SideChain) —
    gleichzeitig, unterschiedlich, parallel; Register offen für jede
    zukünftige Side Chain (registriere_side_chain).
  · Bridge-Regel 1 (side_chain.py): jede Bewegung wird gelockt, nie verbrannt —
    deshalb bleibt jede Historie erhalten: nichts wird gelöscht, Redundanz ist Potenzial.
  · Idempotent: ohne Veränderung kein Block (nie wieder anfassen).
  · Gebunden: MAX_DATEIEN, MAX_SIDE_CHAINS, MAX_BLOECKE_PRO_KETTE.
"""

import datetime
import hashlib
import json
import os

MAX_DATEIEN = 4096
MAX_SIDE_CHAINS = 64
MAX_BLOECKE_PRO_KETTE = 4096
MAX_ORDNER = 4096
VERZEICHNIS = "historie"
AUSGESCHLOSSEN = (".git", "__pycache__", VERZEICHNIS, ".venv", "node_modules")

SIDE_CHAINS = ("ton", "github")
"""Dual: TON-SideChain und GitHub-SideChain — gleichzeitig, parallel."""

COIN_DER_CHAIN = {k: f"SAI {k - 1}" for k in range(1, 10)}
"""Die 9 Chains C1..C9 tragen die Coins SAI 0..8 (side_chain.py REGEL 5: genau diese 9)."""

ART_NEU = "neu"
ART_AENDERUNG = "aenderung"
ART_ENTFERNT = "entfernt"
ART_GENESIS = "genesis"


def _utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_datei(pfad: str) -> str:
    h = hashlib.sha256()
    with open(pfad, "rb") as d:
        for stueck in iter(lambda: d.read(65536), b""):
            h.update(stueck)
    return h.hexdigest()


def chain_von(pfad: str) -> int:
    """Deterministische Zuordnung Datei → Chain C1..C9 (Coin SAI 0..8)."""
    return int(hashlib.sha256(pfad.encode("utf-8")).hexdigest(), 16) % 9 + 1


def _kanon(block: dict) -> bytes:
    return json.dumps(block, sort_keys=True, ensure_ascii=False).encode("utf-8")


def _block_hash(block: dict) -> str:
    ohne = {k: v for k, v in block.items() if k != "hash"}
    return hashlib.sha256(_kanon(ohne)).hexdigest()


def _genesis_block(coin: str, seiten: tuple[str, ...]) -> dict:
    block = {
        "nummer": 0,
        "zeit": "genesis",
        "datei": "-",
        "coin": coin,
        "art": ART_GENESIS,
        "vorher": "0" * 64,
        "neu": "0" * 64,
        "vorher_hash": "0" * 64,
        "wert": "1u",
        "seiten": {name: "SAI 10" for name in seiten},
    }
    block["hash"] = _block_hash(block)
    return block


def _dateien(wurzel: str) -> list[str]:
    gefunden: list[str] = []
    for basis, ordner, namen in os.walk(wurzel):
        ordner[:] = [o for o in ordner if o not in AUSGESCHLOSSEN]
        for name in sorted(namen):
            if name.endswith((".pyc", ".pyo")):
                continue
            voll = os.path.join(basis, name)
            rel = os.path.relpath(voll, wurzel).replace(os.sep, "/")
            gefunden.append(rel)
            if len(gefunden) >= MAX_DATEIEN:
                return gefunden
    return gefunden


def ordner_hash(pfad: str) -> str:
    """Jeder Ordner hat einen Hash — Merkle über alle Einträge (Datei: sha256, Ordner: rekursiv)."""
    eintraege: list[str] = []
    for name in sorted(os.listdir(pfad)):
        if name in AUSGESCHLOSSEN or name.endswith((".pyc", ".pyo")):
            continue
        voll = os.path.join(pfad, name)
        if os.path.isdir(voll):
            eintraege.append(f"{name}/:{ordner_hash(voll)}")
        else:
            eintraege.append(f"{name}:{_sha256_datei(voll)}")
    return hashlib.sha256("\n".join(eintraege).encode("utf-8")).hexdigest()


def _ordner(wurzel: str) -> list[str]:
    gefunden: list[str] = ["."]
    for basis, ordner, _namen in os.walk(wurzel):
        ordner[:] = [o for o in ordner if o not in AUSGESCHLOSSEN]
        for name in sorted(ordner):
            rel = os.path.relpath(os.path.join(basis, name), wurzel).replace(os.sep, "/")
            gefunden.append(rel)
            if len(gefunden) >= MAX_ORDNER:
                return gefunden
    return gefunden


class Historie:
    """Die SAI-eigene Datei-Historie als 9 Blockketten — außerhalb von GitHub, dual parallel."""

    def __init__(self, wurzel: str = ".", side_chains: tuple[str, ...] | None = None) -> None:
        self.wurzel = wurzel
        self.verzeichnis = os.path.join(wurzel, VERZEICHNIS)
        self.side_chains = list(side_chains or SIDE_CHAINS)
        self._geladen: dict[int, list[dict]] = {}

    def kette_pfad(self, kette: int) -> str:
        return os.path.join(self.verzeichnis, f"kette_C{kette}.json")

    def index_pfad(self) -> str:
        return os.path.join(self.verzeichnis, "INDEX.json")

    def registriere_side_chain(self, name: str) -> bool:
        """Jede zukünftige Side Chain wird nachgetragen und ab jetzt parallel mitgeführt."""
        if not name or len(name) > 64 or name in self.side_chains:
            return False
        if len(self.side_chains) >= MAX_SIDE_CHAINS:
            return False
        self.side_chains.append(name)
        return True

    def lade(self) -> dict[int, list[dict]]:
        self._geladen = {}
        for kette in range(1, 10):
            pfad = self.kette_pfad(kette)
            if os.path.exists(pfad):
                with open(pfad, encoding="utf-8") as d:
                    self._geladen[kette] = json.load(d)
            else:
                self._geladen[kette] = [_genesis_block(COIN_DER_CHAIN[kette], tuple(self.side_chains))]
        return self._geladen

    def _speichere(self) -> None:
        os.makedirs(self.verzeichnis, exist_ok=True)
        for kette, bloecke in self._geladen.items():
            if len(bloecke) > MAX_BLOECKE_PRO_KETTE:
                raise ValueError(f"Kette C{kette} über Gebunden-Regel hinaus")
            with open(self.kette_pfad(kette), "w", encoding="utf-8") as d:
                json.dump(bloecke, d, ensure_ascii=False, indent=1)
        index = {
            "side_chains": list(self.side_chains),
            "ordner": {rel: ordner_hash(os.path.join(self.wurzel, rel)) for rel in _ordner(self.wurzel)},
            "ketten": {
                f"C{k}": {"coin": COIN_DER_CHAIN[k], "bloecke": len(self._geladen[k]),
                          "spitze": self._geladen[k][-1]["hash"]}
                for k in sorted(self._geladen)
            },
        }
        with open(self.index_pfad(), "w", encoding="utf-8") as d:
            json.dump(index, d, ensure_ascii=False, indent=1)

    def letzer_stand(self) -> dict[str, str]:
        stand: dict[str, str] = {}
        for bloecke in self._geladen.values():
            for block in bloecke:
                if block["art"] == ART_GENESIS:
                    continue
                stand[block["datei"]] = block["neu"] if block["art"] != ART_ENTFERNT else ""
        return stand

    def _anhaengen(self, kette: int, datei: str, art: str, vorher: str, neu: str, zeit: str) -> dict:
        vorgaenger = self._geladen[kette][-1]
        block = {
            "nummer": vorgaenger["nummer"] + 1,
            "zeit": zeit,
            "datei": datei,
            "coin": COIN_DER_CHAIN[kette],
            "art": art,
            "vorher": vorher,
            "neu": neu,
            "vorher_hash": vorgaenger["hash"],
            "seiten": {name: "SAI 10" for name in self.side_chains},
        }
        block["hash"] = _block_hash(block)
        self._geladen[kette].append(block)
        return block

    def historisiere(self, zeit: str | None = None) -> dict:
        """Jede Datei prüfen: neu/verändert/entfernt → Block in alle Side Chains (gleichzeitig)."""
        zeit = zeit or _utc()
        self.lade()
        stand = self.letzer_stand()
        vorhanden = set(_dateien(self.wurzel))
        neu = veraendert = entfernt = 0
        for datei in sorted(vorhanden):
            pfad = os.path.join(self.wurzel, datei)
            pruefsumme = _sha256_datei(pfad)
            kette = chain_von(datei)
            if datei not in stand:
                self._anhaengen(kette, datei, ART_NEU, "0" * 64, pruefsumme, zeit)
                neu += 1
            elif stand[datei] != pruefsumme:
                self._anhaengen(kette, datei, ART_AENDERUNG, stand[datei], pruefsumme, zeit)
                veraendert += 1
        for datei in sorted(set(stand) - vorhanden):
            self._anhaengen(chain_von(datei), datei, ART_ENTFERNT, stand[datei], "0" * 64, zeit)
            entfernt += 1
        self._speichere()
        return {
            "neu": neu,
            "veraendert": veraendert,
            "entfernt": entfernt,
            "unveraendert": len(vorhanden) - neu - veraendert,
            "bloecke": neu + veraendert + entfernt,
            "side_chains": list(self.side_chains),
        }

    def historie_datei(self, datei: str) -> list[dict]:
        """Der Nachweis: alle Blöcke EINER Datei, in Ordnung, unveränderlich verkettet."""
        kette = chain_von(datei)
        self.lade()
        return [b for b in self._geladen[kette] if b["datei"] == datei]

    def pruefe(self) -> list[str]:
        """Ketten-Verkettung + Gegenwarts-Nachweis (aktuelle Datei = letzter Block)."""
        fehler: list[str] = []
        if not self._geladen:
            self.lade()
        for kette, bloecke in sorted(self._geladen.items()):
            vorgaenger_hash = None
            for block in bloecke:
                if block["hash"] != _block_hash(block):
                    fehler.append(f"C{kette} Block {block['nummer']}: Hash falsch")
                if vorgaenger_hash is not None and block["vorher_hash"] != vorgaenger_hash:
                    fehler.append(f"C{kette} Block {block['nummer']}: Verkettung gebrochen")
                vorgaenger_hash = block["hash"]
        for datei, pruefsumme in sorted(self.letzer_stand().items()):
            pfad = os.path.join(self.wurzel, datei)
            if os.path.exists(pfad) and _sha256_datei(pfad) != pruefsumme:
                fehler.append(f"{datei}: Gegenwart ≠ letzter Block (nachweisbar abweichend)")
        index_pfad = self.index_pfad()
        if os.path.exists(index_pfad):
            with open(index_pfad, encoding="utf-8") as d:
                index = json.load(d)
            for rel, soll in sorted(index.get("ordner", {}).items()):
                voll = os.path.join(self.wurzel, rel)
                if not os.path.isdir(voll):
                    fehler.append(f"Ordner {rel}: fehlt (Historie unvollständig)")
                elif ordner_hash(voll) != soll:
                    fehler.append(f"Ordner {rel}: Hash falsch")
        return fehler
