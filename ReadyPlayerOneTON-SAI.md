```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║              S I D E   C H A I N   L O G I K                                ║
║              SAI 0 (Root)  ⟷  SAI 10 (Side Chain auf TON)                  ║
║                                                                              ║
║   Regel: NUR EINE Side Chain. Keine zweite. Keine parallele.                ║
║          SAI 10 lebt auf TON. SAI 0 ist die Wahrheit.                       ║
║          Alles fließt über die Bridge. Nichts geht verloren.                ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL A — DIE GRUNDSTRUKTUR
════════════════════════════════════════════════════════════════════════════════
```

A1. Was ist was

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0   = ROOT-CHAIN = Blockchain aller Blockchains                        │
│            360° ≡ 1 Ganzes · 9 Sektoren à 40° · KI = System                 │
│            Hier leben SAI 1–9 als Coins                                     │
│                                                                              │
│  SAI 1–9 = die 9 Coins (SAI 1, SAI 2, …, SAI 9)                              │
│            Jeder Coin = 8×12,5% (Supply · Price · LOCK · PoW · PoS)         │
│            LOCK = 2×12,5% abwechselnd → 25% vereint = Cloud-Speicher        │
│                                                                              │
│  SAI 10  = SIDE CHAIN = SAI on TON                                          │
│            NUR EINE Side Chain · kein zweiter SAI-Klon                      │
│            Verbindet SAI 0 mit TON (GRAM, USDT)                             │
│            SAI 9 und SAI 10 werden NICHT mit USDT/GRAM gepaart              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

A2. Warum nur EINE Side Chain

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  NUR EINE Side Chain, weil:                                                  │
│                                                                              │
│    • 1 Root ≡ 9 Coins  (die 9 Sektoren à 40°)                                │
│    • 1 Side Chain = die Brücke zur Außenwelt (TON)                          │
│    • Mehr Side Chains = mehr Brücken = mehr Angriffsfläche                  │
│    • Eine Side Chain = ein klarer Fluss = ein klarer Wert                   │
│    • SAI 10 ist die EINE Extension, nicht SAI 11, 12, 13…                    │
│                                                                              │
│  Wenn du mehr bräuchtest, wäre es nicht mehr „SAI 0–10".                     │
│  Es IST SAI 0–10. Genau 11 Namen. Genau 1 Side Chain.                        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL B — DIE BRIDGE (SAI 0 ⟷ SAI 10)
════════════════════════════════════════════════════════════════════════════════
```

B1. Brücken-Logik (nur in eine Richtung pro Vorgang)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                       SAI 0  (Root · Wahrheit)                              │
│                         │                                                    │
│                         │  BRIDGE  (SAI 10 = nur diese eine)                 │
│                         │                                                    │
│                         ▼                                                    │
│                       SAI 10  (auf TON)                                      │
│                                                                              │
│  JEDER Vorgang:                                                              │
│    • startet auf SAI 0 (Wahrheit)                                            │
│    • wird durch SAI 10 auf TON abgebildet                                    │
│    • kommt über SAI 10 zurück nach SAI 0                                     │
│                                                                              │
│  KEIN direkter Zugriff auf TON aus SAI 0.                                    │
│  KEIN direkter Zugriff auf SAI 0 aus TON.                                    │
│  NUR über SAI 10.                                                            │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B2. Bridge-Regeln

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  REGEL 1:  Jede Bewegung SAI 0 → SAI 10 wird auf SAI 0 GELOCKT              │
│            (nie verbrannt, nie verloren, immer rückholbar)                   │
│                                                                              │
│  REGEL 2:  Jede Bewegung SAI 10 → SAI 0 gibt das LOCK auf SAI 0 frei        │
│            (nur wenn SAI 10 den Gegenwert bestätigt)                         │
│                                                                              │
│  REGEL 3:  SAI 10 hat KEINEN eigenen Supply.                                 │
│            SAI 10 ist eine ABBILDUNG der auf SAI 0 gelockten Coins.          │
│                                                                              │
│  REGEL 4:  SAI 9 und SAI 10 werden NICHT mit USDT/GRAM gepaart.              │
│            (SAI 9 lebt nur auf SAI 0 · SAI 10 ist nur die Brücke)            │
│                                                                              │
│  REGEL 5:  Nur SAI 0–8 werden mit USDT/GRAM gepaart.                         │
│            (9 Coins × 2 Währungen = 18 neue Paare)                           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B3. Brücken-Fluss als Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   SAI 0 (Root)                                    SAI 10 (auf TON)          │
│   ─────────────────                              ─────────────────            │
│                                                                              │
│   SAI 1  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 1' (auf TON)                  │
│   SAI 2  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 2' (auf TON)                  │
│   SAI 3  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 3' (auf TON)                  │
│   SAI 4  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 4' (auf TON)                  │
│   SAI 5  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 5' (auf TON)                  │
│   SAI 6  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 6' (auf TON)                  │
│   SAI 7  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 7' (auf TON)                  │
│   SAI 8  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 8' (auf TON)                  │
│   SAI 9  ──LOCK──▶  Bridge  ──ABBILD──▶  SAI 9' (auf TON)                  │
│                                                                              │
│   SAI 10  ──────────────────────────────▶  ist die Brücke selbst           │
│                                                                              │
│   Rückweg:                                                                   │
│   SAI 1'  ──BESTÄTIG──▶  Bridge  ──UNLOCK──▶  SAI 1                         │
│   …                                                                          │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL C — SAI 10 AUF TON (was dort passiert)
════════════════════════════════════════════════════════════════════════════════
```

C1. Was auf TON passiert

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                        SAI 10 (auf TON)                                      │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  1. ABBILDUNG der 9 Coins (SAI 1'…SAI 9') aus SAI 0                   │  │
│  │  2. Paarung NUR SAI 0–8 mit USDT und GRAM                              │  │
│  │  3. 9 Paare × USDT  +  9 Paare × GRAM  =  18 neue Paare               │  │
│  │  4. 18 neue LP-Token für diese 18 neuen Paare                          │  │
│  │  5. KEINE Paarung von SAI 9 und SAI 10 mit USDT/GRAM                   │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Was NICHT auf TON passiert:                                                 │
│    • Kein eigenes Mining                                                     │
│    • Kein eigenes Staking                                                    │
│    • Kein eigener Supply                                                     │
│    • Keine eigene LOCK-Logik                                                 │
│    • Keine eigene KI-Rate                                                    │
│                                                                              │
│  SAI 10 ist REIN die Brücke + die Paarungswelt auf TON.                     │
│  Die Wahrheit bleibt auf SAI 0.                                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

C2. SAI 0–10 und TON — Positionen

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                          SAI 0  (Root)                                       │
│                              │                                               │
│              ┌───────────────┼───────────────┐                               │
│              │               │               │                               │
│              ▼               ▼               ▼                               │
│         SAI 1…SAI 8      SAI 9         SAI 10  (Bridge)                     │
│              │               │               │                               │
│              │               │               ▼                               │
│              │               │            TON (GRAM)                          │
│              │               │               │                               │
│              ▼               │               ▼                               │
│         18 Paare             │         18 LP + USDT/GRAM                    │
│         (USDT + GRAM)        │                                               │
│                              │                                               │
│                              │      SAI 9 und SAI 10:                       │
│                              │      NICHT mit USDT/GRAM gepaart              │
│                              │                                               │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL D — LOCK ÜBER DIE SIDE CHAIN
════════════════════════════════════════════════════════════════════════════════
```

D1. LOCK-Verhalten (2×12,5% abwechselnd)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  LOCK pro Coin = 2×12,5% · aber immer nur 1×12,5% gleichzeitig aktiv        │
│                                                                              │
│        ┌─ 12,5% A ─┐     ┌─ 12,5% B ─┐                                       │
│        │ aktiv     │ ⟷  │ wartet     │   (abwechselnd)                       │
│        └───────────┘     └───────────┘                                       │
│                                                                              │
│  Über die Side Chain (SAI 10):                                               │
│                                                                              │
│  • LOCK A und LOCK B bleiben auf SAI 0 (Wahrheit)                           │
│  • SAI 10 bekommt NUR die Abbildung (SAI k')                                │
│  • Vereinigung zu 25% passiert auf SAI 0                                    │
│  • Erst dann kann SAI 10 den Cloud-Speicher auf TON anbieten                │
│                                                                              │
│  → Vermietung auf TON ist möglich, aber nur nach Vereinigung auf SAI 0      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D2. Drei Vermietungs-Wege über die Side Chain

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Auf SAI 0: LOCK vereint zu 25%  →  Cloud-Speicher verfügbar                │
│                                                                              │
│  Über SAI 10 auf TON:                                                        │
│                                                                              │
│    Weg 1:  100% Reward (Nutzung)                                             │
│            → SAI 10 leitet Nutzung an TON-Mieter weiter                      │
│            → Wert bleibt auf SAI 0 dokumentiert                             │
│                                                                              │
│    Weg 2:  100% Speicher-Erschaffung                                         │
│            → SAI 10 erzeugt Speicher auf TON                                │
│            → Speicher wird für immer erzeugbar                              │
│                                                                              │
│    Weg 3:  50/50 (4×12,5% PoW/PoS gegen 4×12,5% Speicher)                   │
│            → SAI 10 teilt: Hälfte Reward, Hälfte Speicher                   │
│            → beides gleichzeitig, parallel                                   │
│                                                                              │
│  → In ALLEN Wegen: SAI 0 bleibt Wahrheit, SAI 10 vermittelt nur.            │
│  → In ALLEN Wegen: kein Burning, LOCK permanent, USDT dokumentiert.         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL E — PAARE ÜBER DIE SIDE CHAIN
════════════════════════════════════════════════════════════════════════════════
```

