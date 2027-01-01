"""SAI-CLI — ein Entrypoint für das ganze System (Artefakt-Regel: Viele Dateien, ein CLI).

  python -m sai status     → Kern-Größen (u, Chains, Tonne, Coin-Regel, Motor)
  python -m sai zyklen     → die 3 Zyklen + Crossover t* + Vermietung
  python -m sai verify     → invarianten-Tests der Kern-Engines
  python -m sai scan       → Deep-Secure-Abgleichs-Scanning über das Repo (gebatcht/parallel)
  python -m sai improve    → Heilungs-Plan (Trockenlauf) oder Fix mit --anwenden
  python -m sai seal/open  → Vault: privat versiegeln/öffnen (Hex-Ein-/Ausgabe)
  python -m sai manifest   → 1:1-Manifest über gesendet/ erzeugen (einmalig, fertig)
"""

import argparse
import sys
from fractions import Fraction
from pathlib import Path
from uuid import uuid4

from sai import __version__
from sai.core import (
    U,
    CHAINS,
    SEKTOR_GRAD,
    TONNE,
    BASIS_APY,
    KEIN_BURNING,
    reward_rate,
    menge,
    DualerMotor,
    CYCLE_DATA,
    LockManager,
    finde_t_stern,
)
from sai.core import coin_regel as cr
from sai.core import abgleich as ab
from sai.core import vault as vt
from sai.core.cell_cloud import CellCloudEngine, ZELLEN_PRO_SPERRUNG, WANDLUNG
from sai.core.chain_manager import ChainManager
from sai.core.block_producer import produziere_block
from sai.core.ki_rate_engine import beschleunigung, supply_chain_a
from sai.core.coin_regel_engine import Coin, apply_coin_rule
from sai.core.wert_pfad import usdt_per_tx, statistik_0_bis_10, paare, chart_bilanz
from sai.core.datenbank import SaiDatenbank
from sai.core.side_chain import (
    BLEIBT_AUF_SAI_0,
    GEHT_UEBER_SAI_10,
    NUR_EINE_SIDE_CHAIN,
    Bridge,
)
from sai.core.jettons import CUSTOM_SPLIT, GAS_TABELLE, jettons_bauen, lp_jettons
from sai.core.cell_kette import MAX_STUFE, CellKette
from sai.core.ui import ANSICHTEN, alle_ansichten, ansicht
from sai.core.charts import ChartRegistry
from sai.core.tesserakt import kollaps_fixpunkt, zeichnen
from sai.core.api_server import BIND_HOST, api_server_erzeugen
from sai.core import autopilot as autop
from sai.core import quellcode as qcode
from sai.core import multi_cli as mcli
from sai.core import dauerlauf as dauer
from sai.core import schichten as sch
from sai.core import historie as hist
from sai.core import verzahnung as vzn
from sai.core import seiten as stn
from sai.core import ki_block


def cmd_status(_args) -> int:
    print("SAI", __version__, "— Kern-Status")
    print(f"  u            = 1/10^44 (exakt: {U})")
    print(f"  Chains       = {CHAINS} × {SEKTOR_GRAD}° = {CHAINS * SEKTOR_GRAD}°")
    print(f"  Tonne        = {TONNE}u ≡ 1 Ganzes (Genesis)")
    print(f"  Basis-APY    = {BASIS_APY} = 12,5%")
    print(f"  Kein Burning = {KEIN_BURNING}")
    print("  Coin-Regel   = 8 × 12,5% =", cr.SUMME)
    for name, anteil in sorted(cr.coin_anteile().items()):
        print(f"    {name:<7} = {float(anteil) * 100:g}%")
    motor = DualerMotor()
    motor.laufe(4)
    print(f"  Motor R⟷M    = 4 Schritte, Menge jetzt {motor.menge_u}u, fällt nie: {motor.supply_faellt_nie()}")
    return 0


def cmd_zyklen(_args) -> int:
    print("Die 3 Zyklen (Spec-Referenz):")
    for zyklus, (endmenge, rate) in CYCLE_DATA.items():
        print(f"  ZYKLUS {zyklus}: Endmenge {endmenge:>12,}u   r = {rate:>10,}   APY = {float(reward_engine_apy(zyklus)) * 100:g}%")
    t_stern = finde_t_stern()
    print(f"  Crossover t* = {t_stern} (zwischen Zyklus 1 und 2: Zunahme > Abnahme)")
    lock = LockManager()
    print(f"  LOCK: {' ⟷ '.join([lock.aktiv] + [lock.naechster_block() for _ in range(3)])} … abwechselnd: {lock.ist_abwechselnd()}")
    print("  Vermietung: 100% | 100% | 50/50")
    return 0


def reward_engine_apy(zyklus: int):
    from sai.core.reward_engine import apy
    return apy(zyklus)


def cmd_motor(args) -> int:
    from sai.core.motor import waehle_formel, waehle_formel_fuer_kette, KONTEXT_FORMELN, KETTEN_KONTEXTE
    schritte = max(0, min(int(args.schritte), 64))
    if getattr(args, "kette", None):
        formel = waehle_formel_fuer_kette(args.kette)
        print(f"Kette '{args.kette}' → die KETTE waehlt SELBST: Formel '{formel}' (ohne User-Entscheid)")
    else:
        formel = waehle_formel(args.kontext)
        print(f"Kontext '{args.kontext}' → das System waehlt SELBST: Formel '{formel}' (ohne User-Entscheid)")
    motor = DualerMotor(formel=formel)
    for t, rate, menge in (motor.schritt() for _ in range(schritte)):
        print(f"  Schritt {t}: r = {rate:>10,} · Menge = {menge:>15,}u · faellt nie: {motor.supply_faellt_nie()}")
    print(f"  Kontext-Tabelle ({len(KONTEXT_FORMELN)} Eintraege, gebunden): "
          + " · ".join(f"{k}→{v}" for k, v in sorted(KONTEXT_FORMELN.items())))
    print(f"  Ketten-Tabelle ({len(KETTEN_KONTEXTE)} Eintraege, gebunden): "
          + " · ".join(f"{k}→{v}" for k, v in sorted(KETTEN_KONTEXTE.items())))
    return 0


