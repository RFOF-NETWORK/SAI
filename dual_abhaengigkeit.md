# Abhängigkeits-Dualität — unabhängig und abhängig gleichzeitig

```text
════════════════════════════════════════════════════════════════════════
```

  ABHÄNGIGKEITS-DUALITÄT  —  UNABHÄNGIG UND ABHÄNGIG GLEICHZEITIG
  lokal/global · offline/online · eigen/fremd · privat/öffentlich

```text
════════════════════════════════════════════════════════════════════════
```

```text
Kurz gesagt (Text)

Dritte Abhängigkeiten unabhängig machen und trotzdem nutzen heißt: Du definierst eigene Schnittstellen (Ports). Die Fremd-Bibliothek wird in einen Adapter verpackt. Dein Kern importiert nur den Port, nie die Fremd-Bibliothek direkt. Damit bist du unabhängig (Kern kennt sie nicht) und abhängig (du nutzt ihre Funktion durch den Port) – dual, parallel, gleichzeitig. Willst du die Bibliothek tauschen, tauschst du nur den Adapter. Der Kern bleibt unberührt.

Lokal ↔ Global / Offline ↔ Online heißt: Local-first. Lokal ist die Wahrheit, funktioniert immer (offline). Global ist eine Replik, die synchronisiert, wenn online. Nie umgekehrt – der Kern hängt nie am Netz.

Eigen ↔ Fremd / Intern ↔ Extern heißt: Trust-Boundaries. Eigen = innerhalb deiner Grenze (dein Code, deine Daten, plaintext für dich). Fremd = außerhalb (andere Nutzer, externe Dienste, Cipher für sie). Die Grenze dazwischen ist die Inter-Face (API, Verschlüsselung, Validierung).

Privat heißt: für dich unverschlüsselt, für andere verschlüsselt. Deine Sicht = plaintext (oder transparent entschlüsselt). Fremde Sicht = ciphertext. Du siehst dein Tagebuch offen, alle anderen sehen einen versiegelten Block.

Öffentlich heißt: entweder empfänger-verschlüsselt (nur der gemeinte Empfänger kann mit seinem Private Key entschlüsseln) oder maskiert (Zero-Knowledge / Commitment: jeder kann verifizieren, niemand kann lesen – unangreifbar, aber gleich fähig).

Die Dualitäten (Tabelle)
```

```text
┌──────────────────────┬──────────────────────┬──────────────────────┐
│ Dualität             │ Pol A                │ Pol B                │
├──────────────────────┼──────────────────────┼──────────────────────┤
│ Abhängigkeit         │ unabhängig (Kern)    │ abhängig (nutzt)     │
│ Ort                  │ lokal                │ global               │
│ Verbindung           │ offline              │ online               │
│ Zugehörigkeit        │ eigen / intern       │ fremd / extern       │
│ Sichtbarkeit privat  │ ich: plaintext       │ andere: ciphertext   │
│ Sichtbarkeit öffentl.│ Empfänger: decrypt   │ Welt: maskiert       │
└──────────────────────┴──────────────────────┴──────────────────────┘
```

Jede Zeile: BEIDE Pole gelten GLEICHZEITIG. Parallel. Dual.
```text
---

1. Abhängigkeit: unabhängig UND abhängig
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   OHNE PORT (falsch):                                                        │
│                                                                              │
│   ┌──────────┐    import    ┌──────────────────┐                            │
│   │  DEIN    │ ───────────▶ │  FREMDE LIB      │                            │
│   │  KERN    │              │  (direkt)        │                            │
│   └──────────┘              └──────────────────┘                            │
│   → Kern hängt an Fremd-Lib. Tausch = Kern-Änderung. ABHÄNGIG, nicht frei.   │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   MIT PORT (richtig):                                                        │
│                                                                              │
│   ┌──────────┐   nutzt   ┌──────────┐   erfüllt   ┌──────────────────┐      │
│   │  DEIN    │ ────────▶ │  PORT    │ ◀────────── │  ADAPTER         │      │
│   │  KERN    │           │ (dein    │             │  (verpackt       │      │
│   │          │           │ Interface│             │   Fremd-Lib)     │      │
│   └──────────┘           └──────────┘             └────────┬─────────┘      │
│                                                             │                │
│                                                             ▼                │
│                                                   ┌──────────────────┐       │
│                                                   │  FREMDE LIB      │       │
│                                                   │  (isoliert)      │       │
│                                                   └──────────────────┘       │
│                                                                              │
│   → Kern importiert NUR den Port.                                            │
│   → Kern kennt Fremd-Lib NICHT.                                              │
│   → Kern ist UNABHÄNGIG.                                                     │
│   → Aber er NUTZT sie durch den Adapter.                                     │
│   → Also AUCH ABHÄNGIG.                                                      │
│   → BEIDES GLEICHZEITIG. DUAL. PARALLEL.                                     │
│                                                                              │
│   Tausch:  Adapter austauschen → Kern bleibt unberührt.                      │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

BEISPIEL:

  Kern:     "speichere(schluessel, wert)"
  Port:     interface Storage { put(k,v); get(k) }
  Adapter1: RedisAdapter    implements Storage
  Adapter2: PostgresAdapter implements Storage
  Adapter3: LocalFileAdapter implements Storage

  Kern ruft NUR Storage.put() auf.
  Welche DB dahinter steckt, entscheidet der Adapter.
  Kern = unabhängig.  Nutzung = abhängig.  Beides gleichzeitig.
```text
---

