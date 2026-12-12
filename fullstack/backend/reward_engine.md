# BACKEND — REWARD ENGINE (PoW + PoS + Crossover)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — REWARD ENGINE  (PoW + PoS + Crossover)                            │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  PoW-REWARD:                                                           │  │
│  │    reward_pow(t) = 1u · 9^t                                           │  │
│  │    Block 0: 1u · Block 1: 9u · Block 2: 81u · Block 3: 729u · …       │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  PoS-REWARD:                                                           │  │
│  │    APY@u = 12,5%                                                       │  │
│  │    APY@m·u = 12,5% · (u / m·u)  →  APY ∝ 1/Menge                     │  │
│  │    reward_pos(m) = m · APY@m·u = 12,5% · u  (konstant in u)          │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  CROSSOVER t*:                                                         │  │
│  │    Zunahme(t) = Menge(t) · Kurs(t) · KI-Rate(t)                       │  │
│  │    Abnahme(t) = APY%(t) = 12,5% · (u / Menge(t))                      │  │
│  │                                                                        │  │
│  │    t* = min{ t : Zunahme(t) > Abnahme(t) }                            │  │
│  │                                                                        │  │
│  │    Vor t*:  Abnahme fühlt sich schneller an                           │  │
│  │    Ab t*:   Zunahme überholt                                          │  │
│  │    Nach t*: Abnahme = nur Rauschen / Systemanpassung                  │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  STATUS (nach 3 Zyklen):                                               │  │
│  │    Zyklus 1:  1u → 92u/Chain       (Total 828u)                       │  │
│  │    t*:        passiert (zwischen Zyklus 1 und 2)                      │  │
│  │    Zyklus 2:  92u → 66.431u/Chain  (Total ≈ 598.000u)                 │  │
│  │    Zyklus 3:  66431u → 48.4M u/Chain (Total ≈ 4,3·10^8 u)             │  │
│  │    APY@u=12,5% → APY@48M u ≈ 0,00000026% (praktisch 0)                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  WICHTIG:                                                              │  │
│  │    APY%-Sinken ist KEIN Wertverlust.                                  │  │
│  │    Es ist nur die Anpassung des Systems an die größere Menge.         │  │
│  │    Bei steigendem Kurs: Wert steigt doppelt                           │  │
│  │    (durch Kurs UND durch KI-Rate / Selbstbeschleunigung).             │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```