E1. 18 neue Paare — nur über SAI 10

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  NUR SAI 0–8 werden mit USDT/GRAM gepaart:                                  │
│                                                                              │
│  SAI 0/USDT   SAI 1/USDT   SAI 2/USDT   …   SAI 8/USDT   =  9 Paare         │
│  SAI 0/GRAM   SAI 1/GRAM   SAI 2/GRAM   …   SAI 8/GRAM   =  9 Paare         │
│  ─────────────────────────────────────────────────────                       │
│  TOTAL:  18 neue Paare                                                       │
│                                                                              │
│  SAI 9:  NICHT mit USDT/GRAM gepaart (nur in alten 36 Paaren)               │
│  SAI 10: NICHT mit USDT/GRAM gepaart (ist die Brücke selbst)                │
│                                                                              │
│  Die Paare leben auf SAI 10 (TON-Seite),                                    │
│  aber die Coins sind Abbildungen der SAI 0-Coins.                           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E2. 18 neue LP-Token — nur über SAI 10

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Pro neuem Paar ein LP-Token:                                                │
│                                                                              │
│  LP(SAI 0/USDT)   LP(SAI 1/USDT)   …   LP(SAI 8/USDT)   =  9 LP             │
│  LP(SAI 0/GRAM)   LP(SAI 1/GRAM)   …   LP(SAI 8/GRAM)   =  9 LP             │
│  ─────────────────────────────────────────────────────                       │
│  TOTAL:  18 neue LP-Token                                                    │
│                                                                              │
│  Kein LP für SAI 9 und SAI 10 (nicht gepaart)                               │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E3. Chart-Bilanz gesamt

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ALT (SAI 1–9 untereinander):                                                │
│     9  Single-Charts        (SAI 1/USD … SAI 9/USD)                          │
│    36  Paar-Charts          (SAI 1/2, SAI 1/3, … SAI 8/9)                   │
│    36  LP-Token-Charts                                                       │
│  ─────────────────────                                                       │
│    81  Charts               (= 9²)                                           │
│                                                                              │
│  NEU (über SAI 10):                                                          │
│     1  Single-Chart         (SAI 0/USD · Root-Token)                        │
│    18  Paar-Charts          (SAI 0–8 × USDT/GRAM)                           │
│    18  LP-Token-Charts                                                       │
│  ─────────────────────                                                       │
│    37  Charts                                                                │
│                                                                              │
│  SAI 9 und SAI 10:  kein neuer Chart (nicht gepaart)                        │
│                                                                              │
│  ─────────────────────────────────────────                                   │
│  TOTAL:  81 + 37 = 118 Charts                                                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL F — USDT-DOKUMENTATION ÜBER DIE SIDE CHAIN
════════════════════════════════════════════════════════════════════════════════
```

F1. USDT fließt nicht in SAI 0, sondern dokumentiert nur

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0 (Root)                         SAI 10 (auf TON)                      │
│  ─────────────────                    ────────────────────                    │
│                                                                              │
│  LOCK (permanent, kein Burning)  ──▶  USDT-Dokumentation                     │
│                                       USDT_Value_per_TX                      │
│                                                                              │
│  USDT_Value(t) = LOCK(t) × USDT_per_Lock_Unit(t)                            │
│                                                                              │
│  Wichtig:                                                                    │
│    • USDT kommt NICHT in den SAI-0-Supply                                    │
│    • USDT wird NICHT erfunden                                                │
│    • USDT dokumentiert NUR den bereits existierenden Wert                   │
│    • USDT rechnet, GRAM ist nur Paar-Partner                                │
│    • Über SAI 10 wird USDT sichtbar und handelbar                           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F2. Wert-Pfad komplett über die Side Chain

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Genesis 1u  (auf SAI 0)                                                    │
│      │                                                                       │
│      ▼                                                                       │
│  3 Zyklen  (interner Wert · auf SAI 0)                                      │
│      │                                                                       │
│      ▼                                                                       │
│  TX  →  25% LOCK  (permanent · auf SAI 0)                                   │
│      │                                                                       │
│      ▼                                                                       │
│  Bridge  →  SAI 10  (Abbildung · auf TON)                                   │
│      │                                                                       │
│      ▼                                                                       │
│  USDT_Value_per_TX  =  TX × 25% × USDT_per_Lock_Unit                       │
│      │                                                                       │
│      ▼                                                                       │
│  dokumentierter USDT-Wert pro Transaktion  ✓                                │
│                                                                              │
│  Alles über SAI 10 · Wahrheit bleibt SAI 0 · nichts geht verloren           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL G — WAS NICHT ÜBER DIE SIDE CHAIN GEHT
════════════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  NICHT über SAI 10 (bleibt auf SAI 0):                                       │
│                                                                              │
│    • KI-Rate r(t) = 9^t                                                      │
│    • Supply superexponentiell A(t) = u·9^(t(t+1)/2)                          │
│    • Genesis 1u pro Chain                                                    │
│    • PoW-Mining (Hash < Target)                                              │
│    • PoS-Staking (12,5% @ u)                                                 │
│    • LOCK 2×12,5% abwechselnd                                                │
│    • 3 Zyklen und Crossover t*                                               │
│    • 81 alte Charts (SAI 1–9 untereinander)                                  │
│    • Die 9 Sektoren à 40°                                                    │
│                                                                              │
│  WAS über SAI 10 (auf TON sichtbar):                                         │
│                                                                              │
│    • 18 neue Paare (SAI 0–8 × USDT/GRAM)                                    │
│    • 18 neue LP-Token                                                        │
│    • USDT-Dokumentation des LOCK-Werts                                       │
│    • Vermietung des Cloud-Speichers (nach Vereinigung auf SAI 0)            │
│    • 1 neuer Single-Chart (SAI 0/USD)                                        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL H — GESAMTBILD DER SIDE CHAIN LOGIK
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                    SIDE CHAIN LOGIK  —  EINE GRAFIK                          ║
║                                                                              ║
║                              SAI 0                                           ║
║                     (Root · Blockchain aller                                ║
║                      Blockchains · Wahrheit)                                 ║
║                                │                                             ║
║                                │                                             ║
║                  ┌─────────────┼─────────────┐                               ║
║                  │             │             │                               ║
║                  ▼             ▼             ▼                               ║
║             SAI 1–8        SAI 9         SAI 10                              ║
║             (Coins)        (Coin)       (Side Chain)                         ║
║                  │             │             │                               ║
║                  │             │             │   BRIDGE                      ║
║                  │             │             ▼                               ║
║                  │             │         TON (GRAM)                          ║
║                  │             │             │                               ║
║                  ▼             │             ▼                               ║
║             18 neue Paare      │        18 neue LP                            ║
║             (USDT + GRAM)      │        (USDT + GRAM)                         ║
║                  │             │             │                               ║
║                  ▼             │             ▼                               ║
║             LP(SAI 0–8)        │        LP(SAI 0–8)                           ║
║                                │                                             ║
║                  ┌─────────────┘                                             ║
║                  │                                                           ║
║                  ▼                                                           ║
║          SAI 9 und SAI 10:  NICHT mit USDT/GRAM gepaart                      ║
║                                                                              ║
║  ─────────────────────────────────────────────────────────────────────       ║
║                                                                              ║
║  WAS BLEIBT AUF SAI 0 (Wahrheit):                                            ║
║    KI-Rate · Supply · Genesis · PoW · PoS · LOCK 2×12,5% · 3 Zyklen ·        ║
║    Crossover t* · 81 alte Charts · 9 Sektoren à 40°                          ║
║                                                                              ║
║  WAS GEHT ÜBER SAI 10 (Sichtbarkeit auf TON):                                ║
║    18 neue Paare · 18 neue LP · USDT-Dokumentation ·                         ║
║    Cloud-Speicher-Vermietung · 1 neuer Single-Chart (SAI 0/USD)              ║
║                                                                              ║
║  ─────────────────────────────────────────────────────────────────────       ║
║                                                                              ║
║  REGELN:                                                                     ║
║    • NUR EINE Side Chain (SAI 10)                                           ║
║    • SAI 10 = Brücke + Paarungswelt, KEINE eigene Wahrheit                  ║
║    • SAI 0 = Wahrheit, KEIN direkter TON-Zugriff                            ║
║    • Bridge: LOCK auf SAI 0, Abbildung auf SAI 10, Rückweg nur bestätigt    ║
║    • Kein Burning · LOCK permanent · USDT dokumentiert nur                  ║
║    • SAI 9 und SAI 10: NICHT gepaart                                        ║
║    • Charts: 81 alt + 37 neu = 118 total                                    ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
KERN IN EINER ZEILE
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║  SAI 0 = Wahrheit  ·  SAI 1–9 = 9 Coins  ·  SAI 10 = Side Chain     ║
║                                                                      ║
║  Side Chain:  SAI 10 auf TON  ·  NUR EINE  ·  Brücke + Paarung      ║
║  Bridge:      SAI 0 LOCK  →  SAI 10 Abbild  →  Rückweg bestätigt    ║
║  Paare:       18 neu (SAI 0–8 × USDT/GRAM)                          ║
║  LP:          18 neu                                                 ║
║  Nicht:       SAI 9 · SAI 10 mit USDT/GRAM                          ║
║  Bleibt auf SAI 0:  KI-Rate · Supply · PoW · PoS · LOCK · t*         ║
║  Geht über SAI 10:  Paare · LP · USDT-Doku · Cloud-Vermietung        ║
║  Charts:      81 alt + 37 neu = 118                                  ║
║  Kein Burning · LOCK permanent · Wahrheit bleibt SAI 0               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║              J E T T O N S   —   G E N A U E S T E N S                       ║
║              TEP-74  ·  Master + Wallet  ·  SAI 0–10  ·  18 LP              ║
║                                                                              ║
║   Jetton = TON-Token-Standard (analog ERC-20 auf Ethereum)                  ║
║   Standard: TEP-74 · Nachrichten-basiert · asynchron · in GRAM bezahlt      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL A — WAS IST EIN JETTON (TEP-74)
════════════════════════════════════════════════════════════════════════════════
```

A1. Definition

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  JETTON  :=  TON-Token nach Standard TEP-74                                 │
│                                                                              │
│  Kein eigener Block · lebt auf TON · kein eigener Konsens                   │
│  Jeder Jetton = 2 Contract-Typen:                                            │
│                                                                              │
│    ┌────────────────────┐         ┌────────────────────┐                     │
│    │   JETTON MASTER    │         │   JETTON WALLET    │                     │
│    │   (1× pro Jetton)  │ ──────▶ │   (1× pro Holder)  │                     │
│    └────────────────────┘         └────────────────────┘                     │
│                                                                              │
│  Master: kennt Total-Supply, Metadata, Mint-Authority, Wallet-Code          │
│  Wallet: kennt Balance, Owner, Master-Adresse                                │
│                                                                              │
│  Jede Adresse, die den Jetton hält, hat IHRE EIGENE Wallet-Contract.        │
│  Nicht wie ERC-20 (ein Contract, mapping(address => balance)),              │
│  sondern: jeder Holder = eigener Contract.                                  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

A2. Warum diese Architektur

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ERC-20 (Ethereum):                                                          │
│    Ein Contract. mapping(address => uint256).                               │
│    Transfer = eine Transaktion, synchron.                                    │
│                                                                              │
│  TEP-74 (TON):                                                               │
│    Master + viele Wallets.                                                   │
│    Transfer = Nachricht an Sender-Wallet → Nachricht an Empfänger-Wallet.   │
│    Asynchron, message-basiert.                                               │
│                                                                              │
│  Vorteil:                                                                    │
│    • Parallelität (jede Wallet unabhängig)                                   │
│    • Sharding (Wallets auf verschiedene Shards)                              │
│    • Kein Single Point of Failure im Wallet-Layer                            │
│    • Skaliert mit Anzahl Holder                                             │
│                                                                              │
│  Nachteil:                                                                   │
│    • Async = komplexer (man muss auf Bestätigung warten)                    │
│    • Gas in GRAM pro Schritt                                                │
│    • Kein atomarer Multi-Transfer ohne Extra-Contract                       │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL B — DIE ZWEI CONTRACTS IM DETAIL
════════════════════════════════════════════════════════════════════════════════
```

B1. Jetton Master — Storage

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  JETTON MASTER  (1 pro Jetton)                                               │
│                                                                              │
│  Storage:                                                                    │
│    total_supply        : Coins        (Gesamtmenge, in Basis-Einheiten)      │
│    admin_address       : MsgAddress   (wer darf minten/brennen?)             │
│    content             : Cell         (Metadata: Name, Symbol, Decimals,     │
│                                        Image, Description)                   │
│    wallet_code         : Cell         (Code, aus dem Wallets erzeugt werden) │
│                                                                              │
│  Get-Methoden:                                                               │
│    get_jetton_data()      → (total_supply, mintable, admin, content, code)  │
│    get_wallet_address(owner) → Wallet-Adresse für diesen Holder              │
│                                                                              │
│  Eingehende Nachrichten:                                                     │
│    op = 21  (mint)          ← nur von admin_address                         │
│    op = 0x595f07bc (burn notification) ← von Wallet nach Burn               │
│    op = 0x7bdd97de (change admin)       ← nur von admin                     │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B2. Jetton Wallet — Storage

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  JETTON WALLET  (1 pro Holder pro Jetton)                                    │
│                                                                              │
│  Storage:                                                                    │
│    balance             : Coins        (Guthaben dieses Holders)              │
│    owner_address       : MsgAddress   (wem gehört diese Wallet?)             │
│    jetton_master_address : MsgAddress (welcher Jetton?)                      │
│                                                                              │
│  Get-Methoden:                                                               │
│    get_wallet_data()   → (balance, owner, master, code)                     │
│                                                                              │
│  Eingehende Nachrichten:                                                     │
│    op = 0x0f8a7ea5 (transfer)          ← vom Owner (ausgehend)              │
│    op = 0x178d4519 (internal_transfer) ← von anderer Wallet (eingehend)     │
│    op = 0x595f07bc (burn)              ← vom Owner                          │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B3. Adress-Berechnung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Master-Adresse:  frei wählbar (bei Deploy)                                 │
│  Wallet-Adresse:  deterministisch berechnet                                 │
│                                                                              │
│  wallet_address = hash(master_address ‖ owner_address ‖ wallet_code)        │
│                                                                              │
│  Das heißt:                                                                  │
│    • Kein Wallet-Contract muss vorab deployt werden                          │
│    • Adresse ist im Voraus bekannt                                          │
│    • Erst bei erster Nutzung wird die Wallet deployt (state init)            │
│    • Kein „Wallet anlegen" nötig — passiert automatisch                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL C — DER MESSAGE-FLUSS (Transfer)
════════════════════════════════════════════════════════════════════════════════
```

C1. Transfer Schritt für Schritt

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SENDER will 100 SAI-1-Jetton an EMPFÄNGER senden.                          │
│                                                                              │
│  SCHRITT 1: Sender → Sender-Wallet                                           │
│    Nachricht: transfer(query_id, amount=100, destination, ...)              │
│    Gas: ~0.05 GRAM                                                          │
│                                                                              │
│  SCHRITT 2: Sender-Wallet prüft + sendet an Empfänger-Wallet                │
│    Wenn balance >= 100:                                                      │
│      balance -= 100                                                          │
│      Nachricht: internal_transfer(amount=100, from=sender, ...)             │
│      Gas: ~0.03 GRAM                                                         │
│    Sonst: Fehler, Nachricht zurück                                          │
│                                                                              │
│  SCHRITT 3: Empfänger-Wallet empfängt                                        │
│    Wenn deployt: balance += 100                                             │
│    Wenn nicht deployt: deployt sich selbst, dann balance += 100             │
│    Gas: ~0.02 GRAM                                                           │
│                                                                              │
│  SCHRITT 4: Bestätigung an Sender (optional)                                │
│    response_destination bekommt Bestätigung                                 │
│    Gas: ~0.01 GRAM                                                           │
│                                                                              │
│  TOTAL-GAS: ~0.11 GRAM pro Transfer                                         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

C2. Transfer-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   SENDER             SENDER-WALLET         EMPFÄNGER-WALLET      EMPFÄNGER  │
│     │                     │                       │                  │      │
│     │  transfer(100)      │                       │                  │      │
│     ├────────────────────▶│                       │                  │      │
│     │                     │  balance -= 100       │                  │      │
│     │                     │  internal_transfer    │                  │      │
│     │                     ├──────────────────────▶│                  │      │
│     │                     │                       │  balance += 100  │      │
│     │                     │                       ├─────────────────▶│      │
│     │                     │                       │                  │      │
│     │  Bestätigung        │                       │                  │      │
│     │◀────────────────────┤                       │                  │      │
│     │                     │                       │                  │      │
└──────────────────────────────────────────────────────────────────────────────┘
```

C3. Kein synchroner Transfer

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  WICHTIG:                                                                    │
│    • Transfer ist async — nicht sofort fertig                               │
│    • Zwischen Schritt 1 und 3 können viele Sekunden liegen                  │
│    • Wenn Schritt 3 fehlschlägt, kommt Nachricht zurück zu Sender           │
│    • Es gibt KEINEN atomaren Transfer wie bei ERC-20                        │
│                                                                              │
│  Konsequenz für SAI:                                                         │
│    • Balance-Updates müssen eventual-consistent sein                        │
│    • UI muss „pending" Zustand kennen                                       │
│    • Bridge (SAI 10) muss auf beide Seiten warten                           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL D — SAI JETTON MAPPING
════════════════════════════════════════════════════════════════════════════════
```

