# Cell Cloud — Speicher-Schaffung durch Liquiditätssperre

> **Kern in einer Zeile:**
> Das System (die KI) sperrt Liquidität (LOCK 12,5 % A ⟷ 12,5 % B) und erschafft damit Cell-Cloud-Speicher. Der Admin vermietet Zellen an User. Jede Miete wandelt 12,5 % der gemieteten Zellen in **ewiges Eigentum** des Users. Der User muss **immer weniger mieten** (Eigenbestand wächst, kein Burning, fällt nie), kann aber **immer mieten** (der Pool wächst durch jede Sperrung weiter).

---

## Die Original-Aussage des USERs (wörtlich, Erhaltungsheilung)

```text
Cell Cloud Speicher Schaffung durch Liquidität sperrung von system(KI)
für Admin zu Usern die dann diesen mieten können um wiederum welchen
zu erschaffen den sie dann für immer behalten können und somit immer
weniger mieten müssen aber immer mieten können.
```

Nichts gelöscht, nichts umgestellt — die Aussage ist die Spec.

---

## Herkunft — KEIN neues Konzept (es war schon alles da, Deep-Secure-Abgleich bestätigt)

Die Cell Cloud ist die bereits existierende **LOCK-Vermietung** aus deinen eigenen Quellen, nur neu benannt. Die Original-Stellen im Repo:

**1. NACHRICHT 10 — Coin-Regel 4×25 % (vor dem Split)** · [gesamter_chatverlauf.md](gesamter_chatverlauf.md) · [gesendet/gesendet_06_gesamter_chatverlauf.txt](gesendet/gesendet_06_gesamter_chatverlauf.txt) · [gesendet/alles_gesendet.md](gesendet/alles_gesendet.md):

```text
2×25%  →  LIQUIDITÄT
             ├─ 25% EINGANG  (für immer gesperrt)
             └─ 25% AUSGANG  (für immer gesperrt)
LOCKED wächst monoton · SUPPLY wächst monoton · PRICE relativ
KEIN Burning. Nichts zerstört.
```

→ **Liquiditätssperre**: die 2×25 % LIQUIDITÄT sind „für immer gesperrt" und wachsen monoton — genau die Sperrung, aus der die Cell-Cloud-Zellen geschaffen werden.

**2. ordner/coin_regel_8x12_5.md** — „KI sperrt" + Vermietung:

```text
KI sperrt  →  LOCK↑ (Rate↑, Menge gedeckelt)
Beide zu 25% vereint → nutzbar (verkaufen ODER vermieten)
Vermieten = Cloud-Speicher, erzeugt für immer Speicherbar
Drei Reward-Wege beim Vermieten: 100% Reward | 100% Speicher-Erschaffung | 50/50
```

**3. NACHRICHT 17 — LOCK ALS VERMIETBARER CLOUD-SPEICHER** · [gesamter_chatverlauf.md](gesamter_chatverlauf.md):

```text
Der LOCK ist keine tote Sperre, sondern dein Speicher-Asset,
das nur im 25%-Zustand nutzbar wird.
Vermietung: 100% Reward | 100% Speicher | 50/50 (4×12,5% gegen 4×12,5%)
```

**4. fullstack/backend/lock_manager.md** — die Vermietung ist schon als Funktion spezifiziert:

```text
FUNKTION: rent(coin, mode)   ·   rented = { amount: lock, mode }
Mieter bekommt:
  • Speicher, der für immer Speicher erzeugbar macht
  • Mieter kann PoW/PoS auf gemietetem Speicher betreiben
Regeln: LOCK nie entnommen, Vermietung nur nach Vereinigung zu 25%
```

**5. [zusammenfuehrung.md](zusammenfuehrung.md) / [gesendet/gesendet_05_vollstaendige_zusammenfuehrung.txt](gesendet/gesendet_05_vollstaendige_zusammenfuehrung.txt)** — „LOCK als vermietbarer Cloud-Speicher" steht dort als Punkt 8 der Korrekturen.