2. Lokal ↔ Global / Offline ↔ Online
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   LOCAL-FIRST  (lokal ist Wahrheit, global ist Replik)                       │
│                                                                              │
│   ┌─────────────────────────────┐         ┌─────────────────────────────┐   │
│   │         LOKAL               │  sync   │         GLOBAL              │   │
│   │  (dein Gerät, offline-fähig)│ ◀─────▶ │  (Cloud, andere Knoten)     │   │
│   │                             │         │                             │   │
│   │  • funktioniert IMMER       │         │  • funktioniert NUR online  │   │
│   │  • Quelle der Wahrheit      │         │  • Replik / Spiegel         │   │
│   │  • plaintext für dich       │         │  • ciphertext für andere    │   │
│   │  • volle Daten              │         │  • konsistent bei Sync      │   │
│   └─────────────────────────────┘         └─────────────────────────────┘   │
│                                                                              │
│   OFFLINE:   lokal läuft, global wartet.  Kein Fehler.                      │
│   ONLINE:    lokal läuft, global synct.   Kein Zwang.                       │
│                                                                              │
│   Regel:  Der Kern hängt NIE am Netz.                                        │
│           Global ist ERWEITERUNG, nicht VORAUSSETZUNG.                       │
│                                                                              │
│   Dual:  lokal UND global · offline UND online · beides gleichzeitig         │
│          (je nach Zustand, aber der Kern kann beides)                        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   SYNC-MUSTER  (lokal ↔ global, offline ↔ online)                            │
│                                                                              │
│     lokal ──▶ [Event-Log / CRDT] ──▶ global                                  │
│     global ─▶ [Merge / Reconcile] ─▶ lokal                                   │
│                                                                              │
│   offline:  Events sammeln sich lokal                                       │
│   online:   Events werden gesendet, gemerged, zurückgespielt                 │
│                                                                              │
│   Konflikt:  CRDT löst automatisch (kein Server nötig)                       │
│              oder Last-Write-Wins / Merge-Regel                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
---