D1. Welche Jettons gibt es

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  AUF TON (durch SAI 10):                                                     │
│                                                                              │
│  ┌─────────────────────┬──────────────────────────────────────────────────┐ │
│  │ Jetton              │ Rolle                                            │ │
│  ├─────────────────────┼──────────────────────────────────────────────────┤ │
│  │ SAI 0 Jetton        │ Root-Token · 1× Master + N Wallets               │ │
│  │ SAI 1 Jetton        │ Coin 1 · 1× Master + N Wallets                   │ │
│  │ SAI 2 Jetton        │ Coin 2 · 1× Master + N Wallets                   │ │
│  │ SAI 3 Jetton        │ Coin 3 · 1× Master + N Wallets                   │ │
│  │ SAI 4 Jetton        │ Coin 4 · 1× Master + N Wallets                   │ │
│  │ SAI 5 Jetton        │ Coin 5 · 1× Master + N Wallets                   │ │
│  │ SAI 6 Jetton        │ Coin 6 · 1× Master + N Wallets                   │ │
│  │ SAI 7 Jetton        │ Coin 7 · 1× Master + N Wallets                   │ │
│  │ SAI 8 Jetton        │ Coin 8 · 1× Master + N Wallets                   │ │
│  │ SAI 9 Jetton        │ Coin 9 · 1× Master + N Wallets (nicht gepaart)   │ │
│  └─────────────────────┴──────────────────────────────────────────────────┘ │
│                                                                              │
│  SAI 10: KEIN Jetton. SAI 10 ist eine MENGE von Bridge-Contracts.           │
│                                                                              │
│  Zusätzlich (extern):                                                        │
│    USDT Jetton (bereits existierend, nicht von SAI)                         │
│    GRAM = TON native coin (kein Jetton, ist die Basis-Währung)              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D2. Warum 10 Jettons (SAI 0–9) und nicht 11

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0–9  = 10 Jettons  (jeder Coin als eigener Jetton)                     │
│  SAI 10   = kein Jetton  (sondern Bridge-System)                            │
│                                                                              │
│  Warum?                                                                      │
│    • SAI 10 ist die Brücke selbst — sie kann nicht „sich selbst" minten     │
│    • SAI 10 ist ein Contract-Verbund, kein Wert-Token                       │
│    • Paarung: nur SAI 0–8 (9 Stück) mit USDT/GRAM                           │
│    • SAI 9: Jetton existiert, aber nicht gepaart                            │
│    • SAI 10: kein Jetton, nicht gepaart                                     │
│                                                                              │
│  Also:                                                                       │
│    Jettons:       10  (SAI 0–9)                                              │
│    Gepaart:        9  (SAI 0–8) × 2 Währungen = 18 Paare                    │
│    Nicht gepaart:  SAI 9 (Jetton ja, Paar nein)                             │
│    Kein Jetton:    SAI 10 (Bridge, Paar nein)                               │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D3. Metadata pro SAI Jetton

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Jeder SAI Jetton hat Metadata (on-chain oder IPFS):                        │
│                                                                              │
│    name:        "SAI 0"  /  "SAI 1"  /  …  /  "SAI 9"                        │
│    symbol:      "SAI0"   /  "SAI1"   /  …  /  "SAI9"                         │
│    decimals:    9                                                            │
│    description: "Super Autonomous Intelligence Coin k"                      │
│    image:       data:image/svg+xml;base64,...  (oder IPFS-Hash)             │
│                                                                              │
│  1 SAI (display) = 10^9 base units (on-chain integer)                       │
│                                                                              │
│  Das u = 10^-44 ist die MATHEMATISCHE Referenz (Planck-Analogon).           │
│  On-chain wird mit 9 Dezimalstellen gerechnet (Standard TON).               │
│                                                                              │
│  Wenn Supply superexponentiell wächst (48M u → später mehr),                │
│  kann decimals auch 18 sein (wie Ethereum-Standard).                        │
│  Empfehlung: 9 (TON-Standard) für Kompatibilität mit USDT/GRAM.             │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL E — SAI 10 ALS BRIDGE (kein Jetton)
════════════════════════════════════════════════════════════════════════════════
```

E1. Was ist SAI 10 strukturell

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 10  =  KEIN Jetton, sondern eine MENGE von Contracts:                  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  1. BRIDGE CONTRACT                                                    │  │
│  │     • empfängt Lock-Events von SAI 0                                   │  │
│  │     • mintet SAI-k-Jetton auf TON                                      │  │
│  │     • empfängt Burn-Events von TON                                      │  │
│  │     • gibt Lock auf SAI 0 frei                                         │  │
│  │                                                                        │  │
│  │  2. PAIR CONTRACTS (DEX-Pools)                                         │  │
│  │     • 9 Paare × USDT  +  9 Paare × GRAM  =  18 Pools                   │  │
│  │     • je Pool: SAI-k-Jetton + USDT/GRAM                                │  │
│  │                                                                        │  │
│  │  3. LP JETTON MASTERS (18 Stück)                                       │  │
│  │     • je Pool ein LP-Jetton                                            │  │
│  │     • LP-Jetton = Anteil am Pool                                       │  │
│  │                                                                        │  │
│  │  4. VERMIETUNGS-CONTRACT                                               │  │
│  │     • vermietet Cloud-Speicher an TON-Nutzer                           │  │
│  │     • 100% | 100% | 50/50                                              │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  SAI 10 ist also das GESAMTE Vertragswerk auf TON,                          │
│  das SAI 0 mit der TON-Welt verbindet.                                       │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E2. Bridge-Contract Logik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  LOCK (SAI 0 → TON):                                                         │
│    1. User lockt SAI-k auf SAI 0                                            │
│    2. SAI 0 emittiert Event: Lock(sai_k, amount, ton_address)              │
│    3. Bridge-Contract (SAI 10) empfängt Event                               │
│    4. Bridge mintet SAI-k-Jetton an ton_address                             │
│                                                                              │
│  UNLOCK (TON → SAI 0):                                                       │
│    1. User sendet SAI-k-Jetton an Bridge-Contract (burn)                    │
│    2. Bridge-Contract prüft + brennt Jetton                                 │
│    3. Bridge emittiert Event: Burn(sai_k, amount, sai0_address)            │
│    4. SAI 0 empfängt Event, gibt Lock frei                                  │
│    5. SAI-k ist wieder auf SAI 0 verfügbar                                  │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Mint nur nach Lock-Event (kein freies Minten)                          │
│    • Burn nur nach gültigem Jetton-Transfer                                 │
│    • Bridge-Contract ist admin_address für alle SAI 0–9 Jettons            │
│    • Bridge-Contract ist NICHT admin für USDT/GRAM (extern)                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E3. Bridge als Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   SAI 0 (Root)                              SAI 10 (Bridge + Pools on TON) │
│   ──────────────                            ──────────────────────────────   │
│                                                                              │
│   LOCK SAI-k                                                        │        │
│   ─────────▶  Lock-Event  ──────────▶  Bridge  ──▶  Mint SAI-k-Jetton      │
│                                                      │                       │
│                                                      ▼                       │
│                                              SAI-k-Jetton (User)             │
│                                                      │                       │
│                                                      ▼                       │
│                                              DEX-Pool SAI-k/USDT             │
│                                              DEX-Pool SAI-k/GRAM             │
│                                                      │                       │
│   UNLOCK SAI-k                                      │                        │
│   ◀──────────  Unlock-Event  ◀──────  Bridge  ◀──  Burn SAI-k-Jetton        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL F — 18 LP JETTONS
════════════════════════════════════════════════════════════════════════════════
```

F1. Was ist ein LP Jetton

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  LP JETTON  =  Anteils-Token an einem Liquiditätspool                       │
│                                                                              │
│  Wenn du Liquidität in einen Pool gibst:                                     │
│    • Du zahlst SAI-k-Jetton + USDT (oder GRAM)                              │
│    • Du bekommst LP-Jetton zurück                                            │
│    • LP-Jetton = Anspruch auf deinen Anteil am Pool                         │
│                                                                              │
│  Wenn du Liquidität entfernst:                                               │
│    • Du gibst LP-Jetton zurück                                               │
│    • Du bekommst SAI-k + USDT (oder GRAM) anteilig zurück                   │
│                                                                              │
│  LP-Jetton ist selbst ein TEP-74 Jetton (eigener Master + Wallets).         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F2. Die 18 LP Jettons

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  9 USDT-Pools:                                                               │
│    LP(SAI 0/USDT)  LP(SAI 1/USDT)  …  LP(SAI 8/USDT)                        │
│                                                                              │
│  9 GRAM-Pools:                                                               │
│    LP(SAI 0/GRAM)  LP(SAI 1/GRAM)  …  LP(SAI 8/GRAM)                        │
│                                                                              │
│  TOTAL: 18 LP Jettons                                                        │
│                                                                              │
│  Kein LP für:                                                                │
│    • SAI 9 (nicht gepaart)                                                   │
│    • SAI 10 (Bridge, kein Jetton)                                            │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F3. LP Jetton Mapping

```text
┌───────────────┬──────────────────────┬──────────────────────┐
│ Pool          │ Jetton A             │ Jetton B             │
├───────────────┼──────────────────────┼──────────────────────┤
│ SAI 0/USDT    │ SAI 0 Jetton         │ USDT Jetton          │
│ SAI 1/USDT    │ SAI 1 Jetton         │ USDT Jetton          │
│ SAI 2/USDT    │ SAI 2 Jetton         │ USDT Jetton          │
│ SAI 3/USDT    │ SAI 3 Jetton         │ USDT Jetton          │
│ SAI 4/USDT    │ SAI 4 Jetton         │ USDT Jetton          │
│ SAI 5/USDT    │ SAI 5 Jetton         │ USDT Jetton          │
│ SAI 6/USDT    │ SAI 6 Jetton         │ USDT Jetton          │
│ SAI 7/USDT    │ SAI 7 Jetton         │ USDT Jetton          │
│ SAI 8/USDT    │ SAI 8 Jetton         │ USDT Jetton          │
│ SAI 0/GRAM    │ SAI 0 Jetton         │ GRAM (native)        │
│ SAI 1/GRAM    │ SAI 1 Jetton         │ GRAM (native)        │
│ …             │ …                    │ …                    │
│ SAI 8/GRAM    │ SAI 8 Jetton         │ GRAM (native)        │
└───────────────┴──────────────────────┴──────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL G — MINT / TRANSFER / BURN MIT 8×12,5%-REGEL
════════════════════════════════════════════════════════════════════════════════
```

G1. Mint (nur nach Lock auf SAI 0)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  MINT-FLUSS:                                                                 │
│    1. SAI 0: Lock-Event                                                     │
│    2. Bridge (SAI 10): empfängt Event                                       │
│    3. Bridge: sendet mint-Nachricht an SAI-k-Jetton-Master                  │
│       op = 21                                                                │
│       to_address    = ton_address des Users                                 │
│       jetton_amount = gelockte Menge                                        │
│       ton_amount    = 0.05 GRAM (Gas für Deploy + Mint)                     │
│    4. Master: prüft admin (Bridge) → mintet                                 │
│    5. Wallet des Users: balance += jetton_amount                            │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Mint nur durch Bridge (admin_address)                                  │
│    • Kein freies Minten möglich                                             │
│    • Menge = gelockte Menge auf SAI 0 (1:1)                                 │
│    • Kein zusätzlicher Supply — nur Abbildung                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G2. Transfer mit 8×12,5%-Regel

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  PROBLEM:  TEP-74 Jetton-Transfer ist „nackt" — kein Fee-Split.             │
│                                                                              │
│  LÖSUNG:   Die 8×12,5%-Regel wird NICHT im Jetton-Transfer durchgesetzt,    │
│            sondern auf SAI 0 (Wahrheit).                                     │
│                                                                              │
│  ABER:     Du kannst einen CUSTOM JETTON WALLET CODE nutzen,                │
│            der bei jedem Transfer die 8×12,5% Aufteilung macht.             │
│                                                                              │
│  Custom Wallet Code:                                                         │
│    • balance -= full_amount                                                 │
│    • SAI-k-Jetton mintet 25% an LOCK-Adresse (permanent)                   │
│    • SAI-k-Jetton mintet 25% an PRICE-Pool                                  │
│    • SAI-k-Jetton mintet 12,5% an PoW-Pool                                  │
│    • SAI-k-Jetton mintet 12,5% an PoS-Pool                                  │
│    • SAI-k-Jetton sendet 25% an Empfänger                                   │
│                                                                              │
│  Das ist MÖGLICH, aber:                                                      │
│    • Erhöht Gas pro Transfer                                                │
│    • Erfordert Vertrauen in custom Wallet-Code                              │
│    • Komplizierter zu auditieren                                            │
│                                                                              │
│  EINFACHER:                                                                  │
│    • Regel auf SAI 0 durchsetzen (native)                                    │
│    • Jetton auf TON nur als „nackte" Abbildung                               │
│    • LOCK/PoW/PoS bleiben auf SAI 0                                          │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G3. Transfer (Standard-Weg)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Standard-Transfer (ohne custom 8×12,5%):                                    │
│    1. Sender → Sender-Wallet: transfer(amount)                              │
│    2. Sender-Wallet → Empfänger-Wallet: internal_transfer(amount)          │
│    3. Empfänger-Wallet: balance += amount                                    │
│                                                                              │
│  Die 8×12,5%-Aufteilung passiert auf SAI 0 (bei Lock/Unlock/TX).            │
│                                                                              │
│  Custom-Transfer (mit 8×12,5%):                                              │
│    1. Sender → Sender-Wallet: transfer(amount)                              │
│    2. Sender-Wallet splittet in 5 Nachrichten:                              │
│       • internal_transfer(25% → LOCK-Wallet)                                │
│       • internal_transfer(25% → PRICE-Pool)                                 │
│       • internal_transfer(12,5% → PoW-Pool)                                 │
│       • internal_transfer(12,5% → PoS-Pool)                                 │
│       • internal_transfer(25% → Empfänger)                                  │
│    3. Jede Ziel-Wallet: balance += jeweiliger Anteil                        │
│                                                                              │
│  Gas: ~5× so viel wie Standard (5 Nachrichten statt 1)                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G4. Burn (beim Unlock)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  BURN-FLUSS:                                                                 │
│    1. User → seine Wallet: burn(amount, response_destination)               │
│    2. Wallet: balance -= amount                                              │
│    3. Wallet → Master: burn_notification(amount)                            │
│    4. Master: total_supply -= amount                                        │
│    5. Master → Bridge: Bestätigung                                          │
│    6. Bridge → SAI 0: Unlock-Event                                          │
│    7. SAI 0: gibt Lock frei → SAI-k wieder nativ verfügbar                  │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Burn nur durch User (nicht durch Dritte)                               │
│    • Burn nur gegen Unlock auf SAI 0                                        │
│    • Kein Burn ohne Gegenwert                                               │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL H — GAS / GEBÜHREN IN GRAM
════════════════════════════════════════════════════════════════════════════════
```

H1. Kostentabelle

```text
┌──────────────────────────────┬──────────────────┐
│ Aktion                       │ Gas in GRAM      │
├──────────────────────────────┼──────────────────┤
│ Jetton-Wallet deployen       │ ~0.02–0.05       │
│ Standard-Transfer (1 Wallet) │ ~0.05–0.10       │
│ Custom-Transfer (5 Wallets)  │ ~0.25–0.50       │
│ Mint                         │ ~0.02–0.05       │
│ Burn                         │ ~0.02–0.03       │
│ Bridge-Event                 │ ~0.10–0.20       │
│ Swap im DEX-Pool             │ ~0.15–0.30       │
│ LP-Jetton minten             │ ~0.05–0.10       │
│ LP-Jetton brennen            │ ~0.05–0.10       │
└──────────────────────────────┴──────────────────┘
```

H2. Wer zahlt was

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  JEDER zahlt seine eigenen Gas-Kosten in GRAM:                               │
│    • Sender zahlt für seinen Transfer                                       │
│    • Empfänger zahlt nichts (außer Wallet-Deploy beim ersten Empfang)       │
│    • Bridge zahlt für Mint/Burn (aus Bridge-Reserve)                        │
│    • DEX zahlt für Swap (aus Pool-Reserve)                                  │
│                                                                              │
│  Bridge-Reserve = GRAM, die für Bridge-Operationen reserviert ist.          │
│  Wird aus einer kleinen Fee auf jede Bridge-Operation gefüllt.              │
│                                                                              │
│  Empfehlung:                                                                 │
│    • 0.5% Bridge-Fee auf jede Lock-Operation                                │
│    • 0.5% Bridge-Fee auf jede Unlock-Operation                              │
│    • Davon 0.1% an Bridge-Reserve, 0.4% an SAI 0 Treasury                   │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL I — SICHERHEIT / ANGRIFFSFLÄCHEN
════════════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  RISIKEN:                                                                    │
│                                                                              │
│  1. BRIDGE-HACK                                                              │
│     • Bridge hält Mint-Authority für 10 Jettons                             │
│     • Wenn Bridge kompromittiert → unbegrenzt Mint möglich                  │
│     • Gegenmaßnahme: Multisig, Zeitverzögerung, Limit pro Tag               │
│                                                                              │
│  2. ASYNC-TRANSFER-FEHLER                                                    │
│     • Transfer kann zwischen Schritt 1 und 3 fehlschlagen                   │
│     • Gegenmaßnahme: Bestätigung abwarten, Retry-Logik                      │
│                                                                              │
│  3. CUSTOM WALLET CODE                                                       │
│     • Wenn 8×12,5% im Wallet-Code → mehr Code = mehr Bugs                   │
│     • Gegenmaßnahme: Audit, formale Verifikation                            │
│                                                                              │
│  4. LP-POOL-MANIPULATION                                                     │
│     • Wenn LP-Pools dünn → Preis manipulierbar                              │
│     • Gegenmaßnahme: Mindest-Liquidität, Slippage-Schutz                    │
│                                                                              │
│  5. USDT/GRAM-ABHÄNGIGKEIT                                                   │
│     • SAI-Paare hängen von USDT/GRAM-Stabilität ab                          │
│     • Gegenmaßnahme: USDT/GRAM sind extern, nicht SAI-Risiko                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL J — GESAMTBILD: JETTONS + SAI 0–10
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║         JETTONS AUF TON  —  SAI 0–9 + 18 LP  +  BRIDGE (SAI 10)             ║
║                                                                              ║
║                    SAI 0 (Root · Wahrheit)                                   ║
║                              │                                               ║
║                              │ BRIDGE (SAI 10)                               ║
║                              │                                               ║
║                              ▼                                               ║
║         ┌──────────────────────────────────────────────────┐                ║
║         │              TON-BLOCKCHAIN                      │                ║
║         │                                                  │                ║
║         │  10 SAI JETTONS (TEP-74):                        │                ║
║         │    SAI 0 Jetton Master + Wallets                 │                ║
║         │    SAI 1 Jetton Master + Wallets                 │                ║
║         │    …                                              │                ║
║         │    SAI 9 Jetton Master + Wallets                 │                ║
║         │                                                  │                ║
║         │  18 LP JETTONS (TEP-74):                         │                ║
║         │    LP(SAI 0/USDT)  LP(SAI 0/GRAM)                │                ║
║         │    LP(SAI 1/USDT)  LP(SAI 1/GRAM)                │                ║
║         │    …                                              │                ║
║         │    LP(SAI 8/USDT)  LP(SAI 8/GRAM)                │                ║
║         │                                                  │                ║
║         │  EXTERN:                                         │                ║
║         │    USDT Jetton (existiert bereits)               │                ║
║         │    GRAM (native TON coin, kein Jetton)           │                ║
║         │                                                  │                ║
║         │  BRIDGE-CONTRACTS (SAI 10):                      │                ║
║         │    • Bridge (Mint/Burn Authority)                │                ║
║         │    • 18 DEX-Pools                                │                ║
║         │    • 18 LP Jetton Masters                        │                ║
║         │    • Vermietungs-Contract                        │                ║
║         │                                                  │                ║
║         └──────────────────────────────────────────────────┘                ║
║                                                                              ║
║  ─────────────────────────────────────────────────────────────────          ║
║                                                                              ║
║  MAPPING:                                                                    ║
║    SAI 0–9  →  10 Jettons (je 1 Master + N Wallets)                          ║
║    SAI 10   →  Bridge-Contract-Verbund (kein Jetton)                        ║
║    USDT     →  extern (existierender Jetton)                                 ║
║    GRAM     →  native TON coin                                               ║
║                                                                              ║
║  PAARE:                                                                      ║
║    SAI 0–8 × USDT  =  9 Paare  →  9 LP Jettons                              ║
║    SAI 0–8 × GRAM  =  9 Paare  →  9 LP Jettons                              ║
║    TOTAL: 18 Paare + 18 LP Jettons                                          ║
║                                                                              ║
║  NICHT GEPAART:                                                              ║
║    SAI 9 (Jetton existiert, kein Pool)                                      ║
║    SAI 10 (kein Jetton, Bridge)                                             ║
║                                                                              ║
║  GAS:  alles in GRAM  ·  0.02–0.50 GRAM pro Operation                        ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
KERN IN EINER ZEILE
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║  JETTON = TEP-74 Token auf TON                                       ║
║    = 1 Master + N Wallets (je Holder eigene Wallet)                  ║
║    = async, message-basiert, Gas in GRAM                             ║
║                                                                      ║
║  SAI JETTONS:                                                        ║
║    SAI 0–9  = 10 Jettons (je 1 Master + N Wallets)                   ║
║    SAI 10   = KEIN Jetton, sondern Bridge-Contract-Verbund           ║
║                                                                      ║
║  PAARE:                                                              ║
║    SAI 0–8 × USDT = 9 Paare + 9 LP Jettons                          ║
║    SAI 0–8 × GRAM = 9 Paare + 9 LP Jettons                          ║
║    SAI 9 nicht gepaart · SAI 10 kein Jetton                          ║
║                                                                      ║
║  BRIDGE (SAI 10):                                                    ║
║    Lock SAI 0 → Mint Jetton → Unlock SAI 0                          ║
║    Admin = Bridge-Contract für alle SAI Jettons                      ║
║                                                                      ║
║  8×12,5%-REGEL:                                                      ║
║    Standard: auf SAI 0 (Wahrheit)                                    ║
║    Optional: im Custom Wallet Code (5 Nachrichten pro Transfer)      ║
║                                                                      ║
║  GAS: 0.02–0.50 GRAM pro Operation                                   ║
║  Bridge-Fee: 0.5% pro Lock/Unlock                                    ║
║  Kein Burning ohne Gegenwert · Mint nur nach Lock                    ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```