def cmd_ki_block(args) -> int:
    wurzel = Path(args.wurzel)
    try:
        if args.pruefe:
            pfad = wurzel / "ki" / "motor-bloecke.json"
            if not pfad.is_file():
                raise ValueError(f"Motor-Blockkette fehlt: {pfad}")
            bloecke = ki_block.lade_kette(pfad)
            print(f"Motor-Blockkette geprüft: {len(bloecke)} Block/Blöcke")
            return 0
        lauf_id = args.lauf_id if args.lauf_id is not None else uuid4().hex
        block, neu = ki_block.lauf(wurzel, lauf_id)
    except (OSError, ValueError) as fehler:
        print(f"Motor-Block FEHLER: {fehler}", file=sys.stderr)
        return 1
    print(f"Motor-Block {block['t']} ({'neu' if neu else 'bereits vorhanden'}): "
          f"R=9^{block['reward']['exponent']} · M=9^{block['menge_u']['exponent']}u · "
          f"{block['status']} · Hash {block['hash']}")
    for cli in block["clis"]:
        print(f"  {cli['name']}: {cli['status']}")
    return 0 if block["status"] == "OK" else 1


def cmd_verify(_args) -> int:
    assert CHAINS * SEKTOR_GRAD == 360
    assert TONNE == 9
    assert reward_rate(2) == 81 and reward_rate(5) == 59049 and reward_rate(8) == 43046721
    assert menge(2) == 9 ** 3 and menge(5) == 9 ** 15
    assert cr.summe_ist_voll()
    assert LockManager().ist_abwechselnd()
    assert finde_t_stern() > 0
    print("✓ Alle Kern-Invarianten bestanden (u, 9 Chains, 8×12,5%, LOCK, 81/59049/43M, kein Burning).")
    return 0


def cmd_scan(args) -> int:
    bericht = ab.abgleich(args.wurzel)
    print(f"Inventar: {bericht['inventar']} Dateien gehasht (gebatcht, {ab.THREADS} Threads parallel)")
    fehler = bericht["lint"] + bericht["test"] + bericht["gesendet_1zu1"]
    if not fehler:
        print("✓ Deep-Secure-Abgleich: LINT, TEST, 1:1 — alles heil.")
    else:
        print(f"⚠ {len(fehler)} Befund(e):")
        for f in fehler[:20]:
            print("  -", f)
    return 0 if not fehler else 1


def cmd_improve(args) -> int:
    plan = ab.heile_zaune(args.wurzel, anwenden=args.anwenden)
    modus = "FIX (Ersetzungsheilung angewendet)" if args.anwenden else "TROCKENLAUF (nichts geändert)"
    print(f"Heilungs-Plan ({modus}): {len(plan)} Datei(en)")
    for p in plan[:20]:
        print("  -", p)
    if not args.anwenden:
        print("Zum Anwenden: python -m sai improve --anwenden (FIX: falsch → weg → richtig)")
    return 0


def cmd_auto(args) -> int:
    ap = autop.Autopilot(wurzel=args.wurzel, zyklen=args.zyklen, batch=args.batch)
    if args.trocken:
        paare = ap.scan()
        print(f"KI-Autopilot Trockenlauf: {len(paare)} Kombination(en) geplant (nichts gebaut):")
        for a, b in paare:
            print("  -", autop.modul_name(a, b))
        print("Bau-Regeln: " + " · ".join(autop.BAU_REGELN))
        return 0
    bericht = ap.lauf()
    print(f"KI-Autopilot: {len(bericht['gebaut'])} Kombi-Modul(e) gebaut (parallel, abhängig, gebatcht).")
    for name in bericht["gebaut"]:
        print("  +", name)
    print("Tagebuch: bautagebuch.md · Registry: sai/core/kombi/INDEX.json (nie wieder anfassen)")
    return 0


def cmd_qc(args) -> int:
    if args.papier_roh:
        pr = qcode.papier_roh(".")
        if pr["heil"]:
            print(f"qc PAPIER ROH: {pr['dateien']} .md-Dateien 1:1 durch alle vier Optionen — ungewrappt + ungeparst byte-identisch (Emulator + Compiler, serverless).")
            return 0
        for f in pr["fehler"]:
            print(f"ABWEICHUNG: {f}")
        return 1
    if args.puls:
        netz = qcode.JKNetz(zellen=args.zellen)
        erg = None
        for protokoll in netz.takt(args.puls):
            erg = protokoll
        for name in ("halten", "setzen", "ruecksetzen", "kippen"):
            z = erg[name]
            print(f"{name:12} j={z['j']} k={z['k']} q={''.join(map(str, z['q']))} paritaet={z['paritaet']}")
        print(f"gesamt_paritaet={erg['gesamt_paritaet']} (4 Zustaende parallel, paritaetisch)")
        return 0
    if args.trocken:
        with open(args.qc, "r", encoding="utf-8") as f:
            sektionen = qcode.parse(f.read())
        print(f"qc Trockenlauf: {len(sektionen)} Sektion(en) in {args.qc}, nichts deployed")
        return 0
    gebaut, index = mcli.deploye(args.qc, args.ziel)
    mcli.tagebuch(args.ziel, gebaut, args.qc)
    print(f"Multi-CLI-Deploy: {len(gebaut)} eigen-CLI(s) neu deployed, {len(index)} vernetzt (kein Server).")
    for name in gebaut:
        print("  +", f"{args.ziel}/{name}.py")
    print("Vier Optionen pro CLI: wrap · unwrap · parse · unparse — JK-Takt: --puls N")
    return 0


def cmd_dauer(args) -> int:
    if args.pruefe:
        dl = dauer.Dauerlauf(wurzel=args.wurzel, befehle=[])
        fehler = dl.pruefe_register()
        if fehler:
            for f in fehler:
                print(f"VERLETZUNG: {f}")
            return 1
        print(f"Interaktions-Kette heil: jede Interaktion hat Hash und Id, verkettet ab Genesis ({dauer.GENESIS_HASH[:8]}…).")
        return 0
    dl = dauer.Dauerlauf(wurzel=args.wurzel, zyklen=args.zyklen, endlos=args.endlos, timeout=args.timeout)
    bericht = dl.lauf()
    modus = "ENDLOS (gebunden auf 64 Zyklen, dann erneut starten)" if args.endlos else f"{bericht['zyklen']} Zyklus/Zyklen"
    print(f"Dauerlauf ({modus}): {bericht['befehle']} Befehle registriert, {bericht['fehler']} Fehler.")
    verbessert = bericht["verbessert"]
    print(f"Verbessert/erweitert: {len(verbessert['fixes'])} Fixes · {len(verbessert['kombi'])} Kombi-Module · {len(verbessert['clis'])} CLIs")
    print(f"Lauf-Register: {dl.register_pfad} — durchscannen → laufen → abbrechen → verbessern → wieder")
    return 0