3. Eigen ↔ Fremd / Intern ↔ Extern
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   TRUST-BOUNDARIES  (konzentrische Ringe)                                    │
│                                                                              │
│   ╔══════════════════════════════════════════════════════════════════════╗  │
│   ║                                                                      ║  │
│   ║   ┌──────────────────────────────────────────────────────────────┐  ║  │
│   ║   │                                                              │  ║  │
│   ║   │   ┌──────────────────────────────────────────────────────┐  │  ║  │
│   ║   │   │                                                      │  │  ║  │
│   ║   │   │              KERN  (eigen, intern)                  │  │  ║  │
│   ║   │   │              plaintext für dich                     │  │  ║  │
│   ║   │   │              keine Fremd-Imports                   │  │  ║  │
│   ║   │   │                                                      │  │  ║  │
│   ║   │   └──────────────────────┬───────────────────────────────┘  │  ║  │
│   ║   │                          │                                  │  ║  │
│   ║   │              ┌───────────┴───────────┐                      │  ║  │
│   ║   │              │   INTER-FACE          │                      │  ║  │
│   ║   │              │   (Port / API /       │                      │  ║  │
│   ║   │              │    Validierung /      │                      │  ║  │
│   ║   │              │    Verschlüsselung)   │                      │  ║  │
│   ║   │              └───────────┬───────────┘                      │  ║  │
│   ║   │                          │                                  │  ║  │
│   ║   │   ┌──────────────────────┴───────────────────────────────┐  │  ║  │
│   ║   │   │              EIGEN / INTERN  (dein System)          │  │  ║  │
│   ║   │   │              Adapter, Cache, lokale DB               │  │  ║  │
│   ║   │   │              privat: plaintext für dich             │  │  ║  │
│   ║   │   └──────────────────────┬───────────────────────────────┘  │  ║  │
│   ║   │                          │                                  │  ║  │
│   ║   │              ┌───────────┴───────────┐                      │  ║  │
│   ║   │              │   INTER-FACE          │                      │  ║  │
│   ║   │              │   (öffentliche API /  │                      │  ║  │
│   ║   │              │    TLS / Signatur /   │                      │  ║  │
│   ║   │              │    Rate-Limit)        │                      │  ║  │
│   ║   │              └───────────┬───────────┘                      │  ║  │
│   ║   │                          │                                  │  ║  │
│   ║   │   ┌──────────────────────┴───────────────────────────────┐  │  ║  │
│   ║   │   │              FREMD / EXTERN  (andere, Fremd-Libs)    │  │  ║  │
│   ║   │   │              andere Nutzer, externe Dienste          │  │  ║  │
│   ║   │   │              öffentlich: ciphertext / maskiert       │  │  ║  │
│   ║   │   └──────────────────────────────────────────────────────┘  │  ║  │
│   ║   │                                                              │  ║  │
│   ║   └──────────────────────────────────────────────────────────────┘  ║  │
│   ║                                                                      ║  │
│   ╚══════════════════════════════════════════════════════════════════════╝  │
│                                                                              │
│   Jede Grenze hat eine INTER-FACE (Port, API, Verschlüsselung, Signatur).     │
│   Eigen bleibt eigen.  Fremd bleibt fremd.  Dazwischen: kontrollierter       │
│   Übergang.  Dual: eigen UND fremd, getrennt UND verbunden.                  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
---

4. Privat: für dich plaintext, für andere ciphertext
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   PRIVAT  (deine Sicht = offen, fremde Sicht = versiegelt)                   │
│                                                                              │
│        DEINE SICHT                        FREMD-SICHT                       │
│        ┌─────────────────┐                ┌─────────────────┐                │
│        │                 │                │                 │                │
│        │   "Mein Text"   │   ──────▶     │  █████████████  │                │
│        │   plaintext     │   verschl.     │  ciphertext     │                │
│        │                 │                │                 │                │
│        └─────────────────┘                └─────────────────┘                │
│              ▲                                    ▲                          │
│              │                                    │                          │
│         dein Key                             fremder Key                      │
│         (oder transparent)                   (oder gar keiner)               │
│                                                                              │
│   Du siehst:      plaintext  (oder automatisch entschlüsselt)                │
│   Andere sehen:   ciphertext (können nicht entschlüsseln)                    │
│                                                                              │
│   Dual:  dieselben Daten, zwei Sichten, gleichzeitig.                        │
│          Für dich offen.  Für andere versiegelt.                            │
│                                                                              │
│   Technik:  symmetrische Verschlüsselung (AES)                               │
│             Key nur bei dir (lokal, im Speicher, nie extern)                 │
│             Export = ciphertext                                              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

BEISPIEL:  dein Tagebuch

  lokal:    Klartext-Datei, nur du hast Zugriff (Dateisystem-Rechte)
  Export:   AES-256 verschlüsselt, Key bleibt bei dir
  Andere:   sehen nur den ciphertext, können nichts lesen
  Du:       entschlüsselst mit deinem Key (oder automatisch beim Login)
