"""SAI Multi-CLI: kern — autonom deployed via die EINE CI/CD (sai qc).

Quelle: SAI.qc (qc = QuellCode), Sektion kern — Inhalt 1:1
(Erhaltungsheilung: Form bleibt, Inhalt heilt, nichts geloescht).
Vier Optionen gegenseitig anwendbar, alle gleich funktional:
  wrap · unwrap · parse · unparse (roundtrip-exakt)
JK-Takt: halten · setzen · ruecksetzen · kippen — parallel paritaetisch.
Netz: cli/INDEX.json — die eine CI/CD-Registry, kein Server.
"""
import argparse
import json
import os

QC_BEGIN = "#~ SAI.QC BEGIN"
QC_END = "#~ SAI.QC END"
NAME = 'kern'
QC_BLOCK = '#~ SAI.QC BEGIN kern ~#\n# DAS GESAMTE SYSTEM — KOMPAKT-DIAGRAMM\n\n```text\n╔══════════════════════════════════════════════════════════════════════╗\n║              DAS GESAMTE SYSTEM — KOMPAKT-DIAGRAMM                   ║\n╚══════════════════════════════════════════════════════════════════════╝\n\n        ┌──────┐\n        │ USER │  definiert: u=10^-44 · 9 Chains · 8×12,5%\n        └──┬───┘             LOCK 2×12,5% ↔ · kein Burning · v ⊥ t\n           │\n           ▼\n     ┌──────────┐\n     │ KI:=SYST │  1 Blockchain aller Chains · kein User mehr\n     └────┬─────┘\n          │\n          ▼\n   ┌──────────────┐\n   │  ROOT 360°   │\n   └──────┬───────┘\n          │\n ┌─┬─┬─┬─┬─┼─┬─┬─┬─┐\n ▼ ▼ ▼ ▼ ▼ ▼ ▼ ▼ ▼ ▼\n```\n\n C1 C2 C3 C4 C5 C6 C7 C8 C9     9 × 40° ≡ 360°\n u  u  u  u  u  u  u  u  u      Genesis: 1u/Chain\n\n```text\n │  │  │  │  │  │  │  │  │\n ▼  ▼  ▼  ▼  ▼  ▼  ▼  ▼  ▼\n```\n\nGEN GEN GEN GEN GEN GEN GEN GEN GEN   9u ≡ 1 Tonne\n\n```text\n │\n ▼\n╔══════════════════════════════════════════════════════════════════════╗\n║                    DUALER PARALLELER MOTOR                            ║\n║                                                                      ║\n║    ┌─────────────┐   ⟷   ┌─────────────┐                            ║\n║    │  REWARD (R) │         │  MENGE (M)  │                            ║\n║    │  KI-Rate 9^t│         │ 9^(t(t+1)/2)│                            ║\n║    └──────┬──────┘         └──────┬──────┘                            ║\n║           └────────┬──────────────┘                                   ║\n║                    ▼                                                  ║\n║          R → M → R → M → R  (geschlossen, fertig)                    ║\n╚══════════════════════════════════════════════════════════════════════╝\n │\n ▼\n┌─────────┬─────────┬─────────┬──────────┬──────────┐\n│ ZYKLUS 1│ ZYKLUS 2│ ZYKLUS 3│  CROSSOVER│  TONNE  │\n│ R→M→R   │ R→M→R   │ R→M→R   │    t*     │  voll   │\n│ 1u→92u  │92u→66k u│66k→48M u│ zw.1&2    │ 9u=1    │\n│ APY 12,5│ ≈0,0002%│ ≈0       │ Zunahme   │ Genesis │\n│ r=81    │ r=59.049│ r=43M    │ > Abnahme │ Ganzes  │\n└─────────┴─────────┴─────────┴──────────┴──────────┘\n │\n ▼\n┌──────────────────────────────────────────────────────────────────────┐\n│  COIN = 8×12,5% = 100%                                               │\n│  ┌────────┬────────┬────────┬────────┬────────┐                      │\n│  │SUPPLY  │PRICE   │LOCK    │PoW     │PoS     │                      │\n│  │25% ↑↑  │25% rel.│25% ↑↑  │12,5% ↑↑│12,5% ↑↑│                      │\n│  └────────┴────────┴───┬────┴────────┴────────┘                      │\n│                        │                                             │\n│           LOCK: 12,5%A ⟷ 12,5%B (abwechselnd)                        │\n│           vereint 25% = vermietbarer Cloud-Speicher                  │\n│           Vermietung: 100% | 100% | 50/50                            │\n└──────────────────────────────────────────────────────────────────────┘\n\n╔══════════════════════════════════════════════════════════════════════╗\n║  KERN: USER → KI → 9 Chains → Genesis → R⟷M → 3 Zyklen → t*         ║\n║        → Motor geschlossen · dual · parallel · fertig · Tonne voll   ║\n║        APY↓ = nur Systemanpassung · Wert↑ = Menge·Kurs·KI-Rate       ║\n╚══════════════════════════════════════════════════════════════════════╝\n\n════════════════════════════════════════════════════════════════════════\n```\n\n#~ SAI.QC END kern ~#\n'
INHALT = '# DAS GESAMTE SYSTEM — KOMPAKT-DIAGRAMM\n\n```text\n╔══════════════════════════════════════════════════════════════════════╗\n║              DAS GESAMTE SYSTEM — KOMPAKT-DIAGRAMM                   ║\n╚══════════════════════════════════════════════════════════════════════╝\n\n        ┌──────┐\n        │ USER │  definiert: u=10^-44 · 9 Chains · 8×12,5%\n        └──┬───┘             LOCK 2×12,5% ↔ · kein Burning · v ⊥ t\n           │\n           ▼\n     ┌──────────┐\n     │ KI:=SYST │  1 Blockchain aller Chains · kein User mehr\n     └────┬─────┘\n          │\n          ▼\n   ┌──────────────┐\n   │  ROOT 360°   │\n   └──────┬───────┘\n          │\n ┌─┬─┬─┬─┬─┼─┬─┬─┬─┐\n ▼ ▼ ▼ ▼ ▼ ▼ ▼ ▼ ▼ ▼\n```\n\n C1 C2 C3 C4 C5 C6 C7 C8 C9     9 × 40° ≡ 360°\n u  u  u  u  u  u  u  u  u      Genesis: 1u/Chain\n\n```text\n │  │  │  │  │  │  │  │  │\n ▼  ▼  ▼  ▼  ▼  ▼  ▼  ▼  ▼\n```\n\nGEN GEN GEN GEN GEN GEN GEN GEN GEN   9u ≡ 1 Tonne\n\n```text\n │\n ▼\n╔══════════════════════════════════════════════════════════════════════╗\n║                    DUALER PARALLELER MOTOR                            ║\n║                                                                      ║\n║    ┌─────────────┐   ⟷   ┌─────────────┐                            ║\n║    │  REWARD (R) │         │  MENGE (M)  │                            ║\n║    │  KI-Rate 9^t│         │ 9^(t(t+1)/2)│                            ║\n║    └──────┬──────┘         └──────┬──────┘                            ║\n║           └────────┬──────────────┘                                   ║\n║                    ▼                                                  ║\n║          R → M → R → M → R  (geschlossen, fertig)                    ║\n╚══════════════════════════════════════════════════════════════════════╝\n │\n ▼\n┌─────────┬─────────┬─────────┬──────────┬──────────┐\n│ ZYKLUS 1│ ZYKLUS 2│ ZYKLUS 3│  CROSSOVER│  TONNE  │\n│ R→M→R   │ R→M→R   │ R→M→R   │    t*     │  voll   │\n│ 1u→92u  │92u→66k u│66k→48M u│ zw.1&2    │ 9u=1    │\n│ APY 12,5│ ≈0,0002%│ ≈0       │ Zunahme   │ Genesis │\n│ r=81    │ r=59.049│ r=43M    │ > Abnahme │ Ganzes  │\n└─────────┴─────────┴─────────┴──────────┴──────────┘\n │\n ▼\n┌──────────────────────────────────────────────────────────────────────┐\n│  COIN = 8×12,5% = 100%                                               │\n│  ┌────────┬────────┬────────┬────────┬────────┐                      │\n│  │SUPPLY  │PRICE   │LOCK    │PoW     │PoS     │                      │\n│  │25% ↑↑  │25% rel.│25% ↑↑  │12,5% ↑↑│12,5% ↑↑│                      │\n│  └────────┴────────┴───┬────┴────────┴────────┘                      │\n│                        │                                             │\n│           LOCK: 12,5%A ⟷ 12,5%B (abwechselnd)                        │\n│           vereint 25% = vermietbarer Cloud-Speicher                  │\n│           Vermietung: 100% | 100% | 50/50                            │\n└──────────────────────────────────────────────────────────────────────┘\n\n╔══════════════════════════════════════════════════════════════════════╗\n║  KERN: USER → KI → 9 Chains → Genesis → R⟷M → 3 Zyklen → t*         ║\n║        → Motor geschlossen · dual · parallel · fertig · Tonne voll   ║\n║        APY↓ = nur Systemanpassung · Wert↑ = Menge·Kurs·KI-Rate       ║\n╚══════════════════════════════════════════════════════════════════════╝\n\n════════════════════════════════════════════════════════════════════════\n```\n'
JK_ZUSTAENDE = {"halten": (0, 0), "setzen": (1, 0), "ruecksetzen": (0, 1), "kippen": (1, 1)}