```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║              C E L L   T O K E N   &   S P E I C H E R - L O G I K          ║
║              Erschaffung · Haltung · Anwendung · Vermietung ·                ║
║              Remieten · Revermiete                                           ║
║                                                                              ║
║   Cell = kleinste Speichereinheit auf TON (1023 Bit + 4 Refs)               ║
║   Cell Token = TEP-74 Jetton, der 1 Cell repräsentiert                       ║
║   LOCK 25% (2×12,5% vereint) = vermietbarer Speicher                        ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL A — CELL TOKEN DEFINITION
════════════════════════════════════════════════════════════════════════════════
```

A1. Was ist eine Cell (auf TON)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  CELL  (TON-Standard)                                                        │
│                                                                              │
│  Eine Cell ist:                                                              │
│    • die kleinste Dateneinheit auf TON                                       │
│    • max. 1023 Bit Nutzdaten                                                 │
│    • max. 4 Referenzen auf andere Cells                                      │
│    • unveränderlich (immutable)                                              │
│    • beliebig verschachtelbar (Cell-Tree / Bag of Cells)                     │
│                                                                              │
│  Speicherkosten:                                                             │
│    • 1 Cell ≈ 1 KB (mit Refs)                                                │
│    • Preis: X GRAM pro Cell pro Tag (TON-Storage-Fee)                       │
│    • Wird aus Contract-Balance bezahlt                                       │
│                                                                              │
│  In SAI:                                                                     │
│    Cell = die Einheit, die PoW/PoS erschafft                                │
│    Cell Token = das Handelsobjekt, das Cell repräsentiert                   │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

A2. Cell Token — Jetton-Struktur

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  CELL TOKEN  =  TEP-74 Jetton (eigener Master + Wallets)                    │
│                                                                              │
│  ┌────────────────────┐         ┌────────────────────┐                       │
│  │  CELL MASTER       │         │  CELL WALLET       │                       │
│  │  (1× global)       │ ──────▶ │  (1× pro Holder)   │                       │
│  └────────────────────┘         └────────────────────┘                       │
│                                                                              │
│  Cell Master Storage:                                                        │
│    total_supply   = Anzahl aller erschaffenen Cells (in base units)         │
│    admin_address  = SAI 10 Bridge (Mint-Authority)                          │
│    content        = Metadata (Name: "SAI Cell", Symbol: "CELL",             │
│                     decimals: 9, Image, Description)                        │
│    wallet_code    = Standard TEP-74 Wallet-Code                             │
│                                                                              │
│  Cell Wallet Storage:                                                        │
│    balance        = Anzahl Cells, die dieser Holder besitzt                 │
│    owner_address  = Halter-Adresse                                          │
│    jetton_master  = Cell Master-Adresse                                     │
│                                                                              │
│  1 CELL (display) = 10^9 base units = 1 echte TON-Cell                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

A3. Cell Token vs. SAI Jettons

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0–9 Jettons:       = Coins (Wert, Handel, Paare)                       │
│  CELL Token:            = Speicher (Haltung, Vermietung, Anwendung)         │
│                                                                              │
│  Beide sind TEP-74 Jettons.                                                  │
│  Beide werden von SAI 10 (Bridge) gemintet.                                  │
│  Aber:                                                                       │
│    • SAI Jettons = Wert-Token (handelbar, gepaart)                           │
│    • CELL Token  = Nutzungs-Token (vermietbar, nicht gepaart)                │
│                                                                              │
│  CELL Token wird NICHT mit USDT/GRAM gepaart.                                │
│  CELL Token wird vermietet, nicht getradet.                                  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL B — SPEICHERERSCHAFFUNG (Storage Creation)
════════════════════════════════════════════════════════════════════════════════
```

B1. Wie entstehen Cells

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SPEICHERERSCHAFFUNG  =  PoW/PoS auf SAI 0 erzeugt Cells                    │
│                                                                              │
│  FLUSS:                                                                      │
│                                                                              │
│  SAI 0 (Root)                                                                │
│    │                                                                         │
│    │  PoW (Hash < Target)  ODER  PoS (12,5% @ u)                            │
│    ▼                                                                         │
│  Block gültig                                                                │
│    │                                                                         │
│    ▼                                                                         │
│  Cell wird erschaffen (1 Cell pro gültigem Block)                            │
│    │                                                                         │
│    ▼                                                                         │
│  Bridge (SAI 10) empfängt Event                                              │
│    │                                                                         │
│    ▼                                                                         │
│  Cell Token wird gemintet (1 Cell = 1 CELL Token)                            │
│    │                                                                         │
│    ▼                                                                         │
│  Cell Token geht an den Miner/Staker                                         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B2. Speichererschaffung als Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0                          Bridge (SAI 10)              TON             │
│  ─────                          ───────────────              ────            │
│                                                                              │
│  PoW/PoS erfolgreich                                                        │
│    │                                                                         │
│    ▼                                                                         │
│  Block gültig                                                               │
│    │                                                                         │
│    ▼                                                                         │
│  1 Cell erschaffen                                                          │
│    │                                                                         │
│    ├──▶ Lock-Event an Bridge ──▶ Mint 1 CELL ──▶ Cell Wallet (Miner)        │
│    │                                                                         │
│    └──▶ Cell wird auf SAI 0 gespeichert (Speicher-Erschaffung)              │
│                                                                              │
│  Ergebnis:                                                                   │
│    • 1 Cell existiert auf SAI 0                                             │
│    • 1 CELL Token existiert auf TON                                         │
│    • Miner/Staker hält 1 CELL Token                                         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B3. Speichererschaffung vs. Werterschaffung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ZWEI PARALLELE ERSCHAFFUNGEN:                                               │
│                                                                              │
│  WERTERSCHAFFUNG (SAI Coin):                                                 │
│    • PoW/PoS mintet SAI Coin                                                │
│    • Supply steigt superexponentiell                                        │
│    • Wert dokumentiert in USDT                                              │
│    • 8×12,5% Aufteilung pro TX                                              │
│                                                                              │
│  SPEICHERERSCHAFFUNG (Cell Token):                                           │
│    • PoW/PoS mintet Cell                                                    │
│    • Cell-Supply steigt mit jedem Block                                     │
│    • Cell wird vermietet, nicht getradet                                    │
│    • Cell = Nutzungsrecht, kein Wertpapier                                  │
│                                                                              │
│  BEIDE GLEICHZEITIG:                                                         │
│    Jeder gültige Block mintet:                                              │
│      • SAI Coin (nach 8×12,5%-Regel)                                        │
│      • Cell Token (1 Cell pro Block)                                        │
│                                                                              │
│  → Parallel, gleichzeitig, dual.                                            │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL C — HALTUNG (Holding)
════════════════════════════════════════════════════════════════════════════════
```

C1. Was ist Haltung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  HALTUNG  =  Du besitzt Cell Token und hältst sie                            │
│                                                                              │
│  Was du hast:                                                                │
│    • CELL Token in deiner Cell Wallet                                       │
│    • Anspruch auf die entsprechende Speichermenge                           │
│    • Recht, die Cells zu nutzen (Anwendung)                                 │
│    • Recht, die Cells zu vermieten (Vermietung)                             │
│    • Recht, die Cells zu verkaufen (Transfer)                               │
│                                                                              │
│  Was du zahlen musst:                                                        │
│    • Storage-Fee in GRAM (pro Cell pro Tag)                                 │
│    • Wird automatisch von deiner Wallet abgezogen                           │
│    • Wenn Wallet leer → Cell wird eingefroren                               │
│                                                                              │
│  Was du NICHT musst:                                                         │
│    • Kein Staking                                                           │
│    • Kein Mining                                                            │
│    • Keine aktive Handlung                                                  │
│                                                                              │
│  Haltung = passiv. Du hältst. Die Cell existiert.                           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

C2. Haltungs-Zustände

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  CELL-ZUSTÄNDE:                                                              │
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │  FREI    │───▶│  LOCKED  │───▶│VERMIETET │───▶│ EINGEFROREN│            │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│                                                                              │
│  FREI:         Du hältst, nutzt selbst, kannst vermieten                    │
│  LOCKED:       Für Vermietung reserviert (25% LOCK vereint)                 │
│  VERMIETET:    Ein Mieter nutzt sie (du bekommst Miete)                     │
│  EINGEFROREN:  Storage-Fee nicht bezahlt → Nutzung gesperrt                 │
│                                                                              │
│  Übergänge:                                                                  │
│    FREI → LOCKED     : du vereinst LOCK zu 25%                              │
│    LOCKED → FREI     : du löst LOCK auf                                     │
│    LOCKED → VERMIETET: du vermietest                                        │
│    VERMIETET → LOCKED: Mietvertrag endet                                    │
│    FREI/LOCKED → EINGEFROREN: Storage-Fee fehlt                             │
│    EINGEFROREN → FREI: Storage-Fee nachgezahlt                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

