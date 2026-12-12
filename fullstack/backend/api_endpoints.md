# BACKEND — API ENDPOINTS

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — API ENDPOINTS                                                     │
│                                                                              │
│  GET  /api/status              →  KI-Status, t, Rate, Supply-Total           │
│  GET  /api/chains              →  9 Chains (Sektor, Supply, Blöcke, Rate)   │
│  GET  /api/chains/:id          →  eine Chain im Detail                       │
│  GET  /api/chains/:id/blocks   →  Block-Kette einer Chain                    │
│  GET  /api/chains/:id/coins    →  Coins einer Chain                          │
│                                                                              │
│  GET  /api/coins/:id           →  Coin-Detail (8×12,5% Aufteilung)           │
│  GET  /api/coins/:id/lock      →  LOCK-Status (12,5%A ⟷ 12,5%B)              │
│  POST /api/coins/:id/lock/unite→  LOCK zu 25% vereinen                       │
│  POST /api/coins/:id/rent      →  Vermietung starten (Modus: 100|100|50/50)  │
│                                                                              │
│  GET  /api/rewards             →  PoW/PoS-Verlauf, APY, Crossover-Status     │
│  GET  /api/rewards/pow         →  PoW-Rewards (1u·9^t)                       │
│  GET  /api/rewards/pos         →  PoS-Rewards (APY@u=12,5%)                  │
│  GET  /api/crossover           →  t*-Status (passiert / nicht)               │
│                                                                              │
│  GET  /api/ki                  →  KI-Status, Rate r(t), Beschleunigung       │
│  GET  /api/ki/rate             →  r(t) = 9^t                                 │
│  GET  /api/ki/acceleration     →  r'(t) = 9^t · ln 9                         │
│                                                                              │
│  GET  /api/charts              →  81 Charts (9 Single + 36 Paar + 36 LP)     │
│  GET  /api/charts/single       →  9 Single-Charts                            │
│  GET  /api/charts/pairs        →  36 Paar-Charts                             │
│  GET  /api/charts/lp           →  36 LP-Token-Charts                         │
│                                                                              │
│  GET  /api/genesis             →  9 Genesis-Blöcke (1u pro Chain)            │
│  GET  /api/tonne               →  Tonne-Status (9u = 1 Genesis-Ganzes)       │
│                                                                              │
│  GET  /api/user                →  User-Modus (Beobachter/Vermieter)          │
│  POST /api/user/mode           →  Modus wechseln                             │
└──────────────────────────────────────────────────────────────────────────────┘
```
