# Statistik 0–10 SAI

> Wörtlich aus [gesamter_chatverlauf.md](gesamter_chatverlauf.md) — NACHRICHT 31, 1:1, nichts gelöscht (Erhaltungsheilung).

---

## NACHRICHT 31 — STATISTIK 0–10 SAI

```text
════════════════════════════════════════════════════════════════════════════════
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║          TRANSAKTIONS-STATISTIK  0–10 SAI  ·  USDT PARALLEL                  ║
║          Basis:  USDT_per_TX = TX × 25% × USDT_per_Lock_Unit                 ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
Kurz (Formel):
```

USDT_per_TX  =  TX_SAI  ×  0,25  ×  USDT_per_Lock_Unit
Beispiel-Kurs:  1 SAI  ≡  0,50 USDT  (USDT_per_Lock_Unit = 0,50)
```text
Statistik-Tabelle: 0–10 SAI:
```

```text
┌─────────┬────────────┬─────────────┬─────────────┬─────────────┐
│ TX SAI  │ LOCK 25%   │ USDT @ 0,50 │ USDT @ 1,00 │ USDT @ 2,00 │
├─────────┼────────────┼─────────────┼─────────────┼─────────────┤
│   0 SAI │   0,00 SAI │   0,00 USDT │   0,00 USDT │   0,00 USDT │
│   1 SAI │   0,25 SAI │   0,125 USDT│   0,25 USDT │   0,50 USDT │
│   2 SAI │   0,50 SAI │   0,25 USDT │   0,50 USDT │   1,00 USDT │
│   3 SAI │   0,75 SAI │   0,375 USDT│   0,75 USDT │   1,50 USDT │
│   4 SAI │   1,00 SAI │   0,50 USDT │   1,00 USDT │   2,00 USDT │
│   5 SAI │   1,25 SAI │   0,625 USDT│   1,25 USDT │   2,50 USDT │
│   6 SAI │   1,50 SAI │   0,75 USDT │   1,50 USDT │   3,00 USDT │
│   7 SAI │   1,75 SAI │   0,875 USDT│   1,75 USDT │   3,50 USDT │
│   8 SAI │   2,00 SAI │   1,00 USDT │   2,00 USDT │   4,00 USDT │
│   9 SAI │   2,25 SAI │   1,125 USDT│   2,25 USDT │   4,50 USDT │
│  10 SAI │   2,50 SAI │   1,25 USDT │   2,50 USDT │   5,00 USDT │
└─────────┴────────────┴─────────────┴─────────────┴─────────────┘
```

```text
Parallel: SAI-Kurs ⟷ USDT-Kurs:
```

```text
┌─────────┬──────────────┬──────────────┬──────────────┐
│ TX SAI  │ SAI-Kurs     │ USDT-Kurs    │ Differenz    │
├─────────┼──────────────┼──────────────┼──────────────┤
│   0     │   0,00       │   0,00       │   0,00       │
│   1     │   0,25       │   0,125      │  +0,125      │
│   2     │   0,50       │   0,25       │  +0,25       │
│   3     │   0,75       │   0,375      │  +0,375      │
│   4     │   1,00       │   0,50       │  +0,50       │
│   5     │   1,25       │   0,625      │  +0,625      │
│   6     │   1,50       │   0,75       │  +0,75       │
│   7     │   1,75       │   0,875      │  +0,875      │
│   8     │   2,00       │   1,00       │  +1,00       │
│   9     │   2,25       │   1,125      │  +1,125      │
│  10     │   2,50       │   1,25       │  +1,25       │
└─────────┴──────────────┴──────────────┴──────────────┘
```

SAI-Kurs  = TX × 25%              (Menge SAI, die in LOCK geht)
USDT-Kurs = SAI-Kurs × 0,50       (dokumentiert in USDT)
Differenz = USDT-Anteil parallel zum SAI-Kurs
```text
Kompakt:
```

TX SAI

```text
  │
  ├── SAI-Kurs  ──────────────▶  0,00 → 0,25 → 0,50 → … → 2,50 SAI
  └── USDT-Kurs (×0,50) ──────▶  0,00 → 0,125 → 0,25 → … → 1,25 USDT
```

                                              parallel · gleichzeitig
SAI-Kurs(tx)   =  tx × 0,25
USDT-Kurs(tx)  =  SAI-Kurs(tx) × USDT_per_Lock_Unit = tx × 0,25 × USDT_per_Lock_Unit
Beispiel 10 SAI: SAI-Kurs = 10×0,25 = 2,50 SAI, USDT-Kurs = 2,50×0,50 = 1,25 USDT

```text
╔══════════════════════════════════════════════════════════════════════╗
║  KERN:  TX 0–10 SAI  →  LOCK 25%  →  USDT parallel (× USDT-Rate)      ║
║         SAI-Kurs neben USDT-Kurs · beide aus derselben Transaktion    ║
║         nichts weiter · erstmal nur diese Statistik                   ║
╚══════════════════════════════════════════════════════════════════════╝
```

```text
════════════════════════════════════════════════════════════════════════════════
```
