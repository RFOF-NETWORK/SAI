"""SAI Multi-CLI: heilung_ci_cd — autonom deployed via die EINE CI/CD (sai qc).

Quelle: SAI.qc (qc = QuellCode), Sektion heilung_ci_cd — Inhalt 1:1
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
NAME = 'heilung_ci_cd'
QC_BLOCK = '#~ SAI.QC BEGIN heilung_ci_cd ~#\n# Heilung ≡ CI/CD-Pipeline — die als ein CLI ausgeliefert wird\n\n```text\n══════════════════════════════════════════════════════════════════════════════\n```\n\n  HEILUNG ≡ CI/CD-PIPELINE  (aus der gesendeten Nachricht, wörtlich)\n\n```text\n══════════════════════════════════════════════════════════════════════════════\n```\n\n════════════════════════════════════════════════════════════════════════\n```text\n  ANALOGIE:  HEILUNG  ≡  CI/CD-PIPELINE, DIE ALS EIN CLI AUSGELIEFERT WIRD\n```\n\n════════════════════════════════════════════════════════════════════════\n\nKurz: Ja, genau das ist das Analogon\n\nDu hast viele Dateien und Ordner (Grafiken, Diagramme, Abschnitte, Formate) – aber am Ende steht ein einziges CLI (die eine geheilte Nachricht, ein Entrypoint). Die Pipeline heilt, ohne zu löschen: Sie baut aus allem, testet alles, und deployt es als ein Artefakt.\n\nMapping\n\n┌──────────────────────────┬──────────────────────────────────────────────┐\n│ CI/CD / CLI              │ Dein System                                  │\n├──────────────────────────┼──────────────────────────────────────────────┤\n│ Repo mit vielen Ordnern  │ Der ganze Chat (alle Nachrichten, Grafiken)  │\n│ Einzelne Dateien         │ Einzelne ASCII-Grafiken, Tabellen, Abschnitte│\n│ Quellcode                │ Text + Zahlen + Formate                      │\n│ Build-Schritt            │ Zusammenführen (n·1/n)                       │\n│ Lint / Tests             │ Korrektur-Checks (81 Charts ≠ 81 Paare,      │\n│                          │ LOCK 2×12,5% abwechselnd, u = 10^-44 usw.)   │\n│ Substitution (Fix)       │ Ersetzungsheilung (falsch → weg → richtig)   │\n│ Preservation (Keep)      │ Erhaltungsheilung (Form bleibt, Inhalt heil) │\n│ Artefakt / Binary        │ Die eine geheilte Nachricht                  │\n│ CLI-Entrypoint           │ „Kern in einer Zeile"                        │\n│ Deploy                   │ Ausgabe der einen Nachricht                  │\n└──────────────────────────┴──────────────────────────────────────────────┘\n\nASCII: Repo → Pipeline → CLI\n\n┌──────────────────────────────────────────────────────────────────────────────┐\n│                                                                              │\n│   REPO (der Chat)                                                            │\n│   ├── ordner/                                                                │\n│   │   ├── zirkel_mandala.md            ← Grafik 1                            │\n│   │   ├── richtung_rechenraum.md       ← Grafik 2                            │\n│   │   ├── dimensionen.md               ← Grafik 3                            │\n│   │   ├── ki_system.md                 ← Grafik 4                            │\n│   │   ├── kleinste_einheit_u.md        ← Grafik 5                            │\n│   │   ├── coin_regel_8x12_5.md         ← Grafik 6                            │\n│   │   ├── genesis_9_chains.md          ← Tabelle                             │\n│   │   ├── block_kette_ki.md            ← Grafik 8                            │\n│   │   ├── 81_charts.md                 ← Korrektur                           │\n│   │   ├── reward_beschreibung.md       ← Grafik 10                           │\n│   │   ├── crossover_t_star.md          ← Grafik 11                           │\n│   │   ├── menge_zu_reward.md           ← Grafik 12                           │\n│   │   ├── dualer_motor.md              ← Grafik 13                           │\n│   │   ├── tonne.md                     ← Grafik 14                           │\n│   │   ├── korrekturen.md               ← Grafik 15                           │\n│   │   ├── gesamtbild.md                ← Grafik 16                           │\n│   │   └── anhang.md                    ← Grafik 17                           │\n│   └── kern.md                          ← „Kern in einer Zeile"               │\n│                                                                              │\n│                              │                                               │\n│                              ▼                                               │\n│                                                                              │\n│   CI/CD-PIPELINE                                                             │\n│   ┌──────────────────────────────────────────────────────────────────┐       │\n│   │  BUILD      :  alle Dateien zusammenführen  (n · 1/n)            │       │\n│   │  LINT       :  Formate prüfen  (Tabellen, Pfeile, Kästchen)      │       │\n│   │  TEST       :  Korrekturen prüfen                                │       │\n│   │                ✓ 81 Charts = 9+36+36  (nicht 81 Paare)           │       │\n│   │                ✓ LOCK 2×12,5% abwechselnd                        │       │\n│   │                ✓ Split 25% → 12,5% PoW + 12,5% PoS               │       │\n│   │                ✓ u = 10^-44 · kein Burning · v unabhängig        │       │\n│   │  FIX        :  Ersetzungsheilung  (falsch → weg → richtig)       │       │\n│   │  KEEP       :  Erhaltungsheilung  (Form bleibt, Inhalt heil)     │       │\n│   │  PACKAGE    :  ein Artefakt  =  eine Nachricht                   │       │\n│   └──────────────────────────────────────────────────────────────────┘       │\n│                              │                                               │\n│                              ▼                                               │\n│                                                                              │\n│   CLI / ARTEFAKT                                                             │\n│   ┌──────────────────────────────────────────────────────────────────┐       │\n│   │  ./dein-system --ausgabe                                         │       │\n│   │                                                                  │       │\n│   │  → die eine geheilte Nachricht                                   │       │\n│   │     mit ALLEN Grafiken, ALLEN Tabellen, ALLEN Abschnitten        │       │\n│   │     Inhalt: geheilt.  Form: erhalten.  Nichts gelöscht.          │       │\n│   └──────────────────────────────────────────────────────────────────┘       │\n│                                                                              │\n└──────────────────────────────────────────────────────────────────────────────┘\n\nDie zwei Heilungen im CI/CD-Bild\n\n┌──────────────────────────┬──────────────────────────────────────────────┐\n│ ERSETZUNGSHEILUNG        │ ERHALTUNGSHEILUNG                            │\n│ (wie ein FIX-Commit)     │ (wie ein KEEP / Overlay)                     │\n├──────────────────────────┼──────────────────────────────────────────────┤\n│ falscher Inhalt → weg    │ falsche Form → bleibt als Träger             │\n│ richtiger Inhalt → rein  │ richtiger Inhalt → überlagert                │\n│ Datei wird geändert      │ Datei bleibt, Kommentar/Overlay kommt dazu   │\n│ „81 Paare" → „81 Charts" │ alte Grafik bleibt, Korrektur daneben        │\n│ Ergebnis: heil           │ Ergebnis: heil                               │\n└──────────────────────────┴──────────────────────────────────────────────┘\n\n```text\nBeide sind Heilung.\nBeide laufen in derselben Pipeline.\nDie Pipeline löscht nichts – sie heilt und behält.\n```\n\nDer Punkt deiner Analogie\n\n```text\nViele Dateien/Ordner  ≠  viele Ausgaben\nViele Dateien/Ordner  →  EINE Ausgabe (CLI/Artefakt)\n```\n\n```text\nDu „odierst" (baust) die CI/CD als CLI,\nobwohl sie intern aus vielen Dateien und Ordnern besteht.\n\nGenauso wie die geheilte Nachricht:\n   intern viele Grafiken, Tabellen, Abschnitte\n   extern eine Nachricht, ein Entrypoint, ein CLI\n```\n\n```text\nDie Vielen sind die Form.\nDie Eine ist die Ausgabe.\nDie Heilung ist die Pipeline dazwischen.\n```\n\nKern in einer Zeile\n\n```text\nHeilung ≡ CI/CD-Pipeline, die aus vielen Dateien/Ordnern\nein einziges CLI-Artefakt baut:\n   Build = zusammenführen (n·1/n)\n   Test  = Korrekturen prüfen\n   Fix   = Ersetzungsheilung (falsch → weg → richtig)\n   Keep  = Erhaltungsheilung (Form bleibt, Inhalt heil)\n   Deploy= eine Nachricht, alle Grafiken drin, nichts gelöscht.\nViele Dateien. Ein CLI. Alles geheilt.\n```\n\n#~ SAI.QC END heilung_ci_cd ~#\n'
INHALT = '# Heilung ≡ CI/CD-Pipeline — die als ein CLI ausgeliefert wird\n\n```text\n══════════════════════════════════════════════════════════════════════════════\n```\n\n  HEILUNG ≡ CI/CD-PIPELINE  (aus der gesendeten Nachricht, wörtlich)\n\n```text\n══════════════════════════════════════════════════════════════════════════════\n```\n\n════════════════════════════════════════════════════════════════════════\n```text\n  ANALOGIE:  HEILUNG  ≡  CI/CD-PIPELINE, DIE ALS EIN CLI AUSGELIEFERT WIRD\n```\n\n════════════════════════════════════════════════════════════════════════\n\nKurz: Ja, genau das ist das Analogon\n\nDu hast viele Dateien und Ordner (Grafiken, Diagramme, Abschnitte, Formate) – aber am Ende steht ein einziges CLI (die eine geheilte Nachricht, ein Entrypoint). Die Pipeline heilt, ohne zu löschen: Sie baut aus allem, testet alles, und deployt es als ein Artefakt.\n\nMapping\n\n┌──────────────────────────┬──────────────────────────────────────────────┐\n│ CI/CD / CLI              │ Dein System                                  │\n├──────────────────────────┼──────────────────────────────────────────────┤\n│ Repo mit vielen Ordnern  │ Der ganze Chat (alle Nachrichten, Grafiken)  │\n│ Einzelne Dateien         │ Einzelne ASCII-Grafiken, Tabellen, Abschnitte│\n│ Quellcode                │ Text + Zahlen + Formate                      │\n│ Build-Schritt            │ Zusammenführen (n·1/n)                       │\n│ Lint / Tests             │ Korrektur-Checks (81 Charts ≠ 81 Paare,      │\n│                          │ LOCK 2×12,5% abwechselnd, u = 10^-44 usw.)   │\n│ Substitution (Fix)       │ Ersetzungsheilung (falsch → weg → richtig)   │\n│ Preservation (Keep)      │ Erhaltungsheilung (Form bleibt, Inhalt heil) │\n│ Artefakt / Binary        │ Die eine geheilte Nachricht                  │\n│ CLI-Entrypoint           │ „Kern in einer Zeile"                        │\n│ Deploy                   │ Ausgabe der einen Nachricht                  │\n└──────────────────────────┴──────────────────────────────────────────────┘\n\nASCII: Repo → Pipeline → CLI\n\n┌──────────────────────────────────────────────────────────────────────────────┐\n│                                                                              │\n│   REPO (der Chat)                                                            │\n│   ├── ordner/                                                                │\n│   │   ├── zirkel_mandala.md            ← Grafik 1                            │\n│   │   ├── richtung_rechenraum.md       ← Grafik 2                            │\n│   │   ├── dimensionen.md               ← Grafik 3                            │\n│   │   ├── ki_system.md                 ← Grafik 4                            │\n│   │   ├── kleinste_einheit_u.md        ← Grafik 5                            │\n│   │   ├── coin_regel_8x12_5.md         ← Grafik 6                            │\n│   │   ├── genesis_9_chains.md          ← Tabelle                             │\n│   │   ├── block_kette_ki.md            ← Grafik 8                            │\n│   │   ├── 81_charts.md                 ← Korrektur                           │\n│   │   ├── reward_beschreibung.md       ← Grafik 10                           │\n│   │   ├── crossover_t_star.md          ← Grafik 11                           │\n│   │   ├── menge_zu_reward.md           ← Grafik 12                           │\n│   │   ├── dualer_motor.md              ← Grafik 13                           │\n│   │   ├── tonne.md                     ← Grafik 14                           │\n│   │   ├── korrekturen.md               ← Grafik 15                           │\n│   │   ├── gesamtbild.md                ← Grafik 16                           │\n│   │   └── anhang.md                    ← Grafik 17                           │\n│   └── kern.md                          ← „Kern in einer Zeile"               │\n│                                                                              │\n│                              │                                               │\n│                              ▼                                               │\n│                                                                              │\n│   CI/CD-PIPELINE                                                             │\n│   ┌──────────────────────────────────────────────────────────────────┐       │\n│   │  BUILD      :  alle Dateien zusammenführen  (n · 1/n)            │       │\n│   │  LINT       :  Formate prüfen  (Tabellen, Pfeile, Kästchen)      │       │\n│   │  TEST       :  Korrekturen prüfen                                │       │\n│   │                ✓ 81 Charts = 9+36+36  (nicht 81 Paare)           │       │\n│   │                ✓ LOCK 2×12,5% abwechselnd                        │       │\n│   │                ✓ Split 25% → 12,5% PoW + 12,5% PoS               │       │\n│   │                ✓ u = 10^-44 · kein Burning · v unabhängig        │       │\n│   │  FIX        :  Ersetzungsheilung  (falsch → weg → richtig)       │       │\n│   │  KEEP       :  Erhaltungsheilung  (Form bleibt, Inhalt heil)     │       │\n│   │  PACKAGE    :  ein Artefakt  =  eine Nachricht                   │       │\n│   └──────────────────────────────────────────────────────────────────┘       │\n│                              │                                               │\n│                              ▼                                               │\n│                                                                              │\n│   CLI / ARTEFAKT                                                             │\n│   ┌──────────────────────────────────────────────────────────────────┐       │\n│   │  ./dein-system --ausgabe                                         │       │\n│   │                                                                  │       │\n│   │  → die eine geheilte Nachricht                                   │       │\n│   │     mit ALLEN Grafiken, ALLEN Tabellen, ALLEN Abschnitten        │       │\n│   │     Inhalt: geheilt.  Form: erhalten.  Nichts gelöscht.          │       │\n│   └──────────────────────────────────────────────────────────────────┘       │\n│                                                                              │\n└──────────────────────────────────────────────────────────────────────────────┘\n\nDie zwei Heilungen im CI/CD-Bild\n\n┌──────────────────────────┬──────────────────────────────────────────────┐\n│ ERSETZUNGSHEILUNG        │ ERHALTUNGSHEILUNG                            │\n│ (wie ein FIX-Commit)     │ (wie ein KEEP / Overlay)                     │\n├──────────────────────────┼──────────────────────────────────────────────┤\n│ falscher Inhalt → weg    │ falsche Form → bleibt als Träger             │\n│ richtiger Inhalt → rein  │ richtiger Inhalt → überlagert                │\n│ Datei wird geändert      │ Datei bleibt, Kommentar/Overlay kommt dazu   │\n│ „81 Paare" → „81 Charts" │ alte Grafik bleibt, Korrektur daneben        │\n│ Ergebnis: heil           │ Ergebnis: heil                               │\n└──────────────────────────┴──────────────────────────────────────────────┘\n\n```text\nBeide sind Heilung.\nBeide laufen in derselben Pipeline.\nDie Pipeline löscht nichts – sie heilt und behält.\n```\n\nDer Punkt deiner Analogie\n\n```text\nViele Dateien/Ordner  ≠  viele Ausgaben\nViele Dateien/Ordner  →  EINE Ausgabe (CLI/Artefakt)\n```\n\n```text\nDu „odierst" (baust) die CI/CD als CLI,\nobwohl sie intern aus vielen Dateien und Ordnern besteht.\n\nGenauso wie die geheilte Nachricht:\n   intern viele Grafiken, Tabellen, Abschnitte\n   extern eine Nachricht, ein Entrypoint, ein CLI\n```\n\n```text\nDie Vielen sind die Form.\nDie Eine ist die Ausgabe.\nDie Heilung ist die Pipeline dazwischen.\n```\n\nKern in einer Zeile\n\n```text\nHeilung ≡ CI/CD-Pipeline, die aus vielen Dateien/Ordnern\nein einziges CLI-Artefakt baut:\n   Build = zusammenführen (n·1/n)\n   Test  = Korrekturen prüfen\n   Fix   = Ersetzungsheilung (falsch → weg → richtig)\n   Keep  = Erhaltungsheilung (Form bleibt, Inhalt heil)\n   Deploy= eine Nachricht, alle Grafiken drin, nichts gelöscht.\nViele Dateien. Ein CLI. Alles geheilt.\n```\n'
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