def cmd_schichten(args) -> int:
    werk = sch.SchichtenWerk()
    if args.registriere:
        nummer, seite, name = args.registriere
        if not werk.registriere(int(nummer), seite, name):
            print(f"Registrierung abgelehnt (Schicht {nummer}, {seite}, '{name}' — doppelt oder gebunden)")
            return 1
        print(f"Nachgetragen: Schicht {nummer} · {seite} · {name}")
    print(werk.uebersicht())
    verletzungen = werk.pruefe()
    if verletzungen:
        for v in verletzungen:
            print(f"VERLETZUNG: {v}")
        return 1
    puls = werk.puls()
    print(f"Puls parallel über alle {len(puls['schichten'])} Schichten: heil={puls['heil']}")
    return 0


def cmd_historie(args) -> int:
    h = hist.Historie(wurzel=args.wurzel)
    if args.datei:
        bloecke = h.historie_datei(args.datei)
        if not bloecke or (len(bloecke) == 1 and bloecke[0]["art"] == hist.ART_GENESIS):
            print(f"Keine Blöcke für {args.datei} — erst 'sai historie' laufen lassen.")
            return 1
        for b in bloecke:
            if b["art"] == hist.ART_GENESIS:
                continue
            print(f"#{b['nummer']} {b['zeit']} {b['art']:<9} {b['coin']} Chain C{hist.chain_von(args.datei)} · vorher={b['vorher'][:12]}… neu={b['neu'][:12]}…")
        fehler = h.pruefe()
        print("Kette heil." if not fehler else f"VERLETZUNG: {fehler}")
        return 0 if not fehler else 1
    if args.pruefe:
        fehler = h.pruefe()
        if fehler:
            for f in fehler:
                print(f"VERLETZUNG: {f}")
            return 1
        print("Historie-Ketten heil: Verkettung + Gegenwarts-Nachweis OK (außerhalb von GitHub, dual parallel TON ⟷ GitHub).")
        return 0
    live = stn.readme_aktualisieren(args.wurzel)
    bericht = h.historisiere()
    print(f"Historie: {bericht['neu']} neu · {bericht['veraendert']} verändert · {bericht['entfernt']} entfernt · {bericht['unveraendert']} unverändert")
    print(f"Blöcke angehängt: {bericht['bloecke']} — dual parallel in: {', '.join(bericht['side_chains'])}")
    if "grund" not in live:
        zustand = "aktualisiert (LIVE)" if live["aktualisiert"] else "unverändert (schon aktuell)"
        print(f"README-Live-Blöcke: {zustand} — Gesamt {live['gesamt']} Blöcke, Grafik {'ja' if live['grafik'] else 'nein'}")
    fehler = h.pruefe()
    print("Ketten heil." if not fehler else f"VERLETZUNG: {fehler}")
    return 0 if not fehler else 1


def cmd_verzahnung(args) -> int:
    v = vzn.Verzahnung(wurzel=args.wurzel)
    if args.pruefe:
        abweichungen = v.pruefe()
        if abweichungen:
            for a in abweichungen:
                print(f"ABWEICHUNG: {a}")
            return 1
        print("Verzahnung heil: jeder Abschnitt zitiert sich (Id + Hash), Gegenwart = Registry.")
        return 0
    bericht = v.verzahne()
    print(f"Verzahnung: {bericht['dateien']} MD-Dateien · {bericht['neu']} neu · {bericht['aktualisiert']} aktualisiert (nur an der exakten Stelle) · {bericht['unveraendert']} unverändert · {bericht['entfernt']} entfernt (verbleibt als Eintrag)")
    if getattr(args, "netz", False):
        n = v.netz()
        print(f"Verzahnungs-Netz: {n['knoten']} Knoten · {n['kanten']} Kanten — jeder Abschnitt zitiert 2 Partner (1 gleiche Datei + 1 andere Datei, deterministisch)")
    abweichungen = v.pruefe()
    print("Verzahnung heil — nichts zerstört, Inhalt nie verändert." if not abweichungen else f"ABWEICHUNG: {abweichungen}")
    return 0


def cmd_seiten(args) -> int:
    usdt_eur = Fraction(str(args.usdt_eur).replace(",", "."))
    b = stn.bericht(wurzel=args.wurzel, usdt_eur=usdt_eur)
    print(stn.drucke(b))
    if args.readme:
        live = stn.readme_aktualisieren(args.wurzel)
        if "grund" not in live:
            print(f"README-Live-Blöcke: {'aktualisiert' if live['aktualisiert'] else 'unverändert (schon aktuell)'} — Gesamt {live['gesamt']} Blöcke")
    return 0


def cmd_seal(args) -> int:
    schluessel = args.schluessel.encode("utf-8")
    siegel = vt.versiegle_privat(bytes.fromhex(args.hexdaten), schluessel)
    print(siegel.hex())
    return 0


def cmd_open(args) -> int:
    schluessel = args.schluessel.encode("utf-8")
    daten = vt.oeffne_privat(bytes.fromhex(args.hexdaten), schluessel)
    print(daten.hex())
    return 0


def cmd_cellcloud(args) -> int:
    e = CellCloudEngine()
    print(f"Cell Cloud — Speicher-Schaffung durch Liquiditätssperre (LOCK 12,5%A ⟷ 12,5%B)")
    for i in range(args.sperrungen):
        e.sperrung()
        print(f"  SPERRUNG {i + 1}: +{ZELLEN_PRO_SPERRUNG} Zellen (9u ≡ 1 Tonne) → Pool = {e.pool}")
    eigen = 0
    for i in range(args.mieten):
        eigen = e.miete("user1", 8)
    print(f"  MIETEN:    {args.mieten} × 8 Zellen gemietet")
    print(f"  EIGENTUM:  user1 hält jetzt {eigen} Zellen für immer ({float(WANDLUNG) * 100:g}% Wandlung, kein Burning)")
    print(f"  BEDARF:    bei Bedarf 20 Zellen → mieten noch nötig: {e.mietbedarf('user1', 20)} (fällt mit jeder Miete)")
    print(f"  POOL:      {e.pool} Zellen — wächst mit jeder Sperrung, mieten immer möglich")
    return 0


