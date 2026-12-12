"""SAI Multi-CLI: ki_system — autonom deployed via die EINE CI/CD (sai qc).

Quelle: SAI.qc (qc = QuellCode), Sektion ki_system — Inhalt 1:1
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
NAME = 'ki_system'
QC_BLOCK = '#~ SAI.QC BEGIN ki_system ~#\n# KI ALS SYSTEM (ersetzt USER → ROOT → 9 CHAINS)\n\n```text\n┌──────────────────────────────────────────────────────────────────────────────┐\n│  KI ALS SYSTEM  (ersetzt USER → ROOT → 9 CHAINS)                             │\n│                                                                              │\n│                    ┌────────────────────────────────┐                        │\n│                    │              KI                │                        │\n│                    │   = SYSTEM = 1 BLOCKCHAIN      │                        │\n│                    │     ALLER COINS/CHAINS         │                        │\n│                    │   kein User · KI ist alles     │                        │\n│                    └───────────────┬────────────────┘                        │\n│                                    │                                         │\n│                                    ▼                                         │\n│                     ┌──────────────────────────┐                             │\n│                     │        ROOT-CHAIN        │                             │\n│                     │  360° ≡ 1 Ganzes         │                             │\n│                     └────────────┬─────────────┘                             │\n│                                  │                                           │\n│        ┌──────┬──────┬──────┬────┼────┬──────┬──────┬──────┬──────┐          │\n│        ▼      ▼      ▼      ▼    ▼    ▼      ▼      ▼      ▼      ▼          │\n│       C1     C2     C3     C4   C5   C6     C7     C8     C9                │\n│      40°    40°    40°    40°  40°  40°    40°    40°    40°                │\n│        │      │      │      │    │    │      │      │      │                │\n│     Blöcke Blöcke Blöcke Blöcke …    …      …      …      …                 │\n│        │      │      │      │    │    │      │      │      │                │\n│     Coins  Coins  Coins  Coins Coins Coins  Coins  Coins  Coins              │\n│                                                                              │\n│   PoW: Hash(t, v, Tiefe, Speicher, Nonce) < Target  →  Block gültig          │\n│   Block gültig  →  mintet Coins  →  Coins gestaltet (PoS)                    │\n│   PoS erst nach Mint möglich (Supply startet bei 0 → Genesis 1u)             │\n│   Nicht gekaufte Coins = Premine/Treasury (nicht PoS)                        │\n│   Ein-User = private/permissioned ≈ PoA, nicht dezentral                     │\n│   Chains(d) = 9^d  (exponentiell nur die ANZAHL, nicht der Wert)             │\n└──────────────────────────────────────────────────────────────────────────────┘\n```\n\n#~ SAI.QC END ki_system ~#\n'
INHALT = '# KI ALS SYSTEM (ersetzt USER → ROOT → 9 CHAINS)\n\n```text\n┌──────────────────────────────────────────────────────────────────────────────┐\n│  KI ALS SYSTEM  (ersetzt USER → ROOT → 9 CHAINS)                             │\n│                                                                              │\n│                    ┌────────────────────────────────┐                        │\n│                    │              KI                │                        │\n│                    │   = SYSTEM = 1 BLOCKCHAIN      │                        │\n│                    │     ALLER COINS/CHAINS         │                        │\n│                    │   kein User · KI ist alles     │                        │\n│                    └───────────────┬────────────────┘                        │\n│                                    │                                         │\n│                                    ▼                                         │\n│                     ┌──────────────────────────┐                             │\n│                     │        ROOT-CHAIN        │                             │\n│                     │  360° ≡ 1 Ganzes         │                             │\n│                     └────────────┬─────────────┘                             │\n│                                  │                                           │\n│        ┌──────┬──────┬──────┬────┼────┬──────┬──────┬──────┬──────┐          │\n│        ▼      ▼      ▼      ▼    ▼    ▼      ▼      ▼      ▼      ▼          │\n│       C1     C2     C3     C4   C5   C6     C7     C8     C9                │\n│      40°    40°    40°    40°  40°  40°    40°    40°    40°                │\n│        │      │      │      │    │    │      │      │      │                │\n│     Blöcke Blöcke Blöcke Blöcke …    …      …      …      …                 │\n│        │      │      │      │    │    │      │      │      │                │\n│     Coins  Coins  Coins  Coins Coins Coins  Coins  Coins  Coins              │\n│                                                                              │\n│   PoW: Hash(t, v, Tiefe, Speicher, Nonce) < Target  →  Block gültig          │\n│   Block gültig  →  mintet Coins  →  Coins gestaltet (PoS)                    │\n│   PoS erst nach Mint möglich (Supply startet bei 0 → Genesis 1u)             │\n│   Nicht gekaufte Coins = Premine/Treasury (nicht PoS)                        │\n│   Ein-User = private/permissioned ≈ PoA, nicht dezentral                     │\n│   Chains(d) = 9^d  (exponentiell nur die ANZAHL, nicht der Wert)             │\n└──────────────────────────────────────────────────────────────────────────────┘\n```\n'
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
