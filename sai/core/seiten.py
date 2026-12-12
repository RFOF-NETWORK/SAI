"""Seiten-Status — läuft SAI 0? Bei welchem Block? Werte je Coin/Chain/LP in Euro.

Satzgetreu: „Ob TON Side Chain jetzt bereits wie GitHub Side Chain läuft —
ob SAI 0 läuft und bei welchem Block, wie welchen Werten jeder Coin und jede
Chain jeweilig sind, auch LPs und in Side Chains die verschränkten, so wie
welchen Wert sie jeweils betragen in Euro umgerechnet."

  · SAI 0 läuft: die 9 Chains C1–C9 (Coins SAI 0–8) mit ECHTEN Blockhöhen
    aus der Historie-Kette (historie/INDEX.json) — außerhalb von GitHub.
  · Supply je Chain: (n+1)·u mit n = Blockhöhe (chain_manager.md), u = 10^-44, exakt.
  · Wert je Chain/Coin: Supply × LOCK 25% × Kurs (Wert-Pfad: USDT_per_TX =
    TX_SAI × 25% × USDT_per_Lock_Unit) — Referenzkurs 1,00 USDT/SAI (Statistik).
  · LPs: 18 (SAI 0–8 × USDT/GRAM) · SAI 9 und SAI 10 werden NICHT gepaart.
  · SAI 10 dual verschränkt: TON (Bridge-Abbildung der Locks) ⟷ GitHub
    (Historie-Ketten) — gleichzeitig, parallel.
  · Euro: Referenzkurs USDT/EUR (Standard 0,92, kein Markt-Feed — Angabe).
  · Alles exakt (Fraction), kein Float, kein Burning.
"""

import json
import os
import re
from fractions import Fraction

from sai.core import U
from sai.core.wert_pfad import LOCK_ANTEIL

HISTORIE_INDEX = "historie/INDEX.json"
REFERENZ_KURS_USDT = Fraction(1)
REFERENZ_USDT_EUR = Fraction(92, 100)
LP_ANZAHL = 18
NICHT_GEPAART = ("SAI 9", "SAI 10")
COIN_DER_CHAIN = {k: f"SAI {k - 1}" for k in range(1, 10)}


def _lade_historie(wurzel: str) -> dict:
    pfad = os.path.join(wurzel, HISTORIE_INDEX)
    if os.path.exists(pfad):
        with open(pfad, encoding="utf-8") as d:
            return json.load(d)
    return {"side_chains": ["ton", "github"], "ketten": {f"C{k}": {"coin": COIN_DER_CHAIN[k], "bloecke": 0, "spitze": "-"} for k in range(1, 10)}}


def wert_kette(n: int, kurs: Fraction = REFERENZ_KURS_USDT) -> dict:
    """Wert einer Chain bei Blockhöhe n: Supply (n+1)·u, LOCK 25%, USDT, Euro — exakt."""
    supply = (n + 1) * U
    usdt = supply * LOCK_ANTEIL * kurs
    return {"block": n, "supply_u": supply, "usdt": usdt, "eur": usdt * REFERENZ_USDT_EUR}


def bericht(wurzel: str = ".", usdt_eur: Fraction = REFERENZ_USDT_EUR) -> dict:
    index = _lade_historie(wurzel)
    ketten = []
    for k in range(1, 10):
        kette = index["ketten"].get(f"C{k}", {"coin": COIN_DER_CHAIN[k], "bloecke": 0, "spitze": "-"})
        wert = wert_kette(kette["bloecke"])
        ketten.append({
            "chain": f"C{k}",
            "coin": kette["coin"],
            "block": wert["block"],
            "spitze": kette["spitze"][:12],
            "supply_u": wert["supply_u"],
            "usdt": wert["usdt"],
            "eur": wert["usdt"] * usdt_eur,
        })
    laeuft = any(k["block"] > 0 for k in ketten)
    return {
        "sai0_laeuft": laeuft,
        "side_chains": index.get("side_chains", ["ton", "github"]),
        "ketten": ketten,
        "lps": LP_ANZAHL,
        "lp_liste": [f"LP(SAI {k}/{paar})" for k in range(0, 9) for paar in ("USDT", "GRAM")],
        "nicht_gepaart": list(NICHT_GEPAART),
        "sai10": {
            "rolle": "SAI 10 = die EINE Side Chain, dual verschränkt",
            "ton": "SAI 10 auf TON — Abbildung der Locks (Bridge REGEL 1–3)",
            "github": "SAI 10 als GitHub-SideChain — die Historie-Ketten",
            "bridge_vorgaenge": "siehe sai bridge (Startzustand: 0, Genesis)",
        },
        "referenz": {
            "kurs_usdt_je_sai": "1,00 (Statistik 0–10, Referenz)",
            "usdt_eur": str(usdt_eur),
            "hinweis": "Referenzkurse aus der Spec, kein Markt-Feed — Angabe, kein Anspruch.",
        },
    }


