# BACKEND — DATABASE SCHEMA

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
