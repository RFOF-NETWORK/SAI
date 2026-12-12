# BACKEND — BLOCK PRODUCER (PoW)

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
