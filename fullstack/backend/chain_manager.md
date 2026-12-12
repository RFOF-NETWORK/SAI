# BACKEND — CHAIN MANAGER

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — CHAIN MANAGER                                                     │
│                                                                              │
│  Verantwortung: 9 Chains verwalten, Root ↔ Child, Sektor-Zuordnung          │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  INIT:                                                                 │  │
│  │    root = Chain(360°)                                                  │  │
│  │    for k in 1..9:                                                      │  │
│  │      chains[k] = Chain(sektor = [(k-1)·40°, k·40°))                   │  │
│  │      chains[k].genesis = Block(0, reward=1u, rate=1)                  │  │
│  │      chains[k].supply = 1u                                             │  │
│  │                                                                        │  │
│  │  ROUTING:                                                              │  │
│  │    Chain(θ) = floor(θ / 40°) + 1                                      │  │
│  │                                                                        │  │
│  │  SUPPLY:                                                               │  │
│  │    Supply(C_k, n) = (n+1) · u                                         │  │
│  │    Supply_total(n) = 9 · (n+1) · u                                    │  │
│  │                                                                        │  │
│  │  RATE:                                                                 │  │
│  │    r(t) = 9^t                                                          │  │
│  │    r'(t) = 9^t · ln 9                                                 │  │
│  │                                                                        │  │
│  │  REGELN:                                                               │  │
│  │    • 9 · 40° ≡ 360° ≡ 1 RICHTUNG                                     │  │
│  │    • Chains(d) = 9^d (Rekursion)                                      │  │
│  │    • Genesis je Chain = 1u                                            │  │
│  │    • 9u ≡ 1 Genesis-Ganzes ≡ 1 Tonne                                  │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  STATE:                                                                │  │
│  │  {                                                                     │  │
│  │    root: Chain,                                                        │  │
│  │    chains: [Chain × 9],                                               │  │
│  │    t: int,                                                             │  │
│  │    totalSupply: BigInt,                                                │  │
│  │    crossoverPassed: bool                                               │  │
│  │  }                                                                     │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```