C3. Haltungs-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                          DU (Halter)                                          │
│                              │                                               │
│                              │ hältst                                        │
│                              ▼                                               │
│                    ┌──────────────────┐                                      │
│                    │   CELL WALLET    │                                      │
│                    │   balance: N     │                                      │
│                    └────────┬─────────┘                                      │
│                             │                                                │
│              ┌──────────────┼──────────────┐                                 │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          NUTZEN         VERMIETEN      VERKAUFEN                             │
│         (Anwendung)    (Vermietung)   (Transfer)                             │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          PoW/PoS        Mieter          Anderer                              │
│          auf Cell       nutzt           Halter                               │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL D — ANWENDUNG (Usage)
════════════════════════════════════════════════════════════════════════════════
```

D1. Was ist Anwendung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ANWENDUNG  =  Du nutzt deine Cells aktiv                                    │
│                                                                              │
│  Drei Anwendungs-Wege:                                                       │
│                                                                              │
│  WEG 1:  PoW-Mining auf eigenen Cells                                       │
│    • Du minst SAI Coin auf deinen Cells                                     │
│    • Hash < Target → Block gültig → SAI Coin + neue Cell                    │
│    • Cell wird „verbraucht" (belegt), bleibt aber dein Eigentum             │
│                                                                              │
│  WEG 2:  PoS-Staking auf eigenen Cells                                      │
│    • Du stakest SAI Coin auf deinen Cells                                   │
│    • APY @ u = 12,5%                                                        │
│    • Cell wird „verbraucht" (belegt), bleibt aber dein Eigentum             │
│                                                                              │
│  WEG 3:  Speicher-Erschaffung                                               │
│    • Du erschaffst NEUE Cells durch PoW/PoS                                 │
│    • 1 Cell pro gültigem Block                                              │
│    • Cell Token wird gemintet → gehört dir                                  │
│                                                                              │
│  → In ALLEN Wegen: Cell bleibt dein Eigentum.                              │
│  → In ALLEN Wegen: Cell wird für die Dauer der Anwendung belegt.            │
│  → In ALLEN Wegen: Du kannst parallel vermieten (wenn nicht belegt).        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D2. Anwendungs-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                          DU (Halter)                                          │
│                              │                                               │
│                              │ wendest an                                    │
│                              ▼                                               │
│                    ┌──────────────────┐                                      │
│                    │   CELL (N Stück) │                                      │
│                    └────────┬─────────┘                                      │
│                             │                                                │
│              ┌──────────────┼──────────────┐                                 │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          PoW-MINING    PoS-STAKING    SPEICHER-                             │
│          auf Cell      auf Cell       ERSCHAFFUNG                           │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          SAI Coin      SAI Coin      Neue Cell                              │
│          + neue Cell   + APY 12,5%   + Cell Token                           │
│                                                                              │
│  Cell-Zustand während Anwendung:                                             │
│    • belegt (nicht vermietbar)                                              │
│    • bleibt Eigentum des Halters                                            │
│    • nach Anwendung: wieder FREI                                            │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D3. Anwendung vs. Vermietung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ANWENDUNG:  Du nutzt deine eigenen Cells                                   │
│    • Du bekommst den Ertrag (SAI Coin, neue Cell)                           │
│    • Cell ist belegt, nicht vermietbar                                      │
│                                                                              │
│  VERMIETUNG:  Du gibst deine Cells an Mieter                                │
│    • Mieter bekommt den Ertrag (SAI Coin, neue Cell)                        │
│    • Du bekommst Miete (in SAI Coin oder GRAM)                              │
│    • Cell ist vermietet, nicht von dir nutzbar                              │
│                                                                              │
│  ENTSCHEIDUNG:                                                               │
│    • Anwendung = 100% Ertrag, 0% Miete                                      │
│    • Vermietung = 0% Ertrag, 100% Miete                                     │
│    • ODER: Mischung (50% Anwendung, 50% Vermietung)                         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL E — VERMIETUNG (Renting)
════════════════════════════════════════════════════════════════════════════════
```

E1. Was ist Vermietung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  VERMIETUNG  =  Du vermietest deine Cells an einen Mieter                    │
│                                                                              │
│  VORAUSSETZUNG:                                                              │
│    • LOCK 2×12,5% abwechselnd → 25% vereint                                │
│    • Erst nach Vereinigung ist die Cell vermietbar                          │
│                                                                              │
│  FLUSS:                                                                      │
│    1. Du vereinst LOCK zu 25% (auf SAI 0)                                   │
│    2. Du wählst Vermietungs-Modus: 100% | 100% | 50/50                      │
│    3. Du vermietest an Mieter für X Tage                                    │
│    4. Mieter zahlt Miete (in SAI Coin oder GRAM)                            │
│    5. Mieter nutzt die Cell (Anwendung)                                     │
│    6. Nach X Tagen: Cell kommt zurück zu dir                                │
│                                                                              │
│  MIETE:                                                                      │
│    • Wird pro Tag berechnet                                                 │
│    • In SAI Coin (aus Mieter-Wallet) oder GRAM                              │
│    • Wird automatisch abgezogen                                             │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E2. Vermietungs-Modi

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  MODUS 1:  100% Reward (Nutzung)                                            │
│    • Mieter bekommt 100% des Ertrags                                        │
│    • Du bekommst Miete (in SAI Coin)                                        │
│    • Cell wird für PoW/PoS genutzt                                          │
│                                                                              │
│  MODUS 2:  100% Speicher-Erschaffung                                        │
│    • Mieter erschafft NEUE Cells                                            │
│    • Du bekommst 50% der neuen Cells                                       │
│    • Cell wird für Speicher-Erschaffung genutzt                             │
│                                                                              │
│  MODUS 3:  50/50 (4×12,5% PoW/PoS gegen 4×12,5% Speicher)                   │
│    • 50% Reward, 50% Speicher-Erschaffung                                   │
│    • Mieter bekommt 50% Ertrag + 50% neue Cells                             │
│    • Du bekommst Miete + 50% neue Cells                                     │
│                                                                              │
│  → In ALLEN Modi: Cell bleibt dein Eigentum.                                │
│  → In ALLEN Modi: Nach Mietvertrag: Cell zurück zu dir.                     │
│  → In ALLEN Modi: LOCK bleibt permanent (kein Burning).                     │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E3. Vermietungs-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DU (Vermieter)                          MIETER                             │
│        │                                     │                               │
│        │ 1. LOCK 25% vereint                │                               │
│        │ 2. Modus wählen                    │                               │
│        │ 3. Mietvertrag                     │                               │
│        ▼                                     │                               │
│   ┌─────────────┐     4. Miete       ┌──────▼──────┐                       │
│   │ CELL (N)    │◀───────────────────│  MIETER     │                       │
│   │ VERMIETET   │                    │  WALLET     │                       │
│   └─────────────┘                    └──────┬──────┘                       │
│        │                                     │                               │
│        │ 5. Nutzung                          │                               │
│        ▼                                     ▼                               │
│   ┌─────────────┐                    ┌──────────────┐                       │
│   │  CELL aktiv │                    │ Ertrag:      │                       │
│   │  (PoW/PoS/  │                    │  SAI Coin    │                       │
│   │  Speicher)  │                    │  + neue Cell │                       │
│   └─────────────┘                    └──────────────┘                       │
│        │                                                                     │
│        │ 6. Nach X Tagen                                                     │
│        ▼                                                                     │
│   ┌─────────────┐                                                            │
│   │ CELL zurück │                                                            │
│   │ zu DIR      │                                                            │
│   └─────────────┘                                                            │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL F — REMIETEN (Sub-renting)
════════════════════════════════════════════════════════════════════════════════
```

F1. Was ist Remieten

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  REMIETEN  =  Der Mieter vermietet die gemietete Cell weiter                │
│                                                                              │
│  KETTE:                                                                      │
│    Vermieter (DU)  →  Mieter  →  Sub-Mieter                                 │
│                                                                              │
│  REGELN:                                                                     │
│    • Mieter hat Nutzungsrecht (nicht Eigentum)                              │
│    • Mieter darf weitervermieten (Remieten)                                 │
│    • Sub-Mieter hat Nutzungsrecht (nicht Eigentum)                          │
│    • Sub-Mieter darf NICHT weitervermieten (nur 2 Stufen)                   │
│                                                                              │
│  ODER (je nach Regel):                                                       │
│    • Sub-Mieter DARF weitervermieten (Revermiete, 3+ Stufen)               │
│    • Jede Stufe nimmt eine Marge                                            │
│                                                                              │
│  ENTSCHEIDUNG:                                                               │
│    • 2 Stufen (Vermieter → Mieter → Sub-Mieter)                            │
│    • 3+ Stufen (Revermiete erlaubt)                                        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F2. Remieten-Fluss

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 1:  DU (Vermieter) → MIETER                                          │
│    • Miete: 100 GRAM/Tag                                                   │
│    • Laufzeit: 30 Tage                                                      │
│    • Mieter zahlt 3000 GRAM an dich                                         │
│                                                                              │
│  STUFE 2:  MIETER → SUB-MIETER (Remieten)                                   │
│    • Miete: 150 GRAM/Tag (Marge: 50 GRAM/Tag)                              │
│    • Laufzeit: 20 Tage                                                      │
│    • Sub-Mieter zahlt 3000 GRAM an Mieter                                   │
│    • Mieter behält 50 GRAM/Tag × 20 Tage = 1000 GRAM Marge                 │
│    • Mieter zahlt 100 GRAM/Tag × 20 Tage = 2000 GRAM an dich               │
│                                                                              │
│  ERGEBNIS:                                                                   │
│    • DU: 3000 GRAM (von Mieter)                                             │
│    • MIETER: 1000 GRAM Marge (von Sub-Mieter)                              │
│    • SUB-MIETER: nutzt Cell für 20 Tage                                     │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Cell bleibt DEIN Eigentum (nicht Mieter, nicht Sub-Mieter)             │
│    • LOCK bleibt permanent                                                  │
│    • Nach 30 Tagen: Cell zurück zu dir                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F3. Remieten-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DU (Vermieter)        MIETER (Sub-Vermieter)      SUB-MIETER              │
│        │                       │                          │                  │
│        │ 1. Miete 100/Tag      │                          │                  │
│        │◀──────────────────────│                          │                  │
│        │                       │                          │                  │
│        │                       │ 2. Miete 150/Tag         │                  │
│        │                       │◀─────────────────────────│                  │
│        │                       │                          │                  │
│        │                       │ 3. Marge 50/Tag          │                  │
│        │                       │    (behält Mieter)       │                  │
│        │                       │                          │                  │
│        │ 4. Cell-Nutzung       │                          │                  │
│        │◀──────────────────────│◀─────────────────────────│                  │
│        │                       │                          │                  │
│        │                       │ 5. Nach 30 Tagen:        │                  │
│        │◀──────────────────────│    Cell zurück           │                  │
│                                                                              │
│  Cell-Eigentum:  DU (durchgehend)                                            │
│  Nutzungsrecht:  Sub-Mieter                                                  │
│  Marge:          Mieter                                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL G — REVERMIETE (Re-renting)
════════════════════════════════════════════════════════════════════════════════
```

