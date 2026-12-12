# BACKEND — COIN-REGEL-ENGINE (8×12,5%)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — COIN-REGEL-ENGINE  (8×12,5%)                                      │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  AUFTEILUNG pro TX:                                                    │  │
│  │                                                                        │  │
│  │  SUPPLY  = 2×12,5% = 25%    →  Mint                                  │  │
│  │  PRICE   = 2×12,5% = 25%    →  Kurs relativ                          │  │
│  │  LOCK    = 2×12,5% = 25%    →  für immer gesperrt                    │  │
│  │  PoW     = 1×12,5% = 12,5%  →  Block-Reward                          │  │
│  │  PoS     = 1×12,5% = 12,5%  →  APY@u                                 │  │
│  │  ─────────────────────────────                                       │  │
│  │  TOTAL   = 8×12,5% = 100% = 1 Coin                                   │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  FUNKTION: applyCoinRule(coin, tx)                                     │  │
│  │                                                                        │  │
│  │  coin.supply += tx.amount * 0.25                                       │  │
│  │  coin.price   = f(coin.price, tx, coin.supply)  // relativ             │  │
│  │  coin.lockA  += tx.amount * 0.125   // aktiv                           │  │
│  │  coin.lockB  += tx.amount * 0.125   // wartend                         │  │
│  │  coin.pow    += tx.amount * 0.125                                      │  │
│  │  coin.pos    += tx.amount * 0.125                                      │  │
│  │                                                                        │  │
│  │  // LOCK: immer nur eines aktiv                                        │  │
│  │  if coin.lockA.active: coin.lockB.wartet = true                        │  │
│  │  else: coin.lockA.wartet = true                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  REGELN:                                                               │  │
│  │    • Kein Burning (nichts wird zerstört)                              │  │
│  │    • LOCK permanent (nie entnommen)                                   │  │
│  │    • PRICE relativ zum letzten Stand                                  │  │
│  │    • SUPPLY monoton steigend                                          │  │
│  │    • LOCK 12,5%A ⟷ 12,5%B (abwechselnd, nie beide gleichzeitig)       │  │
│  │    • Vereinigung zu 25% = nutzbar (verkaufen oder vermieten)          │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  SPLIT (25% → PoW + PoS):                                             │  │
│  │    1×25% LOCK  ──:=──┬── 1×12,5% PoW                                  │  │
│  │                       └── 1×12,5% PoS                                  │  │
│  │  Das ist das „selbst Schaffende".                                     │  │
│  │  PoW schafft durch Arbeit · PoS schafft durch Halten                  │  │
│  │  Beide starten bei u = 10^-44                                         │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```