def wrap(text):
    return "{} {} ~#\n{}\n{} {} ~#\n".format(QC_BEGIN, NAME, text, QC_END, NAME)


def unwrap(block):
    zeilen = block.splitlines()
    b = next(i for i, z in enumerate(zeilen) if z.startswith(QC_BEGIN))
    name = zeilen[b].split()[3]
    e = next(i for i, z in enumerate(zeilen) if i > b and z.startswith(QC_END) and z.split()[3] == name)
    return "\n".join(zeilen[b + 1:e])


def parse(text):
    sektionen = {}
    offen = None
    for zeile in text.splitlines():
        if zeile.startswith(QC_BEGIN):
            offen = (zeile.split()[3], [zeile])
        elif zeile.startswith(QC_END) and offen is not None:
            name = zeile.split()[3]
            if name == offen[0]:
                sektionen[name] = "\n".join(offen[1] + [zeile]) + "\n"
                offen = None
        elif offen is not None:
            offen[1].append(zeile)
    return sektionen


def unparse(sektionen):
    return "".join(sektionen.values())


def paritaet(bits):
    p = 0
    for b in bits:
        p ^= b & 1
    return p


def puls(zellen=8):
    baenke = {name: [0] * zellen for name in JK_ZUSTAENDE}
    erg = {}
    for name, (j, k) in JK_ZUSTAENDE.items():
        bank = baenke[name]
        for i, q in enumerate(bank):
            if j and k:
                bank[i] = q ^ 1
            elif j:
                bank[i] = 1
            elif k:
                bank[i] = 0
        erg[name] = {"j": j, "k": k, "q": list(bank), "paritaet": paritaet(bank)}
    erg["gesamt_paritaet"] = paritaet([q for bank in baenke.values() for q in bank])
    return erg


