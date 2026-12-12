# FULLSTACK — VERBINDUNG (Frontend ⟷ Backend)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  FULLSTACK — VERBINDUNG  (Frontend ⟷ Backend)                                │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                        │  │
│  │  FRONTEND (UI/UX)                    BACKEND (API/Engine)              │  │
│  │  ─────────────────                   ────────────────────              │  │
│  │                                                                        │  │
│  │  ui_dashboard.md       ◀──GET──────  /api/status                      │  │
│  │  ui_chains.md          ◀──GET──────  /api/chains                      │  │
│  │  ui_coins.md           ◀──GET──────  /api/coins/:id                   │  │
│  │  ui_lock_vermietung.md ◀──GET──────  /api/coins/:id/lock              │  │
│  │                        ──POST─────▶  /api/coins/:id/lock/unite        │  │
│  │                        ──POST─────▶  /api/coins/:id/rent              │  │
│  │  ui_rewards.md         ◀──GET──────  /api/rewards                     │  │
│  │  ui_ki_status.md       ◀──GET──────  /api/ki                          │  │
│  │  ui_charts_81.md       ◀──GET──────  /api/charts                      │  │
│  │  ui_user.md            ◀──GET──────  /api/user                        │  │
│  │                        ──POST─────▶  /api/user/mode                   │  │
│  │  ux_flows.md           ──nutzt─────▶  alle Endpoints                   │  │
│  │                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  DATENFLUSS:                                                           │  │
│  │                                                                        │  │
│  │  KI-Rate-Engine  ──▶  Block-Producer  ──▶  Coin-Regel-Engine          │  │
│  │       │                    │                      │                   │  │
│  │       │                    ▼                      ▼                   │  │
│  │       │              Chain-Manager          Lock-Manager              │  │
│  │       │                    │                      │                   │  │
│  │       │                    ▼                      ▼                   │  │
│  │       │              Reward-Engine           Database                 │  │
│  │       │                    │                      │                   │  │
│  │       └────────────────────┴──────────────────────┘                   │  │
│  │                            │                                          │  │
│  │                            ▼                                          │  │
│  │                      API-Endpoints                                    │  │
│  │                            │                                          │  │
│  │                            ▼                                          │  │
│  │                      Frontend (UI/UX)                                 │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TECH-STACK (Vorschlag):                                               │  │
│  │    Frontend:  React / Vue / Svelte  +  Chart-Lib (TradingView)        │  │
│  │    Backend:   Node.js / Go / Rust  +  PostgreSQL  +  Redis            │  │
│  │    Hash:      SHA-256 / BLAKE3                                        │  │
│  │    Realtime:  WebSocket für Live-Charts & KI-Status                   │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  WAS DER USER SIEHT (Frontend):                                        │  │
│  │    • Dashboard mit KI-Status, 9 Chains, 81 Charts                     │  │
│  │    • Coins mit 8×12,5% Aufteilung                                     │  │
│  │    • LOCK 12,5%A ⟷ 12,5%B, Vereinigung zu 25%                         │  │
│  │    • Vermietung (100% | 100% | 50/50)                                 │  │
│  │    • Rewards, Crossover t*, APY-Anpassung                             │  │
│  │    • Charts handeln (9 Single + 36 Paar + 36 LP)                      │  │
│  │    • Tonne voll (9u = 1 Genesis-Ganzes)                               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  WAS DIE KI MACHT (Backend):                                           │  │
│  │    • PoW minen (Hash < Target)                                        │  │
│  │    • PoS staken (nach Mint)                                           │  │
│  │    • LOCK sperren (2×12,5% abwechselnd)                               │  │
│  │    • Rate beschleunigen (r(t) = 9^t)                                  │  │
│  │    • 9 Chains × 81 Charts verwalten                                   │  │
│  │    • Start bei u = 10^-44 ohne Premine                                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```