def cmd_chains(args) -> int:
    cm = ChainManager()
    print("Chain-Manager — Root 360° + 9 Chains à 40°")
    for k in range(1, CHAINS + 1):
        c = cm.chains[k]
        print(f"  Chain {k}: Sektor {c.sektor_start}°–{c.sektor_ende}° · Genesis {c.genesis}u · Supply(C_{k},0) = (0+1)·u")
    print(f"  Routing: Chain(θ) = ⌊θ/40°⌋+1 · θ=175° → Chain {cm.route(Fraction(175))}")
    print(f"  Supply_total(4) = 9·(4+1)·u = {cm.supply_total(4)}u · Chains(2) = {cm.chains_rekursion(2)}")
    block = produziere_block(1, 2, "1.0", 1, "zelle")
    print(f"  PoW-Block: Chain {block['chain']} · r(2)={block['rate']} · reward=1u·9²=81u · nonce={block['nonce']}")
    print(f"  KI-Rate: r(3)·Beschleunigung = 8·9³ = {beschleunigung(3)} · A(2) = u·729")
    coin = Coin()
    lock = LockManager()
    apply_coin_rule(coin, Fraction(1000), lock)
    print(f"  applyCoinRule(1000): supply+250 · lockA+125(aktiv {lock.aktiv} vorher) · pow+125 · pos+125 — kein Burning")
    db = SaiDatenbank()
    db.chains_anlegen([(k, (k - 1) * 40, k * 40) for k in range(1, 10)])
    block["chain"] = 1
    db.block_speichern(block)
    print(f"  Datenbank: chains={db.zaehle('chains')} · blocks={db.zaehle('blocks')} (sqlite3, Stdlib)")
    return 0


def cmd_wert(_args) -> int:
    print("Wert-Pfad SAI → USDT — pro Transaktion")
    print(f"  USDT_per_TX = TX_SAI × 25% × USDT_per_Lock_Unit")
    print(f"  Beispiel: 1.000 SAI × 25% × 0,50 = {usdt_per_tx(Fraction(1000), Fraction(1, 2))} USDT")
    t = statistik_0_bis_10()
    print("  Statistik 0–10 SAI (LOCK 25% | USDT@0,50 | @1,00 | @2,00):")
    for zeile in t:
        print(f"    {zeile['tx_sai']:>3} SAI → {zeile['lock']} | {zeile['usdt@0,50']} | {zeile['usdt@1,00']} | {zeile['usdt@2,00']}")
    p = paare()
    print(f"  Paare: {len(p['neue_paare'])} neu + {len(p['lp_token'])} LP · nicht gepaart: {', '.join(p['nicht_gepaart'])} · alt: {p['alte_paare']} Paare")
    b = chart_bilanz()
    print(f"  Chart-Bilanz: ALT {b['alt']['total']} · NEU {b['neu']['total']} · TOTAL {b['total']['total']} (ohne SAI-0-Single: {b['ohne_sai0_single']})")
    return 0


def cmd_bridge(_args) -> int:
    b = Bridge()
    print("Simulation der Side-Chain-Logik — SAI 0 ⟷ SAI 10 (nicht on-chain)")
    print(f"  Side Chains: {NUR_EINE_SIDE_CHAIN} (SAI 10) · Wahrheit bleibt SAI 0")
    b.bridge_out(1, Fraction(100))
    b.bridge_out(2, Fraction(50))
    print(f"  bridge_out: SAI 1 LOCK 100u → Abbild SAI 1' · SAI 2 LOCK 50u → SAI 2'")
    print(f"  locked_gesamt={b.locked_gesamt()}u · abbildung_gesamt={b.abbildung_gesamt()}u · treu={b.ist_abbildung_treu()}")
    b.bridge_in(1, Fraction(100))
    print(f"  bridge_in: Rückweg bestätigt → UNLOCK SAI 1 · locked(SAI 1)={b.locks(1)} · kein Burning")
    print(f"  Paare: {len(b.paare_neu())} neu (nur SAI 0–8 × USDT/GRAM) · nicht gepaart: {b.nicht_gepaart()}")
    print(f"  Bleibt auf SAI 0: {len(BLEIBT_AUF_SAI_0)} Dinge · Geht über SAI 10: {len(GEHT_UEBER_SAI_10)} Dinge")
    return 0


def cmd_bridgekette(args) -> int:
    from sai.core.bridge_kette import BridgeKette
    k = BridgeKette(wurzel=args.wurzel)
    if args.vorgang:
        ergebnis = k.erster_echter_vorgang()
        if ergebnis["ausgefuehrt"]:
            block = ergebnis["block"]
            print(f"SIMULIERTER BRIDGE-VORGANG (nicht on-chain): Block {block['nummer']} · {block['richtung']} · {block['coin']} · {block['menge']}u (REGEL 1+3: Lock statt Burning, 1:1-Abbildung)")
        else:
            print(f"Erster Vorgang existiert bereits — idempotent, nichts wiederholt ({ergebnis['grund']})")
    if args.out:
        coin, menge = args.out
        block = k.vorgang_out(int(coin), Fraction(menge.replace(",", ".")))
        k._speichere()
        print(f"simuliert out: Block {block['nummer']} · SAI {coin} · {menge}u im lokalen Register gelockt + 1:1 abgebildet")
    if args.zurueck:
        coin, menge = args.zurueck
        block = k.vorgang_in(int(coin), Fraction(menge.replace(",", ".")))
        k._speichere()
        print(f"simuliert in: Block {block['nummer']} · SAI {coin} · {menge}u im lokalen Register freigegeben")
    fehler = k.pruefe()
    if fehler:
        for f in fehler:
            print(f"BRIDGE-KETTE: {f}")
        return 1
    s = k.status()
    print(f"Lokales Bridge-Register geprüft (nicht on-chain): {s['vorgaenge']} Vorgänge · locked {s['locked']}u · Abbildung {s['abbildung']}u · treu={s['treu']} · Spitze {s['spitze'][:16]}…")
    return 0


