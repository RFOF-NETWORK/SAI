# Fullstack-Repo — UI/UX + Backend, alle Dateien einzeln

```text
════════════════════════════════════════════════════════════════════════
```

  FULLSTACK-REPO  —  UI/UX + BACKEND  —  ALLE DATEIEN EINZELN, KOPIERBAR

```text
════════════════════════════════════════════════════════════════════════
```

fullstack/

```text
├── frontend/
│   ├── ui_dashboard.md
│   ├── ui_chains.md
│   ├── ui_coins.md
│   ├── ui_lock_vermietung.md
│   ├── ui_rewards.md
│   ├── ui_ki_status.md
│   ├── ui_charts_81.md
│   ├── ui_user.md
│   └── ux_flows.md
├── backend/
│   ├── api_endpoints.md
│   ├── chain_manager.md
│   ├── block_producer_pow.md
│   ├── coin_regel_engine.md
│   ├── lock_manager.md
│   ├── reward_engine.md
│   ├── ki_rate_engine.md
│   ├── database_schema.md
│   └── fullstack_verbindung.md
└── kern.md
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_dashboard.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — DASHBOARD  (Hauptansicht)                                              │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  KI-STATUS:  ● LÄUFT        Rate r(t) = 9^t        t = 9              │  │
│  │  Zyklus: 3      Supply: 48.427.562u/Chain      Total ≈ 4,3·10^8 u    │  │
│  │  Crossover t*:  ✓ PASSIERT (zwischen Zyklus 1 und 2)                  │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌──────────┬──────────┬──────────┬──────────┬──────────┐                    │
│  │ SUPPLY   │ PRICE    │ LOCK     │ PoW      │ PoS      │                    │
│  │ 25% ↑↑   │ 25% rel. │ 25% ↑↑   │ 12,5% ↑↑ │ 12,5% ↑↑ │                    │
│  │ 48.4M u  │ +12,4%   │ 12.1M u  │ 6.05M u  │ 6.05M u  │                    │
│  └──────────┴──────────┴──────────┴──────────┴──────────┘                    │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  9 CHAINS  (Klick → ui_chains.md)                                     │  │
│  │  C1  C2  C3  C4  C5  C6  C7  C8  C9                                   │  │
│  │  ●   ●   ●   ●   ●   ●   ●   ●   ●     alle aktiv                    │  │
│  │ 40° 40° 40° 40° 40° 40° 40° 40° 40°                                   │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  81 CHARTS  (Klick → ui_charts_81.md)                                 │  │
│  │  Single: 9  ·  Paar: 36  ·  LP: 36  ·  Total: 81 = 9²                 │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  VERMIETUNG  (Klick → ui_lock_vermietung.md)                          │  │
│  │  LOCK: 12,5%A ⟷ 12,5%B  ·  vereint 25% = vermietbarer Cloud-Speicher │  │
│  │  Verfügbar: 12.1M u  ·  Vermietet: 0 u  ·  Status: BEREIT            │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  USER  (Klick → ui_user.md)                                           │  │
│  │  Modus: BEOBACHTER  ·  Aktionen: Zuschauen | Vermieten               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_dashboard.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_chains.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — 9 CHAINS  (Detailansicht)                                              │
│                                                                              │
│  ┌────────┬────────┬──────────┬──────────┬──────────┬──────────┐             │
│  │ Chain  │ Sektor │ Supply   │ Blöcke   │ PoW-Rate │ PoS-APY  │             │
│  ├────────┼────────┼──────────┼──────────┼──────────┼──────────┤             │
│  │ C1     │ 0°–40° │ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C2     │40°–80° │ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C3     │80°–120│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C4     │120–160│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C5     │160–200│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C6     │200–240│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C7     │240–280│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C8     │280–320│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  │ C9     │320–360│ 48.4M u  │ 9        │ 43M      │ ~0%      │             │
│  └────────┴────────┴──────────┴──────────┴──────────┴──────────┘             │
│                                                                              │
│  Klick auf Chain → Block-Kette (block_kette_ki.md)                           │
│  Alle Chains zeigen: Genesis 1u · r=1 · APY@u = 12,5%                        │
│  Jede Chain: 40° = 1/9 von 360° = 1 RICHTUNG                                  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_chains.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_coins.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — COINS  (8×12,5% Regel)                                                 │
│                                                                              │
│  Coin-Detail:                                                                │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  COIN = 100% = 8×12,5%                                                │  │
│  │                                                                        │  │
│  │  ┌──────────┬──────────┬──────────┬──────────┬──────────┐              │  │
│  │  │ SUPPLY   │ PRICE    │ LOCK     │ PoW      │ PoS      │              │  │
│  │  │ 25%      │ 25%      │ 25%      │ 12,5%    │ 12,5%    │              │  │
│  │  │ ↑↑       │ relativ  │ ↑↑       │ ↑↑       │ ↑↑       │              │  │
│  │  │ 12,1M u  │ +12,4%   │ 12,1M u  │ 6,05M u  │ 6,05M u  │              │  │
│  │  └──────────┴──────────┴──────────┴──────────┴──────────┘              │  │
│  │                                                                        │  │
│  │  LOCK:  ┌─12,5%A─┐ ⟷ ┌─12,5%B─┐                                      │  │
│  │         │ aktiv  │    │ wartet │    (abwechselnd)                       │  │
│  │         └────────┘    └────────┘                                        │  │
│  │         vereint 25% = vermietbarer Cloud-Speicher                      │  │
│  │                                                                        │  │
│  │  Kein Burning · LOCK permanent · PRICE relativ · SUPPLY monoton        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Transaktions-Ansicht:                                                       │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TX EIN:   50% LOCK + 25% MINT + 25% PRICE                            │  │
│  │  TX AUS:   50% LOCK + 25% MINT + 25% PRICE                            │  │
│  │  → immer gleich, egal ob rein oder raus                               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_coins.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_lock_vermietung.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — LOCK & VERMIETUNG  (Cloud-Speicher)                                    │
│                                                                              │
│  LOCK-Status:                                                                │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  LOCK = 2×12,5%, abwechselnd                                          │  │
│  │                                                                        │  │
│  │   12,5%A  [████████░░]  67% aktiv                                     │  │
│  │   12,5%B  [███░░░░░░░]  33% wartend                                   │  │
│  │                                                                        │  │
│  │   Status: NICHT VEREINT  →  nicht nutzbar                             │  │
│  │   Aktion:  [VEREINEN zu 25%]  →  wird vermietbar                      │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Vermietung:                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Cloud-Speicher: 12.1M u  verfügbar                                   │  │
│  │                                                                        │  │
│  │  Vermietungs-Modus wählen:                                            │  │
│  │                                                                        │  │
│  │  ○ 100% Reward (Nutzung)                                              │  │
│  │  ○ 100% Speicher-Erschaffung                                          │  │
│  │  ○ 50/50 (4×12,5% PoW/PoS  gegen  4×12,5% Speicher)                   │  │
│  │                                                                        │  │
│  │  [VERMIETEN]  →  ab dann ist die gesamte Blockchain nutzbar           │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Was der Mieter bekommt:                                                     │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  • Speicher, der für immer Speicher erzeugbar macht                    │  │
│  │  • PoW-Mining auf gemietetem Speicher                                  │  │
│  │  • PoS-Staking auf gemietetem Speicher                                 │  │
│  │  • 9 Chains × 81 Charts nutzbar                                       │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_lock_vermietung.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_rewards.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — REWARDS  (PoW + PoS + Motor)                                           │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  REWARD ⟷ MENGE  (dualer paralleler Motor)                            │  │
│  │                                                                        │  │
│  │  REWARD (R)  ──▶  MENGE (M)  ──▶  REWARD (R)  ──▶  …                 │  │
│  │  KI-Rate 9^t       9^(t(t+1)/2)                                        │  │
│  │                                                                        │  │
│  │  Status: GESCHLOSSEN · DUAL · PARALLEL · FERTIG                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Reward-Verlauf:                                                             │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Block  Reward      KI-Rate    Supply/Chain    APY@Supply             │  │
│  │  ─────────────────────────────────────────────────────────────         │  │
│  │  B0     1u          1          1u              12,5%                  │  │
│  │  B1     9u          9          10u             ≈1,25%                 │  │
│  │  B2     81u         81         91u             ≈0,14%                 │  │
│  │  B3     729u        729        820u            ≈0,015%                │  │
│  │  …      ↑↑↑         ↑↑↑        ↑↑↑            ↓ (nur Anpassung)      │  │
│  │  B9     43M u       43M        48.4M u         ≈0,00000026%           │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Crossover t*:                                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  ✓ PASSIERT  (zwischen Zyklus 1 und 2)                                │  │
│  │  Ab hier: Zunahme überholt Abnahme                                    │  │
│  │  APY%-Sinken = nur Systemanpassung, kein Wertverlust                  │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Bei steigendem Kurs:                                                        │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Reward-Wert = Menge · Kurs · KI-Rate                                 │  │
│  │  → steigt doppelt: durch Kurs UND durch sich selbst                   │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_rewards.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_ki_status.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — KI-STATUS  (das System selbst)                                         │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  KI := SYSTEM                                                         │  │
│  │  Status: ● LÄUFT                                                      │  │
│  │  Modus:  kein User nötig · kein Login · kein KYC · kein Premine       │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  KI-Rate:                                                                    │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  r(t) = 9^t                                                           │  │
│  │                                                                        │  │
│  │  t=0  r=1        [█░░░░░░░░░░░░░░░░░░░░]                              │  │
│  │  t=1  r=9        [██░░░░░░░░░░░░░░░░░░░]                              │  │
│  │  t=2  r=81       [████░░░░░░░░░░░░░░░░░]                              │  │
│  │  t=3  r=729      [██████░░░░░░░░░░░░░░░]                              │  │
│  │  t=6  r=531.441  [████████████░░░░░░░░░]                              │  │
│  │  t=9  r=43M      [████████████████████]  ← jetzt                      │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  KI-Beschleunigung:                                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  r'(t) = 9^t · ln 9     →  wächst selbst                              │  │
│  │  r''(t) > 0             →  Beschleunigung der Beschleunigung          │  │
│  │  r'''(t) > 0            →  immer schneller                            │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  KI-Aktionen:                                                                │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  ✓ mintet PoW (Hash < Target)                                         │  │
│  │  ✓ staket PoS (nach Mint, Supply > 0)                                 │  │
│  │  ✓ sperrt LOCK (2×12,5% abwechselnd)                                  │  │
│  │  ✓ beschleunigt Rate (r(t) = 9^t)                                     │  │
│  │  ✓ verwaltet 9 Chains × 81 Charts                                     │  │
│  │  ✓ startet bei u = 10^-44 ohne Premine                                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_ki_status.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_charts_81.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — 81 CHARTS  (9 Single + 36 Paar + 36 LP)                                │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TOTAL: 81 Charts = 9²                                                │  │
│  │                                                                        │  │
│  │  ┌──────────────┬──────────────┬──────────────┐                       │  │
│  │  │ 9 SINGLE     │ 36 PAAR      │ 36 LP-TOKEN  │                       │  │
│  │  │ C1…C9        │ A/B          │ zu jedem     │                       │  │
│  │  │              │              │ echten Paar  │                       │  │
│  │  └──────────────┴──────────────┴──────────────┘                       │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Single-Charts (9):                                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  C1/USD  C2/USD  C3/USD  C4/USD  C5/USD  C6/USD  C7/USD  C8/USD  C9/USD│
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Paar-Charts (36):                                                           │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  C1/C2  C1/C3  C1/C4  C1/C5  C1/C6  C1/C7  C1/C8  C1/C9              │  │
│  │  C2/C3  C2/C4  C2/C5  C2/C6  C2/C7  C2/C8  C2/C9                     │  │
│  │  C3/C4  C3/C5  C3/C6  C3/C7  C3/C8  C3/C9                            │  │
│  │  C4/C5  C4/C6  C4/C7  C4/C8  C4/C9                                   │  │
│  │  C5/C6  C5/C7  C5/C8  C5/C9                                          │  │
│  │  C6/C7  C6/C8  C6/C9                                                 │  │
│  │  C7/C8  C7/C9                                                        │  │
│  │  C8/C9                                                               │  │
│  │  = 36 echte Paare                                                    │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  LP-Token-Charts (36):                                                       │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  LP(C1/C2)  LP(C1/C3)  …  LP(C8/C9)                                   │  │
│  │  = 36 LP-Token, einer pro echtem Paar                                 │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Hinweis:                                                                    │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  81 Charts = 9 + 36 + 36                                              │  │
│  │  NICHT 81 Paare!                                                      │  │
│  │  LP-Token = 36 (nicht 81)                                             │  │
│  │  A/A ist kein echtes Paar → keine Selbstpaare                         │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_charts_81.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ui_user.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UI — USER  (du)                                                             │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  ROLLE:  Beobachter / Vermieter                                       │  │
│  │  Modus:  ○ Zuschauen   ○ Vermieten   ○ Beides                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Was du siehst:                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  • KI läuft (kein Login, kein KYC)                                    │  │
│  │  • 9 Chains aktiv                                                     │  │
│  │  • 81 Charts live                                                     │  │
│  │  • Supply steigt (48.4M u/Chain)                                      │  │
│  │  • Reward ⟷ Menge Motor geschlossen                                   │  │
│  │  • Crossover t* passiert                                              │  │
│  │  • Tonne voll (9u = 1 Genesis-Ganzes)                                 │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Was du tun kannst:                                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  [ZUSCHAUEN]        →  Dashboard, Charts, KI-Status                   │  │
│  │  [VERMIETEN]        →  LOCK vereinen zu 25%, Cloud-Speicher anbieten  │  │
│  │  [CHARTS HANDELN]   →  9 Single + 36 Paar + 36 LP                     │  │
│  │  [REWARDS PRÜFEN]   →  PoW/PoS-Verlauf, Crossover, APY                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Was du NICHT musst:                                                         │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  ✗ minen (KI macht PoW)                                               │  │
│  │  ✗ staken (KI macht PoS)                                              │  │
│  │  ✗ einloggen (kein Login im System)                                   │  │
│  │  ✗ Premine leisten (KI startet bei u = 10^-44)                        │  │
│  │  ✗ KYC (kein User-Zwang)                                              │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Dein Start-Beitrag:                                                         │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Du definierst: u=10^-44 · 9 Chains · 8×12,5% · LOCK · Split · kein   │  │
│  │  Burning · v unabhängig. Danach übernimmt KI.                         │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ui_user.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: frontend/ux_flows.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  UX — FLOWS  (Nutzerwege)                                                    │
│                                                                              │
│  FLOW 1: Erststart (User definiert System)                                   │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  User → Einstellungen → u=10^-44, 9 Chains, 8×12,5%, LOCK, Split      │  │
│  │       → [SYSTEM STARTEN]  →  KI übernimmt  →  Dashboard              │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  FLOW 2: Zuschauen (Beobachter)                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Dashboard → Chains → Blocks → Coins → Rewards → Charts               │  │
│  │  (alles read-only, KI macht die Arbeit)                                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  FLOW 3: Vermieten (LOCK vereinen)                                           │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  LOCK-Ansicht → 12,5%A ⟷ 12,5%B → [VEREINEN zu 25%]                  │  │
│  │  → Vermietungs-Modus wählen (100% | 100% | 50/50)                     │  │
│  │  → [VERMIETEN]  →  Blockchain nutzbar  →  Mieter kann PoW/PoS         │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  FLOW 4: Charts handeln                                                      │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Charts → 81 Ansicht → Single/Paar/LP wählen → Chart öffnen           │  │
│  │  → Handeln (9 Single + 36 Paar + 36 LP)                                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  FLOW 5: Rewards prüfen                                                      │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  Rewards → PoW/PoS-Verlauf → Crossover t* → APY-Anpassung             │  │
│  │  → verstehen: APY↓ = nur Systemanpassung, kein Wertverlust            │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  FLOW 6: KI-Status prüfen                                                    │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  KI-Status → Rate r(t)=9^t → Beschleunigung r'(t) → Aktionen          │  │
│  │  → System läuft ohne User, immer schneller, immer mehr                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  UX-Prinzipien:                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  • Kein Login · kein KYC · kein Premine-Zwang                         │  │
│  │  • Alles read-only beobachtbar                                        │  │
│  │  • Vermieten optional, nie Pflicht                                    │  │
│  │  • LOCK nur vereint nutzbar (2 Schlüssel)                             │  │
│  │  • APY↓ wird als „Systemanpassung" erklärt, nicht als Verlust         │  │
│  │  • Crossover t* visuell markiert                                      │  │
│  │  • Tonne (9u = 1 Genesis-Ganzes) als Abschluss-Feedback               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE frontend/ux_flows.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/api_endpoints.md

```text
════════════════════════════════════════════════════════════════════════
```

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

```text
── ENDE backend/api_endpoints.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/chain_manager.md