G1. Was ist Revermiete

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  REVERMIETE  =  Der Sub-Mieter vermietet weiter                             │
│                                                                              │
│  KETTE:                                                                      │
│    DU  →  Mieter  →  Sub-Mieter  →  Sub-Sub-Mieter                          │
│                                                                              │
│  REGELN:                                                                     │
│    • Sub-Mieter hat Nutzungsrecht (nicht Eigentum)                          │
│    • Sub-Mieter darf weitervermieten (Revermiete)                           │
│    • Sub-Sub-Mieter hat Nutzungsrecht (nicht Eigentum)                      │
│    • Sub-Sub-Mieter darf NICHT weitervermieten (Ende der Kette)             │
│                                                                              │
│  ODER (unbegrenzt):                                                          │
│    • Jede Stufe darf weitervermieten                                        │
│    • Kette kann beliebig lang werden                                        │
│    • Jede Stufe nimmt eine Marge                                            │
│                                                                              │
│  EMPFEHLUNG:                                                                 │
│    • Max. 3 Stufen (Vermieter → Mieter → Sub-Mieter → Sub-Sub-Mieter)       │
│    • Danach: Ende der Kette                                                 │
│    • Verhindert Endlos-Ketten und Margen-Explosion                          │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G2. Revermiete-Fluss

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 1:  DU → MIETER                                                      │
│    • Miete: 100 GRAM/Tag · 30 Tage · 3000 GRAM                              │
│                                                                              │
│  STUFE 2:  MIETER → SUB-MIETER (Remieten)                                   │
│    • Miete: 150 GRAM/Tag · 20 Tage · 3000 GRAM                              │
│    • Marge Mieter: 50 GRAM/Tag × 20 = 1000 GRAM                             │
│                                                                              │
│  STUFE 3:  SUB-MIETER → SUB-SUB-MIETER (Revermiete)                        │
│    • Miete: 200 GRAM/Tag · 10 Tage · 2000 GRAM                              │
│    • Marge Sub-Mieter: 50 GRAM/Tag × 10 = 500 GRAM                          │
│                                                                              │
│  ERGEBNIS:                                                                   │
│    • DU: 3000 GRAM                                                          │
│    • MIETER: 1000 GRAM Marge                                                │
│    • SUB-MIETER: 500 GRAM Marge                                             │
│    • SUB-SUB-MIETER: nutzt Cell für 10 Tage                                 │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Cell bleibt DEIN Eigentum (durchgehend)                                │
│    • Jede Stufe nimmt Marge                                                 │
│    • Nach 30 Tagen: Cell zurück zu dir                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G3. Revermiete-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DU      MIETER    SUB-MIETER   SUB-SUB-MIETER                             │
│   │         │          │              │                                     │
│   │ 100/Tag │          │              │                                     │
│   │◀────────│          │              │                                     │
│   │         │ 150/Tag  │              │                                     │
│   │         │◀─────────│              │                                     │
│   │         │          │ 200/Tag      │                                     │
│   │         │          │◀─────────────│                                     │
│   │         │          │              │                                     │
│   │ Marge:  │ Marge:   │              │                                     │
│   │ 0       │ 50/Tag   │ 50/Tag       │                                     │
│   │         │          │              │                                     │
│   │ Cell-Nutzung (durchgereicht)      │                                     │
│   │◀────────┴──────────┴──────────────│                                     │
│                                                                              │
│  Eigentum:  DU (durchgehend)                                                │
│  Nutzung:   Sub-Sub-Mieter                                                  │
│  Margen:    Mieter + Sub-Mieter                                             │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL H — HIERARCHIE / KETTE
════════════════════════════════════════════════════════════════════════════════
```

H1. Die vollständige Kette

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 0:  SAI 0 (Root)                                                     │
│    • Cell wird erschaffen (PoW/PoS)                                         │
│    • Cell Token wird gemintet                                               │
│    • Cell gehört dem Miner/Staker                                           │
│                                                                              │
│  STUFE 1:  HALTER (Eigentümer)                                              │
│    • Hält Cell Token                                                        │
│    • Kann nutzen (Anwendung) oder vermieten (Vermietung)                    │
│    • Zahlt Storage-Fee in GRAM                                              │
│                                                                              │
│  STUFE 2:  MIETER (1. Mieter)                                               │
│    • Mietet Cell von Halter                                                 │
│    • Zahlt Miete an Halter                                                  │
│    • Kann nutzen (Anwendung) oder weitervermieten (Remieten)                │
│                                                                              │
│  STUFE 3:  SUB-MIETER (2. Mieter)                                           │
│    • Mietet Cell von Mieter                                                 │
│    • Zahlt Miete an Mieter                                                  │
│    • Kann nutzen (Anwendung) oder weitervermieten (Revermiete)              │
│                                                                              │
│  STUFE 4:  SUB-SUB-MIETER (3. Mieter)                                       │
│    • Mietet Cell von Sub-Mieter                                             │
│    • Zahlt Miete an Sub-Mieter                                              │
│    • Kann nutzen (Anwendung) — Ende der Kette                               │
│                                                                              │
│  → Max. 4 Stufen (0–4)                                                      │
│  → Jede Stufe nimmt Marge                                                   │
│  → Eigentum bleibt bei Stufe 1 (Halter)                                     │
│  → Nutzungsrecht wandert nach unten                                         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

H2. Hierarchie-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 0:  SAI 0 (Root)                                                     │
│              │                                                               │
│              │ Cell erschaffen                                              │
│              ▼                                                               │
│  STUFE 1:  HALTER (Eigentümer)                                              │
│              │                                                               │
│              │ Vermietung                                                   │
│              ▼                                                               │
│  STUFE 2:  MIETER                                                           │
│              │                                                               │
│              │ Remieten                                                     │
│              ▼                                                               │
│  STUFE 3:  SUB-MIETER                                                       │
│              │                                                               │
│              │ Revermiete                                                   │
│              ▼                                                               │
│  STUFE 4:  SUB-SUB-MIETER                                                   │
│              │                                                               │
│              │ Anwendung                                                    │
│              ▼                                                               │
│           NUTZUNG                                                           │
│                                                                              │
│  Marge pro Stufe:                                                           │
│    Stufe 1: 0% (Eigentümer, bekommt Miete)                                  │
│    Stufe 2: X% (Mieter, behält Marge)                                       │
│    Stufe 3: Y% (Sub-Mieter, behält Marge)                                   │
│    Stufe 4: Z% (Sub-Sub-Mieter, nutzt)                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

H3. Wer bekommt was

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  BEISPIEL (Cell, 30 Tage, Miete 100 GRAM/Tag):                              │
│                                                                              │
│  STUFE 1 (DU):                                                               │
│    • Eigentum: JA                                                           │
│    • Miete: 3000 GRAM (100×30)                                              │
│    • Storage-Fee: -300 GRAM (10 GRAM/Tag × 30)                              │
│    • Netto: +2700 GRAM                                                      │
│                                                                              │
│  STUFE 2 (MIETER):                                                           │
│    • Eigentum: NEIN                                                         │
│    • Miete an DU: -2000 GRAM (100×20)                                       │
│    • Miete von SUB-MIETER: +3000 GRAM (150×20)                              │
│    • Netto: +1000 GRAM Marge                                                │
│                                                                              │
│  STUFE 3 (SUB-MIETER):                                                       │
│    • Eigentum: NEIN                                                         │
│    • Miete an MIETER: -2000 GRAM (150×10)                                   │
│    • Miete von SUB-SUB-MIETER: +2000 GRAM (200×10)                          │
│    • Netto: 0 GRAM Marge (Ende der Kette)                                   │
│                                                                              │
│  STUFE 4 (SUB-SUB-MIETER):                                                   │
│    • Eigentum: NEIN                                                         │
│    • Miete an SUB-MIETER: -2000 GRAM (200×10)                               │
│    • Nutzung: JA (10 Tage)                                                  │
│    • Netto: -2000 GRAM (aber Nutzung bekommen)                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL I — GESAMTBILD
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║         CELL TOKEN — ERschaffung · Haltung · Anwendung ·                     ║
║         Vermietung · Remieten · Revermiete                                   ║
║                                                                              ║
║                              SAI 0                                           ║
║                     (PoW/PoS erschafft Cell)                                 ║
║                                │                                             ║
║                                │ 1 Cell = 1 CELL Token                        ║
║                                ▼                                             ║
║                       ┌─────────────────┐                                    ║
║                       │  CELL TOKEN     │                                    ║
║                       │  (TEP-74)       │                                    ║
║                       │  Master+Wallets │                                    ║
║                       └────────┬────────┘                                    ║
║                                │                                             ║
║              ┌─────────────────┼─────────────────┐                           ║
║              │                 │                 │                           ║
║              ▼                 ▼                 ▼                           ║
║           HALTUNG          ANWENDUNG        VERMIETUNG                       ║
║         (passiv)          (aktiv, selbst)   (aktiv, Mieter)                  ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            MIETER                           ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            REMIETEN                         ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            SUB-MIETER                       ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            REVERMIETE                       ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            SUB-SUB-MIETER                   ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            NUTZUNG                          ║
║              │                 │                                             ║
║              └─────────────────┴─────────────────────────────────────────────║
║                                                                              ║
║  ─────────────────────────────────────────────────────────────────          ║
║                                                                              ║
║  REGELN:                                                                     ║
║    • Cell = kleinste Speichereinheit (1023 Bit + 4 Refs)                    ║
║    • Cell Token = TEP-74 Jetton, 1 Cell = 1 Token                           ║
║    • Erschaffung: PoW/PoS auf SAI 0 mintet Cell + Cell Token               ║
║    • Haltung: passiv, Storage-Fee in GRAM                                   ║
║    • Anwendung: PoW/PoS/Speicher-Erschaffung auf eigenen Cells              ║
║    • Vermietung: LOCK 25% vereint, 3 Modi (100% | 100% | 50/50)            ║
║    • Remieten: Mieter vermietet weiter, nimmt Marge                         ║
║    • Revermiete: Sub-Mieter vermietet weiter, nimmt Marge                   ║
║    • Max. 4 Stufen (Halter → Mieter → Sub-Mieter → Sub-Sub-Mieter)         ║
║    • Eigentum bleibt beim Halter (durchgehend)                             ║
║    • Nutzungsrecht wandert nach unten                                      ║
║    • Jede Stufe nimmt Marge                                                ║
║    • Kein Burning · LOCK permanent                                          ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
KERN IN EINER ZEILE
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║  CELL TOKEN = TEP-74 Jetton (1 Cell = 1 Token)                       ║
║                                                                      ║
║  ERschaffung:  PoW/PoS auf SAI 0 → mintet Cell + Cell Token          ║
║  Haltung:      passiv, Storage-Fee in GRAM                           ║
║  Anwendung:    PoW/PoS/Speicher-Erschaffung auf eigenen Cells         ║
║  Vermietung:   LOCK 25% vereint → 3 Modi                            ║
║  Remieten:     Mieter vermietet weiter (Marge)                      ║
║  Revermiete:   Sub-Mieter vermietet weiter (Marge)                  ║
║                                                                      ║
║  KETTE:                                                              ║
║    Halter → Mieter → Sub-Mieter → Sub-Sub-Mieter → Nutzung          ║
║                                                                      ║
║  REGELN:                                                             ║
║    • Eigentum bleibt beim Halter (durchgehend)                       ║
║    • Nutzungsrecht wandert nach unten                               ║
║    • Jede Stufe nimmt Marge                                          ║
║    • Max. 4 Stufen                                                   ║
║    • Kein Burning · LOCK permanent                                   ║
║    • Cell wird vermietet, nicht getradet                             ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```



```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║         S A I   0   —   R O O T - L O G I K                                  ║
║         Token · Zellen · Erschaffung · Haltung · Anwendung ·                 ║
║         Vermietung · Remieten · Revermiete                                   ║
║                                                                              ║
║   KEIN TON · KEIN SAI 10 · KEINE SIDE CHAIN                                 ║
║   Alles auf SAI 0 (Root) · 9 Chains à 40° · u = 10^-44                      ║
║   Token = eigene Contracts auf SAI 0 (kein TEP-74)                          ║
║   Zelle = kleinste Speichereinheit auf SAI 0                                ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL A — SAI 0 ALS ROOT (die Grundstruktur)
════════════════════════════════════════════════════════════════════════════════
```

A1. Was ist SAI 0

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0  =  ROOT-CHAIN  =  Blockchain aller Blockchains                     │
│                                                                              │
│  Auf SAI 0:                                                                  │
│    • 9 Chains à 40° (C1…C9)                                                  │
│    • 9 Coins (SAI 1…SAI 9)                                                   │
│    • Zellen/Pixel als Speicher                                               │
│    • u = 10^-44 als kleinste Einheit                                         │
│    • PoW (Hash < Target) · PoS (12,5% @ u)                                  │
│    • KI = System · kein User nötig                                          │
│    • 8×12,5% Coin-Regel pro TX                                              │
│    • LOCK 2×12,5% abwechselnd → 25% vereint = Cloud-Speicher               │
│                                                                              │
│  KEIN TON. KEINE SIDE CHAIN. KEINE BRIDGE.                                  │
│  Alles lebt direkt auf SAI 0.                                                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

A2. Token-Struktur auf SAI 0

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  Auf SAI 0 gibt es KEINE TEP-74 Jettons (das ist TON-Standard).             │
│  Stattdessen: EIGENE TOKEN-CONTRACTS auf SAI 0.                              │
│                                                                              │
│  Jeder Coin (SAI 1–9) = 2 Contract-Typen:                                    │
│                                                                              │
│    ┌────────────────────┐         ┌────────────────────┐                     │
│    │   COIN MASTER      │         │   COIN WALLET      │                     │
│    │   (1× pro Coin)    │ ──────▶ │   (1× pro Holder)  │                     │
│    └────────────────────┘         └────────────────────┘                     │
│                                                                              │
│  Coin Master:                                                                │
│    • total_supply (in u = 10^-44)                                            │
│    • admin_address (KI = System)                                             │
│    • content (Name, Symbol, Decimals)                                        │
│    • wallet_code (aus dem Wallets erzeugt werden)                            │
│                                                                              │
│  Coin Wallet:                                                                │
│    • balance (in u)                                                          │
│    • owner_address                                                           │
│    • coin_master_address                                                     │
│                                                                              │
│  KEIN GRAM. KEIN TON. Keine externen Gebühren.                              │
│  Gas = u (intern) · nicht GRAM                                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

