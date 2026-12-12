# Contracts — Tact (Schicht 1, fremd)

Umsetzung der ReadyPlayerOneTON-SAI.md: die echten Contracts auf TON. Der Python-Kern (`sai/core/`) bleibt unabhängig (stdlib-only); hier liegt die **fremde** Seite der Dualität (Schicht 1 fremd: Tact), angebunden über die Spec — der Kern importiert nie Tact direkt.

| Spec (ReadyPlayerOneTON-SAI.md) | Contract | Inhalt |
|---|---|---|
| SIDE CHAIN TEIL B + E, JETTONS TEIL E2 | [`bridge.tact`](bridge.tact) | SAI 10 Bridge: Lock-Event → Mint 1:1, Burn → Unlock-Event, nur SAI 0–8 gepaart, NUR EINE Side Chain, admin für SAI 0–9, nicht USDT/GRAM |
| JETTONS TEIL B1/B2/C/G1 | [`jetton.tact`](jetton.tact) | TEP-74 Master (`op 21` Mint nur admin, `0x595f07bc` Burn-Notification, `0x7bdd97de` Change-Admin) + Wallet (`0x0f8a7ea5` Transfer, `0x178d4519` internal_transfer, Burn, Custom-Split) |
| JETTONS TEIL G2 | `jetton.tact` (Wallet) | Custom 8×12,5%-Split: `0x5f95e4a3` → 25% LOCK + 25% PRICE + 12,5% PoW + 12,5% PoS + 25% Empfänger (Basis-Punkte 2500/2500/1250/1250/2500) |
| JETTONS TEIL E1 (2.) + F | [`pair.tact`](pair.tact) | DEX-Pool: 9×USDT + 9×GRAM = 18 Pools, kein Pool für SAI 9/10, LP-Jetton = Anteil, Add/Remove/Swap mit Slippage |
| JETTONS TEIL E1 (4.), SIDE CHAIN TEIL D | [`vermietung.tact`](vermietung.tact) | Vermietungs-Contract: Cloud-Speicher an TON-Nutzer, Modi 100% \| 100% \| 50/50, Stufen Vermietung→Remieten→Revermiete (max. Stufe 4) |
| CELL TOKEN TEIL A | [`cell_token.tact`](cell_token.tact) | CELL Master + Wallet (TEP-74), decimals 9, 1 CELL = 10⁹ base units = 1 echte TON-Cell, nicht gepaart, Mint nur Bridge |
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

Die Tests in `tests/test_contracts.py` gleichen jeden Contract statisch gegen die Spec ab (Ops, Split-Konstanten, Decimals, Paar-Regeln, Stufen, Modi) und laufen in der CI. Bauen/Deployen erfolgt extern mit dem Tact-Toolchain (`tact build`, Migrator) — das Repo hält den Contract-Code 1:1 nach der Spec.
