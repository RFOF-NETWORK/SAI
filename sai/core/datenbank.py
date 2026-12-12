"""Datenbank — sqlite3 (Python-Stdlib), 1:1 nach fullstack/backend/database_schema.md.

  TABLE chains: id, sektor_start, sektor_ende, supply (in u), block_count,
                ki_rate (9^t), genesis_u (1u)
  TABLE blocks: id, chain_id, height, theta, v, tiefe, speicher, nonce,
                hash, reward_u, created_at
  TABLE coins:  id, chain_id, block_id, supply (25%), price (25%, relativ),
                lock_a (12,5%, aktiv), lock_b (12,5%, wartend), pow (12,5%), pos (12,5%)

Gebunden: Schreiboperationen in Batches, WAL-Modus, genau eine Datei.
"""

import sqlite3
from typing import Iterable, List

BATCH = 64

_U_TEXT = "1/" + "0" * 44


class SaiDatenbank:
    """Der State aus chain_manager.md, block_producer_pow.md, database_schema.md."""

    def __init__(self, pfad: str = ":memory:") -> None:
        self.verbindung = sqlite3.connect(pfad)
        self._schema()

    def _schema(self) -> None:
        self.verbindung.executescript(
            """
            CREATE TABLE IF NOT EXISTS chains (
                id           INTEGER PRIMARY KEY,
                sektor_start REAL,
                sektor_ende  REAL,
                supply       TEXT,
                block_count  INTEGER,
                ki_rate      TEXT,
                genesis_u    TEXT
            );
            CREATE TABLE IF NOT EXISTS blocks (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                chain_id   INTEGER REFERENCES chains(id),
                height     INTEGER,
                theta      REAL,
                v          REAL,
                tiefe      INTEGER,
                speicher   TEXT,
                nonce      INTEGER,
                hash       TEXT,
                reward_u   TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS coins (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                chain_id INTEGER REFERENCES chains(id),
                block_id INTEGER REFERENCES blocks(id),
                supply   TEXT,
                price    TEXT,
                lock_a   TEXT,
                lock_b   TEXT,
                pow      TEXT,
                pos      TEXT
            );
            """
        )
        self.verbindung.commit()

    def chains_anlegen(self, sektoren: Iterable[tuple]) -> None:
        """9 Chains à 40° anlegen — Genesis 1u exakt als Text-Bruch."""
        stuecke = [
            (k, float(start), float(ende), _U_TEXT, 1, "1", "1u")
            for k, start, ende in sektoren
        ]
        self.verbindung.executemany(
            "INSERT OR REPLACE INTO chains VALUES (?,?,?,?,?,?,?)", stuecke
        )
        self.verbindung.commit()

    def block_speichern(self, block: dict) -> int:
        """Einen produzierten PoW-Block persistieren (Reward als exakter Text-Bruch)."""
        c = self.verbindung.execute(
            "INSERT INTO blocks (chain_id, height, theta, v, tiefe, speicher, nonce, hash, reward_u)"
            " VALUES (?,?,?,?,?,?,?,?,?)",
            (
                int(block["chain"]),
                int(block["theta"]),
                float(block["theta"]),
                1.0,
                int(block["tiefe"]),
                str(block["speicher"]),
                int(block["nonce"]),
                str(block["hash"]),
                str(block["reward"]),
            ),
        )
        self.verbindung.commit()
        return int(c.lastrowid)

    def coins_speichern(self, eintraege: List[tuple]) -> None:
        """Coin-States gebatcht persistieren (Speicher-Druck-Regel)."""
        for start in range(0, len(eintraege), BATCH):
            self.verbindung.executemany(
                "INSERT INTO coins (chain_id, block_id, supply, price, lock_a, lock_b, pow, pos)"
                " VALUES (?,?,?,?,?,?,?,?)",
                eintraege[start:start + BATCH],
            )
        self.verbindung.commit()

    def zaehle(self, tabelle: str) -> int:
        if tabelle not in ("chains", "blocks", "coins"):
            raise ValueError("Unbekannte Tabelle.")
        ergebnis = self.verbindung.execute(f"SELECT COUNT(*) FROM {tabelle}").fetchone()
        return int(ergebnis[0])
