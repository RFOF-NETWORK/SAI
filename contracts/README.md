# Contracts — Tact (Schicht 1, fremd)

**Nicht produktionsreif; nicht deployen oder mit Vermögen verwenden.** Die
nachstehende Tabelle beschreibt die beabsichtigte Umsetzung, keine nachgewiesenen
Deployments oder funktionierenden Transaktionen. Die vorhandenen Python-Tests
prüfen überwiegend Text, nicht die Ausführung der Contracts.

Mit Tact 1.6.13 und `tact --check contracts/DATEI.tact` scheitern drei der sechs
Dateien bereits einzeln an Syntax- oder Typfehlern: `bridge.tact` an `??`,
`jetton.tact` am Feld `stateInit` und `pair.tact` am unbekannten Typ
`MintAnMaster`. Die übrigen drei bestehen diese isolierte Syntax-/Typprüfung.
Dies ist **kein**
Beleg für sichere oder vollständige Vertragslogik. Insbesondere verbucht der
Pair-Entwurf Beträge, ohne Token-Ein- und Auszahlungen umzusetzen. Eine
projektweite Tact-Konfiguration und vollständige Sandbox-Transaktionstests
fehlen. Vor einem Deployment müssen Implementierung, Nachrichtenformate,
Berechtigungen, Rückabwicklung und Sicherheitsaudit vollständig geklärt werden.
Für den eigenen Pool sind 0,3 % Handelsgebühr pro Swap vorgesehen: 0,15 % des
Swap-Betrags für den Pool und 0,15 % für die SAI-Treasury. Der Pair-Entwurf
erhebt und verteilt diese Gebühr noch nicht.

Der SAI-0-ZELL-Entwurf akzeptiert Erschaffung und Wandlung nur vom
konfigurierten Admin und weist wiederverwendete IDs je Vorgangsart zurück.
Bei der Mietwandlung werden Bruchteile pro Empfänger für spätere
Wandlungen vorgetragen.
Dies ist eine vertrauensbasierte Freigabe, **kein Nachweis** einer realen
Sperrung oder Miete. Die gespeicherten IDs wachsen dauerhaft; Speicher- und
Betriebsstrategie fehlen. Eine TON-Sandbox beweist keine native Ausführung auf
einer SAI-0-Blockchain. Der Contract ist nicht für ein Deployment geeignet.

Ein Sandbox-Test prüft positive Zellzahlen und Laufzeiten sowie, ob der
eingehende Nachrichtenwert mindestens `mieteProCellTag × zellen × tage`
beträgt. Der Nachrichtenwert enthält auch Gas und ist kein Nachweis einer
vollständigen Zahlung oder Auszahlung. Eine frühere Sandbox-Prüfung zeigte,
dass der Entwurf 0,1 TON bei 10 TON Miete pro Zelle/Tag akzeptierte. Der
Contract implementiert weiterhin keine vollständige Zahlungsabwicklung,
Bereitstellung von Speicher oder Auszahlung.

Ein weiterer Sandbox-Test prüft autorisierten CELL-Mint, Transfers zwischen
den Entwurfs-Wallets sowie die Wiederherstellung der Tokenmenge bei
fehlgeschlagener Zustellung. Der CELL-Entwurf erfüllt weiterhin nicht den
TEP-74-Standard, ist nicht mit der Bridge verbunden und nicht für ein
Deployment geeignet.