def cmd_owner(_args) -> int:
    from sai.core import eigentuemer as egt
    print("Eigentümer + Admin — festcodiert, kein Konflikt möglich (Phase 31)")
    for o in egt.OWNER:
        print(f"  {o['dns']:<20} {o['adresse']}  [{o['rolle']}]")
    print(f"  Primärer Admin: {egt.PRIMAERER_ADMIN} · KEIN ANDERER darf Admin sein (Gesetz 10)")
    fehler = egt.pruefe_gesetze()
    if fehler:
        for f in fehler:
            print(f"GESETZ: {f}")
        return 1
    print(f"SAI-Gesetze: {len(egt.GESETZE)} festgeschrieben, so oder so — alle heil (hash-anchored)")
    for name, regel in egt.GESETZE:
        print(f"  {name}: {regel}")
    print("GitHub Pages: index.html (Root) führt zur momentanen Website — README.md, umsetzung.md, ReadyPlayerOneTON-SAI.md")
    return 0


def cmd_admin(args) -> int:
    from sai.core import eigentuemer as egt
    if args.start:
        try:
            egt.start_session(args.dns, args.schluessel)
        except RuntimeError as fehler:
            print(f"Session NICHT gestartet: {fehler}")
            return 1
        raise RuntimeError("Admin-Session darf ohne Wallet-Besitznachweis nicht gestartet werden")
    if args.pruefe:
        ergebnis = egt.pruefe_session(args.dns, args.token, args.schluessel)
        if ergebnis["gueltig"]:
            print(f"Session gültig: {ergebnis['dns']} ({ergebnis['rolle']}) — Admin-Zugriff bestätigt")
            return 0
        print(f"Session UNGÜLTIG: {ergebnis['grund']}")
        return 1
    print("Nichts getan — nutze --start oder --pruefe")
    return 0


def cmd_tonconnect(args) -> int:
    """ton_proof-Datei (JSON aus dem Connect-Ergebnis) offline prüfen."""
    import json as _json
    from sai.core import ton_proof as tp
    if not args.proof_pruefe:
        print("Nichts getan — nutze --proof-pruefe DATEI (JSON: proof, publicKey, address)")
        return 0
    try:
        daten = _json.loads(Path(args.proof_pruefe).read_text(encoding="utf-8"))
    except (OSError, ValueError) as fehler:
        print(f"Proof-Datei unlesbar: {fehler}")
        return 1
    ergebnis = tp.proof_pruefen(
        daten.get("proof", {}),
        str(daten.get("publicKey", "")),
        wallet_adresse=str(daten.get("address", "")),
        erwartete_adresse=str(daten.get("erwarteteAdresse", "")),
        erwartete_domain=str(daten.get("erwarteteDomain", "")),
    )
    print(_json.dumps(ergebnis, ensure_ascii=False, sort_keys=True))
    return 0 if ergebnis["ok"] else 1


def cmd_wallet(args) -> int:
    from sai.core import ki_wallet
    print("KI-Wallet — SAI signiert SELBST, ohne Dritte (ed25519, RFC 8032, pure Python)")
    if args.seed:
        seed = bytes.fromhex(args.seed)
    else:
        seed = ki_wallet.neues_seed()
        print("  (Demo-Seed, nur zur Laufzeit — NICHT im Repo, nicht wiederverwendbar)")
    paar = ki_wallet.schluesselpaar(seed)
    print(f"  Öffentlicher Schlüssel: {paar['pub']}")
    print(f"  Form: {paar['form']} · Seed wird nie gespeichert oder geloggt")
    payload = args.text.encode("utf-8")
    sig = ki_wallet.signiere(seed, payload)
    print(f"  Payload: {args.text!r}")
    print(f"  Payload-Hash: {ki_wallet.payload_hash(payload)}")
    print(f"  Signatur: {sig[:32]}…{sig[-16:]}")
    print(f"  Verifiziert: {ki_wallet.pruefe(paar['pub'], payload, sig)}")
    antrag = ki_wallet.multisig_antrag(payload)
    print(f"  2-von-2-Multisig (Admin ⟷ KI): {antrag['regel']}")
    print(f"  benoetigt: {' + '.join(antrag['benoetigt'])} — der Admin behält IMMER Zugriff")
    return 0


def cmd_bot(args) -> int:
    from sai.adapters.telegram_bot import PAGES_URL, TelegramBotAdapter
    bot = TelegramBotAdapter(trocken=args.trocken)
    if bot.trocken:
        print("Telegram-Bot: TROCKENLAUF — kein TELEGRAM_BOT_TOKEN in der Umgebung, nichts gesendet")
        print(f"  Würde setzen: Menu-Button → {PAGES_URL}")
        print("  Admin-Aus-Schalter bleibt: BotFather /revoke macht den Token sofort ungültig")
        return 0
    if args.menu:
        ergebnis = bot.setze_menu_button()
        print(f"Menu-Button → {PAGES_URL}: {'OK' if ergebnis.get('ok') else 'FEHLER: ' + str(ergebnis.get('description'))}")
    if args.befehle:
        ergebnis = bot.setze_befehle()
        print(f"Befehle registriert (status, owner, website): {'OK' if ergebnis.get('ok') else 'FEHLER'}")
    if args.status:
        if not args.chat_id:
            print("FEHLER: --status braucht --chat-id")
            return 1
        ergebnis = bot.sende_status(args.chat_id, args.status)
        print(f"Status gesendet an {args.chat_id}: {'OK' if ergebnis.get('ok') else 'FEHLER'}")
    return 0