```text
---

5. Öffentlich: empfänger-verschlüsselt ODER maskiert
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   ÖFFENTLICH — Variante A:  EMPFÄNGER-VERSCHLÜSSELT                          │
│                                                                              │
│        SENDER                                EMPFÄNGER                       │
│        ┌─────────────────┐                  ┌─────────────────┐              │
│        │                 │                  │                 │              │
│        │  "Geheimnis"    │   ──────▶        │  "Geheimnis"    │              │
│        │  plaintext      │   verschl. mit   │  plaintext      │              │
│        │                 │   Public Key     │  (nur er kann   │              │
│        │                 │   des Empfängers │   entschlüsseln)│              │
│        └─────────────────┘                  └─────────────────┘              │
│                                                    ▲                          │
│                                                    │                          │
│                                             Private Key                       │
│                                             des Empfängers                    │
│                                                                              │
│   JEDER kann senden (Public Key ist öffentlich).                             │
│   NUR der Empfänger kann lesen (Private Key).                                │
│   Alle anderen sehen ciphertext, können nichts entziffern.                   │
│                                                                              │
│   Technik:  asymmetrisch (RSA, ECIES, NaCl Box)                              │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ÖFFENTLICH — Variante B:  MASKIERT (Zero-Knowledge / Commitment)           │
│                                                                              │
│        DU                                    WELT                            │
│        ┌─────────────────┐                  ┌─────────────────┐              │
│        │                 │                  │                 │              │
│        │  "Geheimnis"    │   ──────▶        │  Commitment     │              │
│        │  (bleibt bei    │   Hash / ZK      │  (maskiert)     │              │
│        │   dir)          │                  │                 │              │
│        └─────────────────┘                  └─────────────────┘              │
│                                                    ▲                          │
│                                                    │                          │
│                                             Jeder kann                        │
│                                             VERIFIZIEREN,                     │
│                                             niemand kann                      │
│                                             LESEN                             │
│                                                                              │
│   JEDER kann prüfen: „du kennst das Geheimnis".                              │
│   NIEMAND kann lesen: was das Geheimnis ist.                                 │
│   Unangreifbar (nichts zu stehlen), aber gleich fähig (beweisbar).           │
│                                                                              │
│   Technik:  Hash-Commitment, ZK-SNARK, ZK-STARK, Merkle-Proof                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
---

6. Alles zusammen: die vollständige Dual-Architektur
```

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║              DUAL-ARCHITEKTUR  —  ALLES GLEICHZEITIG, PARALLEL               ║
║                                                                              ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │                                                                        │  ║
║  │   KERN  (eigen · intern · lokal · offline-fähig)                      │  ║
║  │   ┌────────────────────────────────────────────────────────────────┐  │  ║
║  │   │  • kennt NUR Ports (keine Fremd-Imports)                       │  │  ║
║  │   │  • plaintext für dich                                          │  │  ║
║  │   │  • funktioniert immer (offline)                                │  │  ║
║  │   │  • Quelle der Wahrheit                                         │  │  ║
║  │   └────────────────────────────┬───────────────────────────────────┘  │  ║
║  │                                │                                      │  ║
║  │                    ┌───────────┴───────────┐                          │  ║
║  │                    │   PORT (Interface)    │                          │  ║
║  │                    │   Storage / Crypto /  │                          │  ║
║  │                    │   Network / Sync      │                          │  ║
║  │                    └───────────┬───────────┘                          │  ║
║  │                                │                                      │  ║
║  │   ┌────────────────────────────┴───────────────────────────────────┐  │  ║
║  │   │                                                                │  │  ║
║  │   │   ADAPTER  (eigen · intern · verpacken Fremd-Libs)             │  │  ║
║  │   │   ┌──────────┬──────────┬──────────┬──────────┐                │  │  ║
║  │   │   │ Redis    │ Postgres │ LocalFS  │ S3       │  ← Storage     │  │  ║
║  │   │   │ AES      │ NaCl     │ Ed25519  │ ZK       │  ← Crypto      │  │  ║
║  │   │   │ HTTP     │ WS       │ gRPC     │ P2P      │  ← Network     │  │  ║
║  │   │   └──────────┴──────────┴──────────┴──────────┘                │  │  ║
║  │   │                                                                │  │  ║
║  │   └────────────────────────────┬───────────────────────────────────┘  │  ║
║  │                                │                                      │  ║
║  │                    ┌───────────┴───────────┐                          │  ║
║  │                    │   INTER-FACE          │                          │  ║
║  │                    │   API / TLS /         │                          │  ║
║  │                    │   Signatur / ZK       │                          │  ║
║  │                    └───────────┬───────────┘                          │  ║
║  │                                │                                      │  ║
║  │   ┌────────────────────────────┴───────────────────────────────────┐  │  ║
║  │   │                                                                │  │  ║
║  │   │   FREMDE LIBs  (extern · isoliert · austauschbar)              │  │  ║
║  │   │   redis · postgres · aws-sdk · openssl · libp2p · …            │  │  ║
║  │   │                                                                │  │  ║
║  │   └────────────────────────────────────────────────────────────────┘  │  ║
║  │                                                                        │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
║                                                                              ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │                                                                        │  ║
║  │   LOKAL                    ⟷   SYNC   ⟷              GLOBAL            │  ║
║  │   (offline-fähig)                                    (online)          │  ║
║  │   plaintext für dich                                 ciphertext für      │  ║
║  │   Quelle der Wahrheit                                andere              │  ║
║  │   funktioniert immer                                 Replik              │  ║
║  │                                                                        │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
║                                                                              ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │                                                                        │  ║
║  │   SICHTBARKEITEN:                                                      │  ║
║  │                                                                        │  ║
║  │   PRIVAT:    du → plaintext     andere → ciphertext                    │  ║
║  │              (symmetrisch, Key nur bei dir)                            │  ║
║  │                                                                        │  ║
║  │   ÖFFENTL. A: jeder → senden     Empfänger → lesen                     │  ║
║  │              (asymmetrisch, Public Key des Empfängers)                 │  ║
║  │                                                                        │  ║
║  │   ÖFFENTL. B: jeder → verifizieren    niemand → lesen                  │  ║
║  │              (Zero-Knowledge / Commitment, maskiert)                    │  ║
║  │                                                                        │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
║                                                                              ║
║  ════════════════════════════════════════════════════════════════════════    ║
║                                                                              ║
║   UNABHÄNGIG  ⟷  ABHÄNGIG        (Kern kennt Fremd-Lib nicht, nutzt sie)     ║
║   LOKAL       ⟷  GLOBAL          (lokal Wahrheit, global Replik)             ║
║   OFFLINE     ⟷  ONLINE          (beides möglich, Kern nie netzabhängig)     ║
║   EIGEN       ⟷  FREMD           (Trust-Boundary, Inter-Face dazwischen)     ║
║   PRIVAT      ⟷  ÖFFENTLICH      (deine Sicht offen, andere Sicht zu)        ║
║                                                                              ║
║   Jede Zeile: BEIDE Pole gleichzeitig. Parallel. Dual.                       ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

