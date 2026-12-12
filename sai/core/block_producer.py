"""Block-Producer (PoW) — produceBlock(chain, t, v, tiefe, speicher, nonce).

Siehe fullstack/backend/block_producer_pow.md (1:1 umgesetzt):

  ALGORITHMUS: H = hash(θ, v, tiefe, speicher, nonce); wenn H < target → Block
  REWARD:      reward = 1u · 9^t
  SUPPLY:      chain.supply += reward
  RATE:        r(t+1) = 9 · r(t)

Gebunden: MAX_NONCE begrenzt die Suche (Speicher-Druck-Regel — nie endlos).
"""

import hashlib
from fractions import Fraction

from sai.core.konstanten import U
from sai.core.reward_engine import reward_rate

MAX_NONCE = 100_000
"""Gebundene Nonce-Suche — kein Endlos-Loop (Laufzeit/Speicher-Druck)."""

TARGET = int("ff" * 32, 16) // 256
"""Target: erstes Byte muss 00 sein — 1/256 Chance pro Hash, schnell findbar."""


def _hash(theta: str, v: str, tiefe: str, speicher: str, nonce: int) -> int:
    daten = f"{theta}|{v}|{tiefe}|{speicher}|{nonce}".encode("utf-8")
    return int.from_bytes(hashlib.sha256(daten).digest(), "big")


def produziere_block(chain: str, t: int, v: str, tiefe: int, speicher: str) -> dict:
    """PoW-Block produzieren: H < target, reward = 1u·9^t (exakte Fraction)."""
    if t < 0:
        raise ValueError("t (Zeit/Richtung) kann nie negativ sein.")
    rate = reward_rate(t)
    for nonce in range(MAX_NONCE):
        h = _hash(str(t), v, str(tiefe), speicher, nonce)
        if h < TARGET:
            return {
                "chain": chain,
                "theta": t,
                "v": v,
                "tiefe": tiefe,
                "speicher": speicher,
                "nonce": nonce,
                "hash": format(h, "064x"),
                "rate": rate,
                "reward": U * rate,
            }
    raise RuntimeError("Kein Block unter MAX_NONCE gefunden — Target anpassen.")


def rate_update(rate_alt: int) -> int:
    """r(t+1) = 9 · r(t) — exakt, kein Float."""
    return 9 * rate_alt