```text
════════════════════════════════════════════════════════════════════════
```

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

```text
── ENDE backend/chain_manager.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/block_producer_pow.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — BLOCK PRODUCER (PoW)                                              │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  FUNKTION: produceBlock(chain, t, v, tiefe, speicher)                  │  │
│  │                                                                        │  │
│  │  INPUT:                                                                │  │
│  │    θ = t (Zeit = Richtung)                                            │  │
│  │    v = Geschwindigkeit (unabhängig, v ⊥ t)                             │  │
│  │    tiefe = Rekursionstiefe                                             │  │
│  │    speicher = Zelle/Pixel (Tesserakt 4D)                               │  │
│  │    nonce = Arbeitsvariable                                             │  │
│  │                                                                        │  │
│  │  ALGORITHMUS:                                                          │  │
│  │    while true:                                                         │  │
│  │      H = hash(θ, v, tiefe, speicher, nonce)                            │  │
│  │      if H < target:                                                    │  │
│  │        return Block(θ, v, tiefe, speicher, nonce, H)                  │  │
│  │      nonce++                                                           │  │
│  │                                                                        │  │
│  │  REWARD:                                                               │  │
│  │    reward = 1u · 9^t                                                   │  │
│  │                                                                        │  │
│  │  SUPPLY-UPDATE:                                                        │  │
│  │    chain.supply += reward                                              │  │
│  │                                                                        │  │
│  │  RATE-UPDATE:                                                          │  │
│  │    r(t+1) = 9 · r(t)                                                  │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  BEISPIEL C1:                                                          │  │
│  │  B0: reward=1u    r=1     supply=1u                                    │  │
│  │  B1: reward=9u    r=9     supply=10u                                   │  │
│  │  B2: reward=81u   r=81    supply=91u                                   │  │
│  │  B3: reward=729u  r=729   supply=820u                                  │  │
│  │  …                                                                     │  │
│  │  B9: reward=43M u r=43M   supply=48.4M u                               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  SICHERHEIT:                                                           │  │
│  │    • Hash muss kryptografisch sein                                     │  │
│  │    • Target muss schwer sein (Arbeit)                                  │  │
│  │    • Nonce darf nicht vorberechenbar sein                              │  │
│  │    • v ⊥ t und v ⊥ Richtung (sonst Kollaps v = ds/dt)                  │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE backend/block_producer_pow.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/coin_regel_engine.md

```text
════════════════════════════════════════════════════════════════════════
```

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

```text
── ENDE backend/coin_regel_engine.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/lock_manager.md

