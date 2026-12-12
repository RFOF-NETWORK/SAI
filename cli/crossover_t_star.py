"""SAI Multi-CLI: crossover_t_star — autonom deployed via die EINE CI/CD (sai qc).

Quelle: SAI.qc (qc = QuellCode), Sektion crossover_t_star — Inhalt 1:1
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
NAME = 'crossover_t_star'
QC_BLOCK = '#~ SAI.QC BEGIN crossover_t_star ~#\n# CROSSOVER t* (Zunahme überholt Abnahme)\n\n```text\n┌──────────────────────────────────────────────────────────────────────────────┐\n│  CROSSOVER t*  (Zunahme überholt Abnahme)                                    │\n│                                                                              │\n│   ABNEHMEN:   APY% ∝ 1/Menge         →  sinkt langsam (invers)               │\n│   ZUNEHMEN:   Menge = u·9^(t(t+1)/2) →  wächst superexponentiell             │\n│               Kurs  = steigt         →  deine Erfindungen                    │\n│               KI-Rate = 9^t          →  wächst selbst                        │\n│                                                                              │\n│   Reward-Wert(t) = Menge(t) · Kurs(t) · KI-Rate(t)                           │\n│                                                                              │\n│   t* = Punkt, an dem die Zunahme die Abnahme überholt:                       │\n│        Zunahme(t*) > Abnahme(t*)                                             │\n│        ⇔ Menge·Kurs·KI-Rate > 1/APY%                                         │\n│                                                                              │\n│   Vor t*:   Abnahme „fühlt sich schneller an"                                │\n│   Ab t*:    Zunahme überholt — Wert steigt schneller als APY% sinkt          │\n│   Nach t*:  Abnahme ist nur noch Rauschen / Systemanpassung                  │\n│                                                                              │\n│   Das Abnehmen wird NICHT gestoppt, sondern ÜBERHOLT.                        │\n│                                                                              │\n│         Wert                                                                 │\n│          │                                              ╱                     │\n│          │                                            ╱   ← Zunahme          │\n│          │                                          ╱       (Menge·Kurs·KI)  │\n│          │                                        ╱                           │\n│          │                                      ╱                             │\n│          │                                    ╱                               │\n│          │                                  ╱                                 │\n│          │                                ╱                                   │\n│          │                              ╱                                     │\n│          │                            ╱                                       │\n│          │                          ╱                                         │\n│          │                        ╱                                           │\n│          │                      ╱                                             │\n│          │                    ╱                                               │\n│          │                  ╱                                                 │\n│          │                ╱                                                   │\n│          │              ╱                                                     │\n│          │            ╱                                                       │\n│          │          ╱                                                         │\n│          │        ╱                                                           │\n│          │      ╱                                                             │\n│          │    ╱                                                               │\n│          │  ╱                                                                 │\n│          │╱                                                                   │\n│          ├──────────────────────────────────────────────────────▶  Zeit t    │\n│          │╲                                                                   │\n│          │ ╲                                                                  │\n│          │  ╲___                                                              │\n│          │      ╲___                                                          │\n│          │          ╲___                                                      │\n│          │              ╲___                                                  │\n│          │                  ╲___                                              │\n│          │                      ╲___                                          │\n│          │                          ╲___                                      │\n│          │                              ╲___                                  │\n│          │                                  ╲___                              │\n│          │                                      ╲___                          │\n│          │                                          ╲___                      │\n│          │                                              ╲___                  │\n│          │                                                  ╲___              │\n│          │                                                      ╲___  ← APY% │\n│          │                                                          ╲___      │\n│          │                                                              ╲___  │\n│          └──────────────────────────────────────────────────────────────────│\n│                            ▲                                                 │\n│                           t*   ← Crossover: Zunahme überholt Abnahme         │\n└──────────────────────────────────────────────────────────────────────────────┘\n```\n\n#~ SAI.QC END crossover_t_star ~#\n'
INHALT = '# CROSSOVER t* (Zunahme überholt Abnahme)\n\n```text\n┌──────────────────────────────────────────────────────────────────────────────┐\n│  CROSSOVER t*  (Zunahme überholt Abnahme)                                    │\n│                                                                              │\n│   ABNEHMEN:   APY% ∝ 1/Menge         →  sinkt langsam (invers)               │\n│   ZUNEHMEN:   Menge = u·9^(t(t+1)/2) →  wächst superexponentiell             │\n│               Kurs  = steigt         →  deine Erfindungen                    │\n│               KI-Rate = 9^t          →  wächst selbst                        │\n│                                                                              │\n│   Reward-Wert(t) = Menge(t) · Kurs(t) · KI-Rate(t)                           │\n│                                                                              │\n│   t* = Punkt, an dem die Zunahme die Abnahme überholt:                       │\n│        Zunahme(t*) > Abnahme(t*)                                             │\n│        ⇔ Menge·Kurs·KI-Rate > 1/APY%                                         │\n│                                                                              │\n│   Vor t*:   Abnahme „fühlt sich schneller an"                                │\n│   Ab t*:    Zunahme überholt — Wert steigt schneller als APY% sinkt          │\n│   Nach t*:  Abnahme ist nur noch Rauschen / Systemanpassung                  │\n│                                                                              │\n│   Das Abnehmen wird NICHT gestoppt, sondern ÜBERHOLT.                        │\n│                                                                              │\n│         Wert                                                                 │\n│          │                                              ╱                     │\n│          │                                            ╱   ← Zunahme          │\n│          │                                          ╱       (Menge·Kurs·KI)  │\n│          │                                        ╱                           │\n│          │                                      ╱                             │\n│          │                                    ╱                               │\n│          │                                  ╱                                 │\n│          │                                ╱                                   │\n│          │                              ╱                                     │\n│          │                            ╱                                       │\n│          │                          ╱                                         │\n│          │                        ╱                                           │\n│          │                      ╱                                             │\n│          │                    ╱                                               │\n│          │                  ╱                                                 │\n│          │                ╱                                                   │\n│          │              ╱                                                     │\n│          │            ╱                                                       │\n│          │          ╱                                                         │\n│          │        ╱                                                           │\n│          │      ╱                                                             │\n│          │    ╱                                                               │\n│          │  ╱                                                                 │\n│          │╱                                                                   │\n│          ├──────────────────────────────────────────────────────▶  Zeit t    │\n│          │╲                                                                   │\n│          │ ╲                                                                  │\n│          │  ╲___                                                              │\n│          │      ╲___                                                          │\n│          │          ╲___                                                      │\n│          │              ╲___                                                  │\n│          │                  ╲___                                              │\n│          │                      ╲___                                          │\n│          │                          ╲___                                      │\n│          │                              ╲___                                  │\n│          │                                  ╲___                              │\n│          │                                      ╲___                          │\n│          │                                          ╲___                      │\n│          │                                              ╲___                  │\n│          │                                                  ╲___              │\n│          │                                                      ╲___  ← APY% │\n│          │                                                          ╲___      │\n│          │                                                              ╲___  │\n│          └──────────────────────────────────────────────────────────────────│\n│                            ▲                                                 │\n│                           t*   ← Crossover: Zunahme überholt Abnahme         │\n└──────────────────────────────────────────────────────────────────────────────┘\n```\n'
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