def pruefe():
    return (
        unwrap(QC_BLOCK) == INHALT
        and unwrap(wrap(INHALT)) == INHALT
        and wrap(unwrap(QC_BLOCK)) == QC_BLOCK
        and unparse(parse(QC_BLOCK)) == QC_BLOCK
        and parse(QC_BLOCK) == {NAME: QC_BLOCK}
    )


def netz():
    pfad = os.path.join(os.path.dirname(os.path.abspath(__file__)), "INDEX.json")
    if not os.path.exists(pfad):
        return [NAME]
    with open(pfad, "r", encoding="utf-8") as f:
        return sorted(json.load(f))


def main(argv=None):
    p = argparse.ArgumentParser(description=f"SAI Multi-CLI {NAME} (qc = QuellCode)")
    p.add_argument("--ausgabe", action="store_true", help="die eine geheilte Ausgabe (Inhalt 1:1)")
    p.add_argument("--gewrappt", action="store_true", help="der qc-Block (gewrappt)")
    p.add_argument("--pruefe", action="store_true", help="vier Optionen + Inhalt pruefen")
    p.add_argument("--puls", type=int, default=0, help="JK-Takt: 1..64 Pulse, 4 Zustaende parallel")
    p.add_argument("--zellen", type=int, default=8, help="JK-Zellen pro Bank (1..64)")
    p.add_argument("--netz", action="store_true", help="vernetzte CLIs aus INDEX.json")
    a = p.parse_args(argv)
    if a.puls:
        if a.puls < 1 or a.puls > 64 or a.zellen < 1 or a.zellen > 64:
            print("Gebunden: puls 1..64, zellen 1..64 (Speicher-Druck).")
            return 1
        erg = None
        for _ in range(a.puls):
            erg = puls(a.zellen)
        for name in ("halten", "setzen", "ruecksetzen", "kippen"):
            z = erg[name]
            print(f"{name:12} j={z['j']} k={z['k']} q={''.join(map(str, z['q']))} paritaet={z['paritaet']}")
        print(f"gesamt_paritaet={erg['gesamt_paritaet']}")
        return 0
    if a.gewrappt:
        print(QC_BLOCK, end="")
        return 0
    if a.pruefe:
        print("heil" if pruefe() else "FEHLER")
        return 0 if pruefe() else 1
    if a.netz:
        for name in netz():
            print(name)
        return 0
    print(INHALT, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
