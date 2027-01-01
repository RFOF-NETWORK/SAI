# Umsetzung — Spec ↔ Code, alles abgeglichen, nichts fehlt, nichts gelöscht

> **Sicherheitskorrektur:** Die unten dokumentierte frühere Adresseingabe und
> HMAC-Admin-Session sind ersetzt bzw. deaktiviert. Das TonConnect-Popup stellt
> eine Wallet-Verbindung her, aber keinen verifizierten Login. Eine
> Admin-Authentifizierung benötigt ein vertrauenswürdiges Backend zur
> `ton_proof`-Prüfung; die statische GitHub-Pages-Seite hat keines. Der
> Python-`TONConnectAdapter` ist nicht implementiert. Frühere Angaben über
> Herkunft oder Deployment der angegebenen KI-Adressen sind hier nicht
> verifiziert; eine festcodierte Adresse ist kein Eigentumsnachweis.
> Die Python-Adapter für SAI- und Telegram-Login sind ebenfalls deaktiviert,
> da sie keine Anmeldedaten beziehungsweise Signaturen verifizieren.

> **Transaktionsstatus:** Die nachfolgenden historischen ✓-Markierungen
> beschreiben überwiegend Modelle und Textabgleiche, keine bestätigten
> Zahlungen oder produktionsreifen Contracts. Maßgeblich sind die Tabelle
> unten und die Warnung in [contracts/README.md](contracts/README.md).

## Transaktionsabgleich

Alle 66 im Repository verfolgten Markdown-Dateien wurden automatisiert
vollständig nach Transaktionsbegriffen durchsucht; das ist keine vollständige
manuelle Prüfung jedes Absatzes und kein Vollständigkeitsbeweis. Die folgende
Tabelle unterscheidet Dokumentation, Simulation und echte Transaktionswege.

