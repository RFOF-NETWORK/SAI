"""Persistenz — Zustand als JSON über den StoragePort (eigen: lokal, offline-first).

Siehe sai/ports.py (StoragePort) und sai/adapters/local_file.py (LocalFileStorage).
Die Cell Cloud (Pool, Sperrungen, ewiges Eigentum) und die Chains sind danach
dauerhaft speicherbar und 1:1 wieder ladbar — kein Verlust, kein Burning.
"""

import json

from sai.core.cell_cloud import CellCloudEngine
from sai.core.chain_manager import ChainManager


def zustand_dokument(engine: CellCloudEngine, cm: ChainManager) -> dict[str, object]:
    return {
        "cell_cloud": engine.zustand(),
        "chains": [
            {"k": k, "genesis": str(c.genesis), "bloecke": [dict(b) for b in c.blocks]}
            for k, c in cm.chains.items()
        ],
    }


def speichern(engine: CellCloudEngine, cm: ChainManager, storage: object, pfad: str = "sai_zustand.json") -> None:
    """Zustand als JSON in den Storage schreiben (gebundene Dokumentgröße)."""
    storage.schreibe(pfad, json.dumps(zustand_dokument(engine, cm), ensure_ascii=False, default=str).encode())


def laden(storage: object, pfad: str = "sai_zustand.json") -> tuple[CellCloudEngine, ChainManager]:
    """Zustand aus dem Storage 1:1 wiederherstellen."""
    dokument = json.loads(storage.lies(pfad).decode())
    engine = CellCloudEngine()
    engine.setze_zustand(dokument["cell_cloud"])
    cm = ChainManager()
    for eintrag in dokument["chains"]:
        k = int(eintrag["k"])
        if k in cm.chains:
            cm.chains[k].blocks = [dict(b) for b in eintrag["bloecke"]]
    return engine, cm