**Fazit:** System sperrt Liquidität (Nachricht 10: 2×25 % für immer gesperrt) → KI sperrt (coin_regel) → vereint 25 % = vermietbarer Cloud-Speicher (Nachricht 17) → Mieter bekommt Speicher für immer (lock_manager.md). Die Cell Cloud benennt diesen geschlossenen Kreislauf nur als eine Datei — nichts ist neu, alles ist Herleitung.

---

## Der Kreislauf (ASCII, geschlossen wie der Motor R ⟷ M)

```text
        ┌────────────────────────────────────────────────────────┐
        │                    SYSTEM (KI)                          │
        │   sperrt Liquidität:  LOCK 12,5%A ⟷ 12,5%B abwechselnd  │
        │   jede Sperrung erschafft 9 Zellen  (9u ≡ 1 Tonne)      │
        └───────────────────────┬────────────────────────────────┘
                                ▼
        ┌────────────────────────────────────────────────────────┐
        │                     ADMIN-POOL                          │
        │   vermietbare Cell-Cloud-Zellen (LOCK 25% vereint)      │
        │   Pool wächst mit jeder Sperrung — fällt nie            │
        └───────────────────────┬────────────────────────────────┘
                                ▼
        ┌────────────────────────────────────────────────────────┐
        │                  USER mietet Zellen                     │
        │   Miete:  Nutzung jetzt  (gemietete Zellen + 12,5%      │
        │           Wandlung → Eigentum, für immer behalten)      │
        └───────────────────────┬────────────────────────────────┘
                                ▼
        ┌────────────────────────────────────────────────────────┐
        │                  USER-EIGENTUM (ewig)                   │
        │   Eigenbestand wächst nur  (kein Burning, v ⊥ t)        │
        │   → Mietbedarf = Bedarf − Eigen  → fällt mit der Zeit   │
        │   → Pool bleibt voll         → mieten immer möglich     │
        └────────────────────────────────────────────────────────┘

        R ⟷ M  ⟷  SPERRUNG ⟷ ZELLEN ⟷ MIETE ⟷ EIGENTUM ⟷ weniger
        MIETBEDARF ⟷ mehr Sperr-Liquidität ⟷ mehr Zellen …
        geschlossen · dual · parallel · fertig · nichts verbrannt
```

---

## Regeln (aus der Spec abgeleitet, 1:1 an die Kern-Größen gekoppelt)

| # | Regel | Herkunft |
|---|-------|----------|
| 1 | Liquiditätssperre = LOCK 12,5 % A ⟷ 12,5 % B, abwechselnd | Coin-Regel, LOCK 2×12,5 % |
| 2 | Jede Sperrung erschafft 9 Zellen | 9u ≡ 1 Tonne ≡ 1 Ganzes |
| 3 | Vermietung läuft über den Admin-Pool | „für Admin zu Usern" |
| 4 | Jede Miete wandelt 12,5 % der Miete in ewiges Eigentum | 8 × 12,5 % — ein Slot schafft Eigentum |
| 5 | Eigentum fällt nie | kein Burning — Supply wächst nur |
| 6 | Mietbedarf = max(0, Bedarf − Eigen) | „immer weniger mieten müssen" |
| 7 | Pool wächst mit jeder Sperrung | „aber immer mieten können" |
| 8 | Gebatchte Verarbeitung, gebundener Speicher | Speicher-Druck-Regel (Deep-Scan-Logik) |

---

## Implementierung

```text
sai/core/cell_cloud.py     CellCloudEngine — Sperrung, Miete, Eigentum, Mietbedarf
sai/core/lock_manager.py   liefert den abwechselnden LOCK A ⟷ B
tests/test_cell_cloud.py   Invarianten: +9 Zellen/Sperrung, 12,5%-Wandlung,
                           Eigentum monoton, Bedarf fällt, Pool wächst
CLI:  python3 -m sai cellcloud --sperrungen 3 --mieten 6
```

```text
Die Cell Cloud ist der vermietbare Anteil des LOCK-Slots:
  LOCK 12,5%A ⟷ 12,5%B  =  25 %  =  vermietbarer Cloud-Speicher.
Sperrung ist Schöpfung. Miete ist Nutzung UND Schöpfung.
Eigentum ist für immer. Nichts wird verbrannt.
```