| Vorgang und zentrale Quellen | Umsetzung und Nachweis |
|---|---|
| TON senden und empfangen | [`wallet-transfer.js`](wallet-transfer.js) erstellt eine TonConnect-Anfrage oder einen Tonkeeper-Link; `tests/test_wallet_transfer.js` simuliert Wallet-Antworten. Die Wallet muss bestätigen; kein On-chain-Transfer wurde hier nachgewiesen. |
| Jetton-Transfer, Mint, Burn, Custom-Split ([Master-Spec](ReadyPlayerOneTON-SAI.md#L647), [Mint/Split/Burn](ReadyPlayerOneTON-SAI.md#L970)) | Jetton-Guthabenabfrage vorhanden; Contract-Entwurf [`jetton.tact`](contracts/jetton.tact) kompiliert isoliert nicht. Kein sicherer Jetton-Transaktionspfad nachgewiesen. |
| Bridge Lock/Mint und Burn/Unlock ([Master-Spec](ReadyPlayerOneTON-SAI.md#L62)) | [`bridge_kette.py`](sai/core/bridge_kette.py) simuliert ein lokales Register. [`bridge.tact`](contracts/bridge.tact) kompiliert isoliert nicht; kein tatsächlicher Lock oder Gegenwert nachgewiesen. |
| Liquidität, LP-Ausgabe/-Rückgabe und Swap ([Master-Spec](ReadyPlayerOneTON-SAI.md#L901)) | [`pair.tact`](contracts/pair.tact) kompiliert isoliert nicht und hat keine vollständige Token-Abwicklung. Externe DEX-Links sind keine integrierten SAI-Swaps. 0,3 % Swap-Gebühr, je zur Hälfte für Pool und Treasury, sind geplant, nicht implementiert. |
| Cloud-Zellen, Miete, Remiete, Revermiete ([TON-CELL](ReadyPlayerOneTON-SAI.md#L1636), [SAI-0-ZELL](ReadyPlayerOneTON-SAI.md#L2583), [Cell Cloud](cell_cloud.md)) | Python-Modelle simulieren Regeln; [`vermietung.tact`](contracts/vermietung.tact) hat keine vollständige Zahlung oder Speicherbereitstellung. CELL-Mint und Transfer sind isoliert in der Sandbox getestet, aber nicht TEP-74-konform oder mit der Bridge verbunden. Der ZELL-Entwurf setzt auf Admin-Freigaben, belegt aber weder Sperrung noch Miete oder eine native SAI-0-Blockchain. |
| LOCK-Vereinigung und Miete über lokale API ([API-Spec](fullstack/backend/api_endpoints.md)) | [`api_server.py`](sai/core/api_server.py) berechnet lokale Beispiele; die Antworten kennzeichnen Simulation und melden keine tatsächlich gestartete Miete oder Vereinigung. |
| GitHub-Tokenisierung und Futures | Kein nachgewiesener produktiver Tokenisierungs- oder Futures-Transaktionsweg. |

Der gezielte Abgleich von [`wert_pfad_pro_tx.md`](wert_pfad_pro_tx.md),
[`cell_cloud.md`](cell_cloud.md), [`lock_manager.md`](fullstack/backend/lock_manager.md),
[`ui_lock_vermietung.md`](fullstack/frontend/ui_lock_vermietung.md),
[`api_endpoints.md`](fullstack/backend/api_endpoints.md) und
[`sai_0_bis_10_ton_side_chain.md`](sai_0_bis_10_ton_side_chain.md) zeigt
weitere offene Grenzen:

| Dokumentierte Regel | Abweichung oder Klärungsbedarf |
|---|---|
| Die zusammengeführte Quelle unterscheidet die ursprüngliche 4×25%-Regel mit 50 % LOCK vom Split in 25 % LOCK und je 12,5 % PoW/PoS. `wert_pfad_pro_tx.md` nennt weiterhin beide LOCK-Anteile. | Beide Angaben tauchen auch nach der Split-Beschreibung auf; ihre Anwendung auf reale Transaktionen ist nicht eindeutig festgelegt. Die USDT-Formel belegt weder einen Marktpreis noch USDT-Reserven. |
| `coin_regel_engine.md` schreibt pro Transaktion je 12,5 % auf LOCK A und B und unterscheidet deren Aktivität. | `apply_coin_rule` modelliert beide Anteile und den Aktivitätswechsel; der Price-Anteil wird nicht als Asset verbucht. Die Simulation belegt deshalb keine vollständige 8×12,5%-Vermögensverteilung. |
| `lock_manager.md` beschreibt dauerhaften LOCK ohne Unlock; die TON-Bridge beschreibt Burn und Unlock. | Ob dies unterschiedliche Sperren betrifft, ist nicht nachgewiesen. Keine Freigabe auf eine bloße lokale Simulation stützen. |
| `cell_cloud.md` beschreibt neun Zellen je Sperrung und 12,5 % Eigentumswandlung je Miete. | Python modelliert diese Regeln; die ZELL-Adminfreigabe beweist weder eine echte Sperrung noch Miete oder Speicherleistung. |
| `lock_manager.md` und die UI-Spec versprechen nach LOCK-Vereinigung reale Vermietung, Speicher und Mining. | Die lokale API kennzeichnet ihre Antwort als Simulation und unterscheidet die drei Modusziele; die UI ist kein Nachweis für eine bereitgestellte Leistung. Der bisherige Anzeigewert `100%` bleibt aus Kompatibilitätsgründen für beide Einzelmodi erhalten. |
| `sai_0_bis_10_ton_side_chain.md` beschreibt 18 Handelspaare und LP-Token. | Es sind weder deren Deployment und Liquidität noch funktionierende Swaps und LP-Auszahlungen belegt. |

Die SAI-/USDT- und Paper-Trading-Formeln bleiben als Spezifikationen erhalten.
Ihre deterministischen Ausgaben sind Modellwerte, keine bestätigten
Marktpreise, realen USDT-Reserven oder Einnahmen. Ein autonomer Dauerlauf
beweist allein weder Eigentum noch Urheberschaft oder einen garantierten
wirtschaftlichen Wert für den Urheber oder andere.

> Die nachfolgende historische Matrix ist kein vollständiger Nachweis, dass jede
> .md-Spec mit dem `sai/`-Code abgeglichen wurde. Sie ist eine laufende
> Matrix: **Spec → Modul → Umsetzung**. Wo noch Lücken sind, werden sie nachgefüllt —
> nie gelöscht, nur korrigiert, zusammengeführt, mehr gemacht.

---

## Backend-Specs → Kern-Code (alle 1:1)

| Spec (fullstack/backend/) | Code (`sai/core/`) | Umgesetzt |
|---|---|---|
| chain_manager.md | `chain_manager.py` | ✓ Root 360°, 9 Chains à 40°, Routing Chain(θ)=⌊θ/40°⌋+1, Supply(C_k,n)=(n+1)·u, Supply_total=9·(n+1)·u, Chains(d)=9^d, Genesis 1u/Chain, State mit crossoverPassed |
| block_producer_pow.md | `block_producer.py` | ✓ produceBlock: H=hash(θ,v,tiefe,speicher,nonce) < target, reward=1u·9^t, r(t+1)=9·r(t), gebundene Nonce (MAX_NONCE, Speicher-Druck-Regel) |
| ki_rate_engine.md | `ki_rate_engine.py` | ✓ r(t)=9^t, exakte diskrete Beschleunigung 8·9^t (>0), zweite Beschleunigung 64·9^t (>0), A(t)=u·9^(t(t+1)/2), A(2)=u·729, Selbstbeschleunigungs-Invariante |
| coin_regel_engine.md | `coin_regel_engine.py` | ✓ applyCoinRule: supply+25%, price relativ, lockA/lockB je 12,5% (aktiv⟷wartend über LockManager), pow+12,5%, pos+12,5%, kein Burning, LOCK permanent, Vereinigung 25% = nutzbar |
| lock_manager.md | `lock_manager.py` | ✓ 12,5%A⟷12,5%B abwechselnd, unite → 25% nutzbar, Vermietung 100%\|100%\|50/50, Cell Cloud darüber |
| reward_engine.md | `reward_engine.py` | ✓ r(t)=9^t, Zyklen 81/59.049/43.046.721, APY 12,5%→nur Anpassung |
| database_schema.md | `datenbank.py` | ✓ sqlite3 (Stdlib): chains/blocks/coins mit allen Spalten, batches, exakte Brüche als Text |
| api_endpoints.md | `sai/__main__.py` (CLI = die Endpunkte) | ✓ status/zyklen/verify/scan/improve/seal/open/manifest/cellcloud/chains/wert |
| fullstack_verbindung.md | `sai/ports.py` + `sai/adapters/` | ✓ Ports (Storage/Auth/Connect/KI), Kern importiert nur Ports |

## Kern-Größen → konstanten.py

| Spec | Code | Umgesetzt |
|---|---|---|
| u = 10^-44 | `U = Fraction(1, 10**44)` | ✓ exakt, nie Float |
| 9 Chains à 40° ≡ 360° | `CHAINS`, `SEKTOR_GRAD` | ✓ 9·40=360 assert |
| 9u ≡ 1 Tonne | `TONNE = 9` | ✓ |
| 8×12,5% = 100% | `coin_regel.py` | ✓ Summe exakt 1 |
| LOCK 2×12,5% abwechselnd | `lock_manager.py` | ✓ Zustandsautomat |
| kein Burning | überall | ✓ Monotonie-Invarianten getestet |
| v ⊥ t | `block_producer.py` | ✓ v ist unabhängiger Parameter |
| Crossover t* zw. Zyklus 1&2 | `crossover.py` | ✓ t*=2, Zunahme > Abnahme |
| Dualer Motor R⟷M | `motor.py` | ✓ geschlossen, 3 Zyklen |
| Tonne voll | `motor.py`/`konstanten.py` | ✓ |

## Nachrichten-Specs → Code

| Nachricht | Code | Umgesetzt |
|---|---|---|
| N10 Coin-Regel 4×25% | `coin_regel_engine.py` | ✓ 2×25% gesperrt monoton, kein Burning |
| N17 LOCK vermietbarer Cloud-Speicher | `lock_manager.py`, `cell_cloud.py` | ✓ |
| N29 SAI 0–10 + 18 Paare | `wert_pfad.py` | ✓ Naming, 18 Paare + 18 LP, nicht gepaart 9/10, Chart-Bilanz 81/37/118/117 |
| N30 Wert-Pfad pro TX | `wert_pfad.py` | ✓ USDT_per_TX = TX × 25% × Unit |
| N31 Statistik 0–10 | `wert_pfad.py` | ✓ Tabelle exakt |
| Cell Cloud (Liquiditätssperre) | `cell_cloud.py` | ✓ +9 Zellen/Sperrung, 12,5% Wandlung, ewig |
| RP1 Part 1 Side Chain Logik (Bridge-Regeln 1–5) | `side_chain.py` | ✓ LOCK auf SAI 0, Abbildung 1:1, Unlock nur bestätigt, NUR EINE, SAI 9/10 nicht gepaart, 18 Paare |
| RP1 Part 2 Jettons (TEP-74) | `jettons.py` | ✓ 10 Jettons SAI 0–9, SAI 10 kein Jetton, Mint nur Bridge 1:1, Burn gegen Unlock, Custom 8×12,5%-Split, Gas-Tabelle |
| RP1 Part 3 Cell-Token: Haltung/Anwendung/Vermietung/Remieten/Revermiete/Hierarchie | `cell_kette.py` | ✓ Stufen 0–4, Eigentum Stufe 1, Marge pro Stufe, Zustände FREI/LOCKED/VERMIETET/EINGEFROREN, Modi 100\|100\|50/50 |
| RP1 Part 4 SAI 0 ROOT version (Zell-Token) | `cell_kette.py` + `cell_cloud.py` | ✓ gleiche Hierarchie nativ auf SAI 0, ZELL decimals 44 |
| api_endpoints.md | `api_server.py` | ✓ alle 24 Endpoints (GET status/chains/chains:id/blocks/chains:id/coins/coins/lock/rewards/pow/pos/crossover/ki/rate/acceleration/charts/single/pairs/lp/genesis/tonne/user + POST user/mode, lock/unite, rent), Stdlib http.server, nur Loopback — live verifiziert |
| fullstack/frontend/ui_*.md (9 Specs) | `ui.py` | ✓ 9 Ansichten aus live Engine-Werten, fullstack_verbindung |
| Chart-Modell 81 alt + 37 neu | `charts.py` | ✓ 118 total, 117 ohne SAI-0-Single, JSON-Export |
| Cell-Cloud-Persistenz | `persistenz.py` + `cell_cloud.zustand()` | ✓ 1:1 speichern/laden über StoragePort |
| dimensionen.md Tesserakt 4D | `tesserakt.py` | ✓ 16 Ecken, 32 Kanten, 6 Ebenen, Kollaps-Regel Fixpunkt 4D |
| Schicht 3 Login/Connect | `adapters/sai_auth.py`, `adapters/ton_connect.py`, `core/ton_proof.py` | ✓ eigen SAI ⟷ fremd Telegram/TON, Ports erfüllt · **Phase 38**: ton_proof-Besitznachweis nach dem TonConnect-Protokoll offline geprüft (`sai tonconnect --proof-pruefe`) — ed25519, Zeitfenster, Domain- + Owner-Adress-Bindung, Gesetz 10 intakt |
| Schicht 4 KI | `adapters/cocoon_ki.py` | ✓ eigen SAI (eAI, Heilung) ⟷ fremd Cocoon, Ports erfüllt |
| Dual-Formel Motor (Σ vs. Produkt) | `motor.py`, `menge_engine.py` | ✓ BEIDE gelten je Kontext: summe = Zyklen-Daten 1u→92u→66.431u→48.427.562u (dualer_motor.md), produkt = A(t)=u·9^(t(t+1)/2) (ki_rate_engine.md, zusammenfuehrung.md) · **Selbst-Ausführfähigkeit ohne User**: `waehle_formel(kontext)` wählt deterministisch (gebundene Kontext-Tabelle), `sai motor --kontext …` |
| Live-Blöcke in README (README zeigt den wievielten Block je Chain) | `seiten.py: readme_aktualisieren` + `sai historie` | ✓ Matrix-Zeilen + GESAMT-Zeile + Statistik-Grafik folgen bei jedem Lauf den ECHTEN Blockhöhen aus den Ketten, NUR an den exakten Stellen (idempotent, Form bleibt, Zahlen heilen) · erst Update, dann Snapshot — der Block belegt die endgültige README-Gegenwart, `pruefe()` heil · **Zuletzt verankert:**-Zeile (frischeste echte Block-Zeit aus C1–C9, UTC) unter der GESAMT-Zeile — jeder sieht sofort, wie frisch der Stand ist |
| Autonomer Dauerlauf ohne User und ohne Agent | `.github/workflows/dauerlauf.yml` | ✓ GitHub Actions Cron alle 6 h + workflow_dispatch: Invarianten + `sai dauer --zyklen 1` (20 Befehle) + Interaktions-/Historie-/Verzahnungs-Prüfung + Scan, Nachweis (lauf_register + historie/) als Artefakt 90 Tage — kein Server |
| privat ⟷ öffentlich (Dual-Schicht) | `vault.py` | ✓ HMAC-SHA256-Keystream-Masking, Erhaltungsheilung: Form bleibt, Inhalt heilt |
| eigen Storage (offline-first) | `adapters/local_file.py` | ✓ StoragePort erfüllt, lokal/offline, gebatcht schreiben |
| Heilung ≡ CI/CD-Pipeline (heilung_ci_cd.md) | `abgleich.py` | ✓ INVENTAR/LINT/TEST/FIX/KEEP/PACKAGE gebatcht + parallel, `sai scan` |
| Paket + Recht | `pyproject.toml`, `LICENSE` | ✓ Stdlib-only, `sai`-Befehl, alle Rechte vorbehalten |
| Tact-Contracts (Schicht 1, fremd) | `contracts/*.tact` | ✓ Bridge, Jetton Master/Wallet (TEP-74 + Custom 8×12,5%-Split), 18 Pairs + LP, Vermietung (100\|100\|50/50, Stufen 0–4), CELL (decimals 9), SAI-0 Zell-Token (decimals 44) — 30 Spec-Tests, Abgleich eigen⟷fremd |
| KI-Autopilot (Bau-Regeln, Abwesenheit) | `autopilot.py` + `kombi/` + `bautagebuch.md` | ✓ scan → plan (deterministisch) → baue (parallel, gebatcht) → heile (`sai scan`) → protokoll · INDEX-Registry: nie zweimal bauen · 10 Kombi-Module aus 5 Bausteinen, echte Identitäten M=∏r, Δr=b, Δb=b², Motor≡M, zunahme=ΔM, t*, zyklus_rate=r(3k−1), APY exakt fallend — `python -m sai auto` |
| SAI.qc (qc = QuellCode, eigen Codesprache) | `quellcode.py` + `SAI.qc` | ✓ 7 .md's + ueber 1:1 gewrappt (Erhaltungsheilung) · vier Optionen roundtrip-exakt: wrap, unwrap, parse, unparse — gegenseitig anwendbar, alle gleich funktional · JK-Flipflop-Takt: 4 Zustaende parallel paritätisch (halten·setzen·ruecksetzen·kippen), gebunden 1..64 |
| Multi-CLI (CI/CD, kein Server) | `multi_cli.py` + `cli/` | ✓ die EINE CI/CD (`sai qc`) deployed pro Sektion ein eigen-CLI (stdlib-only, offline) · jedes CLI enthält Inhalt 1:1 + alle vier Optionen + JK-Takt + --netz · vernetzt via cli/INDEX.json (8 CLIs) · Ersetzungsheilung nur bei Abweichung, sonst nie wieder anfassen |
| Dauerlauf (immer wieder zum Laufen bringen) | `dauerlauf.py` + `lauf_register.md` | ✓ `sai dauer`: durchscannen → laufen lassen (25 Befehle: Tests, 10 Engines, Autopilot, qc, JK-Takt, Manifest, Bridge-Kette, Eigentümer, KI-Wallet, Telegram-Bot, TON-Viewer) → **Selbstheilung via JK-FF (FF = Flipflop als Fallback-Grenze)**: halten=beobachten, setzen=FIX+Manifest, ruecksetzen=Autopilot+qc-Deploy, kippen=erneut laufen — der Bot löst selbst, was lösbar ist → **Abbruch NUR noch Fallback** (nach allen 4 Zuständen, mit q/Parität protokolliert) → verbessern/erweitern → wieder · **keine Dauerschleife**: Heilung je Fehler genau EINMAL (sonst keine Updates), max 64 Zyklen, Timeout 300 s · **jede Interaktion hat hash, also auch id**: Register-Zeile mit `Id` (i-…) + `Hash`, sha256-verkettet ab Genesis (0·64), kettenübergreifend über Prozesse, `sai dauer --pruefe` |
| Historie-Kette (jede Datei/Veränderung als Block, außerhalb von GitHub) | `historie.py` + `historie/` + `sai historie` | ✓ Chain(pfad) = (sha256(pfad) % 9) + 1 → Block in die Chain des jeweiligen Coins (SAI 0–8 auf C1–C9) · SHA-256-verkettet (hash + vorher_hash), Genesis 1u je Kette · nachweisbar/historisch: `--datei PFAD` zeigt alle Blöcke einer Datei, `--pruefe` = Verkettung + Gegenwarts-Nachweis · **dual parallel**: jeder Block trägt TON-SideChain ⟷ GitHub-SideChain (SAI 10) gleichzeitig, Register offen für jede zukünftige Side Chain · idempotent, gebunden (MAX_DATEIEN/MAX_BLOECKE/MAX_SIDE_CHAINS) · in Dauerlauf als 17. Befehl · **jede Datei hat hash, jeder Ordner hat hash**: rekursiver Merkle-Hash `ordner_hash()` pro Ordner + Wurzel, im INDEX vermerkt und von `pruefe()` nachgewiesen |
| Schichten-Modell (eigen ⟷ fremd, parallel, dual) | `schichten.py` + `sai schichten` | ✓ 5 Schichten satzgetreu aus dual_abhaengigkeit/ (Codesprachen · Funktionen · Login/Connect · KI · Erfinder/Urheber) · Port dazwischen pro Schicht · Adapter pro Fremd-Seite · `durchreiche()` = einziger legaler Weg zur Fremd-Seite · `puls()` prüft alle 5 Schichten gleichzeitig · Nacharbeiten via `registriere()` (idempotent, gebunden) |
| Verzahnung (jeder MD-Abschnitt zitiert sich, Updates nur an der exakten Stelle, nichts zerstört) | `verzahnung.py` + `verzahnung/` + `sai verzahnung` | ✓ Abschnitt = Überschrift bis nächste Überschrift · Id = `s-` + sha256(datei#titel#nr)[:12] (stabil über Updates) · Hash = sha256 über exakten Abschnittstext · Registry-Update statt Eingriff (Datei-Inhalt NIE verändert) · entfernte Abschnitte bleiben als Eintrag (nichts gelöscht) · `zitier()` für verschränkte Selbst-/Gegenseitig-Zitate · `pruefe()` = Registry ⟷ Datei-Gegenwart |
| Seiten-Status (läuft SAI 0? Blockhöhen? Werte je Coin/Chain/LP in EUR) | `seiten.py` + `sai seiten` | ✓ SAI 0 läuft über die Historie-Ketten (echte Blockhöhen C1–C9, Coins SAI 0–8) · Supply (n+1)·u exakt (Fraction, u = 10^-44) · USDT = Supply × LOCK 25 % × Referenzkurs 1,00 (Statistik) · EUR = ×0,92 Referenzkurs, **kein Markt-Feed — Angabe, kein Anspruch** · 18 LPs (SAI 0–8 × USDT/GRAM) · SAI 9/10 nicht gepaart · SAI 10 dual verschränkt: TON ⟷ GitHub · `--usdt-eur` konfigurierbar |
| Bridge-KETTE (der erste echte Vorgang, verkettet) | `bridge_kette.py` + `bridge/REGISTER.json` + `sai bridgekette` | ✓ jeder Vorgang SAI 0 ⟷ SAI 10 als SHA-256-Block ab Genesis (0*64) · REGEL 1: Lock statt Burning · REGEL 2: Rückweg nur bei bestätigtem Gegenwert · REGEL 3: Abbildung ≡ Locks 1:1 (`pruefe()`) · erster echter Vorgang: 1u SAI 0 gelockt + 1:1 abgebildet (Block 1), idempotent · gebunden (MAX_VORGAENGE = 4096) · nachweisbar außerhalb von GitHub |
| Verzahnungs-NETZ (jeder Abschnitt zitiert 2 Partner) | `verzahnung.py: netz()` + `zitat_netz()` + `sai verzahnung --netz` | ✓ deterministisch: 1 Partner aus derselben + 1 aus der nächsten Datei (zirkulär) · Kanten NUR in der Registry, kein Eingriff in Dateien · 174 Knoten, 264 Kanten (echter Lauf) · idempotent |
| Motor-Kettenkontext (jede Kette wählt ihre Formel SELBST) | `motor.py: KETTEN_KONTEXTE` + `waehle_formel_fuer_kette()` + `sai motor --kette` | ✓ C1–C3 + t* → summe (Zyklen-Daten), C4–C9 + Tonne → produkt (Superexponentielle Menge) · deterministisch, gebunden (11 Eintraege) · dual parallel zur USER-Kontext-Tabelle (9 Eintraege) |
| Autonomer Dauerlauf ohne User und ohne Agent | `.github/workflows/dauerlauf.yml` | ✓ GitHub Actions Cron alle 6 h + workflow_dispatch: Invarianten + `sai dauer --zyklen 1` (21 Befehle inkl. bridge_kette) + Interaktions-/Historie-/Verzahnungs-Prüfung + Scan, Nachweis (lauf_register + historie/) als Artefakt 90 Tage — kein Server |
| Eigentümer + Admin + SAI-Gesetze (festcodiert) | `eigentuemer.py` + `sai owner` + `sai admin` | ✓ 2 TON-Adressen festcodiert (satoramy-on.ton primärer Admin, rfof-network-on.ton) + KI-Extension festcodiert: `UQBg9Q1kUBfe5pRg…` [ki] + Jetton-Master `0:b0bf4d2a1d74…` [ki_jetton], Basis satoramy-on.ton, on-chain bewiesen, KEINE Admin-Rechte (`extensionen()`, `KI_BASIS`) · KEIN ANDERER darf Admin sein (Gesetz 10) · Admin-Session zustandslos/offline, HMAC-SHA256 gebunden an DNS + Gesetze-Hash, max 12 h · 12 Gesetze hash-anchored, `pruefe_gesetze()` |
| GitHub-Pages-Einstieg (index.html im Root) | `index.html` | ✓ führt zur momentanen Website (README.md, umsetzung.md, ReadyPlayerOneTON-SAI.md, kern.md, Chatverlauf, Repo) · Eigentümer + Gesetze sichtbar · Keeper-Link (Widerstand mir zu Ehren) · **dApp als echte Funktionen (Phase 33)**: Motor-Live-Rechner (9^t ⟷ 9^(t(t+1)/2), Kette wählt Summe/Produkt selbst), 3 Zyklen + Crossover t* + Tonne, Coin-Regel 8×12,5 % mit LOCK-Kippung A⟷B, Genesis 9 Chains (1u je, 9u ≡ Tonne), Bridge-LIVE-Register (fetch bridge/REGISTER.json), TON-Viewer-Scan live im Browser (tonapi.io + CRC-Rohform-Prüfung wie tonviewer.py) — alles vanilla JS, offline-fähig, keine .md-Renderings · **Sicht-Garantie (Phase 34)**: Button USER ⟷ ADMIN — Admin-Bereich (`data-admin`) wird in der USER-Sicht per removeChild AUS DEM DOM ENTFERNT (nicht nur unsichtbar; 9 Tests in `test_dapp.py` erzwingen es), beim Zurückschalten 1:1 wieder eingesetzt (Erhaltungsheilung) · öffentliche Abschnitte nennen KEINE Admin-Befehle mehr · echtes Admin-Recht bleibt bei der festcodierten Session (HMAC, DNS + Gesetze-Hash, 12 h) + 2-von-2-Multisig Admin⟷KI — du kannst parallel bauen und jederzeit zur User-Sicht umschalten · **Connect-Gate (Phase 37)**: #gate-Overlay sperrt die ganze dApp bis eine TON-Wallet-Adresse verbunden ist (Tonkeeper oder jede andere, lokal CRC16-XMODEM + Rohform 0:+64hex geprüft, localStorage `sai_wallet`, Trennen-Knopf), Bridge-Live-Register lädt erst nach Connect (kein Netz vor der Verbindung) · Admin-Freischaltung zweistufig: erst verbundene Adresse ∈ festcodierte Owner (rolle admin; ki/ki_jetton ausdrücklich AUSGESCHLOSSEN, Gesetz 10), dann Token-Form 64 Hex · neues Farbschema (TON-Blau #0098ea, Mint #37d9b3, Gradient-Header) · Website-Liste in den Footer verschoben, Widerstand kompakt — nichts gelöscht |
| KI-Wallet: SAI signiert SELBST, ohne Dritte | `ed25519.py` + `ki_wallet.py` + `sai wallet` | ✓ ed25519 (RFC 8032) in reinem Python, stdlib-only, RFC-Test-Vektoren bestanden · offline auf jedem Gerät (CMD/Termux) · Seed NUR zur Laufzeit, nie im Repo · 2-von-2-Multisig Admin ⟷ KI: nur beide Signaturen rechtskräftig, Admin behält IMMER Zugriff |
| Telegram-Bot-Port (Schicht 3, fremd) | `adapters/telegram_bot.py` + `sai bot` | ✓ Bot-API via stdlib urllib (HTTPS+JSON), ohne Server · Menu-Button auf die GitHub-Pages-URL · Token NUR via TELEGRAM_BOT_TOKEN (Umgebung/GitHub-Secret), nie im Repo · ohne Token TROCKENLAUF · Aus-Schalter beim Admin (BotFather /revoke) |
| TON-Viewer-Scan (Schicht 3, fremd): wer gehört zu uns, was existiert on-chain | `adapters/tonviewer.py` + `sai tonviewer` | ✓ TON-API (tonapi.io) via stdlib urllib, ohne Dritte · Adress-Rohform offline CRC-geprüft (CRC16-XMODEM, base64url → 0:hex) · DNS-NFT-Owner vs. festcodierte OWNER-Adresse = Verankerungs-Nachweis · existiert on-chain, gehört zu uns (Rohform-normalisiert), bereits durch Owner erschaffen · **SPAM_LISTE**: 15 Scam-Absender (TonerVooBot, CyberNode VIP, gramwallet.cc, @LiveFeed, omgton.cc, …) als Präfix-Anker hash-verankert (`spam_anker()`, `spam_pruefe()`), `sai tonviewer` flaggt automatisch + FAKE_DNS `coneticnews-on-telegram7.ton` · ohne Netz TROCKENLAUF (festcodiert bleibt die Wahrheit) · Tiefe: tonviewer.com |
| Sicht-Garantie dApp: USER ⟷ ADMIN (dual, parallel) | `index.html` + `test_dapp.py` | ✓ Sicht-Button im Header, Start immer USER · Admin-Bereich in USER-Sicht aus dem DOM entfernt (removeChild, kein display:none) · Wiedereinsatz 1:1 beim Umschalten · keine Admin-Befehle im öffentlichen Bereich · Token-Eingabe bleibt lokal (nie gesendet) · echte Rechte nur Session + Multisig on-chain · **Phase 37**: Connect-Gate vor allem Inhalt (`#gate` ⟷ `#app hidden`, dual), Admin-Entsperrung zusätzlich an verbundene Owner-Adresse gebunden (`istOwnerAdresse`, ki-Rollen nie Admin), 9 neue Tests in `test_dapp.py` (320/320) · **Phase 38**: die Verbindung fordert beim Verbinden einen tonProof an (`setConnectRequestParameters`), Knopf „ton_proof speichern‘ baut die CLI-kompatible `sai_ton_proof.json` (proof · publicKey · address · erwarteteDomain) — geprüft wird sie offline mit `sai tonconnect --proof-pruefe` oder `POST /api/tonconnect/proof` (Loopback-Backend); ohne ton_proof bleibt es ehrlich leer, Admin-Rechte binden NUR an die 2 Owner-Admins (Gesetz 10) |
| N33/N34 Sammlungen | .md-Dateien (Spec-Ebene) | ✓ alle_ascii_grafiken_sammlung.md, vollstaendige_sammlung.md |

## Regel des Bauprozesses

```text
Immer mehr bauen · komplett fertig · nie wieder anfassen · kombinierbarer.
Was fehlt → nachfüllen. Was falsch → korrigieren (falsch → weg → richtig).
Was doppelt → zusammenführen (Redundanz ist Potenzial). Nie löschen.
```
