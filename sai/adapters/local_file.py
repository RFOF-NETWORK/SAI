"""LocalFileStorage — eigener, offline-first Storage-Adapter (Schicht 2/Storage).

Eigen Seite der Dualität: lokal, global im Kontext, offline-first.
Fremde Storages (Cloud) kommen später als weitere Adapter — der Kern bleibt unberührt
(Regel: komplett fertig bauen, nie wieder anfassen müssen, nur kombinierbarer werden).
"""

import os
from typing import Iterable, List

from sai.ports import StoragePort

BATCH_GROESSE = 64
"""Gebundene Batch-Größe — Schutz vor Speicher-Druck bei großen Repos."""


class LocalFileStorage(StoragePort):
    """Liest/schreibt Dateien lokal, gebatcht, ohne alles im Speicher zu halten."""

    def __init__(self, wurzel: str = ".") -> None:
        self._wurzel = os.path.abspath(wurzel)

    def lies(self, pfad: str) -> bytes:
        voll = self._voll(pfad)
        with open(voll, "rb") as datei:
            return datei.read()

    def schreibe(self, pfad: str, daten: bytes) -> None:
        voll = self._voll(pfad)
        os.makedirs(os.path.dirname(voll) or ".", exist_ok=True)
        with open(voll, "wb") as datei:
            datei.write(daten)

    def liste(self, wurzel: str = ".") -> Iterable[str]:
        """Liefert relative Dateipfade — gebatcht (Generator, kein Riesen-List)."""
        basis = self._voll(wurzel)
        for dirpfad, _, dateien in os.walk(basis):
            if any(teil in dirpfad for teil in (os.path.join(".git"), "__pycache__")):
                continue
            dateien.sort()
            for name in dateien:
                voll = os.path.join(dirpfad, name)
                rel = os.path.relpath(voll, self._wurzel)
                yield rel.replace(os.sep, "/")

    def in_batches(self, pfade: List[str], groesse: int = BATCH_GROESSE):
        """Teilt Pfadlisten in gebundene Batches (Speicher-Druck: nie alles auf einmal)."""
        for i in range(0, len(pfade), groesse):
            yield pfade[i:i + groesse]

    def _voll(self, pfad: str) -> str:
        voll = os.path.abspath(os.path.join(self._wurzel, pfad))
        if not voll.startswith(self._wurzel):
            raise ValueError("Pfad verlässt die Wurzel (Sandbox-Regel).")
        return voll