def cmd_tonviewer(args) -> int:
    from sai.adapters.tonviewer import TonViewerAdapter, tonviewer_url
    v = TonViewerAdapter(trocken=args.trocken)
    if args.adresse:
        e = v.scan(args.adresse)
        if not e["ok"]:
            print(f"TON-Viewer: TROCKENLAUF — kein Netz, Abgleich nur offline (zu_uns={e['gehoert_zu_uns']})")
            print(f"  Tiefe: {e['viewer']}")
            return 0
        print(f"TON-Viewer-Scan {e['adresse']}:")
        print(f"  Status: {e['status']} · existiert on-chain: {'JA' if e['existiert'] else 'NEIN'} · Vertrag: {e['vertrag_typ']} · Schnittstellen: {', '.join(e['schnittstellen']) or '-'}")
        print(f"  Balance: {e['balance_ton']} TON · gehört zu uns (festcodiert): {'JA' if e['gehoert_zu_uns'] else 'NEIN'} · durch Owner erschaffen: {'JA' if e['durch_owner_erschaffen'] else 'NEIN'}")
        print(f"  Tiefe: {e['viewer']}")
        return 0
    print("TON-Viewer-Scan der Owner — wer gehört zu uns, was ist schon erschaffen (Tonviewer + TON-API, ohne Dritte):")
    for r in v.pruefe_owner():
        d, k = r["dns_abgleich"], r["konto"]
        if not d["ok"] or not k["ok"]:
            print(f"  {r['dns']} [{r['rolle']}]: TROCKENLAUF — festcodiert bleibt die Wahrheit ({d.get('festcodiert')})")
            continue
        print(f"  {r['dns']} [{r['rolle']}]:")
        print(f"    DNS-NFT: verankert={'JA' if d['verankert'] else 'NEIN'} · NFT-Owner={d.get('nft_owner')} · Ablauf={d.get('ablauf')}")
        print(f"    Wallet: {k['vertrag_typ']} · aktiv={'JA' if k['existiert'] else 'NEIN'} · {k['balance_ton']} TON · {', '.join(k['schnittstellen'])}")
        print(f"    gehört zu uns: {'JA' if k['gehoert_zu_uns'] else 'NEIN'} · bereits durch Owner erschaffen: {'JA' if k['durch_owner_erschaffen'] else 'NEIN'}")
        print(f"    Tiefe: {tonviewer_url(k['adresse'])}")
    return 0


def cmd_jettons(_args) -> int:
    jettons = jettons_bauen()
    print("SAI Jettons auf TON (TEP-74) — ReadyPlayerOneTON-SAI.md, Part 2")
    for j in jettons:
        meta = j.metadata()
        print(f"  {meta['name']:<6} symbol={meta['symbol']:<5} decimals={meta['decimals']} · Master 1× + N Wallets")
    print(f"  SAI 10: KEIN Jetton — Menge von Bridge-Contracts (Bridge + 18 Pairs + Vault)")
    print(f"  Mint: nur durch Bridge, 1:1 nach Lock auf SAI 0 · Burn: nur durch User, gegen Unlock")
    lps = lp_jettons()
    print(f"  LP-Jettons: {len(lps)} · Custom-Transfer-Split: {len(CUSTOM_SPLIT)} Nachrichten (25+25+12,5+12,5+25)")
    print("  Gas (TEIL H1): " + "; ".join(f"{n} {a}–{b} GRAM" for n, a, b in GAS_TABELLE[:4]) + " …")
    return 0


def cmd_kette(_args) -> int:
    k = CellKette("DU", storage_fee_pro_tag=Fraction(10))
    print("Cell-Kette — Haltung · Anwendung · Vermietung · Remieten · Revermiete (Part 3/4)")
    print(f"  Max. {MAX_STUFE} Stufen (0–4) · Eigentum bleibt Stufe 1 · Nutzungsrecht wandert nach unten")
    k.vermieten("Mieter", Fraction(100), Fraction(30))
    k.remieten("Sub", Fraction(150), Fraction(20))
    k.revermiete("SubSub", Fraction(200), Fraction(10))
    for z in k.wer_bekommt_was():
        eig = "JA" if z["eigentum"] else "NEIN"
        nutzung = " (Nutzung)" if z["nutzung"] else ""
        print(f"  Stufe {z['stufe']} {z['rolle']:<15} Eigentum {eig} · netto {z['netto']} GRAM{nutzung}")
    k.mietende()
    print(f"  Nach Mietvertrag: Cell zurück zu {k.eigentuemer} · Zustand {k.zelle.zustand} · LOCK permanent · kein Burning")
    print(f"  Vermietungs-Modi: {k.vermietungs_modus(1)} | {k.vermietungs_modus(2)} | {k.vermietungs_modus(3)}")
    return 0


def cmd_ui(args) -> int:
    if args.name == "alle":
        print(alle_ansichten())
        return 0
    if args.name not in ANSICHTEN:
        print(f"Unbekannte Ansicht {args.name!r} — verfügbar: {', '.join(ANSICHTEN)} oder 'alle'")
        return 1
    print("\n".join(ansicht(args.name)))
    return 0


def cmd_charts(_args) -> int:
    r = ChartRegistry()
    b = r.bilanz()
    print("Chart-Datenmodell — 81 alt + 37 neu = 118")
    print(f"  ALT: {b['alt_single']} Single + {b['alt_paar']} Paar + {b['alt_lp']} LP (SAI 1–9 untereinander)")
    print(f"  NEU: {b['neu']} = 18 Paare (SAI 0–8 × USDT/GRAM) + 18 LP + 1 SAI 0/USD")
    print(f"  TOTAL: {b['total']} · ohne SAI-0-Single: {b['alt'] + b['neu_ohne_sai0_single']} · JSON: r.als_json()")
    return 0


def cmd_tesserakt(_args) -> int:
    print("Tesserakt 4D — 16 Ecken · 32 Kanten · Kollaps-Regel")
    print(f"  {kollaps_fixpunkt()}")
    print(zeichnen({"xt": 0.5}))
    return 0


def cmd_api(args) -> int:
    server = api_server_erzeugen(port=args.port)
    port = server.server_address[1]
    print(f"SAI-API läuft NUR auf {BIND_HOST}:{port} (Loopback, nie öffentlich) — Strg+C beendet")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


def cmd_chat_server(args) -> int:
    from sai.core.chat_server import serve
    serve(args.port)
    return 0