def drucke(b: dict) -> str:
    zeilen: list[str] = []
    zustand = "LÄUFT" if b["sai0_laeuft"] else "GENESIS (noch keine Blöcke)"
    zeilen.append(f"SAI 0 (Root · Blockchain aller Blockchains): {zustand}")
    zeilen.append(f"Side Chains (dual, verschränkt, gleichzeitig): {' ⟷ '.join(b['side_chains'])}")
    zeilen.append("")
    zeilen.append("  Chain | Coin   | Block | Spitze (Hash) | Supply (u)            | USDT (LOCK 25%) | EUR")
    zeilen.append("  " + "-" * 100)
    for k in b["ketten"]:
        zeilen.append(
            f"  {k['chain']:<5} | {k['coin']:<6} | {k['block']:>5} | {k['spitze']:<12} | "
            f"{str(k['supply_u']).rjust(20)} | {float(k['usdt']):.2e} | {float(k['eur']):.2e}"
        )
    gesamt_usdt = sum((k["usdt"] for k in b["ketten"]), Fraction(0))
    gesamt_eur = sum((k["eur"] for k in b["ketten"]), Fraction(0))
    zeilen.append("  " + "-" * 100)
    zeilen.append(f"  GESAMT (SAI 0–8): USDT {float(gesamt_usdt):.2e} · EUR {float(gesamt_eur):.2e}")
    zeilen.append("")
    zeilen.append(f"  LPs: {b['lps']} (SAI 0–8 × USDT/GRAM) · nicht gepaart: {', '.join(b['nicht_gepaart'])}")
    zeilen.append(f"  LP-Liste: {', '.join(b['lp_liste'])}")
    zeilen.append(f"  SAI 10: {b['sai10']['ton']} ⟷ {b['sai10']['github']}")
    zeilen.append(f"  Referenz: Kurs {b['referenz']['kurs_usdt_je_sai']} · USDT/EUR {b['referenz']['usdt_eur']} · {b['referenz']['hinweis']}")
    return "\n".join(zeilen)


def _deutsch(x: Fraction) -> str:
    return f"{float(x):.2e}".replace(".", ",")


def verankert_zeit(wurzel: str = ".") -> str:
    """Frischeste echte Block-Zeit über alle Ketten C1–C9 (UTC, aus den
    Kettendateien) — der Zeitstempel der LIVE-Zeile in README.md.
    Offline, deterministisch, ohne Netz; leer, wenn noch kein Block."""
    neueste = ""
    for nr in range(1, 10):
        pfad = os.path.join(wurzel, "historie", f"kette_C{nr}.json")
        if not os.path.exists(pfad):
            continue
        with open(pfad, encoding="utf-8") as d:
            kette = json.load(d)
        bloecke = kette if isinstance(kette, list) else kette.get("bloecke", [])
        if bloecke:
            zeit = str(bloecke[-1].get("zeit", ""))
            if zeit > neueste:
                neueste = zeit
    return neueste