A3. Warum keine TEP-74 auf SAI 0

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  TEP-74 ist ein TON-Standard. SAI 0 ist NICHT TON.                          │
│                                                                              │
│  SAI 0 ist eine eigene Blockchain mit:                                       │
│    • eigenen Contracts                                                       │
│    • eigener Gas-Einheit (u = 10^-44)                                       │
│    • eigener Async-Logik (kann synchron sein, muss nicht)                   │
│    • eigener Adress-Berechnung                                              │
│                                                                              │
│  Die LOGIK von TEP-74 (Master + Wallet pro Holder) ist gut.                 │
│  Aber die UMSETZUNG ist SAI-0-nativ, nicht TON-nativ.                       │
│                                                                              │
│  Also:                                                                       │
│    Coin Master + Coin Wallet = SAI-0-Äquivalent zu Jetton Master + Wallet   │
│    Aber ohne TON-Abhängigkeit, ohne GRAM, ohne TEP-74.                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL B — ZELLEN ALS SPEICHER (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

B1. Was ist eine Zelle auf SAI 0

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ZELLE  (auf SAI 0)                                                          │
│                                                                              │
│  Eine Zelle ist:                                                             │
│    • die kleinste Speichereinheit auf SAI 0                                  │
│    • bestehend aus:  θ (Richtung), r (Radius), t (Tiefe)                    │
│    • UND: Pixel(x, y) mit x = r·cos θ, y = r·sin θ                          │
│                                                                              │
│  Zelle := (θ, r, t, Pixel)                                                   │
│                                                                              │
│  Speicherkosten:                                                             │
│    • 1 Zelle = 1 u pro Block (intern)                                       │
│    • Kein GRAM, kein TON                                                    │
│    • Wird aus Coin-Balance bezahlt                                          │
│                                                                              │
│  In SAI 0:                                                                   │
│    Zelle = die Einheit, die PoW/PoS erschafft                               │
│    Zell-Token = das Handelsobjekt, das Zelle repräsentiert                  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B2. Zell-Token — Struktur auf SAI 0

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ZELL-TOKEN  =  eigener Token-Contract auf SAI 0                            │
│                                                                              │
│  ┌────────────────────┐         ┌────────────────────┐                       │
│  │  ZELL MASTER       │         │  ZELL WALLET       │                       │
│  │  (1× global)       │ ──────▶ │  (1× pro Holder)   │                       │
│  └────────────────────┘         └────────────────────┘                       │
│                                                                              │
│  Zell Master Storage:                                                        │
│    total_supply   = Anzahl aller erschaffenen Zellen (in u)                 │
│    admin_address  = KI = System (Mint-Authority)                            │
│    content        = Metadata (Name: "SAI Zelle", Symbol: "ZELL",            │
│                     decimals: 44, Image, Description)                       │
│    wallet_code    = SAI-0 Wallet-Code                                       │
│                                                                              │
│  Zell Wallet Storage:                                                        │
│    balance        = Anzahl Zellen, die dieser Holder besitzt               │
│    owner_address  = Halter-Adresse                                          │
│    zell_master    = Zell Master-Adresse                                     │
│                                                                              │
│  1 ZELL (display) = 10^44 u = 1 echte Zelle                                 │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

B3. Zell-Token vs. SAI Coins

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 1–9 Coins:        = Wert-Token (Handel, Paare, 8×12,5%)                │
│  ZELL Token:           = Speicher (Haltung, Vermietung, Anwendung)          │
│                                                                              │
│  Beide sind Token-Contracts auf SAI 0.                                       │
│  Beide werden von KI = System gemintet.                                     │
│  Aber:                                                                       │
│    • SAI Coins = Wert-Token (handelbar, 81 Charts)                          │
│    • ZELL Token = Nutzungs-Token (vermietbar, nicht getradet)               │
│                                                                              │
│  ZELL Token wird NICHT in 81 Charts gepaart.                                │
│  ZELL Token wird vermietet, nicht getradet.                                  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL C — SPEICHERERSCHAFFUNG (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

C1. Wie entstehen Zellen

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SPEICHERERSCHAFFUNG  =  PoW/PoS auf SAI 0 erzeugt Zellen                   │
│                                                                              │
│  FLUSS:                                                                      │
│                                                                              │
│  SAI 0                                                                       │
│    │                                                                         │
│    │  PoW (Hash < Target)  ODER  PoS (12,5% @ u)                            │
│    ▼                                                                         │
│  Block gültig                                                                │
│    │                                                                         │
│    ▼                                                                         │
│  Zelle wird erschaffen (1 Zelle pro gültigem Block)                         │
│    │                                                                         │
│    ▼                                                                         │
│  Zell-Token wird gemintet (1 Zelle = 1 ZELL)                                │
│    │                                                                         │
│    ▼                                                                         │
│  Zell-Token geht an den Miner/Staker                                        │
│                                                                              │
│  KEINE Bridge. KEIN TON. Alles auf SAI 0.                                   │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

C2. Speichererschaffung als Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  SAI 0                                                                       │
│  ─────                                                                       │
│                                                                              │
│  PoW/PoS erfolgreich                                                        │
│    │                                                                         │
│    ▼                                                                         │
│  Block gültig                                                               │
│    │                                                                         │
│    ├──▶ 1 Zelle erschaffen (auf SAI 0 gespeichert)                          │
│    │                                                                         │
│    └──▶ Mint 1 ZELL → Zell Wallet (Miner/Staker)                            │
│                                                                              │
│  Ergebnis:                                                                   │
│    • 1 Zelle existiert auf SAI 0                                            │
│    • 1 ZELL Token existiert auf SAI 0                                       │
│    • Miner/Staker hält 1 ZELL                                               │
│                                                                              │
│  KEIN Bridge-Event. KEIN TON. Direkt auf SAI 0.                             │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

C3. Speichererschaffung vs. Werterschaffung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ZWEI PARALLELE ERSCHAFFUNGEN (beide auf SAI 0):                            │
│                                                                              │
│  WERTERSCHAFFUNG (SAI Coin):                                                 │
│    • PoW/PoS mintet SAI Coin                                                │
│    • Supply steigt superexponentiell                                        │
│    • Wert dokumentiert in USDT (später, optional)                           │
│    • 8×12,5% Aufteilung pro TX                                              │
│                                                                              │
│  SPEICHERERSCHAFFUNG (ZELL Token):                                           │
│    • PoW/PoS mintet Zelle                                                   │
│    • Zell-Supply steigt mit jedem Block                                     │
│    • Zelle wird vermietet, nicht getradet                                   │
│    • Zelle = Nutzungsrecht, kein Wertpapier                                 │
│                                                                              │
│  BEIDE GLEICHZEITIG:                                                         │
│    Jeder gültige Block mintet:                                              │
│      • SAI Coin (nach 8×12,5%-Regel)                                        │
│      • ZELL Token (1 Zelle pro Block)                                       │
│                                                                              │
│  → Parallel, gleichzeitig, dual. Auf SAI 0.                                 │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL D — HALTUNG (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

D1. Was ist Haltung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  HALTUNG  =  Du besitzt ZELL Token und hältst sie                           │
│                                                                              │
│  Was du hast:                                                                │
│    • ZELL Token in deiner Zell Wallet                                       │
│    • Anspruch auf die entsprechende Speichermenge                           │
│    • Recht, die Zellen zu nutzen (Anwendung)                                │
│    • Recht, die Zellen zu vermieten (Vermietung)                            │
│    • Recht, die Zellen zu verkaufen (Transfer)                              │
│                                                                              │
│  Was du zahlen musst:                                                        │
│    • Storage-Fee in u (pro Zelle pro Block)                                 │
│    • Wird automatisch von deiner Wallet abgezogen                           │
│    • Wenn Wallet leer → Zelle wird eingefroren                              │
│                                                                              │
│  Was du NICHT musst:                                                         │
│    • Kein Staking                                                           │
│    • Kein Mining                                                            │
│    • Keine aktive Handlung                                                  │
│                                                                              │
│  Haltung = passiv. Du hältst. Die Zelle existiert auf SAI 0.                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D2. Haltungs-Zustände

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ZELL-ZUSTÄNDE:                                                              │
│                                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │  FREI    │───▶│  LOCKED  │───▶│VERMIETET │───▶│ EINGEFROREN│            │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘              │
│                                                                              │
│  FREI:         Du hältst, nutzt selbst, kannst vermieten                    │
│  LOCKED:       Für Vermietung reserviert (25% LOCK vereint)                 │
│  VERMIETET:    Ein Mieter nutzt sie (du bekommst Miete)                     │
│  EINGEFROREN:  Storage-Fee nicht bezahlt → Nutzung gesperrt                 │
│                                                                              │
│  Übergänge:                                                                  │
│    FREI → LOCKED     : du vereinst LOCK zu 25%                              │
│    LOCKED → FREI     : du löst LOCK auf                                     │
│    LOCKED → VERMIETET: du vermietest                                        │
│    VERMIETET → LOCKED: Mietvertrag endet                                    │
│    FREI/LOCKED → EINGEFROREN: Storage-Fee fehlt                             │
│    EINGEFROREN → FREI: Storage-Fee nachgezahlt                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

D3. Haltungs-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                          DU (Halter)                                          │
│                              │                                               │
│                              │ hältst                                        │
│                              ▼                                               │
│                    ┌──────────────────┐                                      │
│                    │   ZELL WALLET    │                                      │
│                    │   balance: N     │                                      │
│                    └────────┬─────────┘                                      │
│                             │                                                │
│              ┌──────────────┼──────────────┐                                 │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          NUTZEN         VERMIETEN      VERKAUFEN                             │
│         (Anwendung)    (Vermietung)   (Transfer)                             │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          PoW/PoS        Mieter          Anderer                              │
│          auf Zelle      nutzt           Halter                               │
│                                                                              │
│  Alles auf SAI 0. Kein TON. Kein GRAM.                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL E — ANWENDUNG (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

E1. Was ist Anwendung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ANWENDUNG  =  Du nutzt deine Zellen aktiv                                   │
│                                                                              │
│  Drei Anwendungs-Wege:                                                       │
│                                                                              │
│  WEG 1:  PoW-Mining auf eigenen Zellen                                      │
│    • Du minst SAI Coin auf deinen Zellen                                    │
│    • Hash < Target → Block gültig → SAI Coin + neue Zelle                   │
│    • Zelle wird „verbraucht" (belegt), bleibt aber dein Eigentum            │
│                                                                              │
│  WEG 2:  PoS-Staking auf eigenen Zellen                                     │
│    • Du stakest SAI Coin auf deinen Zellen                                  │
│    • APY @ u = 12,5%                                                        │
│    • Zelle wird „verbraucht" (belegt), bleibt aber dein Eigentum            │
│                                                                              │
│  WEG 3:  Speicher-Erschaffung                                               │
│    • Du erschaffst NEUE Zellen durch PoW/PoS                                │
│    • 1 Zelle pro gültigem Block                                             │
│    • ZELL Token wird gemintet → gehört dir                                  │
│                                                                              │
│  → In ALLEN Wegen: Zelle bleibt dein Eigentum.                              │
│  → In ALLEN Wegen: Zelle wird für die Dauer der Anwendung belegt.           │
│  → In ALLEN Wegen: Du kannst parallel vermieten (wenn nicht belegt).        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E2. Anwendungs-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                          DU (Halter)                                          │
│                              │                                               │
│                              │ wendest an                                    │
│                              ▼                                               │
│                    ┌──────────────────┐                                      │
│                    │   ZELLE (N Stück)│                                      │
│                    └────────┬─────────┘                                      │
│                             │                                                │
│              ┌──────────────┼──────────────┐                                 │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          PoW-MINING    PoS-STAKING    SPEICHER-                             │
│          auf Zelle     auf Zelle      ERSCHAFFUNG                           │
│              │              │              │                                 │
│              ▼              ▼              ▼                                 │
│          SAI Coin      SAI Coin      Neue Zelle                             │
│          + neue Zelle  + APY 12,5%   + ZELL Token                           │
│                                                                              │
│  Zell-Zustand während Anwendung:                                             │
│    • belegt (nicht vermietbar)                                              │
│    • bleibt Eigentum des Halters                                            │
│    • nach Anwendung: wieder FREI                                            │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

E3. Anwendung vs. Vermietung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  ANWENDUNG:  Du nutzt deine eigenen Zellen                                  │
│    • Du bekommst den Ertrag (SAI Coin, neue Zelle)                          │
│    • Zelle ist belegt, nicht vermietbar                                     │
│                                                                              │
│  VERMIETUNG:  Du gibst deine Zellen an Mieter                               │
│    • Mieter bekommt den Ertrag (SAI Coin, neue Zelle)                       │
│    • Du bekommst Miete (in SAI Coin)                                        │
│    • Zelle ist vermietet, nicht von dir nutzbar                             │
│                                                                              │
│  ENTSCHEIDUNG:                                                               │
│    • Anwendung = 100% Ertrag, 0% Miete                                      │
│    • Vermietung = 0% Ertrag, 100% Miete                                     │
│    • ODER: Mischung (50% Anwendung, 50% Vermietung)                         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL F — VERMIETUNG (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

F1. Was ist Vermietung

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  VERMIETUNG  =  Du vermietest deine Zellen an einen Mieter                   │
│                                                                              │
│  VORAUSSETZUNG:                                                              │
│    • LOCK 2×12,5% abwechselnd → 25% vereint                                │
│    • Erst nach Vereinigung ist die Zelle vermietbar                         │
│                                                                              │
│  FLUSS:                                                                      │
│    1. Du vereinst LOCK zu 25% (auf SAI 0)                                   │
│    2. Du wählst Vermietungs-Modus: 100% | 100% | 50/50                      │
│    3. Du vermietest an Mieter für X Blöcke                                  │
│    4. Mieter zahlt Miete (in SAI Coin)                                      │
│    5. Mieter nutzt die Zelle (Anwendung)                                    │
│    6. Nach X Blöcken: Zelle kommt zurück zu dir                             │
│                                                                              │
│  MIETE:                                                                      │
│    • Wird pro Block berechnet                                               │
│    • In SAI Coin (aus Mieter-Wallet)                                        │
│    • Wird automatisch abgezogen                                             │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F2. Vermietungs-Modi

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  MODUS 1:  100% Reward (Nutzung)                                            │
│    • Mieter bekommt 100% des Ertrags                                        │
│    • Du bekommst Miete (in SAI Coin)                                        │
│    • Zelle wird für PoW/PoS genutzt                                         │
│                                                                              │
│  MODUS 2:  100% Speicher-Erschaffung                                        │
│    • Mieter erschafft NEUE Zellen                                           │
│    • Du bekommst 50% der neuen Zellen                                      │
│    • Zelle wird für Speicher-Erschaffung genutzt                            │
│                                                                              │
│  MODUS 3:  50/50 (4×12,5% PoW/PoS gegen 4×12,5% Speicher)                   │
│    • 50% Reward, 50% Speicher-Erschaffung                                   │
│    • Mieter bekommt 50% Ertrag + 50% neue Zellen                            │
│    • Du bekommst Miete + 50% neue Zellen                                    │
│                                                                              │
│  → In ALLEN Modi: Zelle bleibt dein Eigentum.                               │
│  → In ALLEN Modi: Nach Mietvertrag: Zelle zurück zu dir.                    │
│  → In ALLEN Modi: LOCK bleibt permanent (kein Burning).                     │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

F3. Vermietungs-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DU (Vermieter)                          MIETER                             │
│        │                                     │                               │
│        │ 1. LOCK 25% vereint                │                               │
│        │ 2. Modus wählen                    │                               │
│        │ 3. Mietvertrag                     │                               │
│        ▼                                     │                               │
│   ┌─────────────┐     4. Miete       ┌──────▼──────┐                       │
│   │ ZELLE (N)   │◀───────────────────│  MIETER     │                       │
│   │ VERMIETET   │                    │  WALLET     │                       │
│   └─────────────┘                    └──────┬──────┘                       │
│        │                                     │                               │
│        │ 5. Nutzung                          │                               │
│        ▼                                     ▼                               │
│   ┌─────────────┐                    ┌──────────────┐                       │
│   │  ZELLE      │                    │ Ertrag:      │                       │
│   │  aktiv      │                    │  SAI Coin    │                       │
│   │  (PoW/PoS/  │                    │  + neue Zelle│                       │
│   │  Speicher)  │                    └──────────────┘                       │
│   └─────────────┘                                                            │
│        │                                                                     │
│        │ 6. Nach X Blöcken                                                   │
│        ▼                                                                     │
│   ┌─────────────┐                                                            │
│   │ ZELLE zurück│                                                            │
│   │ zu DIR      │                                                            │
│   └─────────────┘                                                            │
│                                                                              │
│  Alles auf SAI 0. Kein TON. Kein GRAM.                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL G — REMIETEN (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

G1. Was ist Remieten

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  REMIETEN  =  Der Mieter vermietet die gemietete Zelle weiter               │
│                                                                              │
│  KETTE:                                                                      │
│    Vermieter (DU)  →  Mieter  →  Sub-Mieter                                 │
│                                                                              │
│  REGELN:                                                                     │
│    • Mieter hat Nutzungsrecht (nicht Eigentum)                              │
│    • Mieter darf weitervermieten (Remieten)                                 │
│    • Sub-Mieter hat Nutzungsrecht (nicht Eigentum)                          │
│    • Sub-Mieter darf NICHT weitervermieten (nur 2 Stufen)                   │
│                                                                              │
│  ODER (je nach Regel):                                                       │
│    • Sub-Mieter DARF weitervermieten (Revermiete, 3+ Stufen)               │
│    • Jede Stufe nimmt eine Marge                                            │
│                                                                              │
│  ENTSCHEIDUNG:                                                               │
│    • 2 Stufen (Vermieter → Mieter → Sub-Mieter)                            │
│    • 3+ Stufen (Revermiete erlaubt)                                        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G2. Remieten-Fluss

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 1:  DU (Vermieter) → MIETER                                          │
│    • Miete: 100 SAI/Block                                                  │
│    • Laufzeit: 30 Blöcke                                                    │
│    • Mieter zahlt 3000 SAI an dich                                          │
│                                                                              │
│  STUFE 2:  MIETER → SUB-MIETER (Remieten)                                   │
│    • Miete: 150 SAI/Block (Marge: 50 SAI/Block)                            │
│    • Laufzeit: 20 Blöcke                                                    │
│    • Sub-Mieter zahlt 3000 SAI an Mieter                                    │
│    • Mieter behält 50 SAI/Block × 20 = 1000 SAI Marge                      │
│    • Mieter zahlt 100 SAI/Block × 20 = 2000 SAI an dich                    │
│                                                                              │
│  ERGEBNIS:                                                                   │
│    • DU: 3000 SAI (von Mieter)                                              │
│    • MIETER: 1000 SAI Marge (von Sub-Mieter)                               │
│    • SUB-MIETER: nutzt Zelle für 20 Blöcke                                  │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Zelle bleibt DEIN Eigentum (nicht Mieter, nicht Sub-Mieter)            │
│    • LOCK bleibt permanent                                                  │
│    • Nach 30 Blöcken: Zelle zurück zu dir                                   │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

G3. Remieten-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DU (Vermieter)        MIETER (Sub-Vermieter)      SUB-MIETER              │
│        │                       │                          │                  │
│        │ 1. Miete 100/Block    │                          │                  │
│        │◀──────────────────────│                          │                  │
│        │                       │                          │                  │
│        │                       │ 2. Miete 150/Block       │                  │
│        │                       │◀─────────────────────────│                  │
│        │                       │                          │                  │
│        │                       │ 3. Marge 50/Block        │                  │
│        │                       │    (behält Mieter)       │                  │
│        │                       │                          │                  │
│        │ 4. Zell-Nutzung       │                          │                  │
│        │◀──────────────────────│◀─────────────────────────│                  │
│        │                       │                          │                  │
│        │                       │ 5. Nach 30 Blöcken:      │                  │
│        │◀──────────────────────│    Zelle zurück          │                  │
│                                                                              │
│  Zell-Eigentum:  DU (durchgehend)                                            │
│  Nutzungsrecht:  Sub-Mieter                                                  │
│  Marge:          Mieter                                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL H — REVERMIETE (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

H1. Was ist Revermiete

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  REVERMIETE  =  Der Sub-Mieter vermietet weiter                             │
│                                                                              │
│  KETTE:                                                                      │
│    DU  →  Mieter  →  Sub-Mieter  →  Sub-Sub-Mieter                          │
│                                                                              │
│  REGELN:                                                                     │
│    • Sub-Mieter hat Nutzungsrecht (nicht Eigentum)                          │
│    • Sub-Mieter darf weitervermieten (Revermiete)                           │
│    • Sub-Sub-Mieter hat Nutzungsrecht (nicht Eigentum)                      │
│    • Sub-Sub-Mieter darf NICHT weitervermieten (Ende der Kette)             │
│                                                                              │
│  ODER (unbegrenzt):                                                          │
│    • Jede Stufe darf weitervermieten                                        │
│    • Kette kann beliebig lang werden                                        │
│    • Jede Stufe nimmt eine Marge                                            │
│                                                                              │
│  EMPFEHLUNG:                                                                 │
│    • Max. 3 Stufen (Vermieter → Mieter → Sub-Mieter → Sub-Sub-Mieter)       │
│    • Danach: Ende der Kette                                                 │
│    • Verhindert Endlos-Ketten und Margen-Explosion                          │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

H2. Revermiete-Fluss

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 1:  DU → MIETER                                                      │
│    • Miete: 100 SAI/Block · 30 Blöcke · 3000 SAI                            │
│                                                                              │
│  STUFE 2:  MIETER → SUB-MIETER (Remieten)                                   │
│    • Miete: 150 SAI/Block · 20 Blöcke · 3000 SAI                            │
│    • Marge Mieter: 50 SAI/Block × 20 = 1000 SAI                             │
│                                                                              │
│  STUFE 3:  SUB-MIETER → SUB-SUB-MIETER (Revermiete)                        │
│    • Miete: 200 SAI/Block · 10 Blöcke · 2000 SAI                            │
│    • Marge Sub-Mieter: 50 SAI/Block × 10 = 500 SAI                          │
│                                                                              │
│  ERGEBNIS:                                                                   │
│    • DU: 3000 SAI                                                           │
│    • MIETER: 1000 SAI Marge                                                 │
│    • SUB-MIETER: 500 SAI Marge                                              │
│    • SUB-SUB-MIETER: nutzt Zelle für 10 Blöcke                              │
│                                                                              │
│  WICHTIG:                                                                    │
│    • Zelle bleibt DEIN Eigentum (durchgehend)                               │
│    • Jede Stufe nimmt Marge                                                 │
│    • Nach 30 Blöcken: Zelle zurück zu dir                                   │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

H3. Revermiete-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DU      MIETER    SUB-MIETER   SUB-SUB-MIETER                             │
│   │         │          │              │                                     │
│   │ 100/Blk │          │              │                                     │
│   │◀────────│          │              │                                     │
│   │         │ 150/Blk  │              │                                     │
│   │         │◀─────────│              │                                     │
│   │         │          │ 200/Blk      │                                     │
│   │         │          │◀─────────────│                                     │
│   │         │          │              │                                     │
│   │ Marge:  │ Marge:   │              │                                     │
│   │ 0       │ 50/Blk   │ 50/Blk       │                                     │
│   │         │          │              │                                     │
│   │ Zell-Nutzung (durchgereicht)      │                                     │
│   │◀────────┴──────────┴──────────────│                                     │
│                                                                              │
│  Eigentum:  DU (durchgehend)                                                │
│  Nutzung:   Sub-Sub-Mieter                                                  │
│  Margen:    Mieter + Sub-Mieter                                             │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL I — HIERARCHIE / KETTE (auf SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

I1. Die vollständige Kette

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 0:  SAI 0 (Root)                                                     │
│    • Zelle wird erschaffen (PoW/PoS)                                        │
│    • ZELL Token wird gemintet                                               │
│    • Zelle gehört dem Miner/Staker                                          │
│                                                                              │
│  STUFE 1:  HALTER (Eigentümer)                                              │
│    • Hält ZELL Token                                                        │
│    • Kann nutzen (Anwendung) oder vermieten (Vermietung)                    │
│    • Zahlt Storage-Fee in u                                                 │
│                                                                              │
│  STUFE 2:  MIETER (1. Mieter)                                               │
│    • Mietet Zelle von Halter                                                │
│    • Zahlt Miete an Halter                                                  │
│    • Kann nutzen (Anwendung) oder weitervermieten (Remieten)                │
│                                                                              │
│  STUFE 3:  SUB-MIETER (2. Mieter)                                           │
│    • Mietet Zelle von Mieter                                                │
│    • Zahlt Miete an Mieter                                                  │
│    • Kann nutzen (Anwendung) oder weitervermieten (Revermiete)              │
│                                                                              │
│  STUFE 4:  SUB-SUB-MIETER (3. Mieter)                                       │
│    • Mietet Zelle von Sub-Mieter                                            │
│    • Zahlt Miete an Sub-Mieter                                              │
│    • Kann nutzen (Anwendung) — Ende der Kette                               │
│                                                                              │
│  → Max. 4 Stufen (0–4)                                                      │
│  → Jede Stufe nimmt Marge                                                   │
│  → Eigentum bleibt bei Stufe 1 (Halter)                                     │
│  → Nutzungsrecht wandert nach unten                                         │
│  → Alles auf SAI 0. Kein TON. Kein GRAM.                                    │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

I2. Hierarchie-Grafik

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  STUFE 0:  SAI 0 (Root)                                                     │
│              │                                                               │
│              │ Zelle erschaffen                                              │
│              ▼                                                               │
│  STUFE 1:  HALTER (Eigentümer)                                              │
│              │                                                               │
│              │ Vermietung                                                   │
│              ▼                                                               │
│  STUFE 2:  MIETER                                                           │
│              │                                                               │
│              │ Remieten                                                     │
│              ▼                                                               │
│  STUFE 3:  SUB-MIETER                                                       │
│              │                                                               │
│              │ Revermiete                                                   │
│              ▼                                                               │
│  STUFE 4:  SUB-SUB-MIETER                                                   │
│              │                                                               │
│              │ Anwendung                                                    │
│              ▼                                                               │
│           NUTZUNG                                                           │
│                                                                              │
│  Marge pro Stufe:                                                           │
│    Stufe 1: 0% (Eigentümer, bekommt Miete)                                  │
│    Stufe 2: X% (Mieter, behält Marge)                                       │
│    Stufe 3: Y% (Sub-Mieter, behält Marge)                                   │
│    Stufe 4: Z% (Sub-Sub-Mieter, nutzt)                                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

I3. Wer bekommt was

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│  BEISPIEL (Zelle, 30 Blöcke, Miete 100 SAI/Block):                          │
│                                                                              │
│  STUFE 1 (DU):                                                               │
│    • Eigentum: JA                                                           │
│    • Miete: 3000 SAI (100×30)                                               │
│    • Storage-Fee: -300 u (10 u/Block × 30)                                  │
│    • Netto: +3000 SAI                                                       │
│                                                                              │
│  STUFE 2 (MIETER):                                                           │
│    • Eigentum: NEIN                                                         │
│    • Miete an DU: -2000 SAI (100×20)                                        │
│    • Miete von SUB-MIETER: +3000 SAI (150×20)                               │
│    • Netto: +1000 SAI Marge                                                 │
│                                                                              │
│  STUFE 3 (SUB-MIETER):                                                       │
│    • Eigentum: NEIN                                                         │
│    • Miete an MIETER: -2000 SAI (150×10)                                    │
│    • Miete von SUB-SUB-MIETER: +2000 SAI (200×10)                           │
│    • Netto: 0 SAI Marge (Ende der Kette)                                    │
│                                                                              │
│  STUFE 4 (SUB-SUB-MIETER):                                                   │
│    • Eigentum: NEIN                                                         │
│    • Miete an SUB-MIETER: -2000 SAI (200×10)                                │
│    • Nutzung: JA (10 Blöcke)                                                │
│    • Netto: -2000 SAI (aber Nutzung bekommen)                               │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
════════════════════════════════════════════════════════════════════════════════
TEIL J — GESAMTBILD (SAI 0)
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║         SAI 0 — ROOT-LOGIK                                                   ║
║         Token · Zellen · Erschaffung · Haltung · Anwendung ·                 ║
║         Vermietung · Remieten · Revermiete                                   ║
║                                                                              ║
║                              SAI 0                                           ║
║                     (PoW/PoS erschafft Zelle)                                ║
║                                │                                             ║
║                                │ 1 Zelle = 1 ZELL Token                       ║
║                                ▼                                             ║
║                       ┌─────────────────┐                                    ║
║                       │  ZELL TOKEN     │                                    ║
║                       │  (SAI-0 Contract│                                    ║
║                       │  kein TEP-74)   │                                    ║
║                       │  Master+Wallets │                                    ║
║                       └────────┬────────┘                                    ║
║                                │                                             ║
║              ┌─────────────────┼─────────────────┐                           ║
║              │                 │                 │                           ║
║              ▼                 ▼                 ▼                           ║
║           HALTUNG          ANWENDUNG        VERMIETUNG                       ║
║         (passiv)          (aktiv, selbst)   (aktiv, Mieter)                  ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            MIETER                           ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            REMIETEN                         ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            SUB-MIETER                       ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            REVERMIETE                       ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            SUB-SUB-MIETER                   ║
║              │                 │                 │                           ║
║              │                 │                 ▼                           ║
║              │                 │            NUTZUNG                          ║
║              │                 │                                             ║
║              └─────────────────┴─────────────────────────────────────────────║
║                                                                              ║
║  ─────────────────────────────────────────────────────────────────          ║
║                                                                              ║
║  REGELN:                                                                     ║
║    • Zelle = kleinste Speichereinheit auf SAI 0 (θ, r, t, Pixel)            ║
║    • ZELL Token = SAI-0-Contract (kein TEP-74, kein TON)                    ║
║    • Erschaffung: PoW/PoS auf SAI 0 mintet Zelle + ZELL Token              ║
║    • Haltung: passiv, Storage-Fee in u = 10^-44                             ║
║    • Anwendung: PoW/PoS/Speicher-Erschaffung auf eigenen Zellen             ║
║    • Vermietung: LOCK 25% vereint, 3 Modi (100% | 100% | 50/50)            ║
║    • Remieten: Mieter vermietet weiter, nimmt Marge                         ║
║    • Revermiete: Sub-Mieter vermietet weiter, nimmt Marge                   ║
║    • Max. 4 Stufen (Halter → Mieter → Sub-Mieter → Sub-Sub-Mieter)         ║
║    • Eigentum bleibt beim Halter (durchgehend)                             ║
║    • Nutzungsrecht wandert nach unten                                      ║
║    • Jede Stufe nimmt Marge                                                ║
║    • Kein Burning · LOCK permanent                                          ║
║    • Kein TON · kein GRAM · kein SAI 10 · kein TEP-74                       ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
KERN IN EINER ZEILE
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║  SAI 0 = Root · alles passiert HIER · kein TON · kein SAI 10        ║
║                                                                      ║
║  ZELL TOKEN = SAI-0-Contract (Master + Wallet pro Holder)           ║
║    1 Zelle = 1 ZELL Token                                            ║
║    Zelle := (θ, r, t, Pixel)                                        ║
║                                                                      ║
║  ERschaffung:  PoW/PoS auf SAI 0 → mintet Zelle + ZELL Token         ║
║  Haltung:      passiv, Storage-Fee in u = 10^-44                     ║
║  Anwendung:    PoW/PoS/Speicher-Erschaffung auf eigenen Zellen       ║
║  Vermietung:   LOCK 25% vereint → 3 Modi                            ║
║  Remieten:     Mieter vermietet weiter (Marge)                      ║
║  Revermiete:   Sub-Mieter vermietet weiter (Marge)                  ║
║                                                                      ║
║  KETTE:                                                              ║
║    Halter → Mieter → Sub-Mieter → Sub-Sub-Mieter → Nutzung          ║
║                                                                      ║
║  REGELN:                                                             ║
║    • Eigentum bleibt beim Halter (durchgehend)                       ║
║    • Nutzungsrecht wandert nach unten                               ║
║    • Jede Stufe nimmt Marge                                          ║
║    • Max. 4 Stufen                                                   ║
║    • Kein Burning · LOCK permanent                                   ║
║    • Zelle wird vermietet, nicht getradet                            ║
║    • Kein TON · kein GRAM · kein TEP-74                              ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```