Auch `jetton.tact` erfüllt TEP-74 noch nicht: Die Transfernachricht und die
Getter haben nicht die standardisierten Felder bzw. Rückgabewerte. Die
Konstante `OP_CHANGE_ADMIN = 0x7bdd97de` kollidiert zudem mit dem in
[TEP-74](https://github.com/ton-blockchain/TEPs/blob/master/text/0074-jettons-standard.md)
für `burn_notification` vorgeschlagenen Opcode. Die deklarierten Konstanten
allein setzen keine passenden Nachrichten-Op-Codes oder Nachrichtenflüsse um.

Mit Node.js 22 oder neuer lässt sich der Sandbox-Test reproduzieren:
`npm ci --prefix contracts --ignore-scripts` und `npm test --prefix contracts`.
Er baut `vermietung.tact`, `cell_token.tact` und `sai0_zell_token.tact`, nicht
die übrigen Contracts. Der festgelegte
Tact-Compiler ist eingestellt; `npm audit` meldet Sicherheitslücken in seinen
Entwicklungsabhängigkeiten. Die Testumgebung nicht für fremde, nicht
vertrauenswürdige Contract-Dateien oder mit sensiblen Daten verwenden.
`npm run check:contracts --prefix contracts` prüft lokal die Syntax und Typen
aller Tact-Dateien und endet mit Fehler, solange eine Prüfung fehlschlägt. Diese
Prüfung wird derzeit nicht automatisch in der CI ausgeführt.

Die Dateien beziehen sich auf `ReadyPlayerOneTON-SAI.md`. Der Python-Kern
(`sai/core/`) ist davon unabhängig.

| Spec (ReadyPlayerOneTON-SAI.md) | Contract | Inhalt |
|---|---|---|
| SIDE CHAIN TEIL B + E, JETTONS TEIL E2 | [`bridge.tact`](bridge.tact) | SAI 10 Bridge: Lock-Event → Mint 1:1, Burn → Unlock-Event, nur SAI 0–8 gepaart, NUR EINE Side Chain, admin für SAI 0–9, nicht USDT/GRAM |
| JETTONS TEIL B1/B2/C/G1 | [`jetton.tact`](jetton.tact) | TEP-74 Master (`op 21` Mint nur admin, `0x595f07bc` Burn-Notification, `0x7bdd97de` Change-Admin) + Wallet (`0x0f8a7ea5` Transfer, `0x178d4519` internal_transfer, Burn, Custom-Split) |
| JETTONS TEIL G2 | `jetton.tact` (Wallet) | Custom 8×12,5%-Split: `0x5f95e4a3` → 25% LOCK + 25% PRICE + 12,5% PoW + 12,5% PoS + 25% Empfänger (Basis-Punkte 2500/2500/1250/1250/2500) |
| JETTONS TEIL E1 (2.) + F | [`pair.tact`](pair.tact) | DEX-Pool: 9×USDT + 9×GRAM = 18 Pools, kein Pool für SAI 9/10, LP-Jetton = Anteil, Add/Remove/Swap mit Slippage |
| JETTONS TEIL E1 (4.), SIDE CHAIN TEIL D | [`vermietung.tact`](vermietung.tact) | Vermietungs-Contract: Cloud-Speicher an TON-Nutzer, Modi 100% \| 100% \| 50/50, Stufen Vermietung→Remieten→Revermiete (max. Stufe 4) |
| CELL TOKEN TEIL A | [`cell_token.tact`](cell_token.tact) | CELL-Entwurf mit Master + Wallet; noch nicht TEP-74-konform oder mit der Bridge verbunden |
| SAI 0 ROOT TEIL B | [`sai0_zell_token.tact`](sai0_zell_token.tact) | Eigene Token-Contracts auf SAI 0 (kein TEP-74), ZELL decimals 44 (u = 10⁻⁴⁴), 9 Zellen pro Sperrung, 12,5%-Miet-Wandlung in ewiges Eigentum |

## Zahlen aus der Spec, 1:1 im Code

| Größe | Wert | Quelle |
|---|---|---|
| Gepaarte Chains | SAI 0–8 (SAI 9/10 nicht) | SIDE CHAIN TEIL G |
| Side Chains | NUR EINE (1) | SIDE CHAIN TEIL G |
| Pools | 18 (9 USDT + 9 GRAM) | JETTONS TEIL E1/F |
| SAI-Jetton-Decimals | 9 | JETTONS TEIL D |
| ZELL-Decimals | 44 (u = 10⁻⁴⁴) | SAI 0 ROOT TEIL B |
| CELL-Base-Units | 10⁹ = 1 echte TON-Cell | CELL TOKEN TEIL A2 |
| Custom-Split | 2500/2500/1250/1250/2500 bp | JETTONS TEIL G2 |
| Mint-Gas | 0,05 GRAM | JETTONS TEIL G1 |
| Vermietungs-Modi | 100% \| 100% \| 50/50 | SIDE CHAIN TEIL D |
| Stufen | 0–4 (max. 4) | CELL TOKEN TEIL H |

## Ops (aus der Spec, JETTONS TEIL B)

| Op | Wert | Richtung |
|---|---|---|
| Mint | `21` | Admin (Bridge) → Master |
| Burn / Burn-Notification | `0x595f07bc` | Wallet ↔ Master |
| Change-Admin | `0x7bdd97de` | Admin → Master |
| Transfer | `0x0f8a7ea5` | Owner → Wallet |
| internal_transfer | `0x178d4519` | Wallet → Wallet |
| Transfer-Custom (8×12,5%) | `0x5f95e4a3` | Owner → Wallet (SAI-Erweiterung) |

## Verifikation

Die Tests in `tests/test_contracts.py` gleichen Quellen statisch gegen
ausgewählte Spec-Angaben ab. Sie kompilieren oder deployen keine Contracts und
beweisen weder vollständige Spec-Erfüllung noch funktionierende Transaktionen.