def readme_aktualisieren(wurzel: str = ".") -> dict:
    """LIVE-BLÖCKE: README.md zeigt den wievielten Block je Chain —
    Matrix-Zeilen, GESAMT-Zeile und Statistik-Grafik werden bei jedem Lauf
    an die ECHTEN Blockhöhen aus den Ketten angepasst, NUR an den exakten
    Stellen (Erhaltungsheilung: Form bleibt, Zahlen heilen, nichts sonst
    verändert, idempotent)."""
    pfad = os.path.join(wurzel, "README.md")
    if not os.path.exists(pfad):
        return {"aktualisiert": False, "grund": "kein README"}
    with open(pfad, encoding="utf-8") as d:
        text = d.read()
    b = bericht(wurzel)
    neu = text

    for kette in b["ketten"]:
        nr = int(kette["chain"][1:])
        muster = re.compile(rf"(\| SAI 0 \| C{nr} \| SAI {nr - 1} \| )\d+( \| )\d+(u \|)")
        neu = muster.sub(rf"\g<1>{kette['block']}\g<2>{kette['block'] + 1}\g<3>", neu)

    gesamt_block = sum(k["block"] for k in b["ketten"])
    gesamt_supply = sum((k["supply_u"] for k in b["ketten"]), Fraction(0))
    gesamt_usdt = sum((k["usdt"] for k in b["ketten"]), Fraction(0))
    gesamt_eur = sum((k["eur"] for k in b["ketten"]), Fraction(0))
    muster_gesamt = re.compile(r"\*\*GESAMT \(SAI 0–8\): \d+ Blöcke · \d+u · USDT [0-9,]+e-[0-9]+ · EUR [0-9,]+e-[0-9]+\*\*")
    ersatz_gesamt = f"**GESAMT (SAI 0–8): {gesamt_block} Blöcke · {gesamt_supply.numerator}u · USDT {_deutsch(gesamt_usdt)} · EUR {_deutsch(gesamt_eur)}**"
    neu = muster_gesamt.sub(ersatz_gesamt, neu)

    verankert = verankert_zeit(wurzel)
    if verankert:
        zeile_verankert = f"**Zuletzt verankert:** {verankert} (UTC) · echte Block-Zeit aus C1–C9 · nur `sai historie` schreibt sie neu"
        zeilen_v = neu.splitlines()
        stelle = next((i for i, z in enumerate(zeilen_v) if z.startswith("**Zuletzt verankert:**")), None)
        if stelle is not None:
            zeilen_v[stelle] = zeile_verankert
        else:
            gesamt_stelle = next((i for i, z in enumerate(zeilen_v) if z.startswith("**GESAMT (SAI 0–8):")), None)
            if gesamt_stelle is not None:
                zeilen_v.insert(gesamt_stelle + 1, zeile_verankert)
                stelle = -1
        if stelle is not None:
            neu = "\n".join(zeilen_v) + ("\n" if text.endswith("\n") else "")

    zeilen = neu.splitlines()
    try:
        start = next(i for i, z in enumerate(zeilen) if z.startswith("  C1 SAI 0 │"))
        ende = next(i for i, z in enumerate(zeilen) if z.startswith("  C9 SAI 8 │"))
        if not any("Änderungs-/Neu-Blöcke" in z for z in zeilen[ende:ende + 3]):
            raise StopIteration
    except StopIteration:
        grafik_gefunden = False
    else:
        grafik_gefunden = True
        grafik = [
            f"  C{nr} SAI {nr - 1} │{'█' * b['ketten'][nr - 1]['block']} {b['ketten'][nr - 1]['block']}"
            for nr in range(1, 10)
        ]
        grafik.append("           " + "└" + "─" * 30)
        grafik.append(f"            9 Genesis (1u) + {gesamt_block - 9} Änderungs-/Neu-Blöcke = {gesamt_block}")
        zeilen[start:ende + 3] = grafik
        neu = "\n".join(zeilen) + ("\n" if text.endswith("\n") else "")

    aktualisiert = neu != text
    if aktualisiert:
        with open(pfad, "w", encoding="utf-8") as d:
            d.write(neu)
    return {
        "aktualisiert": aktualisiert,
        "bloecke": {k["chain"]: k["block"] for k in b["ketten"]},
        "gesamt": gesamt_block,
        "grafik": grafik_gefunden,
        "verankert": verankert,
    }
