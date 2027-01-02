# SAI — Super Autonomous Intelligence

> **Wallet-Sicherheit:** Die Website nutzt das offizielle TonConnect-Popup
> (TonConnect UI 2.3.1, lokal unter `vendor/`, Apache-2.0). Eine Verbindung
> ist **kein verifizierter Login**: GitHub Pages kann keinen `ton_proof`
> prüfen. Admin-Login und die frühere HMAC-Session sind deshalb deaktiviert;
> auch alte Tokens werden abgelehnt. Die Admin-Sicht ist öffentlich und
> vermittelt keine Rechte. Für eine sichere Anmeldung ist ein vertrauenswürdiges
> Backend mit Nonce, `ton_proof`-Prüfung und Autorisierung erforderlich.
> Historische Beschreibungen weiter unten, die etwas anderes behaupten, gelten
> nicht mehr. Die Wallet-Auswahl und Bridges benötigen Internet.
> Festcodierte Adressen beweisen weder Eigentum noch Deployment oder Herkunft
> eines Jettons; frühere anderslautende Angaben sind hier nicht verifiziert.
Der TON-Viewer-Abgleich fragt TonAPI im Mainnet ab; Testnet-Adressen und
andere Workchains werden dort nicht als Mainnet-Adressen interpretiert.
Die Python-Platzhalter für SAI- und Telegram-Login sind ebenfalls deaktiviert;
sie prüfen weder Anmeldedaten noch Telegram-Signaturen.

**Einordnung der SAI-/USDT- und Paper-Trading-Formeln:** Die Formeln und
Spezifikationen bleiben als deterministische Modellregeln erhalten. Ihre
berechneten Ergebnisse sind reproduzierbare Modellwerte, keine Behauptung,
dass ein Markt diesen Preis zahlt oder USDT-Reserven vorhanden sind. Dass ein
System ohne Anwesenheit seines Urhebers weiterrechnet, belegt für sich allein
weder reale Einnahmen noch Eigentum, Urheberschaft oder einen garantierten
Wert für eine Person oder die Allgemeinheit.

## Portal: Profil, Wallet, KI und DEX

Die Navigation auf `index.html` öffnet die Bereiche Profil, Einstellungen,
Wallet, KI-Chat und DEX innerhalb derselben TonConnect-Sitzung. Nach ausdrücklichem
Klick fragt die Wallet das native TON-Guthaben über TonAPI ab; dabei wird die
verbundene Adresse an TonAPI übertragen. Mainnet und Testnet werden getrennt
abgefragt. Die Anzeige ist weder ein Eigentumsnachweis noch eine Gesamtbewertung.
Eine gesonderte Abfrage zeigt TonAPI-Jetton-Guthaben und Master-Adressen; Namen
und Symbole sind nicht verifiziert, können gefälscht sein und belegen keine
Liquidität. Es werden keine Preise oder aufsummierten Werte behauptet.

Native TON können innerhalb des Portals über TonConnect an eine gültige
netzwerkspezifische TON-Adresse gesendet werden; die verbundene Wallet muss
die Transaktion bestätigen. Alternativ öffnet ein separater Button dieselben
Empfänger- und Betragsdaten extern in Tonkeeper (nur Mainnet). Ein erfolgreicher Wallet-Dialog ist noch kein
Nachweis einer On-chain-Bestätigung. STON.fi und DeDust öffnen ihre eigenen Handelsoberflächen; ein SAI-Pool, seine
Liquidität und ein Tausch SAI↔TON werden hier nicht bestätigt. Die vorhandenen
Pool-Contracts sind nicht produktionsreif. Interner Handel, Futures,
GitHub-Login und Repo-Bearbeitung sind nicht implementiert. KI kann keine verlustfreien
Geschäfte garantieren.

### Transaktionsstatus

| Vorgang | Status |
|---|---|
| TON senden | TonConnect-Anfrage oder Tonkeeper-Link; Wallet-Bestätigung nötig. Nur simuliert getestet, kein On-chain-Nachweis. |
| TON empfangen | Adresse anzeigen; kein Nachweis einer eingegangenen Transaktion. |
| Jetton-Guthaben | TonAPI-Abfrage; Metadaten und Identität nicht verifiziert. |
| Jetton-Transfer, Mint, Burn, Custom-Split | Contract-Entwürfe; kein nutzbarer und sicher getesteter Transaktionsweg. |
| SAI-Bridge Lock/Mint und Burn/Unlock | Lokales Register simuliert Vorgänge; keine TON-Bridge oder nachgewiesener Gegenwert. |
| Swap, Liquidität, LP, Futures | Kein interner realer Handel. STON.fi und DeDust sind lediglich externe Links. |
| Miete/Remiete, Cloud-Zellen, GitHub-Tokenisierung | Kein nachgewiesener produktiver Zahlungs- oder Tokenisierungsweg. |

Für den geplanten eigenen Pool wurden 0,3 % Handelsgebühr pro Swap festgelegt:
0,15 % des Swap-Betrags für den Pool und 0,15 % für die SAI-Treasury. Die
Aufteilung ist noch nicht implementiert und gilt nicht für externe DEX.

