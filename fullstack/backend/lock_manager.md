# BACKEND — LOCK MANAGER (Cloud-Speicher)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — LOCK MANAGER  (Cloud-Speicher)                                    │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  STATE pro Coin:                                                       │  │
│  │  {                                                                     │  │
│  │    lockA: { amount, active },   // 12,5%                              │  │
│  │    lockB: { amount, active },   // 12,5%                              │  │
│  │    united: bool,                // beide zu 25% vereint?              │  │
│  │    rented: { amount, mode }     // Vermietung                         │  │
│  │  }                                                                     │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  FUNKTION: uniteLock(coin)                                             │  │
│  │    if lockA.active xor lockB.active:                                   │  │
│  │      lockA.amount += lockB.amount                                      │  │
│  │      lockB.amount = 0                                                  │  │
│  │      united = true                                                     │  │
│  │      return 25% LOCK (nutzbar)                                         │  │
│  │    else:                                                               │  │
│  │      return error("Beide müssen abwechselnd aktiv sein")               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  FUNKTION: rent(coin, mode)                                            │  │
│  │    if not united: return error("LOCK nicht vereint")                   │  │
│  │                                                                        │  │
│  │    mode ∈ { 100_REWARD, 100_STORAGE, 50_50 }                          │  │
│  │                                                                        │  │
│  │    if mode == 100_REWARD:                                              │  │
│  │      reward = lock * APY  (alles in Reward)                           │  │
│  │    if mode == 100_STORAGE:                                             │  │
│  │      storage = lock  (alles in Speicher-Erschaffung)                  │  │
│  │    if mode == 50_50:                                                   │  │
│  │      reward  = lock * 0.5  (= 4×12,5%)                                │  │
│  │      storage = lock * 0.5  (= 4×12,5%)                                │  │
│  │                                                                        │  │
│  │    rented = { amount: lock, mode }                                     │  │
│  │    blockchain.nutzbar = true                                           │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  WAS DER MIETER BEKOMMT:                                               │  │
│  │    • Speicher, der für immer Speicher erzeugbar macht                 │  │
│  │    • PoW-Mining auf gemietetem Speicher                               │  │
│  │    • PoS-Staking auf gemietetem Speicher                              │  │
│  │    • 9 Chains × 81 Charts nutzbar                                     │  │
│  │    • v ⊥ t und v ⊥ Richtung (volle Dimensionalität)                   │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  REGELN:                                                               │  │
│  │    • LOCK nie entnommen (kein Burning, kein Unlock)                   │  │
│  │    • Vermietung nur nach Vereinigung zu 25%                           │  │
│  │    • Vermietung macht gesamte Blockchain nutzbar                      │  │
│  │    • Mieter kann PoW/PoS auf gemietetem Speicher betreiben            │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```