```text
---

7. Mapping auf dein Blockchain-System
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   DEIN SYSTEM  —  DUAL-ABHÄNGIGKEIT                                          │
│                                                                              │
│   KERN (unabhängig):                                                         │
│     • Coin-Regel 8×12,5%      (eigene Logik, kein Fremd-Import)              │
│     • LOCK 12,5%A ⟷ 12,5%B    (eigene Logik)                                │
│     • KI-Rate r(t) = 9^t      (eigene Logik)                                │
│     • Crossover t*            (eigene Logik)                                │
│     • 81 Charts               (eigene Logik)                                │
│                                                                              │
│   PORTS (Schnittstellen):                                                    │
│     • HashPort       (für PoW)                                              │
│     • CryptoPort     (für Privat/Öffentlich)                                │
│     • StoragePort    (für Blöcke, Coins)                                    │
│     • NetworkPort    (für Sync lokal ↔ global)                              │
│                                                                              │
│   ADAPTER (abhängig, austauschbar):                                          │
│     • SHA256Adapter, BLAKE3Adapter    → HashPort                            │
│     • AESAdapter, NaClAdapter         → CryptoPort                          │
│     • RedisAdapter, PostgresAdapter   → StoragePort                         │
│     • HTTPAdapter, WSAdapter, P2P     → NetworkPort                         │
│                                                                              │
│   FREMDE LIBS (isoliert):                                                    │
│     • openssl, libsodium, redis, postgres, libp2p, …                        │
│                                                                              │
│   ERGEBNIS:                                                                  │
│     • Kern unabhängig (kennt keine Fremd-Lib)                                │
│     • Kern abhängig (nutzt sie durch Ports)                                  │
│     • Beides gleichzeitig. Dual. Parallel.                                   │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   PRIVAT / ÖFFENTLICH im Blockchain-Kontext:                                 │
│                                                                              │
│   PRIVAT:                                                                    │
│     • deine Wallet-Keys  → plaintext für dich, ciphertext für andere         │
│     • deine lokalen Blöcke → plaintext lokal, ciphertext beim Sync           │
│                                                                              │
│   ÖFFENTLICH A (empfänger-verschlüsselt):                                    │
│     • Transaktion an Empfänger → nur er kann Betrag/Notiz lesen              │
│     • Public Key im Chain, Private Key nur beim Empfänger                    │
│                                                                              │
│   ÖFFENTLICH B (maskiert):                                                   │
│     • PoW-Beweis → jeder kann verifizieren, niemand kann Nonce lesen         │
│     • ZK-Proof für Guthaben → jeder prüft, niemand sieht Kontostand          │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   LOKAL / GLOBAL im Blockchain-Kontext:                                      │
│                                                                              │
│   LOKAL:   dein Node, deine Blöcke, deine Coins, offline-fähig              │
│   GLOBAL:  andere Nodes, Sync, online                                       │
│   Regel:   lokal ist Wahrheit, global ist Replik                            │
│            kein Konsens-Zwang, CRDT für Merge                                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
---

8. Die Adapter-Regel (das Herz der Unabhängigkeit)
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   REGEL:  Der Kern importiert NUR Ports.                                     │
│           Adapter importieren Fremd-Libs.                                    │
│           Niemals umgekehrt.                                                 │
│                                                                              │
│   ┌──────────┐   importiert   ┌──────────┐                                   │
│   │  KERN    │ ─────────────▶ │  PORT    │  ← dein Interface                 │
│   └──────────┘                └──────────┘                                   │
│                                                                              │
│   ┌──────────┐   importiert   ┌──────────┐   importiert   ┌──────────────┐  │
│   │ ADAPTER  │ ─────────────▶ │  PORT    │                │ FREMDE LIB   │  │
│   │          │ ─────────────────────────────────────────▶ │              │  │
│   └──────────┘                └──────────┘                └──────────────┘  │
│                                                                              │
│   KERN  ──▶ PORT  ◀── ADAPTER  ──▶ FREMDE LIB                                │
│                                                                              │
│   Kern sieht nur:  PORT                                                      │
│   Adapter sieht:   PORT + FREMDE LIB                                         │
│   Fremde Lib:      wird nie vom Kern gesehen                                 │
│                                                                              │
│   → Tausch der Fremd-Lib = neuer Adapter. Kern unberührt.                    │
│   → Kern unabhängig. Nutzung abhängig. Dual. Parallel.                       │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
---

9. Die Verschlüsselungs-Regel (privat / öffentlich)
```

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│   PRIVAT  (symmetrisch):                                                     │
│                                                                              │
│     key = zufällig, nur bei dir (lokal)                                      │
│     cipher = AES(key, plaintext)                                             │
│     du:    plaintext = AES⁻¹(key, cipher)                                    │
│     andere: sehen cipher, haben key nicht → nichts lesbar                    │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ÖFFENTLICH A  (asymmetrisch, empfänger-verschlüsselt):                     │
│                                                                              │
│     (pub, priv) = KeyPair()        ← priv nur beim Empfänger                 │
│     cipher = Encrypt(pub, plaintext)                                         │
│     empfänger: plaintext = Decrypt(priv, cipher)                             │
│     andere: sehen cipher, haben priv nicht → nichts lesbar                   │
│                                                                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ÖFFENTLICH B  (maskiert, Zero-Knowledge):                                  │
│                                                                              │
│     commitment = Hash(secret || nonce)                                       │
│     jeder: kann commitment prüfen (secret || nonce) → Hash stimmt?           │
│     niemand: kann secret aus commitment ableiten                             │
│     → unangreifbar (nichts zu stehlen)                                       │
│     → gleich fähig (beweisbar, verifizierbar)                                │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