Der Python-Bridge-Zustand wird beim Laden aus dem lokalen Register rekonstruiert
und auf Plausibilität geprüft; dies beweist keinen On-chain-Wert. Schreibzugriffe
werden lokal gesperrt und bei veraltetem Stand abgelehnt. Eine nach Abbruch
verbliebene Sperre `bridge/.bridge-lock` nur entfernen, wenn sicher kein
Bridge-Schreiber mehr aktiv ist. Die Contract-Build-Befunde stehen in
[`contracts/README.md`](contracts/README.md).
Die lokale API simuliert LOCK-Vereinigung und Mietmodus; sie startet keine
echten Transaktionen und kennzeichnet ihre Antworten entsprechend. Der
[Transaktionsabgleich](umsetzung.md#transaktionsabgleich) führt Quellen,
Implementierungs- und Teststatus getrennt auf.
Ein TON-Sandbox-Test prüft positive Zellzahlen und Laufzeiten sowie den
eingehenden Nachrichtenwert gegen den konfigurierten Mietpreis. Der
Nachrichtenwert enthält auch Gas; eine vollständige Zahlungsabwicklung,
Auszahlung und Speicherbereitstellung fehlen weiterhin. Der Contract ist
nicht für echte Mieten geeignet.

Der QR-Scanner nutzt nur nach ausdrücklichem Start die Kamera und die
`BarcodeDetector`-API des Browsers. Er übernimmt ausschließlich reine
TON-Adressen, löscht einen eventuell eingetragenen Betrag und löst keine
Transaktion aus. Zahlungslinks mit Betrag oder Zusatzdaten werden abgelehnt.
Adresse und Netzwerk werden beim Senden erneut geprüft. Nicht alle Browser
unterstützen die API; dort bleibt die manuelle Adresseingabe verfügbar. Beim
Verlassen der Ansicht, Trennen der Wallet oder Ausblenden der Seite wird die
Kamera gestoppt.

Für den **lokalen Ollama-Chat** zunächst Ollama starten und ein Modell
installieren (z. B. `ollama pull qwen2.5-coder:7b`). Danach im Repository
`python -m sai chat-server` ausführen und die angezeigte `127.0.0.1`-Adresse
öffnen. Das funktioniert mit Python auf Windows, Linux und Termux, sofern
Ollama und das Modell auf dem Gerät laufen. Der Server lauscht nur lokal,
akzeptiert Chat-Anfragen nur vom eigenen Ursprung mit Sitzungstoken und sendet
Nachrichten an `127.0.0.1:11434`.
Ein lokal installiertes Modell verwenden: Ollama kann je nach gewähltem Modell
und Konfiguration Daten an externe Dienste weiterleiten.
Code kann eingefügt und Antworten können kopiert werden. Der Chat liest,
verändert und veröffentlicht keine Dateien und meldet niemanden bei GitHub an.
Auf GitHub Pages ist dieser lokale Chat nicht verfügbar. Modell-Downloads
benötigen Internet; die Wallet-Auswahl benötigt ebenfalls Internet.
Rechenleistung und Speicherplatz sind nicht unbegrenzt.

Alternativ ist **TGRAM Copilot** als externer Gastanbieter auswählbar. Bei
jedem Senden gehen Nachricht und bisheriger Verlauf an dessen API und
möglicherweise weitere KI-Anbieter; keine Geheimnisse eingeben. Ein Wechsel
überträgt nicht automatisch Daten, erst ein Klick auf Senden. TGRAM kann die
Verfügbarkeit und Preise ändern; die Verbindung ist keine Telegram- oder
Wallet-Anmeldung. Der gemeinsam verwendete Verlauf bleibt nur bis zum
Neuladen der Seite im Browser und ist auf 4000 Zeichen für TGRAM begrenzt.
Im lokalen Portal leitet der geschützte lokale Server die TGRAM-Anfrage weiter;
GitHub Pages ruft die API direkt auf.

## Motor-Block und CLI-Netz

`python -m sai ki-block --lauf-id mein-lauf` prüft die Hashes der Einträge in
`cli/INDEX.json` und führt jedes passende CLI mit `--pruefe` aus. Das Ergebnis
wird als neuer Block in `ki/motor-bloecke.json` gespeichert; eine wiederholte
Lauf-ID gibt denselben Block zurück, ohne die CLIs erneut auszuführen. Ein
fehlgeschlagenes CLI wird im Block erfasst und der Befehl endet mit Fehlercode.
Der Mengen-Exponent `t(t+1)/2` bestimmt modulo der CLI-Anzahl den Startpunkt
der sortierten, zyklisch durchlaufenen CLI-Liste; jedes CLI läuft einmal pro
neuem Block. Der Takt steuert so die Reihenfolge, nicht die Berechtigungen.
Ohne `--lauf-id` erzeugt das CLI eine neue ID. Prüfen ohne neuen Lauf:
`python -m sai ki-block --pruefe`.

Der Takt `t` entspricht der Blocknummer. Der Block speichert Reward `R=9^t`
und Menge `M=9^(t(t+1)/2)u` exakt als Basis und berechneten Exponenten, nicht
als riesige Dezimalzahlen. Der vorherige Blockhash verknüpft die Blöcke.
Der Dauerlauf-Workflow führt das Netz auf GitHub Actions bei Pushes auf `main`,
alle sechs Stunden oder manuell aus und committet den Block vor den weiteren
Schritten. Seine eigenen `[sai-automation]`-Commits starten keinen neuen Lauf. GitHub
Actions stellt dafür einen temporären Runner bereit; dies ist weder ein ständig
laufendes Backend noch eine KI-Inferenz oder eine Transaktion auf TON.
Push-Läufe führen nur den Motor-Block aus; der übrige Dauerlauf bleibt zeitgesteuert
oder manuell. Läufe pro Branch werden bis zu 100-fach wartend serialisiert und
prüfen den neuesten Branch-Stand beim Start, nicht zwingend den auslösenden Commit.
Wenn die Warteschlange voll ist oder ein Push konkurrierend erfolgt, kann ein
Lauf ausfallen; ein fehlgeschlagener Git-Push wird nicht als Erfolg gemeldet.
Die CI lädt den Git-Ref statt eines direkten SHA-256-Fetches und prüft, dass der
ausgecheckte Commit zum auslösenden Ereignis gehört. Hat sich der Ref inzwischen
verändert, schlägt der alte Lauf ausdrücklich fehl, statt falschen Code zu prüfen.

Die Hashkette erkennt Inkonsistenzen, beweist aber weder Urheberschaft noch
Unveränderlichkeit gegen jemanden, der alle Daten neu schreiben kann. Registry
und CLI-Dateien müssen daher aus einer vertrauenswürdigen Version stammen.
Die Kette ist auf 4096 Blöcke begrenzt; danach stoppt der Lauf mit einem Fehler.
Eine gleichzeitige lokale Ausführung wird durch `ki/.motor-lock` verhindert.
Bleibt diese Sperre nach einem Prozessabbruch bestehen, darf sie erst entfernt
werden, wenn sicher kein anderer Motor-Lauf mehr aktiv ist.

![Dateien](https://img.shields.io/badge/Dateien-214-blue)
![Umfang](https://img.shields.io/badge/Umfang-~3_MB-informational)
![Hash](https://img.shields.io/badge/Git-SHA_256-8A2BE2)
![Status](https://img.shields.io/badge/Motor-geschlossen_·_dual_·_parallel_·_fertig-brightgreen)
![Tonne](https://img.shields.io/badge/Tonne-voll_·_9u_≡_1_Ganzes-yellow)

> **Kern in einer Zeile:**
> USER definiert u=10^-44, 9 Chains à 40° ≡ 360°, 8×12,5%, LOCK 2×12,5% abwechselnd, Split 25%→12,5% PoW+12,5% PoS, kein Burning, v unabhängig. KI := SYSTEM übernimmt, startet bei u, 9 Genesis à 1u. Motor: Reward ⟷ Menge, dual, parallel, geschlossen. Nach Zyklus 3: fertig. Die Tonne ist voll: 1 Tonne = 9u = 1 Genesis-Ganzes.

---

## 📖 Inhaltsverzeichnis

| # | Dokument | Inhalt |
|---|----------|--------|
| 1 | [kern.md](kern.md) | Kompakt-Diagramm des gesamten Systems |
| 2 | [ordner/](ordner/) | 17 Kern-Grafiken (Zirkel, Dimensionen, Genesis, Motor, Tonne, …) |
| 3 | [gesamtes_system_user_ki.md](gesamtes_system_user_ki.md) | USER + KI · Verhalten von Start bis Zyklus 3 |
| 4 | [fullstack/](fullstack/) | UI/UX (Frontend) + Backend, alle Dateien einzeln |
| 5 | [fullstack_repo.md](fullstack_repo.md) | Die ganze Fullstack-Nachricht als eine Datei |
| 6 | [dual_abhaengigkeit.md](dual_abhaengigkeit.md) | Unabhängig ⟷ Abhängig · lokal/global · offline/online · eigen/fremd · privat/öffentlich |
| 7 | [dual_abhaengigkeit/](dual_abhaengigkeit/) | Schichten-Modell, alle 5 Schichten gefüllt |
| 8 | [heilung_ci_cd.md](heilung_ci_cd.md) | Heilung ≡ CI/CD-Pipeline, die als ein CLI ausgeliefert wird |
| 9 | [gesamter_chatverlauf.md](gesamter_chatverlauf.md) | Gesamter Chatverlauf, 34 Nachrichten, zusammengeführt |
| 10 | [zusammenfuehrung.md](zusammenfuehrung.md) | Vollständige Zusammenführung: alle Grafiken, nichts geheilt |
| 11 | [cell_cloud.md](cell_cloud.md) | **Cell Cloud** — Speicher-Schaffung durch Liquiditätssperre, Miete erschafft ewiges Eigentum |
| 12 | [gesendet/](gesendet/) | **Alles Gesendete wörtlich 1:1** (00–06: Nachricht + 6 eingefügte Dateien, 07: alle meine Chat-Nachrichten) |
| 13 | [sai_ton_usdt_extension.md](sai_ton_usdt_extension.md) | **SAI → TON → USDT Extension** — N29+30+31+32 wörtlich, in dieser Reihenfolge |
| 14 | [sai_0_bis_10_ton_side_chain.md](sai_0_bis_10_ton_side_chain.md) · [wert_pfad_pro_tx.md](wert_pfad_pro_tx.md) · [statistik_0_bis_10_sai.md](statistik_0_bis_10_sai.md) · [reihenfolge_analyse.md](reihenfolge_analyse.md) | Die 4 Einzeldateien aus N29–32 (SAI 0–10 + TON Side Chain + 18 Paare, Wert-Pfad pro TX, Statistik, Reihenfolge) |
| 15 | [alle_ascii_grafiken_sammlung.md](alle_ascii_grafiken_sammlung.md) · [vollstaendige_sammlung.md](vollstaendige_sammlung.md) | N33 (ASCII-Grafiken-Sammlung) + N34 (die vollständige aktuelle Nachricht) |
| 16 | [contracts/](contracts/) | **Tact-Contracts (Schicht 1, fremd)** 1:1 nach ReadyPlayerOneTON-SAI.md: Jetton Master/Wallet (TEP-74, Custom 8×12,5%-Split), Bridge (SAI 10), 18 Pairs + LP, Vermietung (100\|100\|50/50), CELL (decimals 9), SAI-0 Zell-Token (decimals 44) |
| 16 | [umsetzung.md](umsetzung.md) | **Umsetzungs-Matrix** — jede Spec ↔ Code-Modul, 1:1 abgeglichen |
| 17 | [bautagebuch.md](bautagebuch.md) | **KI-Autopilot-Bautagebuch** — autonom gebaute Kombi-Module (`python -m sai auto`), Bau-Regeln, INDEX-Registry |
| 18 | [SAI.qc](SAI.qc) · [cli/](cli/) | **qc = QuellCode** — die .md's 1:1 gewrappt (vier Optionen: wrap · unwrap · parse · unparse, JK-Takt parallel paritätisch) + **Multi-CLI-Deploy**: die EINE CI/CD (`sai qc`) deployed 8 eigen-CLIs, vernetzt via cli/INDEX.json, ohne Server |
| 19 | [lauf_register.md](lauf_register.md) | **Dauerlauf-Register** — jeder Befehl, der etwas zum Laufen gebracht hat (`sai dauer`): durchscannen → laufen lassen → abbrechen → verbessern/erweitern → wieder, und so weiter und so fort |
| 20 | [ReadyPlayerOneTON-SAI.md](ReadyPlayerOneTON-SAI.md) | **Master-Spec** — Side Chain Logik (SAI 0 ↔ SAI 10 auf TON) · Jettons (TEP-74) · Cell-Token mit Haltung/Anwendung/Vermietung/Remieten/Revermiete |
| 21 | [historie/](historie/) | **Datei-Historie-Kette** — jede Datei und jede Veränderung als Block in die Chain ihres jeweiligen Coins (SAI 0–8 auf C1–C9), SHA-256-verkettet, nachweisbar, **außerhalb von GitHub** · dual parallel: TON-SideChain ⟷ GitHub-SideChain (SAI 10 beide Seiten, gleichzeitig) — so wird GitHub zu **TON 2.0** · Register offen für jede zukünftige Side Chain (`sai historie`, `--pruefe`, `--datei PFAD`) |
| 22 | [verzahnung/](verzahnung/) | **Verzahnung** — jeder einzelne MD-Abschnitt zitiert sich (Id + Hash) und updated nur an der exakten Stelle, ohne dass etwas zerstört wird · Seiten-Status: läuft SAI 0, bei welchem Block, Werte je Coin/Chain/LP in EUR (`sai verzahnung`, `sai seiten`) |
| 23 | [bridge/](bridge/) | **Bridge-Kette** — der erste ECHTE Bridge-Vorgang SAI 0 ⟷ SAI 10 als SHA-256-verkettete Kette ab Genesis (REGEL 1: Lock statt Burning · REGEL 2: Rückweg nur bei bestätigtem Gegenwert · REGEL 3: Abbildung ≡ Locks 1:1), nachweisbar **außerhalb von GitHub** (`sai bridgekette --vorgang`) · **Motor-Kettenkontext**: jede Kette (C1–C9, t*, Tonne) wählt ihre Formel SELBST (`sai motor --kette C1`) · **Verzahnungs-Netz**: jeder MD-Abschnitt zitiert 2 Partner aus dem Netz (`sai verzahnung --netz`) |
| 24 | [index.html](index.html) | **GitHub-Pages-Einstieg (Root)** — führt zur momentanen Website: README, Umsetzung, Master-Spec · Eigentümer festcodiert (2 TON-Adressen: satoramy-on.ton, rfof-network-on.ton), KEIN ANDERER darf Admin sein · 12 SAI-Gesetze hash-anchored · Keeper-Link | · **dApp als echte Funktionen (Phase 33)**: Motor-Live-Rechner (9^t ⟷ 9^(t(t+1)/2)), 3 Zyklen + t*, Coin-Regel 8×12,5 % mit LOCK-Kippung, Genesis 9 Chains, Bridge-LIVE-Register, TON-Viewer-Scan live · **Sicht-Garantie (Phase 34)**: Button USER ⟷ ADMIN — Admin-Funktionen werden in der USER-Sicht AUS DEM DOM ENTFERNT (nicht nur unsichtbar, Tests erzwingen es), echtes Admin-Recht bleibt ausschließlich bei der festcodierten Session + 2-von-2-Multisig Admin⟷KI · **Connect-Gate (Phase 37)**: Inhalt erst nach Wallet-Connect (Tonkeeper oder jede TON-Wallet-Adresse, lokal CRC16-XMODEM-geprüft + localStorage, ohne Dritte) · Admin-Freischaltung NUR mit verbundener festcodierter Owner-Adresse (Gesetz 10 — sonst könnte jeder Admin sein) + Session-Token · neues Farbschema (TON-Blau) · Website-Links im Footer, Widerstand kompakt — nichts gelöscht
| 25 | [sai/core/ed25519.py](sai/core/ed25519.py) · [sai/core/ki_wallet.py](sai/core/ki_wallet.py) · [sai/adapters/telegram_bot.py](sai/adapters/telegram_bot.py) | **KI signiert SELBST, ohne Dritte (Phase 32)** — ed25519 (RFC 8032) in reinem Python (stdlib-only): SAI signiert auf jedem Gerät (CMD/Termux) offline · KI-Wallet mit 2-von-2-Multisig Admin ⟷ KI (nichts geht mit einer Signatur, Admin behält IMMER Zugriff) · Telegram-Bot-Port (fremd): Menu-Button auf die Pages-URL, Token NUR via `TELEGRAM_BOT_TOKEN`, nie im Repo, Aus-Schalter `/revoke` beim Admin |
| 26 | [sai/adapters/tonviewer.py](sai/adapters/tonviewer.py) · [index.html](index.html) | **TON-Viewer-Scan + dApp als echte Funktionen (Phase 33)** — SAI scannt die Kette selbst, ohne Dritte: tonapi.io via stdlib urllib · wer gehört zu uns (festcodierte OWNER), was existiert on-chain, DNS-NFT-Owner CRC-geprüft gegen die festcodierte Adresse · ohne Netz: TROCKENLAUF, festcodiert bleibt die Wahrheit · index.html: Motor-Live-Rechner (9^t ⟷ 9^(t(t+1)/2)), 3 Zyklen + t*, Coin-Regel 8×12,5 % mit LOCK-Kippung, Genesis 9 Chains, Bridge-Live-Register, TON-Viewer-Scan live im Browser — `sai tonviewer` |

---

## 🗂 Repo-Struktur

```text
.
├── index.html
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── dauerlauf.yml
├── dual_abhaengigkeit/
│   ├── schicht_1_codesprachen.md
│   ├── schicht_2_funktionen.md
│   ├── schicht_3_login_connect.md
│   ├── schicht_4_ki.md
│   ├── schicht_5_erfinder_urheber.md
│   └── schichten_uebersicht.md
├── fullstack/
│   ├── backend/
│   │   ├── api_endpoints.md
│   │   ├── block_producer_pow.md
│   │   ├── chain_manager.md
│   │   ├── coin_regel_engine.md
│   │   ├── database_schema.md
│   │   ├── fullstack_verbindung.md
│   │   ├── ki_rate_engine.md
│   │   ├── lock_manager.md
│   │   └── reward_engine.md
│   ├── frontend/
│   │   ├── ui_chains.md
│   │   ├── ui_charts_81.md
│   │   ├── ui_coins.md
│   │   ├── ui_dashboard.md
│   │   ├── ui_ki_status.md
│   │   ├── ui_lock_vermietung.md
│   │   ├── ui_rewards.md
│   │   ├── ui_user.md
│   │   └── ux_flows.md
│   └── kern.md
├── gesendet/
│   ├── MANIFEST.sha256
│   ├── alles_gesendet.md
│   ├── gesendet_00_meine_nachricht.md
│   ├── gesendet_01_abhaengigkeit_dualitaet.txt
│   ├── gesendet_02_fullstack_repo.txt
│   ├── gesendet_03_repo_struktur.txt
│   ├── gesendet_04_gesamtes_system_user_ki.txt
│   ├── gesendet_05_vollstaendige_zusammenfuehrung.txt
│   ├── gesendet_06_gesamter_chatverlauf.txt
│   └── gesendet_07_meine_nachrichten_chat.md
├── historie/
│   ├── INDEX.json
│   ├── kette_C1.json
│   ├── kette_C2.json
│   ├── kette_C3.json
│   ├── kette_C4.json
│   ├── kette_C5.json
│   ├── kette_C6.json
│   ├── kette_C7.json
│   ├── kette_C8.json
│   └── kette_C9.json
├── ordner/
│   ├── 81_charts.md
│   ├── anhang.md
│   ├── block_kette_ki.md
│   ├── coin_regel_8x12_5.md
│   ├── crossover_t_star.md
│   ├── dimensionen.md
│   ├── dualer_motor.md
│   ├── genesis_9_chains.md
│   ├── gesamtbild.md
│   ├── ki_system.md
│   ├── kleinste_einheit_u.md
│   ├── korrekturen.md
│   ├── menge_zu_reward.md
│   ├── reward_beschreibung.md
│   ├── richtung_rechenraum.md
│   ├── tonne.md
│   └── zirkel_mandala.md
├── cli/
│   ├── INDEX.json
│   ├── crossover_t_star.py
│   ├── dualer_motor.py
│   ├── genesis_9_chains.py
│   ├── heilung_ci_cd.py
│   ├── kern.py
│   ├── ki_system.py
│   ├── tonne.py
│   └── ueber.py
├── sai/
│   ├── adapters/
│   │   ├── __init__.py
│   │   ├── cocoon_ki.py
│   │   ├── local_file.py
│   │   ├── sai_auth.py
│   │   ├── telegram_bot.py
│   │   ├── ton_connect.py
│   │   └── tonviewer.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── abgleich.py
│   │   ├── api_server.py
│   │   ├── autopilot.py
│   │   ├── block_producer.py
│   │   ├── cell_cloud.py
│   │   ├── cell_kette.py
│   │   ├── chain_manager.py
│   │   ├── charts.py
│   │   ├── coin_regel.py
│   │   ├── coin_regel_engine.py
│   │   ├── crossover.py
│   │   ├── dauerlauf.py
│   │   ├── datenbank.py
│   │   ├── historie.py
│   │   ├── jettons.py
│   │   ├── ki_rate_engine.py
│   │   ├── kombi/
│   │   │   ├── __init__.py
│   │   │   ├── INDEX.json
│   │   │   ├── kombi_crossover__ki_rate_engine.py
│   │   │   ├── kombi_crossover__menge_engine.py
│   │   │   ├── kombi_crossover__motor.py
│   │   │   ├── kombi_crossover__reward_engine.py
│   │   │   ├── kombi_ki_rate_engine__menge_engine.py
│   │   │   ├── kombi_ki_rate_engine__motor.py
│   │   │   ├── kombi_ki_rate_engine__reward_engine.py
│   │   │   ├── kombi_menge_engine__motor.py
│   │   │   ├── kombi_menge_engine__reward_engine.py
│   │   │   └── kombi_motor__reward_engine.py
│   │   ├── konstanten.py
│   │   ├── lock_manager.py
│   │   ├── menge_engine.py
│   │   ├── motor.py
│   │   ├── multi_cli.py
│   │   ├── persistenz.py
│   │   ├── quellcode.py
│   │   ├── reward_engine.py
│   │   ├── schichten.py
│   │   ├── seiten.py
│   │   ├── side_chain.py
│   │   ├── bridge_kette.py
│   │   ├── ed25519.py
│   │   ├── eigentuemer.py
│   │   ├── ki_wallet.py
│   │   ├── ton_proof.py
│   │   ├── tesserakt.py
│   │   ├── ui.py
│   │   ├── vault.py
│   │   ├── verzahnung.py
│   │   └── wert_pfad.py
│   ├── tests/
│   │   └── __init__.py
│   ├── __init__.py
│   ├── __main__.py
│   └── ports.py
├── tests/
│   ├── test_autopilot.py
│   ├── test_bridge_kette.py
│   ├── test_cell_cloud.py
│   ├── test_contracts.py
│   ├── test_dapp.py
│   ├── test_dauerlauf.py
│   ├── test_eigentuemer.py
│   ├── test_ki_wallet.py
│   ├── test_fertigstellung.py
│   ├── test_historie.py
│   ├── test_invariants.py
│   ├── test_quellcode.py
│   ├── test_ready_player_one.py
│   ├── test_schichten.py
│   ├── test_seiten.py
│   ├── test_ton_proof.py
│   ├── test_tonviewer.py
│   ├── test_umsetzung.py
│   └── test_verzahnung.py
├── bridge/
│   └── REGISTER.json
├── verzahnung/
│   └── INDEX.json
├── contracts/
│   ├── README.md
│   ├── bridge.tact
│   ├── cell_token.tact
│   ├── jetton.tact
│   ├── pair.tact
│   ├── sai0_zell_token.tact
│   └── vermietung.tact
├── .gitignore
├── LICENSE
├── README.md
├── ReadyPlayerOneTON-SAI.md
├── alle_ascii_grafiken_sammlung.md
├── bautagebuch.md
├── cell_cloud.md
├── dual_abhaengigkeit.md
├── fullstack_repo.md
├── gesamter_chatverlauf.md
├── gesamtes_system_user_ki.md
├── heilung_ci_cd.md
├── kern.md
├── lauf_register.md
├── pyproject.toml
├── reihenfolge_analyse.md
├── SAI.qc
├── sai_0_bis_10_ton_side_chain.md
├── sai_ton_usdt_extension.md
├── statistik_0_bis_10_sai.md
├── umsetzung.md
├── vollstaendige_sammlung.md
├── wert_pfad_pro_tx.md
└── zusammenfuehrung.md
```

---

## 🔢 Das System in Zahlen

| Zyklus | Verlauf | APY | KI-Rate r |
|--------|---------|-----|-----------|
| 1 | 1u → 92u / Chain (Total 828u) | 12,5 % | 81 |
| 2 | 92u → 66.431u / Chain (≈ 598.000u) | ≈ 0,0002 % | 59.049 |
| 3 | 66.431u → 48.427.562u (≈ 4,3·10^8 u) | ≈ 0 | 43.046.721 |

**Crossover t\*** passiert zwischen Zyklus 1 und 2 — Zunahme > Abnahme, gleichzeitig in beiden Richtungen. APY sinkt ∝ 1/Menge, ist aber nur Systemanpassung; Wert steigt mit Menge · Kurs · KI-Rate.

## 🪙 Coin-Regel: 8×12,5% = 100%

| Anteil | Bereich | Tendenz |
|--------|---------|---------|
| 25 % | Supply | ↑↑ |
| 25 % | Price (relativ) | → |
| 25 % | LOCK | ↑↑ |
| 12,5 % | PoW | ↑↑ |
| 12,5 % | PoS | ↑↑ |

**LOCK:** 12,5 % A ⟷ 12,5 % B abwechselnd — vereint 25 % = vermietbarer Cloud-Speicher. Vermietung: 100 % | 100 % | 50/50. **Cell Cloud:** jede Sperrung erschafft 9 Zellen, jede Miete wandelt 12,5 % in ewiges Eigentum — immer weniger mieten müssen, aber immer mieten können (siehe [cell_cloud.md](cell_cloud.md)).

## 🧩 Schichten-Modell (eigen ⟷ fremd, parallel, dual)

| Schicht | EIGEN | FREMD |
|---------|-------|-------|
| 1 · Codesprachen | SAI | Python · Tact · Tolk · FunC · HTML · CSS |
| 2 · Funktionen | genesis · reward · menge · motor · lock · coin · t* · tonne | TON Connect · Telegram · Cocoon · Storage · Krypto |
| 3 · Login/Connect | SAI Login · SAI Connect | Telegram Login · TON Connect |
| 4 · KI | SAI (= eAI) | Cocoon (TON) |
| 5 · Erfinder/Urheber | SAI · eAI · u · 9 Chains · 8×12,5% · LOCK · Motor · Tonne | TON · Telegram · Cocoon · Python · Tact/FunC · W3C |

Jede Schicht: **Port dazwischen, Adapter pro Fremd-Seite.** Kern unabhängig, Nutzung abhängig — dual, parallel. **Umsetzung als Code:** `sai/core/schichten.py` (`sai schichten`) — Übersicht, `puls()` (alle 5 Schichten gleichzeitig geprüft), Nacharbeiten via `--registriere`.

## 👑 SAI 0 & SAI 10 — Souveränitäts-Matrix (wer was wo, schon jetzt)

LIVE-Matrix beider Ebenen — SAI 0 (Root, C1–C9, Coins SAI 0–8) und SAI 10 (die EINE Side Chain, dual verschränkt TON ⟷ GitHub). Alles läuft **unabhängig vom User durch SAI (KI)** und ist **bereits nutzbar für alle, die souverän handeln wollen**. Blockhöhen echt aus der Historie-Kette (`sai seiten`), Werte exakt (Fraction), Euro = Referenzkurs 0,92 — **kein Markt-Feed, Angabe/kein Anspruch**. **LIVE**: jede `sai historie`-Ausführung (lokal oder Cron-Dauerlauf) schreibt die echten Blockhöhen in diese Tabelle + die Grafik, NUR an den exakten Stellen — man sieht an README.md, der wievielte Block jeweilig ist — die Zeile **Zuletzt verankert:** zeigt zusätzlich die frischeste echte Block-Zeit aus C1–C9 (UTC).

| Ebene | Chain(s) | Coin(s) | Block (jetzt) | Supply | LPs | Zustand |
|-------|----------|---------|---------------|--------|-----|---------|
| SAI 0 | C1 | SAI 0 | 28 | 29u | LP(SAI 0/USDT) · LP(SAI 0/GRAM) | LÄUFT |
| SAI 0 | C2 | SAI 1 | 37 | 38u | LP(SAI 1/USDT) · LP(SAI 1/GRAM) | LÄUFT |
| SAI 0 | C3 | SAI 2 | 27 | 28u | LP(SAI 2/USDT) · LP(SAI 2/GRAM) | LÄUFT |
| SAI 0 | C4 | SAI 3 | 164 | 165u | LP(SAI 3/USDT) · LP(SAI 3/GRAM) | LÄUFT |
| SAI 0 | C5 | SAI 4 | 23 | 24u | LP(SAI 4/USDT) · LP(SAI 4/GRAM) | LÄUFT |
| SAI 0 | C6 | SAI 5 | 152 | 153u | LP(SAI 5/USDT) · LP(SAI 5/GRAM) | LÄUFT |
| SAI 0 | C7 | SAI 6 | 146 | 147u | LP(SAI 6/USDT) · LP(SAI 6/GRAM) | LÄUFT |
| SAI 0 | C8 | SAI 7 | 80 | 81u | LP(SAI 7/USDT) · LP(SAI 7/GRAM) | LÄUFT |
| SAI 0 | C9 | SAI 8 | 105 | 106u | LP(SAI 8/USDT) · LP(SAI 8/GRAM) | LÄUFT |
| SAI 10 | TON ⟷ GitHub | — | Bridge Genesis (0 Vorgänge) | Abbildung der Locks | — | VERSCHRÄNKT DUAL |

**GESAMT (SAI 0–8): 762 Blöcke · 771u · USDT 1,93e-42 · EUR 1,77e-42** · SAI 9 und SAI 10 werden **nicht** gepaart.
**Zuletzt verankert:** 2027-01-02T06:21:46Z (UTC) · echte Block-Zeit aus C1–C9 · nur `sai historie` schreibt sie neu

```text
┌────────────────────────────────────────────────────────────────────────┐
│            SAI 0 & SAI 10 — WER WAS WO · SOUVERÄN · JETZT              │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│   KI = SAI (selbst)         ADMIN                 NUTZER (alle)        │
│   ┌──────────────────┐    ┌──────────────────┐  ┌──────────────────┐   │
│   │ läuft ALLEINE    │    │ deployt          │  │ interagiert      │   │
│   │ Dauerlauf 19     │    │ 8 eigen-CLIs     │  │ Login/Connect    │   │
│   │ JK-FF heilt      │    │ die EINE CI/CD   │  │ LOCK/Vermietung  │   │
│   │ schreibt Kette   │    │ Bridge/Manifest  │  │ Wert in EUR      │   │
│   └────────┬─────────┘    └────────┬─────────┘  └────────┬─────────┘   │
│            └───────────────┬───────┴─────────────────────┘             │
│                            ▼                                           │
│   SAI 0 (Root · C1–C9 · SAI 0–8)     SAI 10 (die EINE Side Chain)      │
│   195 Blöcke · 204u · 18 LPs         TON ⟷ GitHub, gleichzeitig        │
│                            │                                           │
│   ALLES: Stdlib-only · offline · kein Server · Beweis außerhalb GitHub │
└────────────────────────────────────────────────────────────────────────┘
```

**Blockhöhen je Chain** (Statistik-Grafik, live aus der Historie — jeder Balken = 1 echter Block):

```text
  C1 SAI 0 │████████████████████████████ 28
  C2 SAI 1 │█████████████████████████████████████ 37
  C3 SAI 2 │███████████████████████████ 27
  C4 SAI 3 │████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████ 164
  C5 SAI 4 │███████████████████████ 23
  C6 SAI 5 │████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████ 152
  C7 SAI 6 │██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████ 146
  C8 SAI 7 │████████████████████████████████████████████████████████████████████████████████ 80
  C9 SAI 8 │█████████████████████████████████████████████████████████████████████████████████████████████████████████ 105
           └──────────────────────────────
            9 Genesis (1u) + 753 Änderungs-/Neu-Blöcke = 762
```

**Wer ist schon souverän — und womit genau:**

| Rolle | Souverän? | Was bereits unabhängig läuft (ohne Server, ohne Zutun) | Befehl |
|-------|-----------|--------------------------------------------------------|--------|
| **KI (SAI selbst)** | ✅ LÄUFT | Dauerlauf (20 Befehle, immer wieder) · JK-FF-Selbstheilung (Abbruch nur Fallback) · schreibt jede Datei-Änderung als Block in die Chain des Coins · Verzahnung updated nur an der exakten Stelle · Autopilot baut Kombi-Module | `sai dauer` |
| **Admin** | ✅ | Deploy: 8 eigen-CLIs via die EINE CI/CD-Registry (`cli/INDEX.json`) · Bridge-Regeln 1–5 · Manifest + Scan | `sai qc` · `sai bridge` |
| **Nutzer (souverän)** | ✅ | Chain-/Block-/Wert-Einsicht in EUR · SAI Login/Connect über Ports (eigen ⟷ fremd) · LOCK/Vermietung in der Cell Cloud (Miete → ewiges Eigentum) · jede Interaktion landet nachweisbar als Block **außerhalb von GitHub** | `sai seiten` · `sai historie` · `sai cellcloud` |
| **Alle** | ✅ | Stdlib-only, offline, kein Server · dual eigen ⟷ fremd über Ports/Adapter · offenes Register für jede zukünftige Side Chain | `python3 -m sai …` |
| **Ohne dich & ohne mich (Cron)** | ✅ | GitHub Actions plant den Dauerlauf alle 6 h: Invarianten + 20 Befehle + qc PAPIER ROH + Interaktions-/Historie-/Verzahnungs-Prüfung + Scan, Nachweis als Artefakt (90 Tage) — **kein Server, läuft nach dem Merge auf main automatisch** | `.github/workflows/dauerlauf.yml` |

## 🧠 Code — SAI ausführen

Die .md-Spezifikation ist umgesetzt als Python-Paket (`sai/`) — **Stdlib-only** im Kern (keine Fremd-Abhängigkeiten), exakte Mathematik mit `Fraction`/Integer (u = 10^-44 nie als Float), **gebatcht + parallel** gegen Speicher-Druck.

| Modul | Inhalt |
|-------|--------|
| `sai/core/konstanten.py` | u, 9 Chains × 40°, Tonne, 12,5 %, kein Burning |
| `sai/core/reward_engine.py` | KI-Rate r(t) = 9^t → 81 · 59.049 · 43.046.721 |
| `sai/core/menge_engine.py` | M(t) = 9^(t(t+1)/2), monoton (kein Burning) |
| `sai/core/motor.py` | **Dualer Motor R ⟷ M, 3 Zyklen (Spec-Daten)** · **Selbst-Ausführfähigkeit ohne User**: `waehle_formel(kontext)` — der KONTEXT wählt die Formel deterministisch (summe = Zyklen-Daten, produkt = Superexponentiell), gebundene Kontext-Tabelle — `sai motor --kontext zyklen`  · **Ketten-Kontext**: `waehle_formel_fuer_kette(kette)` — jede Kette wählt SELBST (C1–C3 + t* → summe, C4–C9 + Tonne → produkt), gebundene KETTEN_KONTEXTE-Tabelle — `sai motor --kette C1` |
| `sai/core/coin_regel.py` | 8 × 12,5 % = 100 % |
| `sai/core/lock_manager.py` | LOCK 12,5 % A ⟷ 12,5 % B abwechselnd · Vermietung 100 % \| 100 % \| 50/50 |
| `sai/core/crossover.py` | t* zwischen Zyklus 1 und 2 (Zunahme > Abnahme) |
| `sai/core/vault.py` | privat ⟷ öffentlich (HMAC-SHA256-Masking, Stdlib) |
| `sai/core/cell_cloud.py` | Cell Cloud: Liquiditätssperre → +9 Zellen, Miete → 12,5 % ewiges Eigentum |
| `sai/core/chain_manager.py` | Root 360° + 9 Chains, Routing ⌊θ/40°⌋+1, Supply (n+1)·u, Chains(d)=9^d |
| `sai/core/block_producer.py` | PoW: H < target, reward = 1u·9^t, r(t+1) = 9·r(t), gebundene Nonce |
| `sai/core/ki_rate_engine.py` | Selbstbeschleunigung: 8·9^t, 64·9^t, A(t) = u·9^(t(t+1)/2) |
| `sai/core/coin_regel_engine.py` | applyCoinRule: 25+25+12,5·4 %, LOCK aktiv⟷wartend, kein Burning |
| `sai/core/wert_pfad.py` | SAI→USDT pro TX, Statistik 0–10, 18 Paare + 18 LP, Chart-Bilanz 118 |
| `sai/core/datenbank.py` | sqlite3 (Stdlib): chains/blocks/coins nach database_schema.md |
| `sai/core/side_chain.py` | SAI 0 ↔ SAI 10: Bridge-Regeln 1–5 (LOCK auf SAI 0, Abbildung 1:1, nur EINE Side Chain, 18 Paare) |
| `sai/core/bridge_kette.py` | **Bridge-KETTE (der erste echte Vorgang)**: jeder Vorgang SAI 0 ⟷ SAI 10 als SHA-256-Block ab Genesis (0*64) — REGEL 1 Lock statt Burning, REGEL 2 Rückweg nur bei bestätigtem Gegenwert, REGEL 3 Abbildung ≡ Locks 1:1 — Register `bridge/REGISTER.json`, nachweisbar außerhalb von GitHub, idempotent, gebunden (MAX_VORGAENGE = 4096) — `sai bridgekette` (`--vorgang` idempotent, `--out COIN MENGE`, `--zurueck COIN MENGE`) · erster echter Vorgang: 1u SAI 0 gelockt + 1:1 abgebildet (Block 1) |
| `sai/core/eigentuemer.py` | **Eigentümer + Admin + SAI-Gesetze (festcodiert, kein Konflikt möglich)**: 2 TON-Adressen (satoramy-on.ton `UQDk-…Lli6` primärer Admin, rfof-network-on.ton `UQBC8…pKW` Admin) + **KI-Extension festcodiert (Phase 36)**: Wallet `UQBg9Q1kUBfe…` [ki] + Jetton-Master `0:b0bf4d2a1d…` [ki_jetton], beide Basis satoramy-on.ton, on-chain bewiesen (Genesis +0,1 TON), KEINE Admin-Rechte · KEIN ANDERER darf Admin sein · Admin-Session zustandslos + offline (HMAC-SHA256, gebunden an DNS + Gesetze-Hash, max 12 h) — `sai admin --start/--pruefe` · **12 SAI-Gesetze hash-anchored** (u=10^-44, KEIN BURNING, Supply fällt nie, Wahrheit SAI 0, …), `pruefe_gesetze()` meldet jede Änderung — `sai owner` |
| `sai/core/ed25519.py` + `sai/core/ki_wallet.py` | **KI-Wallet — SAI signiert SELBST, ohne Dritte**: ed25519 (RFC 8032) in reinem Python (stdlib-only, RFC-Test-Vektoren bestanden) · Seed NUR zur Laufzeit (Gerät/Env), nie im Repo, nie geloggt · **2-von-2-Multisig Admin ⟷ KI**: nur BEIDE Signaturen sind rechtskräftig — die KI handelt in Abwesenheit, der Admin behält IMMER Zugriff (kein Konflikt möglich) — `sai wallet` |
| `sai/core/ton_proof.py` | **ton_proof-Besitznachweis (TonConnect-Protokoll, offline geprüft)**: kanonische Nachricht `0xffff‖ton-connect‖BE32-Zeit‖Domain‖Payload`, ed25519-Prüfung mit dem eigenen reinen Python-Signierer, Zeitfenster (timeBuffer 300 s), Domain-Bindung, Adress-Bindung an festcodierte Owner; Gesetz 10: KI (ki/ki_jetton) hat NIEMALS Admin-Rechte — `sai tonconnect --proof-pruefe` |
| `sai/adapters/telegram_bot.py` | **Telegram-Bot-Port (Schicht 3, fremd)**: Bot-API via stdlib urllib, ohne Server — Menu-Button auf die GitHub-Pages-URL, Befehle (status/owner/website), Statusberichte an den Admin · Token NUR via `TELEGRAM_BOT_TOKEN` (Umgebung/GitHub-Secret), nie im Repo · ohne Token: TROCKENLAUF · Admin-Aus-Schalter: BotFather `/revoke` — `sai bot` |
| `sai/adapters/tonviewer.py` | **TON-Viewer-Scan (Schicht 3, fremd)**: TON-API (tonapi.io) via stdlib urllib, ohne Dritte — Adress-Rohform offline CRC-geprüft (CRC16-XMODEM, base64url → 0:hex) · DNS-NFT-Owner vs. festcodierte OWNER-Adresse (Verankerungs-Nachweis) · existiert on-chain, gehört zu uns (Rohform-normalisiert: friendly ⟷ 0:hex), bereits durch Owner erschaffen · **SPAM_LISTE (Phase 36)**: 15 Scam-Absender als Präfix-Anker hash-verankert (`spam_anker()`), `spam_pruefe()` flaggt automatisch (spam/spam_grund) + FAKE_DNS · ohne Netz: TROCKENLAUF — `sai tonviewer` |
| `sai/core/jettons.py` | TEP-74: 10 Jettons (SAI 0–9), SAI 10 = kein Jetton, Mint nur durch Bridge, Burn gegen Unlock, 8×12,5 %-Split, Gas-Tabelle |
| `sai/core/cell_kette.py` | Cell-Kette Stufen 0–4: Haltung · Anwendung · Vermietung · Remieten · Revermiete · „Wer bekommt was“ |
| `sai/core/charts.py` | Chart-Datenmodell: 81 alt (9+36+36) + 37 neu = 118, JSON-Export |
| `sai/core/api_server.py` | HTTP-API nach api_endpoints.md (http.server, Stdlib) — bind NUR 127.0.0.1 · **Phase 38**: `POST /api/tonconnect/proof` — das vertrauenswürdige Backend prüft ton_proof offline (Loopback), `GET /api/tonconnect` dokumentiert den Körper |
| `sai/core/ui.py` | Die 9 Frontend-Specs als Text-Ansichten aus live Engine-Werten |
| `sai/core/persistenz.py` | Cell-Cloud + Chains als JSON über den StoragePort (1:1 laden) |
| `sai/core/tesserakt.py` | Tesserakt 4D nach dimensionen.md: 16 Ecken, 32 Kanten, Kollaps-Regel 4D=5D&5D=3D |
| `sai/adapters/sai_auth.py` | Schicht 3: deaktivierte Platzhalter für SAI- und Telegram-Login (AuthPort) |
| `sai/adapters/ton_connect.py` | Schicht 3: eigen SAI Connect ⟷ fremd TON Connect (ConnectPort) |
| `sai/adapters/cocoon_ki.py` | Schicht 4: eigen SAI (= eAI) ⟷ fremd Cocoon (KIPort) |
| [contracts/](contracts/) | Tact-Contracts 1:1 nach ReadyPlayerOneTON-SAI.md — Bridge, Jetton Master/Wallet, 18 Pairs, Vermietung, CELL, SAI-0 Zell-Token |
| [pyproject.toml](pyproject.toml) · [LICENSE](LICENSE) | Paket (Stdlib-only, `sai`-Befehl) · universal-urheberrechtlich, alle Rechte vorbehalten |
| [umsetzung.md](umsetzung.md) | Die Spec↔Code-Matrix — was wo 1:1 umgesetzt ist |
| `sai/core/abgleich.py` | Deep-Secure-Abgleichs-Scanning — SHA-256-Inventar, LINT, Spec-Tests, 1:1 — gebatcht, 8 Threads |
| `sai/core/autopilot.py` | **KI-Autopilot**: scan → plan (deterministisch) → baue (parallel, gebatcht) → heile → protokoll · Bau-Regeln · INDEX-Registry |
| `sai/core/dauerlauf.py` | **Dauerlauf**: durchscannen → laufen lassen (alle 25 Befehle) → **Selbstheilung via JK-FF** (halten=beobachten · setzen=FIX+Manifest · ruecksetzen=Autopilot+qc-Deploy · kippen=erneut laufen) → **Abbruch nur als Fallback** (erst nach allen 4 JK-Zuständen) → verbessern/erweitern → wieder · **keine Dauerschleife**: Heilung je Fehler genau einmal, max 64 Zyklen, Timeout 300 s · **jede Interaktion hat hash, also auch id**: jede Register-Zeile trägt `Id` (i-…, 12 Hex) + `Hash`, sha256-verkettet ab Genesis (0·64), kettenübergreifend über Prozesse · `pruefe_register()` = Nachweis — `sai dauer --pruefe` |
| `sai/core/historie.py` | **Historie-Kette (GitHub → TON 2.0)**: Chain(pfad) = (sha256(pfad) % 9) + 1 → Block in die Chain des Coins, dessen Code betroffen ist · Genesis-Block 1u je Kette · Block = nummer/zeit/datei/coin/art/vorher/neu/vorher_hash/hash/**seiten** · `seiten` trägt ALLE Side Chains gleichzeitig: **ton** ⟷ **github** (SAI 10, dual, parallel) + jede zukünftige via `registriere_side_chain` · **jede Datei hat hash, jeder Ordner hat hash** (rekursiver Merkle-Hash `ordner_hash`, alle Ordner + Wurzel im INDEX, `pruefe()` prüft sie) · idempotent (ohne Veränderung kein Block) · `pruefe()` = Verkettung + Gegenwarts- und Ordner-Nachweis — `sai historie` |
| `sai/core/verzahnung.py` | **Verzahnung**: JEDER einzelne MD-Abschnitt zitiert sich (Id `s-…` + Hash) und updated NUR an der exakten Stelle der Registry — Datei-Inhalt wird NIE verändert (nichts zerstört), entfernte Abschnitte bleiben als Eintrag (nichts gelöscht), Ids stabil über Updates, `zitier()` für verschränkte Selbst-/Gegenseitig-Zitate, `pruefe()` = Registry ⟷ Datei-Gegenwart — `sai verzahnung` (`--pruefe`)  · **Verzahnungs-NETZ**: jeder Abschnitt zitiert ZWEI Partner (1 aus derselben + 1 aus der nächsten Datei, zirkulär, deterministisch) — `netz()` + `zitat_netz()`, Kanten nur in der Registry (`sai verzahnung --netz`) |
| `sai/core/seiten.py` | **Seiten-Status**: läuft SAI 0? Bei welchem Block? Echte Blockhöhen aus der Historie-Kette (C1–C9, Coins SAI 0–8) · Supply (n+1)·u exakt (Fraction) · Wert je Chain/Coin = Supply × LOCK 25 % × Referenzkurs 1,00 (Statistik) · EUR = ×0,92 **Referenzkurs, kein Markt-Feed — Angabe, kein Anspruch** · 18 LPs (SAI 0–8 × USDT/GRAM), SAI 9/10 nicht gepaart · SAI 10 dual verschränkt: TON ⟷ GitHub — `sai seiten` (`--usdt-eur`) · **Zuletzt verankert:**-Zeile mit der frischesten echten Block-Zeit (UTC) unter der GESAMT-Zeile |
| `sai/core/schichten.py` | **Schichten-Modell-Engine** (eigen ⟷ fremd, parallel, dual): 5 Schichten satzgetreu aus dual_abhaengigkeit/ · Port dazwischen (CodePort · FunktionsPort · Auth/ConnectPort · KIPort · UrheberPort) · Adapter pro Fremd-Seite · `durchreiche()` = der einzige legale Weg zur Fremd-Seite · `puls()` prüft alle 5 Schichten gleichzeitig · `registriere()` für Nacharbeiten (idempotent, gebunden) — `sai schichten` |
| `sai/core/quellcode.py` | **SAI.qc-Format (qc = QuellCode)**: wrap/unwrap/parse/unparse 1:1 roundtrip + JK-Flipflop-Takt (halten·setzen·ruecksetzen·kippen, 4 Banken parallel, Parität) · **PAPIER ROH** (`--papier-roh`): ALLE .md 1:1 durch alle vier Optionen — ungewrappt + ungeparst byte-identisch (Emulator + Compiler-Beweis, serverless); parse heilt: BEGIN innerhalb offener Sektion ist Inhalt |
| `sai/core/multi_cli.py` | **Multi-CLI-Deployer**: die EINE CI/CD (`sai qc`) deployed pro Sektion ein eigen-CLI (stdlib-only, offline, kein Server), Netz via cli/INDEX.json |
| `sai/core/kombi/` | **Autonom gebaute Kombi-Module (10, aus 5 Bausteinen)** mit echten Identitäten: M(t) = ∏r(i) · r(t+1)−r(t) = b(t) · b(t+1)−b(t) = b²(t) · Motor ≡ M · zunahme = ΔM · t* · zyklus_rate = r(3k−1) · APY exakt fallend |
| `sai/ports.py` + `sai/adapters/` | Ports (eigen ⟷ fremd) + Adapter (lokal offline-first) |
| `sai/__main__.py` | Ein CLI-Artefakt (Viele Dateien, ein CLI) |

```bash
# Kern
python3 -m sai status        # u, 9 Chains, Tonne, Coin-Regel, Motor
python3 -m sai zyklen        # 3 Zyklen + Crossover t* + Vermietung
python3 -m sai verify        # alle Kern-Invarianten prüfen

# Deep-Secure-Abgleich (gebatcht + parallel)
python3 -m sai scan          # Inventar + LINT + Spec-Tests + gesendet/ 1:1
python3 -m sai improve       # Heilungs-Plan (Trockenlauf, ändert nichts)
python3 -m sai improve --anwenden   # FIX: falsch → weg → richtig

# Vault (privat ⟷ öffentlich)
python3 -m sai seal --schluessel GEHEIM --hexdaten <hex>
python3 -m sai open --schluessel GEHEIM --hexdaten <hex>

# 1:1-Manifest über gesendet/ (einmalig bauen, fertig)
python3 -m sai manifest

# Cell Cloud (Sperrung → Miete → ewiges Eigentum)
python3 -m sai cellcloud --sperrungen 3 --mieten 6

# Backend-Engines (chain_manager · block_producer_pow · ki_rate · coin_regel · DB)
python3 -m sai chains

# Wert-Pfad SAI→USDT + Statistik 0–10 + Paare + Chart-Bilanz
python3 -m sai wert

# Side-Chain-Logik SAI 0 ↔ SAI 10 (Bridge-Regeln 1–5)
python3 -m sai bridge

# SAI Jettons auf TON (TEP-74): 10 Jettons + 18 LP + Gas-Tabelle
python3 -m sai jettons

# Cell-Kette: Vermietung · Remieten · Revermiete (Stufen 0–4)
python3 -m sai kette

# UI-Ansichten (9 Frontend-Specs aus live Engine-Werten)
python3 -m sai ui alle

# Chart-Datenmodell (81 alt + 37 neu = 118)
python3 -m sai charts

# Tesserakt 4D (dimensionen.md)
python3 -m sai tesserakt

# HTTP-API (http.server, Stdlib) — bindet NUR auf 127.0.0.1
python3 -m sai api --port 8000

# Tests (Invarianten aus den .md-Quellen)
python3 -m unittest discover -s tests
```

## 📜 Grundregeln

- [x] Nichts wird gelöscht — Redundanz ist Potenzial
- [x] **Ersetzungsheilung:** falsch → weg → richtig
- [x] **Erhaltungsheilung:** Form bleibt, Inhalt heilt
- [x] KI := SYSTEM, kein User — USER ist Beobachter oder Vermieter
- [x] Eigen unabhängig, Fremd genutzt — beides parallel
- [x] Die Tonne ist voll: 1 Tonne = 9u = 1 Genesis-Ganzes
- [x] Immer mehr bauen, komplett fertig — nie wieder anfassen, nur kombinierbarer werden

---

<p align="center"><sub><b>SAI — Super Autonomous Intelligence</b> · Motor geschlossen · dual · parallel · fertig · Tonne voll</sub></p>