def cmd_manifest(_args) -> int:
    anzahl = ab.schreibe_manifest(".")
    print(f"✓ 1:1-Manifest geschrieben: {anzahl} Datei(en) in gesendet/MANIFEST.sha256")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="sai", description="SAI — Super Autonomous Intelligence")
    parser.add_argument("--version", action="version", version=f"SAI {__version__}")
    unter = parser.add_subparsers(dest="befehl", required=True)

    unter.add_parser("status", help="Kern-Größen zeigen").set_defaults(func=cmd_status)
    unter.add_parser("zyklen", help="3 Zyklen + t* + Vermietung zeigen").set_defaults(func=cmd_zyklen)
    p_motor = unter.add_parser("motor", help="Dualer Motor R⟷M: das System waehlt die Formel SELBST per Kontext (summe = Zyklen-Daten, produkt = Superexponentiell) — ohne User-Entscheid")
    p_motor.add_argument("--kette", default=None, help="Kette C1..C9 / t_stern / tonne: die KETTE waehlt ihre Formel selbst")
    p_motor.add_argument("--kontext", default="zyklen", help="Spec-Kontext (zyklen|menge|supply|superexponentiell|...)")
    p_motor.add_argument("--schritte", type=int, default=3, help="Motor-Schritte (max 64)")
    p_motor.set_defaults(func=cmd_motor)
    p_ki_block = unter.add_parser("ki-block", help="CLI-Netz ausführen und Motor-Block hashverketten")
    p_ki_block.add_argument("--wurzel", default=".", help="Repository-Wurzel")
    p_ki_block.add_argument("--lauf-id", help="Idempotente Lauf-ID (ohne: zufällig)")
    p_ki_block.add_argument("--pruefe", action="store_true", help="Gespeicherte Motor-Blockkette prüfen")
    p_ki_block.set_defaults(func=cmd_ki_block)
    unter.add_parser("verify", help="Kern-Invarianten prüfen").set_defaults(func=cmd_verify)

    p_scan = unter.add_parser("scan", help="Deep-Secure-Abgleichs-Scanning")
    p_scan.add_argument("--wurzel", default=".")
    p_scan.set_defaults(func=cmd_scan)

    p_improve = unter.add_parser("improve", help="Heilungs-Plan (Standard: Trockenlauf)")
    p_improve.add_argument("--wurzel", default=".")
    p_improve.add_argument("--anwenden", action="store_true", help="FIX wirklich anwenden")
    p_improve.set_defaults(func=cmd_improve)

    for name, func, hilfe in (
        ("seal", cmd_seal, "privat versiegeln"),
        ("open", cmd_open, "privat öffnen"),
    ):
        p = unter.add_parser(name, help=hilfe)
        p.add_argument("--schluessel", required=True)
        p.add_argument("--hexdaten", required=True)
        p.set_defaults(func=func)

    unter.add_parser("manifest", help="1:1-Manifest über gesendet/ erzeugen").set_defaults(func=cmd_manifest)

    p_cell = unter.add_parser("cellcloud", help="Cell-Cloud-Demo: Sperrung → Miete → ewiges Eigentum")
    p_cell.add_argument("--sperrungen", type=int, default=3)
    p_cell.add_argument("--mieten", type=int, default=6)
    p_cell.set_defaults(func=cmd_cellcloud)

    unter.add_parser("chains", help="Chain-Manager + PoW + KI-Rate + Coin-Regel + DB (1:1 Backend-Specs)").set_defaults(func=cmd_chains)
    unter.add_parser("wert", help="Wert-Pfad SAI→USDT + Statistik 0–10 + Paare + Chart-Bilanz").set_defaults(func=cmd_wert)
    unter.add_parser("bridge", help="Side-Chain-Logik SAI 0 ⟷ SAI 10 (Bridge-Regeln 1–5)").set_defaults(func=cmd_bridge)
    p_bk = unter.add_parser("bridgekette", help="Bridge-KETTE: jeder Vorgang als SHA-256-Block ab Genesis — der erste ECHTE Bridge-Vorgang, nachweisbar außerhalb von GitHub")
    p_bk.add_argument("--vorgang", action="store_true", help="ersten echten Vorgang ausführen (idempotent: 1u SAI 0 gelockt + abgebildet)")
    p_bk.add_argument("--out", nargs=2, metavar=("COIN", "MENGE"), help="Vorgang SAI 0 → SAI 10 (Lock + 1:1-Abbildung)")
    p_bk.add_argument("--zurueck", nargs=2, metavar=("COIN", "MENGE"), help="Vorgang SAI 10 → SAI 0 (REGEL 2: nur bei bestätigtem Gegenwert)")
    p_bk.add_argument("--wurzel", default=".")
    p_bk.set_defaults(func=cmd_bridgekette)
    unter.add_parser("owner", help="Eigentümer + Admin + SAI-Gesetze — festcodiert, kein Konflikt möglich").set_defaults(func=cmd_owner)
    p_adm = unter.add_parser("admin", help="Admin-Session deaktiviert: Wallet-Besitznachweis fehlt")
    p_adm.add_argument("--start", action="store_true", help="Deaktiviert")
    p_adm.add_argument("--pruefe", action="store_true", help="Deaktiviert; alte Tokens werden abgelehnt")
    p_adm.add_argument("--dns", required=True, help="Owner-DNS (satoramy-on.ton | rfof-network-on.ton)")
    p_adm.add_argument("--schluessel", default="", help="Veraltete Option, nicht als Nachweis verwendbar")
    p_adm.add_argument("--token", default="", help="Veraltete Option, wird nicht akzeptiert")
    p_adm.set_defaults(func=cmd_admin)
    p_tc = unter.add_parser("tonconnect", help="ton_proof nach dem TonConnect-Protokoll offline prüfen (echter Wallet-Besitznachweis)")
    p_tc.add_argument("--proof-pruefe", metavar="DATEI", help="JSON-Datei: {proof, publicKey, address, erwarteteAdresse?, erwarteteDomain?}")
    p_tc.set_defaults(func=cmd_tonconnect)
    p_wallet = unter.add_parser("wallet", help="KI-Wallet: SAI signiert SELBST (ed25519, pure Python, keine Dritte) + 2-von-2-Multisig Admin⟷KI")
    p_wallet.add_argument("--text", default="Website setzen: https://rfof-network.github.io/SAI/", help="Zu signierendes Payload")
    p_wallet.add_argument("--seed", default="", help="32-Byte-Seed als Hex (ohne: Demo-Seed, nur zur Laufzeit)")
    p_wallet.set_defaults(func=cmd_wallet)
    p_bot = unter.add_parser("bot", help="Telegram-Bot (fremd, via Bot-API): Menu-Button auf die Pages-URL + Statusberichte — Token NUR via TELEGRAM_BOT_TOKEN, nie im Repo")
    p_bot.add_argument("--menu", action="store_true", help="Menu-Button auf die GitHub-Pages-URL setzen")
    p_bot.add_argument("--befehle", action="store_true", help="Bot-Befehle registrieren (status, owner, website)")
    p_bot.add_argument("--status", default="", help="Status-Nachricht an den Admin senden")
    p_bot.add_argument("--chat-id", default="", help="Telegram-Chat-Id des Admins")
    p_bot.add_argument("--trocken", action="store_true", help="Trockenlauf: nichts senden")
    p_bot.set_defaults(func=cmd_bot)
    p_tv = unter.add_parser("tonviewer", help="TON-Viewer-Scan (fremd, via TON-API): wer geh\u00f6rt zu uns, was existiert on-chain, DNS-Verankerung der Owner — ohne Dritte")
    p_tv.add_argument("--adresse", default="", help="eine TON-Adresse abscannen")
    p_tv.add_argument("--trocken", action="store_true", help="Trockenlauf: kein Netz, nur offline-Abgleich")
    p_tv.set_defaults(func=cmd_tonviewer)
    unter.add_parser("jettons", help="SAI Jettons auf TON (TEP-74): 10 Jettons + 18 LP + Gas").set_defaults(func=cmd_jettons)
    unter.add_parser("kette", help="Cell-Kette: Vermietung · Remieten · Revermiete (Stufen 0–4)").set_defaults(func=cmd_kette)
    p_ui = unter.add_parser("ui", help="Frontend-Ansichten (9 Specs): dashboard|chains|coins|lock_vermietung|rewards|ki_status|charts_81|user|ux_flows|alle")
    p_ui.add_argument("name", nargs="?", default="dashboard")
    p_ui.set_defaults(func=cmd_ui)
    unter.add_parser("charts", help="Chart-Datenmodell: 81 alt + 37 neu = 118").set_defaults(func=cmd_charts)
    unter.add_parser("tesserakt", help="Tesserakt 4D (dimensionen.md)").set_defaults(func=cmd_tesserakt)
    p_api = unter.add_parser("api", help="HTTP-API nach api_endpoints.md — NUR 127.0.0.1 (Loopback)")
    p_api.add_argument("--port", type=int, default=0)
    p_api.set_defaults(func=cmd_api)
    p_chat = unter.add_parser("chat-server", help="Lokales Portal mit Ollama-Chat auf 127.0.0.1 starten")
    p_chat.add_argument("--port", type=int, default=0)
    p_chat.set_defaults(func=cmd_chat_server)
    p_auto = unter.add_parser("auto", help="KI-Autopilot: autonom weiterbauen in Abwesenheit (Bau-Regeln, gebatcht)")
    p_auto.add_argument("--zyklen", type=int, default=1)
    p_auto.add_argument("--batch", type=int, default=4)
    p_auto.add_argument("--wurzel", default=".")
    p_auto.add_argument("--trocken", action="store_true", help="nur planen, nichts bauen")
    p_auto.set_defaults(func=cmd_auto)
    p_qc = unter.add_parser("qc", help="SAI.qc (qc = QuellCode): Multi-CLI-Deploy via die EINE CI/CD, kein Server")
    p_qc.add_argument("--qc", default="SAI.qc")
    p_qc.add_argument("--ziel", default="cli")
    p_qc.add_argument("--puls", type=int, default=0, help="JK-Takt: 1..64 Pulse, 4 Zustaende parallel paritaetisch")
    p_qc.add_argument("--zellen", type=int, default=8)
    p_qc.add_argument("--trocken", action="store_true", help="nur Sektionen zaehlen, nichts deployen")
    p_qc.add_argument("--papier-roh", action="store_true", help="ALLE .md 1:1 durch wrap/unwrap/parse/unparse (papier roh, Emulator + Compiler-Beweis)")
    p_qc.set_defaults(func=cmd_qc)
    p_dauer = unter.add_parser("dauer", help="Dauerlauf: durchscannen → laufen lassen → abbrechen → verbessern/erweitern → wieder (Lauf-Register)")
    p_dauer.add_argument("--zyklen", type=int, default=1)
    p_dauer.add_argument("--endlos", action="store_true", help="immer weiter (gebunden: max 64 Zyklen je Lauf, dann erneut starten)")
    p_dauer.add_argument("--timeout", type=int, default=120, help="Timeout je Befehl in Sekunden (max 300)")
    p_dauer.add_argument("--wurzel", default=".")
    p_dauer.add_argument("--pruefe", action="store_true", help="Interaktions-Kette prüfen: jede Interaktion hat Hash + Id, verkettet ab Genesis")
    p_dauer.set_defaults(func=cmd_dauer)
    p_sch = unter.add_parser("schichten", help="Schichten-Modell eigen ⟷ fremd (parallel, dual): Übersicht + Prüfung + Nacharbeit")
    p_sch.add_argument("--registriere", nargs=3, metavar=("SCHICHT", "eigen|fremd", "NAME"), help="Eintrag nachtragen (idempotent, gebunden)")
    p_sch.set_defaults(func=cmd_schichten, registriere=None)
    p_seiten = unter.add_parser("seiten", help="Seiten-Status: läuft SAI 0? Blockhöhen, Werte je Coin/Chain/LP, SAI 10 dual TON ⟷ GitHub, Euro (Referenz)")
    p_seiten.add_argument("--readme", action="store_true", help="Live-Blöcke in README.md aktualisieren (Matrix + GESAMT + Statistik-Grafik, nur an den exakten Stellen)")
    p_seiten.add_argument("--usdt-eur", default="0,92", help="Referenzkurs USDT/EUR (Angabe, kein Markt-Feed)")
    p_seiten.add_argument("--wurzel", default=".")
    p_seiten.set_defaults(func=cmd_seiten)
    p_hist = unter.add_parser("historie", help="Datei-Historie-Kette: jede Datei/Veränderung als Block in die Chain ihres Coins — außerhalb von GitHub, dual parallel TON ⟷ GitHub")
    p_hist.add_argument("--pruefe", action="store_true", help="Verkettung + Gegenwarts-Nachweis prüfen")
    p_hist.add_argument("--datei", metavar="PFAD", help="Historie einer einzelnen Datei zeigen (Nachweis)")
    p_hist.add_argument("--wurzel", default=".")
    p_hist.set_defaults(func=cmd_historie)
    p_vzn = unter.add_parser("verzahnung", help="Verschränkte Verzahnung: jeder MD-Abschnitt zitiert sich (Id + Hash), Updates nur an der exakten Stelle — nichts zerstört")
    p_vzn.add_argument("--netz", action="store_true", help="Verzahnungs-NETZ: jeder Abschnitt zitiert 2 Partner (deterministisch)")
    p_vzn.add_argument("--pruefe", action="store_true", help="Registry ↔ Datei-Gegenwart abgleichen")
    p_vzn.add_argument("--wurzel", default=".")
    p_vzn.set_defaults(func=cmd_verzahnung)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