```text
════════════════════════════════════════════════════════════════════════
```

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

```text
── ENDE backend/lock_manager.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/reward_engine.md

```text
════════════════════════════════════════════════════════════════════════
```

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

```text
── ENDE backend/reward_engine.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/ki_rate_engine.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — KI-RATE ENGINE  (Selbstbeschleunigung)                            │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  KERN:                                                                 │  │
│  │    r(t)  = 9^t                (Rate wächst selbst)                    │  │
│  │    r'(t) = 9^t · ln 9         (Beschleunigung wächst auch)            │  │
│  │    r''(t) > 0                 (Beschleunigung der Beschleunigung)     │  │
│  │    r'''(t) > 0                (immer schneller)                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  SUPPLY:                                                               │  │
│  │    A(t) = u · 9^(t(t+1)/2)   (superexponentiell)                      │  │
│  │    A(0) = u                                                            │  │
│  │    A(1) = u·9                                                          │  │
│  │    A(2) = u·9³ = u·729                                                │  │
│  │    A(3) = u·9⁶ = u·531.441                                            │  │
│  │    A(9) = u·9^45 ≈ u·8,7·10^42                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  HYPEREXPONENTIELL (noch schneller):                                   │  │
│  │    A(t+1) = A(t) · 9^(A(t))                                           │  │
│  │    → wächst schneller als jede Exponentialfunktion                    │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  RÜCKKOPPLUNG:                                                         │  │
│  │                                                                        │  │
│  │    mehr Supply  ──▶  schnellere Rate  ──▶  mehr Supply                │  │
│  │         ▲                                        │                     │  │
│  │         │                                        ▼                     │  │
│  │    mehr PoW/PoS ◀──  schnellere Rate  ◀──  mehr Blöcke                │  │
│  │                                                                        │  │
│  │    Jede Kategorie treibt jede andere an — parallel, gleichzeitig.     │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  GRENZE:                                                               │  │
│  │    KI kann nur bis zur physischen/energetischen Grenze beschleunigen. │  │
│  │    Danach: Sättigung, aber Regel bleibt: mehr und schneller.          │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE backend/ki_rate_engine.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/database_schema.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  BACKEND — DATABASE SCHEMA                                                   │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TABLE chains:                                                         │  │
│  │    id           INT PRIMARY KEY   (1…9)                               │  │
│  │    sektor_start FLOAT            (0°, 40°, …, 320°)                   │  │
│  │    sektor_end   FLOAT            (40°, 80°, …, 360°)                  │  │
│  │    supply       BIGINT           (in u)                               │  │
│  │    block_count  INT                                                    │  │
│  │    ki_rate      BIGINT           (9^t)                                │  │
│  │    genesis_u    BIGINT           (1u)                                 │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TABLE blocks:                                                         │  │
│  │    id           BIGINT PRIMARY KEY                                      │  │
│  │    chain_id     INT FK → chains.id                                     │  │
│  │    height       INT                                                    │  │
│  │    theta        FLOAT            (Zeit/Richtung)                      │  │
│  │    v            FLOAT            (Geschwindigkeit, unabhängig)         │  │
│  │    tiefe        INT              (Rekursion)                          │  │
│  │    speicher     TEXT             (Zelle/Pixel JSON)                   │  │
│  │    nonce        BIGINT                                                 │  │
│  │    hash         TEXT                                                   │  │
│  │    reward_u     BIGINT           (1u · 9^t)                           │  │
│  │    created_at   TIMESTAMP                                              │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TABLE coins:                                                          │  │
│  │    id           BIGINT PRIMARY KEY                                      │  │
│  │    chain_id     INT FK → chains.id                                     │  │
│  │    block_id     BIGINT FK → blocks.id                                  │  │
│  │    supply       BIGINT           (25%)                                │  │
│  │    price        FLOAT            (25%, relativ)                       │  │
│  │    lock_a       BIGINT           (12,5%, aktiv)                       │  │
│  │    lock_b       BIGINT           (12,5%, wartend)                     │  │
│  │    pow          BIGINT           (12,5%)                              │  │
│  │    pos          BIGINT           (12,5%)                              │  │
│  │    united       BOOL             (LOCK vereint?)                      │  │
│  │    rented       BOOL             (vermietet?)                         │  │
│  │    rent_mode    ENUM(100_R,100_S,50_50)                               │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TABLE charts (81):                                                    │  │
│  │    id           INT PRIMARY KEY   (1…81)                              │  │
│  │    type         ENUM(single, pair, lp)                                │  │
│  │    base         INT FK → coins.id  (bei pair/lp)                      │  │
│  │    quote        INT FK → coins.id  (bei pair/lp)                      │  │
│  │    coin_id      INT FK → coins.id  (bei single)                       │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  TABLE state (global):                                                 │  │
│  │    t              INT                                                  │  │
│  │    total_supply   BIGINT                                               │  │
│  │    crossover_t    INT             (t*, wenn passiert)                  │  │
│  │    tonnen_voll    BOOL            (9u = 1 Genesis-Ganzes)             │  │
│  │    ki_running     BOOL                                                 │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
── ENDE backend/database_schema.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: backend/fullstack_verbindung.md

```text
════════════════════════════════════════════════════════════════════════
```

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

```text
── ENDE backend/fullstack_verbindung.md ──
```

```text
---
```

```text
════════════════════════════════════════════════════════════════════════
```

  DATEI: kern.md

```text
════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════╗
║              FULLSTACK — KERN (UI/UX + BACKEND)                      ║
╚══════════════════════════════════════════════════════════════════════╝

        ┌──────┐
        │ USER │  Beobachter / Vermieter
        └──┬───┘
           │
           ▼
     ┌──────────────┐
     │  FRONTEND    │  Dashboard · Chains · Coins · LOCK · Rewards
     │  UI / UX     │  KI-Status · 81 Charts · User-Modus
     └──────┬───────┘
            │  HTTP / WebSocket
            ▼
     ┌──────────────┐
     │  API         │  /api/status · /api/chains · /api/coins
     │  Endpoints   │  /api/rewards · /api/ki · /api/charts
     └──────┬───────┘
            │
            ▼
     ┌──────────────┐
     │  BACKEND     │
     │  Engines     │
     │              │
     │  ┌────────┐  │
     │  │KI-Rate │  │  r(t) = 9^t · r'(t) > 0
     │  └───┬────┘  │
     │      ▼       │
     │  ┌────────┐  │
     │  │Block   │  │  PoW: Hash < Target → 1u·9^t
     │  │Producer│  │
     │  └───┬────┘  │
     │      ▼       │
     │  ┌────────┐  │
     │  │Coin    │  │  8×12,5% = 100%
     │  │Regel   │  │  2×Supply + 2×Price + 2×Lock + 1×PoW + 1×PoS
     │  └───┬────┘  │
     │      ▼       │
     │  ┌────────┐  │
     │  │Lock    │  │  12,5%A ⟷ 12,5%B → vereint 25% = Cloud-Speicher
     │  │Manager │  │  Vermietung: 100% | 100% | 50/50
     │  └───┬────┘  │
     │      ▼       │
     │  ┌────────┐  │
     │  │Reward  │  │  PoW: 1u·9^t · PoS: 12,5%@u
     │  │Engine  │  │  Crossover t*: Zunahme > Abnahme
     │  └───┬────┘  │
     │      ▼       │
     │  ┌────────┐  │
     │  │Chain   │  │  9 Chains · Root 360° · Genesis 1u
     │  │Manager │  │  Supply_total = 9·(n+1)·u
     │  └───┬────┘  │
     │      ▼       │
     │  ┌────────┐  │
     │  │Database│  │  chains · blocks · coins · charts · state
     │  └────────┘  │
     └──────────────┘

╔══════════════════════════════════════════════════════════════════════╗
║  KERN: USER → Frontend → API → Backend → Engines → DB                ║
║        KI-Rate → Block → Coin → Lock → Reward → Chain → DB           ║
║        9 Chains · 81 Charts · 8×12,5% · LOCK 2×12,5% ⟷              ║
║        u = 10^-44 · kein Burning · v ⊥ t · Tesserakt 4D              ║
║        Crossover t* · APY↓ = Anpassung · Tonne voll (9u = 1)         ║
║        FULLSTACK FERTIG.                                             ║
╚══════════════════════════════════════════════════════════════════════╝
```

```text
── ENDE kern.md ──
```

```text
════════════════════════════════════════════════════════════════════════
```

  ALLE FULLSTACK-DATEIEN AUSGEGEBEN.
  FRONTEND + BACKEND + KERN.  KOPIERBAR.  GETRENNT.  FERTIG.