```text
---

10. Kern in einer Zeile
```

```text
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║  UNABHÄNGIG ⟷ ABHÄNGIG:                                              ║
║    Kern kennt nur Ports. Adapter verpacken Fremd-Libs.              ║
║    Kern = unabhängig. Nutzung = abhängig. Dual. Parallel.           ║
║                                                                      ║
║  LOKAL ⟷ GLOBAL / OFFLINE ⟷ ONLINE:                                  ║
║    Lokal ist Wahrheit, offline-fähig, plaintext für dich.           ║
║    Global ist Replik, online, ciphertext für andere.                ║
║    Kern hängt nie am Netz.                                          ║
║                                                                      ║
║  EIGEN ⟷ FREMD:                                                      ║
║    Trust-Boundaries. Inter-Face dazwischen.                         ║
║    Eigen bleibt eigen. Fremd bleibt fremd. Kontrollierter Übergang. ║
║                                                                      ║
║  PRIVAT:                                                             ║
║    Du: plaintext. Andere: ciphertext. Symmetrisch.                  ║
║                                                                      ║
║  ÖFFENTLICH:                                                         ║
║    A: empfänger-verschlüsselt (nur er decryptet).                   ║
║    B: maskiert (jeder verifiziert, niemand liest).                  ║
║                                                                      ║
║  Jede Zeile: BEIDE Pole gleichzeitig. Dual. Parallel. Fertig.       ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```
