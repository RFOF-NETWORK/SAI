# LAUF-REGISTER — jeder Befehl, der etwas zum Laufen gebracht hat

Siehe sai/core/dauerlauf.py: durchscannen → laufen lassen → abbrechen →
verbessern/erweitern → wieder laufen lassen, und so weiter und so fort.

| Zeit (UTC) | Zyklus | Befehl | Status | Dauer (ms) |
|---|---|---|---|---|
| 2026-12-12T13:04:46Z | 1 | durchscannen (`scan`) | OK | 344 |
| 2026-12-12T13:04:49Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 2846 |
| 2026-12-12T13:04:49Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 182 |
| 2026-12-12T13:04:49Z | 1 | chain_manager (`chains`) | OK | 209 |
| 2026-12-12T13:04:49Z | 1 | wert_pfad (`wert`) | OK | 185 |
| 2026-12-12T13:04:49Z | 1 | side_chain_bridge (`bridge`) | OK | 184 |
| 2026-12-12T13:04:50Z | 1 | jettons (`jettons`) | OK | 179 |
| 2026-12-12T13:04:50Z | 1 | cell_kette (`kette`) | OK | 187 |
| 2026-12-12T13:04:50Z | 1 | frontend (`ui alle`) | OK | 187 |
| 2026-12-12T13:04:50Z | 1 | charts (`charts`) | OK | 178 |
| 2026-12-12T13:04:50Z | 1 | tesserakt (`tesserakt`) | OK | 178 |
| 2026-12-12T13:04:50Z | 1 | autopilot_plan (`auto --trocken`) | OK | 196 |
| 2026-12-12T13:04:51Z | 1 | autopilot_bau (`auto`) | OK | 542 |
| 2026-12-12T13:04:51Z | 1 | qc_sektionen (`qc --trocken`) | OK | 176 |
| 2026-12-12T13:04:51Z | 1 | multi_cli_deploy (`qc`) | OK | 197 |
| 2026-12-12T13:04:52Z | 1 | jk_takt (`qc --puls 4`) | OK | 188 |
| 2026-12-12T13:04:52Z | 1 | manifest (`manifest`) | OK | 189 |
| 2026-12-12T13:04:52Z | 2 | durchscannen (`scan`) | OK | 342 |
| 2026-12-12T13:04:55Z | 2 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 2805 |
| 2026-12-12T13:04:55Z | 2 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 176 |
| 2026-12-12T13:04:55Z | 2 | chain_manager (`chains`) | OK | 181 |
| 2026-12-12T13:04:56Z | 2 | wert_pfad (`wert`) | OK | 199 |
| 2026-12-12T13:04:56Z | 2 | side_chain_bridge (`bridge`) | OK | 176 |
| 2026-12-12T13:04:56Z | 2 | jettons (`jettons`) | OK | 172 |
| 2026-12-12T13:04:56Z | 2 | cell_kette (`kette`) | OK | 180 |
| 2026-12-12T13:04:56Z | 2 | frontend (`ui alle`) | OK | 176 |
| 2026-12-12T13:04:56Z | 2 | charts (`charts`) | OK | 175 |
| 2026-12-12T13:04:57Z | 2 | tesserakt (`tesserakt`) | OK | 169 |
| 2026-12-12T13:04:57Z | 2 | autopilot_plan (`auto --trocken`) | OK | 180 |
| 2026-12-12T13:04:57Z | 2 | autopilot_bau (`auto`) | OK | 555 |
| 2026-12-12T13:04:58Z | 2 | qc_sektionen (`qc --trocken`) | OK | 171 |
| 2026-12-12T13:04:58Z | 2 | multi_cli_deploy (`qc`) | OK | 176 |
| 2026-12-12T13:04:58Z | 2 | jk_takt (`qc --puls 4`) | OK | 172 |
| 2026-12-12T13:04:58Z | 2 | manifest (`manifest`) | OK | 177 |
| 2026-12-12T13:05:32Z | 1 | durchscannen (`scan`) | OK | 340 |
| 2026-12-12T13:05:35Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 2784 |
| 2026-12-12T13:05:35Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 175 |
| 2026-12-12T13:05:35Z | 1 | chain_manager (`chains`) | OK | 191 |
| 2026-12-12T13:05:35Z | 1 | wert_pfad (`wert`) | OK | 185 |
| 2026-12-12T13:05:35Z | 1 | side_chain_bridge (`bridge`) | OK | 183 |
| 2026-12-12T13:05:36Z | 1 | jettons (`jettons`) | OK | 177 |
| 2026-12-12T13:05:36Z | 1 | cell_kette (`kette`) | OK | 179 |
| 2026-12-12T13:05:36Z | 1 | frontend (`ui alle`) | OK | 188 |
| 2026-12-12T13:05:36Z | 1 | charts (`charts`) | OK | 178 |
| 2026-12-12T13:05:36Z | 1 | tesserakt (`tesserakt`) | OK | 188 |
| 2026-12-12T13:05:37Z | 1 | autopilot_plan (`auto --trocken`) | OK | 179 |
| 2026-12-12T13:05:37Z | 1 | autopilot_bau (`auto`) | OK | 523 |
| 2026-12-12T13:05:37Z | 1 | qc_sektionen (`qc --trocken`) | OK | 175 |
| 2026-12-12T13:05:37Z | 1 | multi_cli_deploy (`qc`) | OK | 178 |
| 2026-12-12T13:05:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 175 |
| 2026-12-12T13:05:38Z | 1 | manifest (`manifest`) | OK | 190 |
| 2026-12-12T13:10:46Z | 1 | durchscannen (`scan`) | OK | 343 |
| 2026-12-12T13:10:50Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3999 |
| 2026-12-12T13:10:54Z | 1 | heilung:halten→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 4023 |
| 2026-12-12T13:10:55Z | 1 | heilung:setzen:manifest (`manifest`) | OK | 185 |
| 2026-12-12T13:10:59Z | 1 | heilung:setzen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 4029 |
| 2026-12-12T13:11:03Z | 1 | heilung:ruecksetzen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 4018 |
| 2026-12-12T13:11:07Z | 1 | heilung:kippen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3983 |
| 2026-12-12T13:11:07Z | 1 | abbruch:fallback (tests unloesbar nach 4 JK-Zustaenden, q=[0, 0, 0, 0], P=0) (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 0 |
| 2026-12-12T13:11:42Z | 1 | durchscannen (`scan`) | OK | 421 |
| 2026-12-12T13:11:46Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3914 |
| 2026-12-12T13:11:50Z | 1 | heilung:halten→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3935 |
| 2026-12-12T13:11:50Z | 1 | heilung:setzen:manifest (`manifest`) | OK | 211 |
| 2026-12-12T13:11:54Z | 1 | heilung:setzen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3935 |
| 2026-12-12T13:11:58Z | 1 | heilung:ruecksetzen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3832 |
| 2026-12-12T13:12:02Z | 1 | heilung:kippen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3996 |
| 2026-12-12T13:12:02Z | 1 | abbruch:fallback (tests unloesbar nach 4 JK-Zustaenden, q=[0, 0, 0, 0], P=0) (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 0 |
| 2026-12-12T13:12:03Z | 2 | durchscannen (`scan`) | OK | 351 |
| 2026-12-12T13:12:07Z | 2 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3965 |
| 2026-12-12T13:12:11Z | 2 | heilung:halten→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3997 |
| 2026-12-12T13:12:11Z | 2 | heilung:setzen:manifest (`manifest`) | OK | 229 |
| 2026-12-12T13:12:15Z | 2 | heilung:setzen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 4029 |
| 2026-12-12T13:12:19Z | 2 | heilung:ruecksetzen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 3976 |
| 2026-12-12T13:12:23Z | 2 | heilung:kippen→tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 4126 |
| 2026-12-12T13:12:23Z | 2 | abbruch:fallback (tests unloesbar nach 4 JK-Zustaenden, q=[0, 0, 0, 0], P=0) (`/usr/local/bin/python3 -m unittest discover -s tests`) | FEHLER | 0 |
| 2026-12-12T13:12:50Z | 1 | durchscannen (`scan`) | OK | 371 |
| 2026-12-12T13:12:54Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 3926 |
| 2026-12-12T13:12:54Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 188 |
| 2026-12-12T13:12:54Z | 1 | chain_manager (`chains`) | OK | 185 |
| 2026-12-12T13:12:55Z | 1 | wert_pfad (`wert`) | OK | 194 |
| 2026-12-12T13:12:55Z | 1 | side_chain_bridge (`bridge`) | OK | 196 |
| 2026-12-12T13:12:55Z | 1 | jettons (`jettons`) | OK | 188 |
| 2026-12-12T13:12:55Z | 1 | cell_kette (`kette`) | OK | 190 |
| 2026-12-12T13:12:55Z | 1 | frontend (`ui alle`) | OK | 201 |
| 2026-12-12T13:12:56Z | 1 | charts (`charts`) | OK | 197 |
| 2026-12-12T13:12:56Z | 1 | tesserakt (`tesserakt`) | OK | 188 |
| 2026-12-12T13:12:56Z | 1 | autopilot_plan (`auto --trocken`) | OK | 195 |
| 2026-12-12T13:12:57Z | 1 | autopilot_bau (`auto`) | OK | 554 |
| 2026-12-12T13:12:57Z | 1 | qc_sektionen (`qc --trocken`) | OK | 185 |
| 2026-12-12T13:12:57Z | 1 | multi_cli_deploy (`qc`) | OK | 187 |
| 2026-12-12T13:12:57Z | 1 | jk_takt (`qc --puls 4`) | OK | 190 |
| 2026-12-12T13:12:57Z | 1 | manifest (`manifest`) | OK | 193 |
| 2026-12-12T13:12:58Z | 2 | durchscannen (`scan`) | OK | 361 |
| 2026-12-12T13:13:02Z | 2 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 3996 |
| 2026-12-12T13:13:02Z | 2 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 202 |
| 2026-12-12T13:13:02Z | 2 | chain_manager (`chains`) | OK | 185 |
| 2026-12-12T13:13:02Z | 2 | wert_pfad (`wert`) | OK | 193 |
| 2026-12-12T13:13:03Z | 2 | side_chain_bridge (`bridge`) | OK | 183 |
| 2026-12-12T13:13:03Z | 2 | jettons (`jettons`) | OK | 236 |
| 2026-12-12T13:13:03Z | 2 | cell_kette (`kette`) | OK | 207 |
| 2026-12-12T13:13:03Z | 2 | frontend (`ui alle`) | OK | 188 |
| 2026-12-12T13:13:03Z | 2 | charts (`charts`) | OK | 190 |
| 2026-12-12T13:13:04Z | 2 | tesserakt (`tesserakt`) | OK | 206 |
| 2026-12-12T13:13:04Z | 2 | autopilot_plan (`auto --trocken`) | OK | 178 |
| 2026-12-12T13:13:04Z | 2 | autopilot_bau (`auto`) | OK | 542 |
| 2026-12-12T13:13:04Z | 2 | qc_sektionen (`qc --trocken`) | OK | 171 |
| 2026-12-12T13:13:05Z | 2 | multi_cli_deploy (`qc`) | OK | 208 |
| 2026-12-12T13:13:05Z | 2 | jk_takt (`qc --puls 4`) | OK | 184 |
| 2026-12-12T13:13:05Z | 2 | manifest (`manifest`) | OK | 197 |
| 2026-12-12T13:25:52Z | 1 | durchscannen (`scan`) | OK | 327 |
| 2026-12-12T13:25:56Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 3956 |
| 2026-12-12T13:25:56Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 184 |
| 2026-12-12T13:25:56Z | 1 | chain_manager (`chains`) | OK | 185 |
| 2026-12-12T13:25:56Z | 1 | wert_pfad (`wert`) | OK | 177 |
| 2026-12-12T13:25:57Z | 1 | side_chain_bridge (`bridge`) | OK | 199 |
| 2026-12-12T13:25:57Z | 1 | historie (`historie`) | OK | 287 |
| 2026-12-12T13:25:57Z | 1 | jettons (`jettons`) | OK | 179 |
| 2026-12-12T13:25:57Z | 1 | cell_kette (`kette`) | OK | 175 |
| 2026-12-12T13:25:57Z | 1 | frontend (`ui alle`) | OK | 177 |
| 2026-12-12T13:25:58Z | 1 | charts (`charts`) | OK | 183 |
| 2026-12-12T13:25:58Z | 1 | tesserakt (`tesserakt`) | OK | 195 |
| 2026-12-12T13:25:58Z | 1 | autopilot_plan (`auto --trocken`) | OK | 183 |
| 2026-12-12T13:25:59Z | 1 | autopilot_bau (`auto`) | OK | 541 |
| 2026-12-12T13:25:59Z | 1 | qc_sektionen (`qc --trocken`) | OK | 196 |
| 2026-12-12T13:25:59Z | 1 | multi_cli_deploy (`qc`) | OK | 192 |
| 2026-12-12T13:25:59Z | 1 | jk_takt (`qc --puls 4`) | OK | 234 |
| 2026-12-12T13:25:59Z | 1 | manifest (`manifest`) | OK | 175 |
