"""Wert-Pfad SAI → USDT — pro Transaktion, Statistik 0–10, 18 Paare, Chart-Bilanz.

Siehe sai_0_bis_10_ton_side_chain.md, wert_pfad_pro_tx.md, statistik_0_bis_10_sai.md (1:1):

  WERT OHNE USDT: intern erschaffen (Supply, LOCK, Reward, KI-Rate, t*).
  WERT MIT USDT:  Dokumentation — USDT wird nicht erfunden, kommt nur hinzu.
  FORMEL:         USDT_per_TX = TX_SAI × 25% × USDT_per_Lock_Unit
  WARUM USDT:     GRAM volatil → schlechte Recheneinheit. GRAM nur Paar-Partner.
  NAMING:         SAI 0 = Blockchain aller Blockchains (Root) · SAI 1–9 = 9 Coins ·
                  SAI 10 = Side Chain Extension in TON (nur eine).
  PAARE:          SAI 0–8 × USDT = 9 · SAI 0–8 × GRAM = 9 → 18 Paare + 18 LP.
                  SAI 9 und SAI 10 werden NICHT gepaart. 36 alte Paare bleiben.
  CHART-BILANZ:   ALT 9+36+36 = 81 · NEU 1+18+18 = 37 · TOTAL 10+54+54 = 118
                  (ohne SAI-0-Single: 117)
"""

from fractions import Fraction
from typing import List

LOCK_ANTEIL = Fraction(25, 100)


def usdt_per_tx(tx_sai: Fraction, usdt_per_lock_unit: Fraction) -> Fraction:
    """USDT_per_TX = TX_SAI × 25% × USDT_per_Lock_Unit — exakt, kein Float."""
    if tx_sai < 0:
        raise ValueError("TX-Menge kann nie negativ sein.")
    return tx_sai * LOCK_ANTEIL * usdt_per_lock_unit


def statistik_0_bis_10(kurse: tuple = ("0,50", "1,00", "2,00")) -> List[dict]:
    """Die Statistik-Tabelle 0–10 SAI (TX, LOCK 25%, USDT je Kurs)."""
    tabelle = []
    for tx in range(11):
        zeile = {"tx_sai": tx, "lock": usdt_per_tx(Fraction(tx), Fraction(1))}
        for kurs in kurse:
            einzeln = Fraction(kurs.replace(",", "."))
            zeile[f"usdt@{kurs}"] = usdt_per_tx(Fraction(tx), einzeln)
        tabelle.append(zeile)
    return tabelle


def naming() -> dict:
    """SAI 0–10 — das Naming aus Nachricht 29."""
    return {
        0: "Blockchain aller Blockchains (Root)",
        **{k: f"Coin {k}" for k in range(1, 10)},
        10: "SAI Side Chain Extension in TON (nur eine Side Chain)",
    }


def paare() -> dict:
    """18 neue Paare + 18 LP — SAI 0–8 × USDT und SAI 0–8 × GRAM."""
    neu = [f"SAI{k}/USDT" for k in range(0, 9)] + [f"SAI{k}/GRAM" for k in range(0, 9)]
    return {
        "neue_paare": neu,
        "lp_token": [f"LP({p})" for p in neu],
        "nicht_gepaart": ["SAI 9", "SAI 10"],
        "alte_paare": 36,
        "alte_lp": 36,
    }


def chart_bilanz() -> dict:
    """ALT 81 · NEU 37 · TOTAL 118 (ohne SAI-0-Single: 117)."""
    return {
        "alt": {"single": 9, "paar": 36, "lp": 36, "total": 81},
        "neu": {"single": 1, "paar": 18, "lp": 18, "total": 37},
        "total": {"single": 10, "paar": 54, "lp": 54, "total": 118},
        "ohne_sai0_single": 117,
    }
