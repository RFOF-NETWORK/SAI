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
| 2026-12-12T13:33:48Z | 1 | durchscannen (`scan`) | OK | 345 | i-2b8491d706a9 | 2b8491d706a92a8a696630e7e95adc7e324e0ac4a9ecd5d58ce1037795fbfaf0 |
| 2026-12-12T13:33:52Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 4479 | i-b8bcfc03e4c1 | b8bcfc03e4c1eb45d0be2912f75d76a6058492d47b8de0ade28f46ef35f7fdbe |
| 2026-12-12T13:33:52Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 177 | i-ca5d0c2b99df | ca5d0c2b99df688904f944625cfa9db0686132bc3075b86b665dfd6e2d824eb1 |
| 2026-12-12T13:33:53Z | 1 | chain_manager (`chains`) | OK | 224 | i-494fe6a63431 | 494fe6a63431f02feb017e9238d6174a1575914b9b2029e57f95ef98552296c9 |
| 2026-12-12T13:33:53Z | 1 | wert_pfad (`wert`) | OK | 184 | i-d18b90986004 | d18b909860049cac164e4ab70f89bd6defc144ac2b5dd5b2696662d3acbd7632 |
| 2026-12-12T13:33:53Z | 1 | side_chain_bridge (`bridge`) | OK | 183 | i-7e85b27667f7 | 7e85b27667f7b5322d1582d03e35494d258504962ec33d41277df61f031a91a9 |
| 2026-12-12T13:33:53Z | 1 | historie (`historie`) | OK | 470 | i-05222848116d | 05222848116d4db957bf6b7b9224e7ae90dc50765fbe23dc5809411b7d9256bc |
| 2026-12-12T13:33:54Z | 1 | jettons (`jettons`) | OK | 179 | i-88a3b25c3510 | 88a3b25c3510b019f366176eba5ae67880d7bf9467752ff00ead622fbb120899 |
| 2026-12-12T13:33:54Z | 1 | cell_kette (`kette`) | OK | 185 | i-669b1af2979b | 669b1af2979b72809e39d4f36e878ec7dac02db0dbd2acd1957d35909d763cce |
| 2026-12-12T13:33:54Z | 1 | frontend (`ui alle`) | OK | 176 | i-d258ecd8d122 | d258ecd8d1229b78497b05923c03bef9f8cf9170a82d7c986c8aa4c2ba8edce3 |
| 2026-12-12T13:33:54Z | 1 | charts (`charts`) | OK | 175 | i-1b9dc7aaa13f | 1b9dc7aaa13f3c1e9e5e6820ed21d0f76d61524f7625636c49dd2fd8364671d1 |
| 2026-12-12T13:33:54Z | 1 | tesserakt (`tesserakt`) | OK | 170 | i-0548e8f900f3 | 0548e8f900f3f1629d8bc3195ab416e9d6dde7a93665d54f08ebf911cd2aa746 |
| 2026-12-12T13:33:55Z | 1 | autopilot_plan (`auto --trocken`) | OK | 191 | i-166e32d6b78f | 166e32d6b78f300a1567fc96529aa0f4989c2e74ad12b57afe123fa1071e702a |
| 2026-12-12T13:33:55Z | 1 | autopilot_bau (`auto`) | OK | 532 | i-ebf9894f7120 | ebf9894f712047edbba3279b8a9839640879dfa4cabf74f315076a7699a7d370 |
| 2026-12-12T13:33:55Z | 1 | qc_sektionen (`qc --trocken`) | OK | 179 | i-5808c2b399e1 | 5808c2b399e17e72e115b891c9b03af087e51786d47fe4db39cdf2949a02a430 |
| 2026-12-12T13:33:55Z | 1 | multi_cli_deploy (`qc`) | OK | 183 | i-71d9f2a1a887 | 71d9f2a1a8871c9d462e7630e63e9c41f756ae627fb862f70690716f0ee7bf74 |
| 2026-12-12T13:33:56Z | 1 | jk_takt (`qc --puls 4`) | OK | 193 | i-f06e69da0fda | f06e69da0fda2ed3e971025abf42ebc13b3a7f99cf11bf57725ddd4826db43ff |
| 2026-12-12T13:33:56Z | 1 | manifest (`manifest`) | OK | 185 | i-8c9644b37bda | 8c9644b37bda59612a15ae85e0802c3da776efa64cbb8330c857883a2c10eedb |
| 2026-12-12T13:41:18Z | 1 | durchscannen (`scan`) | OK | 360 | i-0e9c9fe893fe | 0e9c9fe893fe77a8bc2f642c83b830b645d2c6b90211e22878edcc7e4ddbf5e3 |
| 2026-12-12T13:41:23Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 4393 | i-1a6d85af5338 | 1a6d85af53383fa4ca33cb81d4a89fdc6cc7eac866d84d1f7c5fbe008f68b776 |
| 2026-12-12T13:41:23Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 179 | i-ba638ac9c28b | ba638ac9c28b35e6b86c7cd6761b4b73051fadb947bb1dbcfab100c661015e63 |
| 2026-12-12T13:41:23Z | 1 | chain_manager (`chains`) | OK | 179 | i-b0ffb7e09792 | b0ffb7e0979248cefad409dc4f4588297453ce6dd75e49d538638ec8ab45be32 |
| 2026-12-12T13:41:23Z | 1 | wert_pfad (`wert`) | OK | 181 | i-8329ce7f1581 | 8329ce7f15818eb5ef3131c5e6b650c6f6ee01bff714d17f2d2db9e160dd7b64 |
| 2026-12-12T13:41:23Z | 1 | side_chain_bridge (`bridge`) | OK | 179 | i-08566e75fe9a | 08566e75fe9a314f2d6d483043b70f16fa31731796a6102f478b4bcf39388c9d |
| 2026-12-12T13:41:24Z | 1 | historie (`historie`) | OK | 506 | i-53809e4c81ef | 53809e4c81ef3dc9545cb6994b4eb7492fb40cdc2afa0832dd833f2fa0fb2b5a |
| 2026-12-12T13:41:24Z | 1 | verzahnung (`verzahnung`) | OK | 243 | i-7aa283f8b528 | 7aa283f8b528b1c87944545481c1fe7fa7c547669e306e7d9e5fe81d2d7b98ce |
| 2026-12-12T13:41:24Z | 1 | seiten_status (`seiten`) | OK | 181 | i-bec78f881141 | bec78f881141208fe54ea4828808a1d7e75c067a28411e75f2594f61532d1249 |
| 2026-12-12T13:41:25Z | 1 | jettons (`jettons`) | OK | 179 | i-07687827e2d5 | 07687827e2d522c81c7a3ffd7cf53b875127414942e9d5d303424f2544a1ce5a |
| 2026-12-12T13:41:25Z | 1 | cell_kette (`kette`) | OK | 189 | i-2e9877f4c7fc | 2e9877f4c7fcfbeb2649ce294abecbd46f64a89b0feae91857d15eae516e3266 |
| 2026-12-12T13:41:25Z | 1 | frontend (`ui alle`) | OK | 180 | i-95e0f8f29701 | 95e0f8f297014486c86c65e5ed3a51f3b14fdfac750a4ce4757a35fa426d32e7 |
| 2026-12-12T13:41:25Z | 1 | charts (`charts`) | OK | 188 | i-7b0f2a8abb9f | 7b0f2a8abb9f6505d11ca0f566b36765a25d02ff0916550097cad56700c2fe50 |
| 2026-12-12T13:41:25Z | 1 | tesserakt (`tesserakt`) | OK | 198 | i-a9feb8d5c2a0 | a9feb8d5c2a0e16aff4c4a0b02b86b48a0402b6785015a40a65dfaba4af4ba3e |
| 2026-12-12T13:41:26Z | 1 | autopilot_plan (`auto --trocken`) | OK | 202 | i-e569983e418f | e569983e418f907c22ac0eec06fc30fa52af318476632300d56a9200fa8c5c36 |
| 2026-12-12T13:41:26Z | 1 | autopilot_bau (`auto`) | OK | 582 | i-38ab41103a27 | 38ab41103a27b78dbc5fda8713ac835466b41b7433d5ae51d1aae5497a537053 |
| 2026-12-12T13:41:26Z | 1 | qc_sektionen (`qc --trocken`) | OK | 189 | i-25be69652de4 | 25be69652de480590eac0572b165f1c91cbcba2fadd59c42bab164a1a6f762a3 |
| 2026-12-12T13:41:26Z | 1 | multi_cli_deploy (`qc`) | OK | 197 | i-41efe16848b3 | 41efe16848b306788ce5e9002519c95a6d1378dd1855c9308db8f3a8fa150070 |
| 2026-12-12T13:41:27Z | 1 | jk_takt (`qc --puls 4`) | OK | 184 | i-a0542dc67650 | a0542dc6765067b426ed3691885bd770917b718eed6a347c448ab97977185587 |
| 2026-12-12T13:41:27Z | 1 | manifest (`manifest`) | OK | 189 | i-40e7dec14fd6 | 40e7dec14fd61d0ae9be887c83c1aa928b1645c8a645f41e9c7e5da75bc70682 |
| 2026-12-12T13:53:01Z | 1 | durchscannen (`scan`) | OK | 376 | i-946d38ccd710 | 946d38ccd710e099d60bac2b2cb677d73f6b31beee1bf2f032166abd0764b611 |
| 2026-12-12T13:53:05Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 4433 | i-c7eb28ffe417 | c7eb28ffe4170a33770fa88db978028c8516bc23a7a882a68b81bb0d77bec1f8 |
| 2026-12-12T13:53:05Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 185 | i-104f13363352 | 104f13363352616cf7cc8fe9b7cc82ba765636038d0b6d5fd9fbcdbcb8a597d9 |
| 2026-12-12T13:53:06Z | 1 | chain_manager (`chains`) | OK | 187 | i-2c36b22dd214 | 2c36b22dd2143dbb28299edc96318c0df7c230c672c21d48e3733da0723d66e7 |
| 2026-12-12T13:53:06Z | 1 | wert_pfad (`wert`) | OK | 184 | i-7f95b88e9aec | 7f95b88e9aec4d0cfed17c17c833885282c743dcb5552ef17a0ea02750508bc0 |
| 2026-12-12T13:53:06Z | 1 | side_chain_bridge (`bridge`) | OK | 182 | i-c5d49ca66f49 | c5d49ca66f496748789e928d34ab888432d19a0276bcf945850c92299a45711d |
| 2026-12-12T13:53:06Z | 1 | historie (`historie`) | OK | 533 | i-2e2ff4555989 | 2e2ff45559898506d4988f1aea761e4b64288a31c3138b6aa683ba3ebc2c80b4 |
| 2026-12-12T13:53:07Z | 1 | verzahnung (`verzahnung`) | OK | 247 | i-f4db2e6cf1c7 | f4db2e6cf1c7bfdfbdd069a17f90340ac35337a580af46269fc414f3e9455b44 |
| 2026-12-12T13:53:07Z | 1 | seiten_status (`seiten`) | OK | 186 | i-cbcec21c55ce | cbcec21c55ce3f1814cad9065e5f13aa0b5e0c93d8de8e0c77acd40fca3ceeba |
| 2026-12-12T13:53:07Z | 1 | jettons (`jettons`) | OK | 180 | i-24a4b4b7d7ba | 24a4b4b7d7ba8c2eae98c822958a99f4fd044ac74f02008a7604e53de912e1ca |
| 2026-12-12T13:53:07Z | 1 | cell_kette (`kette`) | OK | 184 | i-045dba56ccd7 | 045dba56ccd7298321c69a7a0b551cd3db98d969ea0610a103426d4766abea20 |
| 2026-12-12T13:53:07Z | 1 | frontend (`ui alle`) | OK | 194 | i-00ce758c6408 | 00ce758c64083af66d729dc5dc1dd162423f17f353d1b58520e8b96adbe8193b |
| 2026-12-12T13:53:08Z | 1 | charts (`charts`) | OK | 186 | i-5fe2c13d0dc5 | 5fe2c13d0dc58f18b520e625090adc7ae5c7867c97805b1c55b40e77e78391c8 |
| 2026-12-12T13:53:08Z | 1 | tesserakt (`tesserakt`) | OK | 185 | i-6eac7fc6d66d | 6eac7fc6d66dfc5717755e7dd27b08c9a144fe1049d0cf68481ebe6c639a0f8d |
| 2026-12-12T13:53:08Z | 1 | autopilot_plan (`auto --trocken`) | OK | 189 | i-b65140559747 | b65140559747c92526a0b4be1650adde70df4771796f1630fed2bfe2982a17da |
| 2026-12-12T13:53:09Z | 1 | autopilot_bau (`auto`) | OK | 544 | i-c227ac1a2c37 | c227ac1a2c37a873da9a8d421ccc571b46578b3669672021959dbb06ea536f08 |
| 2026-12-12T13:53:09Z | 1 | qc_sektionen (`qc --trocken`) | OK | 206 | i-a746f2708576 | a746f270857683aa29dd5bfb44de13d9487b14b1f0e7eb543d8555fcc9c863a6 |
| 2026-12-12T13:53:09Z | 1 | multi_cli_deploy (`qc`) | OK | 199 | i-87bc8eb4f456 | 87bc8eb4f456c80fa2ae8813221cf224fd94f4093d489d03deb2e18d33a54467 |
| 2026-12-12T13:53:09Z | 1 | jk_takt (`qc --puls 4`) | OK | 187 | i-59d75426fcf0 | 59d75426fcf0acd342b22068bf1ce24b06bf181c768fe0faaac246b580062d44 |
| 2026-12-12T13:53:09Z | 1 | manifest (`manifest`) | OK | 187 | i-13a0cce80aaf | 13a0cce80aafa91e2d157c09d2ceb806fedc750e5e7bab5476e032afb4f2f7a1 |
| 2026-12-12T14:09:17Z | 1 | durchscannen (`scan`) | OK | 367 | i-4f4569b4c959 | 4f4569b4c959ac42979de35de56a6d08fd8e1f502b33aba0bb2bfaf4dfd407ed |
| 2026-12-12T14:09:22Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 4466 | i-3b2c2f41b20e | 3b2c2f41b20e4b486d34a885f06d56292cf2db1af81fa6aab726816876f37f95 |
| 2026-12-12T14:09:22Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 190 | i-1e5d7d05629e | 1e5d7d05629e3929d9e8f07da504882bd2df072da46eb0efeeefb3ba447a886e |
| 2026-12-12T14:09:22Z | 1 | chain_manager (`chains`) | OK | 188 | i-174e7b8ed717 | 174e7b8ed7176fe5c550271ad7f2fc038d4ab9bfb5e1161a84c401e9e14e16a8 |
| 2026-12-12T14:09:22Z | 1 | wert_pfad (`wert`) | OK | 181 | i-227cf1889b1c | 227cf1889b1cc1695fd2df59338e49a56dbd1e0c3b1aa93a77d751e7c6204f63 |
| 2026-12-12T14:09:22Z | 1 | side_chain_bridge (`bridge`) | OK | 190 | i-e2664d7848be | e2664d7848beed708b81e094c5cb43992d2ef565ff259a1bec4859b37cd336f0 |
| 2026-12-12T14:09:23Z | 1 | historie (`historie`) | OK | 503 | i-25de191fbe59 | 25de191fbe59f2898eb5592d0be2ec28914bf77c9346676056026ef1aa51f6ab |
| 2026-12-12T14:09:23Z | 1 | verzahnung (`verzahnung`) | OK | 241 | i-9a1d86641967 | 9a1d86641967bebfdc371125ed89ae66c37bd77b80665e872d2134e8c99a1fbf |
| 2026-12-12T14:09:23Z | 1 | seiten_status (`seiten`) | OK | 189 | i-3f254b2f1233 | 3f254b2f12333b8674a4e67f705fb5d59f0f18ce0155a86844ea84b510b8e851 |
| 2026-12-12T14:09:24Z | 1 | jettons (`jettons`) | OK | 191 | i-f0b9a747c6b5 | f0b9a747c6b58871cb0682deec60df787e5aec700adf15898b46a9bdfcc8a6dc |
| 2026-12-12T14:09:24Z | 1 | cell_kette (`kette`) | OK | 185 | i-a5aa48c369de | a5aa48c369de5eae5167677f3e394285914590013fa7db2a3cae0012c574a594 |
| 2026-12-12T14:09:24Z | 1 | frontend (`ui alle`) | OK | 182 | i-598829bb7fc0 | 598829bb7fc0253008b85d65bf2669ccbbb2dd4542c3e71947478b66b4b856b9 |
| 2026-12-12T14:09:24Z | 1 | charts (`charts`) | OK | 187 | i-a877ae620d0e | a877ae620d0e2a4ca9efa5c738ac01762f98e141c6ddba0adf113efc54e7a4cc |
| 2026-12-12T14:09:24Z | 1 | tesserakt (`tesserakt`) | OK | 207 | i-f3a312936809 | f3a31293680922f1a61c91bc84ea27785a9abadb3b6fe8bdf439633fca9c7597 |
| 2026-12-12T14:09:24Z | 1 | autopilot_plan (`auto --trocken`) | OK | 190 | i-c64b010a382b | c64b010a382bcfbcd52ca2a8518e348d93c56c9d2f69fb7849a67feb4d347a6a |
| 2026-12-12T14:09:25Z | 1 | autopilot_bau (`auto`) | OK | 569 | i-06fc9d79f12f | 06fc9d79f12f3fab2d621466bc862ec5671297408ae97a23d7073be70858128a |
| 2026-12-12T14:09:25Z | 1 | qc_sektionen (`qc --trocken`) | OK | 183 | i-9fa389803dd5 | 9fa389803dd5bff116a493e32094aff8ea86c56d7ce99e73f20a4213588eb32d |
| 2026-12-12T14:09:25Z | 1 | multi_cli_deploy (`qc`) | OK | 198 | i-ccb69632200c | ccb69632200c15d166e1011b7a3f88ebb94a92cdca6dccb585eeb707d8e76496 |
| 2026-12-12T14:09:26Z | 1 | jk_takt (`qc --puls 4`) | OK | 212 | i-fa747b5f6b95 | fa747b5f6b95bea9ced29c89b1d955342db7b085c1cd34ed5a22924086f375f0 |
| 2026-12-12T14:09:26Z | 1 | manifest (`manifest`) | OK | 192 | i-03d33290b56c | 03d33290b56c448570002c778773047960cce51f9046c9f40c43bc38762cbd2f |
| 2026-12-12T14:19:59Z | 1 | durchscannen (`scan`) | OK | 367 | i-3a3d8b3c80a7 | 3a3d8b3c80a70e303fd7a493a5cfeddb261f50880b882a2dd97aca8712ee539a |
| 2026-12-12T14:20:03Z | 1 | tests (`/usr/local/bin/python3 -m unittest discover -s tests`) | OK | 4438 | i-a6ded5c69be2 | a6ded5c69be2e184574e457d5079f6e37c850950a1b09db050535b327c8cca88 |
| 2026-12-12T14:20:03Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 179 | i-0e2f99b9d160 | 0e2f99b9d1607db3403568bebc0980664509d1fa6afa56571351a9dc5726a0f1 |
| 2026-12-12T14:20:03Z | 1 | chain_manager (`chains`) | OK | 195 | i-efe1eba0ec14 | efe1eba0ec145757893aef32cf106caf869038d4cbd4187991314891987d3109 |
| 2026-12-12T14:20:04Z | 1 | wert_pfad (`wert`) | OK | 247 | i-a8d37feef501 | a8d37feef5014e85a63567315e092ecda66ea1cfb2bc473cfdbb65b94cd5021c |
| 2026-12-12T14:20:04Z | 1 | side_chain_bridge (`bridge`) | OK | 188 | i-f3f0dd3e4511 | f3f0dd3e451166e77aa8d106348c727042b20e28350cdc790629f13ad639620b |
| 2026-12-12T14:20:04Z | 1 | historie (`historie`) | OK | 502 | i-af0d1d99f4fe | af0d1d99f4feee8ea2cacbdfa7306ec2734483dcd1ad2b1ad5edce5d89e9b078 |
| 2026-12-12T14:20:05Z | 1 | verzahnung (`verzahnung`) | OK | 241 | i-ae6279cb294c | ae6279cb294caa381555dba1dbf62141ebce1069c2a12decfe1f556d12ae84e0 |
| 2026-12-12T14:20:05Z | 1 | seiten_status (`seiten`) | OK | 185 | i-a895410dc189 | a895410dc1897698ba64615b800166c2324c05d0f33ad75e4723f6b27bc50a27 |
| 2026-12-12T14:20:05Z | 1 | jettons (`jettons`) | OK | 184 | i-6d4e22481b55 | 6d4e22481b55e862bd2ab13cd7938a8c61a2f284063414eb63cad0c85d3b4655 |
| 2026-12-12T14:20:05Z | 1 | cell_kette (`kette`) | OK | 190 | i-e25bfdce5914 | e25bfdce5914f8aaf742c0deb05acab78194659072d99111d7daa54c8bd2b4a1 |
| 2026-12-12T14:20:05Z | 1 | frontend (`ui alle`) | OK | 198 | i-943848c27577 | 943848c27577fbd66777b25fdb0c6595b52552e3fda431910d290e01bee6b2ef |
| 2026-12-12T14:20:06Z | 1 | charts (`charts`) | OK | 186 | i-57488a9fe8fb | 57488a9fe8fbe93613fe54b8f83535073c845f33061b4f6583d724727903f541 |
| 2026-12-12T14:20:06Z | 1 | tesserakt (`tesserakt`) | OK | 206 | i-5eec70b9de38 | 5eec70b9de382ee64a0bd34b9820b8d9127ce52019d74e0b7fb97cab41e43213 |
| 2026-12-12T14:20:06Z | 1 | autopilot_plan (`auto --trocken`) | OK | 208 | i-823be27cddbd | 823be27cddbd2f64b2534364cf071f1fb29cae2e0d9b849027f94d73a806e386 |
| 2026-12-12T14:20:06Z | 1 | autopilot_bau (`auto`) | OK | 556 | i-72808c125d51 | 72808c125d5107df9a0ccdb35f61c71811e18b532edfd895397971189b2dfa32 |
| 2026-12-12T14:20:07Z | 1 | qc_sektionen (`qc --trocken`) | OK | 189 | i-f8504bfef99c | f8504bfef99c67fd948ae488dd5e53ed262e4dfa22717b945d2860a167a00ac6 |
| 2026-12-12T14:20:07Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 238 | i-13951dbbcab0 | 13951dbbcab0ace4abf45f7c4905116f329c684089c1fbc9af5db55ebcf2c2dd |
| 2026-12-12T14:20:07Z | 1 | multi_cli_deploy (`qc`) | OK | 196 | i-8918fa381e2d | 8918fa381e2db143d11e9d539f91e7bc51de691289814a34b7de37a19c2c9dad |
| 2026-12-12T14:20:07Z | 1 | jk_takt (`qc --puls 4`) | OK | 186 | i-446ded50db94 | 446ded50db94f1953aa60b543cf3dc51d5c6246eed13f3d5fb43934b3b5398af |
| 2026-12-12T14:20:07Z | 1 | manifest (`manifest`) | OK | 193 | i-f27be77c2377 | f27be77c23772306e435aeb872350ec9bae8c3d92f5ed4b51b305bd7a0e97e6d |
| 2026-12-12T14:51:50Z | 1 | durchscannen (`scan`) | OK | 372 | i-04ee780c6e55 | 04ee780c6e55312a739b4bdc18f5aa9f80913a12d7f41ea919b49e892b22e287 |
| 2026-12-12T14:51:55Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 4506 | i-97b4328452d8 | 97b4328452d820da492a038e6efb442849fb9120195ddd5c3c5c2a781edee747 |
| 2026-12-12T14:51:55Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 200 | i-e31e983a7e0d | e31e983a7e0d119b3c5635e693d449dbeaa877441ab01e32a96077a7e7cd1b98 |
| 2026-12-12T14:51:55Z | 1 | chain_manager (`chains`) | OK | 188 | i-582c74d92c80 | 582c74d92c80619f16f105780debba1ffeba36feb73983baa84727bb91acd793 |
| 2026-12-12T14:51:55Z | 1 | wert_pfad (`wert`) | OK | 191 | i-e0ba01482680 | e0ba0148268024d081bc5404afd5363c9770f04ab391c5bd9e0f5d6e08dcdd3d |
| 2026-12-12T14:51:56Z | 1 | side_chain_bridge (`bridge`) | OK | 196 | i-f0b4842e4320 | f0b4842e432012b34c58cf4b99ac0dd88da20c3bf8e31be672f0a19454aa6f2e |
| 2026-12-12T14:51:56Z | 1 | bridge_kette (`bridgekette`) | OK | 203 | i-a7b43be55637 | a7b43be5563739abf5aa6916674ef4a673b2129519fdb0e367e718f13b9d8e6f |
| 2026-12-12T14:51:56Z | 1 | historie (`historie`) | OK | 514 | i-76ee70695ed4 | 76ee70695ed4fa7bd258be42d5864603c93aa8349c6a7dcd3b590689d2e29e25 |
| 2026-12-12T14:51:57Z | 1 | verzahnung (`verzahnung`) | OK | 270 | i-1e80ed132862 | 1e80ed1328626998fb5a770c8eee7642d0cb740403adabbcaf04879f3b069c72 |
| 2026-12-12T14:51:57Z | 1 | seiten_status (`seiten`) | OK | 186 | i-24efdff65e36 | 24efdff65e36666d4756f36e0e6c19b554a492e17af76aaa67903e7ed085dfed |
| 2026-12-12T14:51:57Z | 1 | jettons (`jettons`) | OK | 174 | i-297d4debe6f2 | 297d4debe6f2f81d9313254682327cb90a6977b7a5dd3741bdb86cd976109676 |
| 2026-12-12T14:51:57Z | 1 | cell_kette (`kette`) | OK | 200 | i-53c221c97581 | 53c221c97581eb1b448ef34c56c9aeea55bae9807d615bafb862a187b08d1786 |
| 2026-12-12T14:51:57Z | 1 | frontend (`ui alle`) | OK | 190 | i-334e40719357 | 334e40719357ccd76042580856975d5b7f87460cd47cc8e8a0b213179b0d341f |
| 2026-12-12T14:51:57Z | 1 | charts (`charts`) | OK | 191 | i-6762f653d66d | 6762f653d66dcfad007f27bcbab5e2db92bfa24aaf3061b49352e680805b6d69 |
| 2026-12-12T14:51:58Z | 1 | tesserakt (`tesserakt`) | OK | 187 | i-1916f2a7b5b4 | 1916f2a7b5b4bd74b405d443a5835ebcec473adf564322e4826a0b52b90a7005 |
| 2026-12-12T14:51:58Z | 1 | autopilot_plan (`auto --trocken`) | OK | 185 | i-c7b51c7f1ec2 | c7b51c7f1ec2c3eea70c336fc946888ca04747e3c551781759b597479fe9aace |
| 2026-12-12T14:51:58Z | 1 | autopilot_bau (`auto`) | OK | 562 | i-dbfe42e1743f | dbfe42e1743f2d6af1b92fdb16fbd92a0b85dac1ea2a211abe7d0e8f5c5b65df |
| 2026-12-12T14:51:59Z | 1 | qc_sektionen (`qc --trocken`) | OK | 186 | i-5015e89eaae8 | 5015e89eaae898d285ce7bb442dd5a99d32d16f09e594f973540cded5b441b63 |
| 2026-12-12T14:51:59Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 233 | i-3af3d97d1d83 | 3af3d97d1d836235e666c55999147583d0472db3a1c998a430da8af241af711a |
| 2026-12-12T14:51:59Z | 1 | multi_cli_deploy (`qc`) | OK | 205 | i-46c4d5f88054 | 46c4d5f8805455555f33f92823552a86e802b1b65b94a93013315078e9ff8c21 |
| 2026-12-12T14:51:59Z | 1 | jk_takt (`qc --puls 4`) | OK | 208 | i-6c19e13ca19c | 6c19e13ca19cc18d7240fa81159a9519c50b094d7de7651596d52d313599bb56 |
| 2026-12-12T14:51:59Z | 1 | manifest (`manifest`) | OK | 206 | i-b43362ecc2cd | b43362ecc2cdc53c946caad40f15a5ab24b4820f30efdb24aa117f94d2a34245 |
| 2026-12-12T14:59:30Z | 1 | durchscannen (`scan`) | OK | 391 | i-0ac14d8fda39 | 0ac14d8fda391c2a6f6e60dfa096ae5e27a82fc7b4e39f6a5b0c5bd235846415 |
| 2026-12-12T14:59:35Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 4537 | i-2f0b2ca42303 | 2f0b2ca42303bb546a979c3513b72540c04e43975aa563ed3d9e6a04b71d0cc9 |
| 2026-12-12T14:59:35Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 196 | i-16a4715a3f01 | 16a4715a3f01d398d7a95dac7f27fe541fb837947415eb44f032300e06f637d3 |
| 2026-12-12T14:59:35Z | 1 | chain_manager (`chains`) | OK | 200 | i-ab55f85fdcb3 | ab55f85fdcb36d4cf4d33f70955718a48ed1cabea52224a8e1648650ed403e7b |
| 2026-12-12T14:59:36Z | 1 | wert_pfad (`wert`) | OK | 192 | i-14ee9eb4c8bc | 14ee9eb4c8bc48ed53b2b81c7258a1a47cea5ee2bcb3df68998d80f7dd165c9b |
| 2026-12-12T14:59:36Z | 1 | side_chain_bridge (`bridge`) | OK | 186 | i-4f0461c804c0 | 4f0461c804c087f46c5a74dcf465679a85ef1cf9d62e30a7b5c8694ff894377a |
| 2026-12-12T14:59:36Z | 1 | bridge_kette (`bridgekette`) | OK | 197 | i-b6f72c65ca80 | b6f72c65ca80f67eea060b6bbd0967b1896db08c1b37a408bca70e4c85b6e09d |
| 2026-12-12T14:59:36Z | 1 | eigentuemer (`owner`) | OK | 185 | i-cf6f7bffd3a1 | cf6f7bffd3a1a9330a499975dea5c30a26841e9418bbca61724a1d6674b9ca2c |
| 2026-12-12T14:59:37Z | 1 | historie (`historie`) | OK | 520 | i-ed83f82ff19d | ed83f82ff19dc08919b70cbe934bd0dfeef3d1802f561308870f3dd9b657e385 |
| 2026-12-12T14:59:37Z | 1 | verzahnung (`verzahnung`) | OK | 245 | i-c40f234b0c1e | c40f234b0c1e4df3e3ac13fff701cf6bd63bfff958b93af5669ceaca36092e1f |
| 2026-12-12T14:59:37Z | 1 | seiten_status (`seiten`) | OK | 182 | i-c3bc693a402e | c3bc693a402e564816646cf722febc286e25367a498100176c5cc673394ad107 |
| 2026-12-12T14:59:37Z | 1 | jettons (`jettons`) | OK | 189 | i-fa0db918c664 | fa0db918c6648ed28d00e75e5014b064037d15dc67df7519a195cab68b6460a3 |
| 2026-12-12T14:59:37Z | 1 | cell_kette (`kette`) | OK | 184 | i-6aebc1b63ad6 | 6aebc1b63ad60c89fb12bd63db5cffff79481adaa3ac5d6ea04ad4fec4c090e6 |
| 2026-12-12T14:59:38Z | 1 | frontend (`ui alle`) | OK | 190 | i-809d3cd77327 | 809d3cd77327357bc332aad3ce80476179f311cd5b4c9d15dcd15418e1efe5bf |
| 2026-12-12T14:59:38Z | 1 | charts (`charts`) | OK | 180 | i-640881e11a85 | 640881e11a857bebf3ba6ef4fe3587b10a33c336dff1b00416b1932c5140783a |
| 2026-12-12T14:59:38Z | 1 | tesserakt (`tesserakt`) | OK | 207 | i-e0b220c86eee | e0b220c86eeebbfd43f603de68b1d38fb594243900ea5414a555dcd9e0f3a59e |
| 2026-12-12T14:59:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 187 | i-c8c2b6b27e38 | c8c2b6b27e389304050afc72b7e56938274bbe156de22335167bf1436def8c89 |
| 2026-12-12T14:59:39Z | 1 | autopilot_bau (`auto`) | OK | 598 | i-7a0cdae544bc | 7a0cdae544bc187ed26dedcee8fb28c9cb6914b507a954e1a121e8bc5a1672f5 |
| 2026-12-12T14:59:39Z | 1 | qc_sektionen (`qc --trocken`) | OK | 200 | i-a238efbe5221 | a238efbe52210780c84a262bcc2921199ba64414e65c73b63e798565d7333d66 |
| 2026-12-12T14:59:39Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 250 | i-81b39338454c | 81b39338454cc66c44587d21a306643794539bead0a1a809c763f88babf6a48e |
| 2026-12-12T14:59:40Z | 1 | multi_cli_deploy (`qc`) | OK | 193 | i-629ae2fee065 | 629ae2fee06583596ff14b9392676b56c7eccffc10d0c599ec6c7e169ae86ced |
| 2026-12-12T14:59:40Z | 1 | jk_takt (`qc --puls 4`) | OK | 183 | i-c90ce3fdffa0 | c90ce3fdffa0e77050cfb1a89fd982c64f0d9c4be04984c2fe3f92deca3b57b4 |
| 2026-12-12T14:59:40Z | 1 | manifest (`manifest`) | OK | 189 | i-b169ef4596d7 | b169ef4596d772b05d6d3de6dcf913d21ce90bbc089d69cd1164f5f2beb6aad0 |
| 2026-12-12T15:26:18Z | 1 | durchscannen (`scan`) | OK | 397 | i-26c49abbc00d | 26c49abbc00dc3ae0fa062d03d903e5d11c243406fe5af9d7a873828564f9566 |
| 2026-12-12T15:26:23Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 4575 | i-388a34c8b107 | 388a34c8b1075b93115238bdaeaf38f8f84abf1e4ded827560582cfa18205070 |
| 2026-12-12T15:26:23Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 168 | i-773479d00988 | 773479d009880954b4c414f2945dd6b13329914fadaca407f9ae8d061b94d468 |
| 2026-12-12T15:26:23Z | 1 | chain_manager (`chains`) | OK | 184 | i-7cf51e2017e5 | 7cf51e2017e5da5f0239989898dc51c4c6777d03457201e474f1a74e7ba66fe4 |
| 2026-12-12T15:26:23Z | 1 | wert_pfad (`wert`) | OK | 165 | i-4245e85c69b0 | 4245e85c69b05cc692d9de5eaeeda44f22173863c975fccea3a9ef2d7a97ff50 |
| 2026-12-12T15:26:23Z | 1 | side_chain_bridge (`bridge`) | OK | 187 | i-57ad8e4435f5 | 57ad8e4435f5dbde86e1ceba93fd80a13053904c787c4faee8b8da98a091d1f3 |
| 2026-12-12T15:26:24Z | 1 | bridge_kette (`bridgekette`) | OK | 188 | i-1ef6778c61e6 | 1ef6778c61e6de6055e093f24acb59e649852f5d709685705c9817266687733b |
| 2026-12-12T15:26:24Z | 1 | eigentuemer (`owner`) | OK | 198 | i-eb3bd01adb64 | eb3bd01adb646bd3105fcb3508e57b03b16e5dc55ddd41de4a469c3ce4f45532 |
| 2026-12-12T15:26:24Z | 1 | telegram_bot (`bot --trocken`) | OK | 188 | i-19ceb3fbf46e | 19ceb3fbf46e0f8f78e4aa4a3e2dbf7a4a59988d8bfbd25c60e9c44672a052b6 |
| 2026-12-12T15:26:24Z | 1 | historie (`historie`) | OK | 517 | i-ea85ba6c4fa6 | ea85ba6c4fa6abc51e6fc6b9b96622bbcc40b66e4457b4458dccef46a7fc8855 |
| 2026-12-12T15:26:25Z | 1 | verzahnung (`verzahnung`) | OK | 248 | i-323065ac8b15 | 323065ac8b15f9f4ba8326c0f06cacf109575934281070c3f94e58fadde41cec |
| 2026-12-12T15:26:25Z | 1 | seiten_status (`seiten`) | OK | 190 | i-cce0d22a23ec | cce0d22a23eca7bf97500f6ede1978ac4f77112bddab04d1bc436cac62b3cfe8 |
| 2026-12-12T15:26:25Z | 1 | jettons (`jettons`) | OK | 205 | i-80bff52539cf | 80bff52539cff1bad9864384a65a55f4fa29027b78626d01b0e313348b00a5fa |
| 2026-12-12T15:26:25Z | 1 | cell_kette (`kette`) | OK | 181 | i-3999bbfcf1cf | 3999bbfcf1cf4bb571cdf32c2074ce73886e0afe9bebb1e0632595779679a87d |
| 2026-12-12T15:26:25Z | 1 | frontend (`ui alle`) | OK | 186 | i-75d2fcc8620f | 75d2fcc8620faa2ad1692ca9613a98eba433eb25541676b35e895c729c147dfd |
| 2026-12-12T15:26:26Z | 1 | charts (`charts`) | OK | 192 | i-3cf3ab877432 | 3cf3ab877432ae78ef2f7b779cb7dd62c5bd23ffe099e6a6973aac1af4730b4f |
| 2026-12-12T15:26:26Z | 1 | tesserakt (`tesserakt`) | OK | 182 | i-4bcf241b083b | 4bcf241b083be54c2cb7b3acd1d023906eca407c646b97bdf2bd68947308f1c3 |
| 2026-12-12T15:26:26Z | 1 | autopilot_plan (`auto --trocken`) | OK | 188 | i-95a2aa9bd255 | 95a2aa9bd255ea35cc380a245d84c3dbde2620d5381bf114827749dac033e5cf |
| 2026-12-12T15:26:27Z | 1 | autopilot_bau (`auto`) | OK | 617 | i-f5da1206c151 | f5da1206c151185e779be9778a2cdde415a3994729f19701ffabee9f2a7ded52 |
| 2026-12-12T15:26:27Z | 1 | qc_sektionen (`qc --trocken`) | OK | 258 | i-624403ef40be | 624403ef40bee5ec2c9c7c2f28f60b92a539b01c7afcd77baeeec2eaf4f51dc0 |
| 2026-12-12T15:26:27Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 230 | i-b15ad90d964e | b15ad90d964eb75c0cea8c0310f7403180a7ac24b84544430e56db5a8ce9f63d |
| 2026-12-12T15:26:27Z | 1 | multi_cli_deploy (`qc`) | OK | 207 | i-8571c408e474 | 8571c408e47429fd3174a3433fb5fe95e3b158142ad9e534c75ea425bf3f1a73 |
| 2026-12-12T15:26:28Z | 1 | jk_takt (`qc --puls 4`) | OK | 189 | i-c3e8a0cf2ee5 | c3e8a0cf2ee5d5ca20b168690c489c9c850964bbc7518a6b1714039c501d7ce2 |
| 2026-12-12T15:26:28Z | 1 | manifest (`manifest`) | OK | 193 | i-5f3bd7d4a077 | 5f3bd7d4a077bb4f059d2c5bf13f9c403c6f60a7b2df91a3902038ff0a140828 |
| 2026-12-12T15:38:58Z | 1 | durchscannen (`scan`) | OK | 397 | i-28cfecac763e | 28cfecac763eb05b2d19c8da68415baf5389bd0158a3509468d7bb2befe1ae8f |
| 2026-12-12T15:39:03Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 4845 | i-ddcfac7ade6b | ddcfac7ade6beb4605bb7b55103998a14f8d8c21fcbbf20055aa6d0723ed349b |
| 2026-12-12T15:39:04Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 225 | i-1e5bcc591b49 | 1e5bcc591b49fa8430c3239699784820247261c0a673b75025ef18acaea16576 |
| 2026-12-12T15:39:04Z | 1 | chain_manager (`chains`) | OK | 195 | i-47480aeaa170 | 47480aeaa170538205241642a880d22817696cacb2e6f9eafaabd9195cb2a77e |
| 2026-12-12T15:39:04Z | 1 | wert_pfad (`wert`) | OK | 184 | i-9121ec6bbe8a | 9121ec6bbe8a3f339ca776d3c6e4fb5ffbed46bfa7ac843533abcea47df5790e |
| 2026-12-12T15:39:04Z | 1 | side_chain_bridge (`bridge`) | OK | 193 | i-9a65b19a87a3 | 9a65b19a87a34d4d360db821967eaf631486f1eb6e9fd1e4db203fe811dc0c4c |
| 2026-12-12T15:39:04Z | 1 | bridge_kette (`bridgekette`) | OK | 185 | i-54a4face1266 | 54a4face1266739a72365f9e9c6ed42d110924cfe0e4951ca70be477dbfbc0ed |
| 2026-12-12T15:39:04Z | 1 | eigentuemer (`owner`) | OK | 210 | i-cdf184ba3f56 | cdf184ba3f56119870976cc93ef65ae5ecfffe570eed23baa8c18c0a86cbda6e |
| 2026-12-12T15:39:05Z | 1 | telegram_bot (`bot --trocken`) | OK | 203 | i-5f359cfdbf51 | 5f359cfdbf51b86f42f3e868cb9c070851cff2fa102d6706b68959fbacab6a45 |
| 2026-12-12T15:39:05Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 200 | i-06a4d55bdc27 | 06a4d55bdc2703df70ea56babd0f5c8e5a451488669bfdfcc52c5f216508b22e |
| 2026-12-12T15:39:05Z | 1 | historie (`historie`) | OK | 544 | i-041a28de543b | 041a28de543b795ee6e96e8ebbbcfe6d2a6be809ffedbf0f9afc354eb4201eae |
| 2026-12-12T15:39:06Z | 1 | verzahnung (`verzahnung`) | OK | 262 | i-c95f9fc0e6a4 | c95f9fc0e6a4a2cd26231ddcdbabbf502a02c0746232074431491b35867a11c0 |
| 2026-12-12T15:39:06Z | 1 | seiten_status (`seiten`) | OK | 186 | i-6540c7410754 | 6540c74107542b01240030821e3efb6394b02de60071467b33e2d888a0cbd3b1 |
| 2026-12-12T15:39:06Z | 1 | jettons (`jettons`) | OK | 187 | i-7b2ab57d0232 | 7b2ab57d023206f931ace3ee6d89ddbf14ee1f0c88d6e0b8638a8759be3478c3 |
| 2026-12-12T15:39:06Z | 1 | cell_kette (`kette`) | OK | 187 | i-67ccc98d7d63 | 67ccc98d7d63abef790fda34e331589748ca816ffabd7f761544095104811896 |
| 2026-12-12T15:39:06Z | 1 | frontend (`ui alle`) | OK | 183 | i-50c9028c7903 | 50c9028c7903bedd0285d40412a24bc494451f031948c7c86e167132a5a285aa |
| 2026-12-12T15:39:07Z | 1 | charts (`charts`) | OK | 183 | i-8d1472728d18 | 8d1472728d18727ab6c1b527a61fc9e94121322e8bfa7feb9f8e799ae8cc0564 |
| 2026-12-12T15:39:07Z | 1 | tesserakt (`tesserakt`) | OK | 192 | i-bcdea037f814 | bcdea037f81447b5701d015a0dcf8de9fab4328fa83e608af9e9108663daf5fc |
| 2026-12-12T15:39:07Z | 1 | autopilot_plan (`auto --trocken`) | OK | 184 | i-cb681bd737d4 | cb681bd737d421838dbc8ea563d2a2c7d090eedb4828e547a87ea8c684ee3a35 |
| 2026-12-12T15:39:08Z | 1 | autopilot_bau (`auto`) | OK | 576 | i-10379d67c705 | 10379d67c705fb0898170ff0f6bbf9e095757143f090968eb803529aa09edcaf |
| 2026-12-12T15:39:08Z | 1 | qc_sektionen (`qc --trocken`) | OK | 181 | i-51da5105ded9 | 51da5105ded92fd96c46740a7f1b7a7e59f2bcf098f8aa3f380663ffec0c1e62 |
| 2026-12-12T15:39:08Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 232 | i-4618f4a9d583 | 4618f4a9d583ee8c223a0dc22120d333da8adde0050bb17f2c44f66be9b9e648 |
| 2026-12-12T15:39:08Z | 1 | multi_cli_deploy (`qc`) | OK | 191 | i-5491d3c837e2 | 5491d3c837e2e83d340979ac18bdda73bb2e42d22a6372d50500a21d27fe94a6 |
| 2026-12-12T15:39:08Z | 1 | jk_takt (`qc --puls 4`) | OK | 191 | i-385f15669967 | 385f15669967459d2e3b20127b98b418af71fa6ad64024634a3e78231806abac |
| 2026-12-12T15:39:09Z | 1 | manifest (`manifest`) | OK | 192 | i-e9b353ac0e29 | e9b353ac0e29df83e2e7d4f4aa304e4b183acbc8f5f17436e533b296c5b32db4 |
| 2026-12-12T15:48:03Z | 1 | durchscannen (`scan`) | OK | 348 | i-aba17cc73d6a | aba17cc73d6ae6d5d264c1df87dd6c50268427cd1f92809f18c78ed663d12855 |
| 2026-12-12T15:48:08Z | 1 | tests (`/usr/local/bin/python -m unittest discover -s tests`) | OK | 4712 | i-c5523491472d | c5523491472d6a13556c0f9eaebe5adeb8b6db903671641627831e3bbff98599 |
| 2026-12-12T15:48:08Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 191 | i-9e55079f02eb | 9e55079f02eb3867ed2bbc30b8dd04dd3ee6ba15b32353f3cfaaf5faf79df77b |
| 2026-12-12T15:48:08Z | 1 | chain_manager (`chains`) | OK | 194 | i-b98d6e7b58a9 | b98d6e7b58a9219d4d48cecb30c4fe1b97c4c242557fb3a06d0345176b70932e |
| 2026-12-12T15:48:08Z | 1 | wert_pfad (`wert`) | OK | 188 | i-5f154bb07690 | 5f154bb07690591924975edcf1b2c60acbf804b3ee51de9f2c24167df590ad4f |
| 2026-12-12T15:48:09Z | 1 | side_chain_bridge (`bridge`) | OK | 190 | i-d8fe7e5dfef2 | d8fe7e5dfef226e1f8ce3ea2e64a97d77083dadfb5e76a95306b3a9cb59bfc48 |
| 2026-12-12T15:48:09Z | 1 | bridge_kette (`bridgekette`) | OK | 192 | i-5fd3e550aa6a | 5fd3e550aa6a1640096d95b54c635054f8290017b1abaf89fbcc8ea1a796e42f |
| 2026-12-12T15:48:09Z | 1 | eigentuemer (`owner`) | OK | 213 | i-f055ac272441 | f055ac27244163fac40963fb6f26689699d3f1cb8cf14f61075618ec360a50b5 |
| 2026-12-12T15:48:09Z | 1 | telegram_bot (`bot --trocken`) | OK | 205 | i-5e4b48b956cf | 5e4b48b956cfab419b3891e65589530bf9fe1c6810fefe1241530f7dec4bd338 |
| 2026-12-12T15:48:09Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 201 | i-23214ea929d0 | 23214ea929d08dbf151a6c0ac643fffebeedbeb44f5778eb3d525905c67da561 |
| 2026-12-12T15:48:10Z | 1 | historie (`historie`) | OK | 526 | i-896302e646bc | 896302e646bc3931274360cb79e4b4eb7f5d086f90da8446daa5f4a242ca90ac |
| 2026-12-12T15:48:10Z | 1 | verzahnung (`verzahnung`) | OK | 262 | i-e58b239f9ba1 | e58b239f9ba13a7705737f68dc8a1cef08978d307146bffe659c06efc3124ed8 |
| 2026-12-12T15:48:10Z | 1 | seiten_status (`seiten`) | OK | 190 | i-20f58207dfb4 | 20f58207dfb469e9a4b03941d629db604b40a4dde520c21a130aba091cc73414 |
| 2026-12-12T15:48:11Z | 1 | jettons (`jettons`) | OK | 221 | i-d54e869952db | d54e869952dbee8c5f54b86c9f910b6431567f695f5e80cc87362f5d2fb5a412 |
| 2026-12-12T15:48:11Z | 1 | cell_kette (`kette`) | OK | 195 | i-001e015316e7 | 001e015316e75ef49343681018cc30b58d4f8823acee8beee67f53d9c6eef6ec |
| 2026-12-12T15:48:11Z | 1 | frontend (`ui alle`) | OK | 186 | i-e743b2d8fca3 | e743b2d8fca3660765d0fc38574db5acdf5ebe8922e789669635d0c8943d1ff7 |
| 2026-12-12T15:48:11Z | 1 | charts (`charts`) | OK | 185 | i-5b44c231dcd6 | 5b44c231dcd61b6d18bdefd52fe44fae90dda6d55b0d5b2925b3c20cd2deb2c9 |
| 2026-12-12T15:48:11Z | 1 | tesserakt (`tesserakt`) | OK | 203 | i-9b919a5474ce | 9b919a5474ce9561659fe9cc5412b4c8690d81a33acf34246358e2513c0de0ac |
| 2026-12-12T15:48:12Z | 1 | autopilot_plan (`auto --trocken`) | OK | 229 | i-8c9dc02bc5a6 | 8c9dc02bc5a6f9f716ba311f2a5db62b57063e202b08d2c0fa89529ed805830c |
| 2026-12-12T15:48:12Z | 1 | autopilot_bau (`auto`) | OK | 579 | i-1f9b52ceb716 | 1f9b52ceb716933716b753e7d59153f01ba51a8bfd43e57218c38587f9a0c264 |
| 2026-12-12T15:48:12Z | 1 | qc_sektionen (`qc --trocken`) | OK | 201 | i-f470c8c8a86a | f470c8c8a86ad09b62d817e8f0a070c48e460b7bfc29f7c3327c817f5422f363 |
| 2026-12-12T15:48:13Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 225 | i-2d1aad24a8d4 | 2d1aad24a8d4c8965b68230b80cac7be04ad7e33d8f6cf088216c416e1548362 |
| 2026-12-12T15:48:13Z | 1 | multi_cli_deploy (`qc`) | OK | 189 | i-642c706c89b7 | 642c706c89b7d8ae8c82b907a07fff7baa07d70f8ecb609f7ea01740c2284751 |
| 2026-12-12T15:48:13Z | 1 | jk_takt (`qc --puls 4`) | OK | 193 | i-7c2ea6d0e4f7 | 7c2ea6d0e4f794de1c099918bdf0913929e579c9ce04bbaf530f964918b70792 |
| 2026-12-12T15:48:13Z | 1 | manifest (`manifest`) | OK | 192 | i-214ca674482a | 214ca674482af9a70c9c4baf909db0cff3d03e86b9e2ee2f4a160c5ae96739d8 |
| 2026-12-12T17:42:49Z | 1 | durchscannen (`scan`) | OK | 109 | i-43d9d9e764bd | 43d9d9e764bd5b68421bc156004986b00af5ce3deb7c7c637c55b13d787f0352 |
| 2026-12-12T17:42:55Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5344 | i-a87b5006fa6a | a87b5006fa6ac950b7d0f82d1fd5035f3c4a74ef19017622f3640b4b40e8fd8f |
| 2026-12-12T17:42:55Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 76 | i-f4a8bc683a94 | f4a8bc683a94ced8f480deea15f2239fbad5a0ce43e112c3d2ae476cd255fd78 |
| 2026-12-12T17:42:55Z | 1 | chain_manager (`chains`) | OK | 75 | i-c2b0825e3168 | c2b0825e3168f8a203259d0b4d8398f5d5d10daa7e389480ba365bbb94236c06 |
| 2026-12-12T17:42:55Z | 1 | wert_pfad (`wert`) | OK | 74 | i-cfdb06622c9c | cfdb06622c9c52da6ec254697c79ecaa0933b4ceb36ef489960e1961981a4218 |
| 2026-12-12T17:42:55Z | 1 | side_chain_bridge (`bridge`) | OK | 74 | i-ef1aeb11cfc6 | ef1aeb11cfc6e3fa9651e035af739c9790e68db6d691dedf2c79e3307b42b213 |
| 2026-12-12T17:42:55Z | 1 | bridge_kette (`bridgekette`) | OK | 76 | i-c8c4d7cfa508 | c8c4d7cfa5085c0292cce6a4f837d4e30e0221c78b1da7254603801ca579c7d6 |
| 2026-12-12T17:42:55Z | 1 | eigentuemer (`owner`) | OK | 76 | i-7c02c13db1ae | 7c02c13db1ae0397e38889a02b47c59dc273da312543f80951ad3938cd282f5e |
| 2026-12-12T17:42:55Z | 1 | telegram_bot (`bot --trocken`) | OK | 78 | i-cdba7a5f7471 | cdba7a5f74710f8f1395425b2b35b28616b99be53a6d0b909d83678bce406230 |
| 2026-12-12T17:42:55Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 77 | i-15f48724f3f3 | 15f48724f3f3fb239bb788f9d27d7b0ff63cba2da3bc646ea8341b1ed196341e |
| 2026-12-12T17:42:55Z | 1 | historie (`historie`) | OK | 121 | i-22e6cad75228 | 22e6cad75228449981ec1488e7cdd71dfdb0f238f4a0218649851f2116163a38 |
| 2026-12-12T17:42:55Z | 1 | verzahnung (`verzahnung`) | OK | 96 | i-fb691099675a | fb691099675aa16a1eeb792b4ceefab3286bade18b433ce73bd33ecbc8e57736 |
| 2026-12-12T17:42:56Z | 1 | seiten_status (`seiten`) | OK | 75 | i-a0b6f52305e7 | a0b6f52305e77e3d75f39b7e478aeb72ab2ddf814a7c2ed8a3b91d7903516694 |
| 2026-12-12T17:42:56Z | 1 | jettons (`jettons`) | OK | 76 | i-2d4cb949fbc6 | 2d4cb949fbc6fba9d317ce626ce4d83435e4ec595d63d7686135e8a74f0ca7a7 |
| 2026-12-12T17:42:56Z | 1 | cell_kette (`kette`) | OK | 74 | i-04f79c6bfba5 | 04f79c6bfba5f62465bf75f27cd044868b1fa682ad2c225e9be5a2b7f84c1395 |
| 2026-12-12T17:42:56Z | 1 | frontend (`ui alle`) | OK | 75 | i-a82b5c5c6584 | a82b5c5c65840f4ed335050165c0c6c9de969436522251fb59b15c4a44796f00 |
| 2026-12-12T17:42:56Z | 1 | charts (`charts`) | OK | 73 | i-89e3671479ce | 89e3671479ce3db7d151a4b0aeeb6da68357b9a11036e2d8df0e4282a5188a5e |
| 2026-12-12T17:42:56Z | 1 | tesserakt (`tesserakt`) | OK | 73 | i-5dc73575a788 | 5dc73575a78807c2a87573066604052bcbd50a336fe580de2d211fa1bb058c47 |
| 2026-12-12T17:42:56Z | 1 | autopilot_plan (`auto --trocken`) | OK | 74 | i-5007acbdac9a | 5007acbdac9a332a65fb3128ad13d76f6f763d4b3d71677414fec1e7273dc335 |
| 2026-12-12T17:42:56Z | 1 | autopilot_bau (`auto`) | OK | 181 | i-2a8c4cb95885 | 2a8c4cb95885378eda9f17d0bf9fd4e327f89ae1ee688884f9ff0df5ae02c2f0 |
| 2026-12-12T17:42:56Z | 1 | qc_sektionen (`qc --trocken`) | OK | 74 | i-273dd88bd86c | 273dd88bd86c8ed1394d524ff26d16b14a8fe136936798f96de83b4163d70895 |
| 2026-12-12T17:42:56Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 99 | i-f86408c4fa24 | f86408c4fa247cc78e3c5dd014e14ae91ed8d656c332bddafe552d67957ee8d8 |
| 2026-12-12T17:42:56Z | 1 | multi_cli_deploy (`qc`) | OK | 75 | i-19fa78393f3f | 19fa78393f3fa89287c4117a9dd8ceb009f3fa34d849d5b236dac6c679647d2b |
| 2026-12-12T17:42:56Z | 1 | jk_takt (`qc --puls 4`) | OK | 73 | i-e196743b2ed3 | e196743b2ed356ccb385f5838ecc037cfc749138a5984454c52fb1b5a20cd6ca |
| 2026-12-12T17:42:57Z | 1 | manifest (`manifest`) | OK | 75 | i-5bf22ce10ba3 | 5bf22ce10ba3886b99371b5d6af0b35606245badcec74b53d6959b66eda3a1bc |
| 2026-12-13T07:35:30Z | 1 | durchscannen (`scan`) | OK | 112 | i-273c2e8f801a | 273c2e8f801a77f773a07ed04b32fd84b7254f45d510c2ba09854b0aa7c5a82b |
| 2026-12-13T07:35:36Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5882 | i-fb5656340c81 | fb5656340c8125f56f40e5b0b08bf2094306fb8c91c3d9594e86431f96fafef8 |
| 2026-12-13T07:35:36Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 75 | i-b29fb0987134 | b29fb0987134bd5c433e42f0cf9bf2489716cc584be18c78db549586f0b91c2f |
| 2026-12-13T07:35:36Z | 1 | chain_manager (`chains`) | OK | 75 | i-2ca42437205d | 2ca42437205d9694520d6da1268b7b116b5b2f2b5037a84c0c6628d023904be4 |
| 2026-12-13T07:35:36Z | 1 | wert_pfad (`wert`) | OK | 75 | i-740b1f947ba1 | 740b1f947ba1d991bf5cd7ac4c41e6c075e38784033daa3dea263c714da8e887 |
| 2026-12-13T07:35:37Z | 1 | side_chain_bridge (`bridge`) | OK | 76 | i-b241eab1c05e | b241eab1c05ea38c0951c5cd9fd75095b4ea74bcd4e3eadbaf59bc47e0552aa5 |
| 2026-12-13T07:35:37Z | 1 | bridge_kette (`bridgekette`) | OK | 75 | i-bc5f3f53d03f | bc5f3f53d03f43298f688b4a30964db4444c5e9d2938b6140f6255f7dc8fd9bf |
| 2026-12-13T07:35:37Z | 1 | eigentuemer (`owner`) | OK | 74 | i-5855683bebc0 | 5855683bebc0899bedfb7ddd894dfcecd30698cc6c40ef7b29906f6e38de7da9 |
| 2026-12-13T07:35:37Z | 1 | telegram_bot (`bot --trocken`) | OK | 75 | i-dbfd7341cf36 | dbfd7341cf362cceedac35cd998f8abf8ec1b9e415a17c7dc8c4417ede2f4331 |
| 2026-12-13T07:35:37Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 77 | i-f1b08a8476b5 | f1b08a8476b540fdac7c0fe2945b4f796598b341dc11b85162729f8efad48cd1 |
| 2026-12-13T07:35:37Z | 1 | historie (`historie`) | OK | 124 | i-45cee734fff1 | 45cee734fff1025c2f9e97a07aea3380166cc7be7fd78e7737889155fc9d0f47 |
| 2026-12-13T07:35:37Z | 1 | verzahnung (`verzahnung`) | OK | 97 | i-6cf54f9edaf3 | 6cf54f9edaf3df5505f94277e4e548e911bb5c92de37c97459d91e8161f022f5 |
| 2026-12-13T07:35:37Z | 1 | seiten_status (`seiten`) | OK | 75 | i-8c712322ec83 | 8c712322ec83d54beb818ce7c29f31e927f990533dfa1d7aeb5e76d67344c1b5 |
| 2026-12-13T07:35:37Z | 1 | jettons (`jettons`) | OK | 77 | i-d708a89380bc | d708a89380bcd2283e7f0a5fab55429154a41ca7492afb23164c19f19fec77d0 |
| 2026-12-13T07:35:37Z | 1 | cell_kette (`kette`) | OK | 77 | i-c455fe4fd304 | c455fe4fd304a316cc6ac47ce3c162e02b328c646e78543baa1574a9cc9719fc |
| 2026-12-13T07:35:37Z | 1 | frontend (`ui alle`) | OK | 77 | i-cfb14c98949c | cfb14c98949ce0de39baf233493382e9e72d13261f4e3dd6df3044abeda4a6bc |
| 2026-12-13T07:35:37Z | 1 | charts (`charts`) | OK | 76 | i-8e4ff618ea49 | 8e4ff618ea49380503c899756ce4e7f052acb6d963f6236eacc2826e264d8419 |
| 2026-12-13T07:35:37Z | 1 | tesserakt (`tesserakt`) | OK | 76 | i-1c8a365a6091 | 1c8a365a609128c32ccfc586e14b0270776bbbec1c0a25e85ad9c74dd5e62912 |
| 2026-12-13T07:35:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 76 | i-a841ec0e8e2f | a841ec0e8e2fb0bc516199aceb69a2c5a1f9f36733c6722537c9da82faa608e5 |
| 2026-12-13T07:35:38Z | 1 | autopilot_bau (`auto`) | OK | 188 | i-1bde4b8d07ed | 1bde4b8d07ed87963108ee7032be2c87380a9885e1e1e6bc4190877e7276febf |
| 2026-12-13T07:35:38Z | 1 | qc_sektionen (`qc --trocken`) | OK | 75 | i-c878b7292e3f | c878b7292e3f155eb1ae4d891650afe0eab868ecf6be733e74dc56a4639b41e0 |
| 2026-12-13T07:35:38Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 103 | i-ba2f0364ebd7 | ba2f0364ebd7457afd5dcb7740cdc9fdd385eae7e58d334776b95e1aa154467b |
| 2026-12-13T07:35:38Z | 1 | multi_cli_deploy (`qc`) | OK | 79 | i-9156c1280c11 | 9156c1280c1166561e28a098300825cb1d79ea477d75210276202bd2107ad3a4 |
| 2026-12-13T07:35:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 74 | i-00d3364c5b5c | 00d3364c5b5c73f3066c8d58a970e040b275edd133b9bbc7639ca1ff6284a984 |
| 2026-12-13T07:35:38Z | 1 | manifest (`manifest`) | OK | 76 | i-5c5f0d12f952 | 5c5f0d12f952409cd8d2b642e5f6e30cdd178f289c6c4e7a063c1b9dfd888ae7 |
| 2026-12-14T03:48:02Z | 1 | durchscannen (`scan`) | OK | 141 | i-c3db931e39c8 | c3db931e39c805979ba2875c178d14fb95eadf3eeeb67f99a6947071a975ac68 |
| 2026-12-14T03:48:08Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6159 | i-a470b1222f03 | a470b1222f032a8e77b0f603e14acfef1d2fb5dbc3200881e3432f8cdba44346 |
| 2026-12-14T03:48:08Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 94 | i-fc6788cedcdc | fc6788cedcdcf60702af527c0c8e20a0217ff5891cd99494b4bcfa36c34ed642 |
| 2026-12-14T03:48:08Z | 1 | chain_manager (`chains`) | OK | 96 | i-806430d74392 | 806430d74392b11c86e1f67f28f17a82bb2a417f46f006dfad5b378d5929e5f2 |
| 2026-12-14T03:48:08Z | 1 | wert_pfad (`wert`) | OK | 96 | i-cfb361e511d9 | cfb361e511d949fc569b67eafb3de6718fc1fa995346757f927c46e48ec5416d |
| 2026-12-14T03:48:09Z | 1 | side_chain_bridge (`bridge`) | OK | 95 | i-fe3f69c225dd | fe3f69c225dd4368528d0cf3c572ad5c2f77478632bf16a0e4ebb25a95f7ec1e |
| 2026-12-14T03:48:09Z | 1 | bridge_kette (`bridgekette`) | OK | 96 | i-e684714eba7c | e684714eba7cda5d33fb0b0ebc83a8fe4bb99cad84f5d09e32780b77fba52406 |
| 2026-12-14T03:48:09Z | 1 | eigentuemer (`owner`) | OK | 95 | i-e1c114e29a7c | e1c114e29a7ce9ff3f7d8bb9076c2978a916d7314d3d7b6f0dc0786d9c9871c6 |
| 2026-12-14T03:48:09Z | 1 | telegram_bot (`bot --trocken`) | OK | 98 | i-f8e36bb74fa1 | f8e36bb74fa197fe6db71ec22ae157ff66c685df6df006b23ff2478f40cffc39 |
| 2026-12-14T03:48:09Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 100 | i-77d83b40b09d | 77d83b40b09d867933d10f16eb3b2c02034454ee120967c00fbe46faec3322a1 |
| 2026-12-14T03:48:09Z | 1 | historie (`historie`) | OK | 159 | i-5e05728923fd | 5e05728923fd2e5b5feeefacec55c1546b61789c2683724c5d618cefe3bc5275 |
| 2026-12-14T03:48:09Z | 1 | verzahnung (`verzahnung`) | OK | 126 | i-a68268b5615d | a68268b5615db197461210077e682740217b7705c7924d4005ac507d47573d81 |
| 2026-12-14T03:48:09Z | 1 | seiten_status (`seiten`) | OK | 97 | i-d19eaf607777 | d19eaf6077778a9ddacb4d01972354161c988a28d2b0e43a0ad0ce3a4028f688 |
| 2026-12-14T03:48:09Z | 1 | jettons (`jettons`) | OK | 95 | i-a7e81291c867 | a7e81291c867e46b5f0bb93b771d241c32ae5f98f6f20d3b3720e6b7388c602b |
| 2026-12-14T03:48:09Z | 1 | cell_kette (`kette`) | OK | 93 | i-c00ccf1e832b | c00ccf1e832b09909f83817553739655f9d880d1dee542282378b75f6b6438a8 |
| 2026-12-14T03:48:10Z | 1 | frontend (`ui alle`) | OK | 96 | i-6f350aa594aa | 6f350aa594aa956e8bceaae20b95ea1ff13a56de6c8c6731c58758784be6402f |
| 2026-12-14T03:48:10Z | 1 | charts (`charts`) | OK | 96 | i-06a2ed414780 | 06a2ed414780e15b2b160ab4cd8deb83a7c47e7ac098fb4eb5dd63cb0ea0ce8f |
| 2026-12-14T03:48:10Z | 1 | tesserakt (`tesserakt`) | OK | 96 | i-db25d1f91ebd | db25d1f91ebdcc71b2d27d1e0e82c490f8db2cd152521ea5b877b759e56b1782 |
| 2026-12-14T03:48:10Z | 1 | autopilot_plan (`auto --trocken`) | OK | 94 | i-3ae884998a44 | 3ae884998a4411db5cf3dd7ad1845d711fe0dd96c50914cb279faaafd06ee8ec |
| 2026-12-14T03:48:10Z | 1 | autopilot_bau (`auto`) | OK | 247 | i-f997498ad178 | f997498ad17881bab302b6ba0be9431059e5cd9c1d49e944cf4e518aef05fd26 |
| 2026-12-14T03:48:10Z | 1 | qc_sektionen (`qc --trocken`) | OK | 95 | i-8385d9ad28a3 | 8385d9ad28a3d59e678afc90a955a1d7104261e0ed9e7aca14ebddb42843d09f |
| 2026-12-14T03:48:10Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 134 | i-4de24f400294 | 4de24f400294652cdf194534984e0513cb797f33d9e069814ba5772e2048a5ff |
| 2026-12-14T03:48:10Z | 1 | multi_cli_deploy (`qc`) | OK | 96 | i-c0c4174e12c0 | c0c4174e12c0750402fedd2bac2e7ddaa6d6a5d448292b81daefc4bfe24d53f7 |
| 2026-12-14T03:48:11Z | 1 | jk_takt (`qc --puls 4`) | OK | 94 | i-f0c79a563b60 | f0c79a563b60212a372d382d52a3df7cdf36b944bd2f50fa37de45bc14fcf43b |
| 2026-12-14T03:48:11Z | 1 | manifest (`manifest`) | OK | 97 | i-2c77e194c241 | 2c77e194c24158bb73967172d8e57420f7f63714b8c012a6be45c2cefcb06682 |
| 2026-12-15T01:49:00Z | 1 | durchscannen (`scan`) | OK | 142 | i-a55808ecb18e | a55808ecb18e8c4ece423b1596d09c31046e20f63c75a51946696650756aa754 |
| 2026-12-15T01:49:07Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6496 | i-9637182c667f | 9637182c667f0a56294b52bb008a1a6888d30ef57ac2b60bed57cb4335bd1a03 |
| 2026-12-15T01:49:07Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 91 | i-c0416cc725d4 | c0416cc725d41672b5e6e82a914e74a7d1e80035ee9c1c7c71e7c69a56f63aaf |
| 2026-12-15T01:49:07Z | 1 | chain_manager (`chains`) | OK | 91 | i-1cca674a9ae7 | 1cca674a9ae748e6aa530db436fade871c1f6c9b5be1cfe7f2b89569760900d5 |
| 2026-12-15T01:49:07Z | 1 | wert_pfad (`wert`) | OK | 91 | i-c997e1468a24 | c997e1468a24a1a9d24301fec43e33522b6b8584dbee884915da3c557a2e65e0 |
| 2026-12-15T01:49:07Z | 1 | side_chain_bridge (`bridge`) | OK | 93 | i-e108acc584e5 | e108acc584e5c56b77bd716e061ed767f232ef0666ce25b14c58edfb03472124 |
| 2026-12-15T01:49:07Z | 1 | bridge_kette (`bridgekette`) | OK | 93 | i-0d4d7cdfb505 | 0d4d7cdfb505491b96b18d04111c291414d6434fa22d6166b03485ca31d1ffec |
| 2026-12-15T01:49:07Z | 1 | eigentuemer (`owner`) | OK | 92 | i-c0af0ffa9e8b | c0af0ffa9e8b6e6621aafc2a34ec23b08b4c74d44bcbc38f5580d28960cab1b8 |
| 2026-12-15T01:49:07Z | 1 | telegram_bot (`bot --trocken`) | OK | 94 | i-dd6572e219cb | dd6572e219cbda2c9bb1401aed074c33bb9e87a56baba2488eae408eb8c39fe2 |
| 2026-12-15T01:49:08Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 97 | i-ba33bb91b281 | ba33bb91b2816c1d407bdf0f232249a02004ea433d9b9bcff817c2fcf96ad890 |
| 2026-12-15T01:49:08Z | 1 | historie (`historie`) | OK | 153 | i-7b6674616d4d | 7b6674616d4d6ae70b39c5a4a4676d71b0eec0a241557bb6657ef356410d090f |
| 2026-12-15T01:49:08Z | 1 | verzahnung (`verzahnung`) | OK | 119 | i-122a2ecc0c5a | 122a2ecc0c5a6e2c18c07bcfc1ec8fd8ca1ed72e972713b1fcd8337c2a72240f |
| 2026-12-15T01:49:08Z | 1 | seiten_status (`seiten`) | OK | 92 | i-f20768f6355e | f20768f6355eab9823cb1e1369a30132083c197395b759086c136ade7f48c8d6 |
| 2026-12-15T01:49:08Z | 1 | jettons (`jettons`) | OK | 91 | i-bb61c14bd946 | bb61c14bd946b96afee13859ede76c5571685de910964320e536497c78bd4c15 |
| 2026-12-15T01:49:08Z | 1 | cell_kette (`kette`) | OK | 91 | i-d3d2842f2d10 | d3d2842f2d10b3c912922b9ac6c1aeba859ca22f8ddc52c5901333ba04d73cb1 |
| 2026-12-15T01:49:08Z | 1 | frontend (`ui alle`) | OK | 91 | i-ef5dba58df44 | ef5dba58df44fe3e1f19b37bb006842aeda8bca7d82b9d686f58abceba6baa2b |
| 2026-12-15T01:49:08Z | 1 | charts (`charts`) | OK | 91 | i-aab32217ecbd | aab32217ecbdcf815240c01e062a6559574b82c671f0dac02427cc39ade20166 |
| 2026-12-15T01:49:08Z | 1 | tesserakt (`tesserakt`) | OK | 91 | i-431fc5c7bab2 | 431fc5c7bab2980554bb9c5a4ff3d30db781c0d60d8cad274c99f23cf08b23fb |
| 2026-12-15T01:49:08Z | 1 | autopilot_plan (`auto --trocken`) | OK | 90 | i-b8e40fc5cc5c | b8e40fc5cc5cac99915b7547acf2f8ed18718cb0eecc63825d66308bbb70dfb8 |
| 2026-12-15T01:49:09Z | 1 | autopilot_bau (`auto`) | OK | 234 | i-b9c83a3db18c | b9c83a3db18c7b6fc866405ece08d626dada18ebdf45a185129a95659fd56d20 |
| 2026-12-15T01:49:09Z | 1 | qc_sektionen (`qc --trocken`) | OK | 93 | i-a2a696e8bc43 | a2a696e8bc43510d8b35ad790cb3076fc03e2821f5acbac80830a63b47665af4 |
| 2026-12-15T01:49:09Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 125 | i-cb31bd4f4f42 | cb31bd4f4f425e706c82c06534701c6d1735f71a740a64e790c4a3f7219e2509 |
| 2026-12-15T01:49:09Z | 1 | multi_cli_deploy (`qc`) | OK | 94 | i-54025ede07b3 | 54025ede07b3c053fc979f7ecdd50fe370ffb937d71d05acea4c51e0676bf391 |
| 2026-12-15T01:49:09Z | 1 | jk_takt (`qc --puls 4`) | OK | 92 | i-26582f1bb292 | 26582f1bb29225f4c10517fdd9f23edead7faea8d776a86750f7418bbba0228e |
| 2026-12-15T01:49:09Z | 1 | manifest (`manifest`) | OK | 96 | i-ff1102b24cdc | ff1102b24cdcbbc0988fa083c3b24eb089bedf6256bb9e241faf72cdd0840325 |
| 2026-12-16T02:21:54Z | 1 | durchscannen (`scan`) | OK | 95 | i-328a95cdda55 | 328a95cdda5542d487bd6f5694ba0ca2886d5df8fecbaf81f60f166013eff8df |
| 2026-12-16T02:21:59Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5205 | i-77b9057ad032 | 77b9057ad0328a8f77f08de7f1aa5c18dbc46d08c1898eadedb41150ad966219 |
| 2026-12-16T02:21:59Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 66 | i-e9b9bbece31d | e9b9bbece31d0dfbfc8a6567118d6394b55781868b504178aee5b633c075d283 |
| 2026-12-16T02:21:59Z | 1 | chain_manager (`chains`) | OK | 66 | i-7d8f6ce9cbea | 7d8f6ce9cbeaa9bc3fd250991e320d4ffd718476e3989442c0fe1eae287d2d6e |
| 2026-12-16T02:21:59Z | 1 | wert_pfad (`wert`) | OK | 67 | i-1afc08cc7577 | 1afc08cc7577998a17689d57c4d94852faf2393868eed4d82c3664b7829f210a |
| 2026-12-16T02:22:00Z | 1 | side_chain_bridge (`bridge`) | OK | 69 | i-e8e28fe6dc83 | e8e28fe6dc832300b5518952b4f4dc402a6681641233fcc732e14268b39ee790 |
| 2026-12-16T02:22:00Z | 1 | bridge_kette (`bridgekette`) | OK | 66 | i-9017ab20c3b8 | 9017ab20c3b81eb84cb1f7f3e0fffa7ab087d025350381ef557d5fee2f1e2c2b |
| 2026-12-16T02:22:00Z | 1 | eigentuemer (`owner`) | OK | 66 | i-46a5d0fe6e0e | 46a5d0fe6e0ec50d545babf853d718361f6380a02820adccf44d8e07a8079ddb |
| 2026-12-16T02:22:00Z | 1 | telegram_bot (`bot --trocken`) | OK | 66 | i-149949e446ce | 149949e446ce4641e7dead5c844e20720de25753a9544e30ac3a195c06bf9d82 |
| 2026-12-16T02:22:00Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 68 | i-93e436819050 | 93e43681905003a03ecabf4ccee67b385fb34e427b44096e6faa039186f37e53 |
| 2026-12-16T02:22:00Z | 1 | historie (`historie`) | OK | 110 | i-31985ca34fa5 | 31985ca34fa53d8a28fe751e8d33e7677ada4f7e6aff632f8c327656a30ca286 |
| 2026-12-16T02:22:00Z | 1 | verzahnung (`verzahnung`) | OK | 86 | i-ed9fbf941fb4 | ed9fbf941fb4bef28a5664bdb22b4fb6dfc2d8d14923ce4b36672634e6909d2c |
| 2026-12-16T02:22:00Z | 1 | seiten_status (`seiten`) | OK | 66 | i-b98b48a09fe3 | b98b48a09fe3dcbc3cbe68182c056798c0c6668ac684880e10c268792200d52f |
| 2026-12-16T02:22:00Z | 1 | jettons (`jettons`) | OK | 67 | i-b69a368a7ece | b69a368a7ecee92db61436eb011ba7b112b276af126e6a80034f043193b02e17 |
| 2026-12-16T02:22:00Z | 1 | cell_kette (`kette`) | OK | 66 | i-be4727129165 | be4727129165d0570c77a96293dd0549c4ab91eaa0a5d459c06efa63f9a972cb |
| 2026-12-16T02:22:00Z | 1 | frontend (`ui alle`) | OK | 67 | i-c165c532bfef | c165c532bfefe9b2b063eaf444ce1fc0ec63001be96aff71fcb4f70edaba3d0a |
| 2026-12-16T02:22:00Z | 1 | charts (`charts`) | OK | 66 | i-97d58aa3d729 | 97d58aa3d7294b688edd8eeda7ff61ca8e65ee7780cdd967c3d9c19999fbf272 |
| 2026-12-16T02:22:00Z | 1 | tesserakt (`tesserakt`) | OK | 68 | i-fa7cb55dd549 | fa7cb55dd5493a7c3a3ee00b671b6eb2d3fac01205e8e180f65382fb4641c569 |
| 2026-12-16T02:22:00Z | 1 | autopilot_plan (`auto --trocken`) | OK | 67 | i-b1f64da8645e | b1f64da8645e11710d399192abbaca87aa28fe4608ba4c2a605bc2ed1040b78a |
| 2026-12-16T02:22:01Z | 1 | autopilot_bau (`auto`) | OK | 209 | i-cb5e99c04bdb | cb5e99c04bdb388634a337fa741c7838becb81b9f568962e7ab90c60069c1fab |
| 2026-12-16T02:22:01Z | 1 | qc_sektionen (`qc --trocken`) | OK | 112 | i-d1885a4b0171 | d1885a4b017125ce017ad094cca61cf01c693fe5265c62da90967ddd1e036323 |
| 2026-12-16T02:22:01Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 96 | i-cf991f984842 | cf991f984842693909d1e7709b5f88d9913b50fa5894a0e0721de4f0a7815441 |
| 2026-12-16T02:22:01Z | 1 | multi_cli_deploy (`qc`) | OK | 69 | i-e801e8db917e | e801e8db917e79b9d880f2d365d5c9f0f86ef54d9d165c94c5c6bee202047a92 |
| 2026-12-16T02:22:01Z | 1 | jk_takt (`qc --puls 4`) | OK | 69 | i-ab86e3f8e7a5 | ab86e3f8e7a522c0eac19d5271f96f3ce4fdc9fe99a08c526b7ec39fb45ac21c |
| 2026-12-16T02:22:01Z | 1 | manifest (`manifest`) | OK | 67 | i-d0dddf0a27aa | d0dddf0a27aa96a045055c4f27665936d480cc49476bb9c7d22fb4b2aff39aa9 |
| 2026-12-18T12:49:22Z | 1 | durchscannen (`scan`) | OK | 76 | i-67d6941398ae | 67d6941398ae87db80d0fd4ce8a3d702e42b0cbb0b963ca1ba5a87e1cca7e684 |
| 2026-12-18T12:49:27Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5708 | i-a3026d8a544c | a3026d8a544c16c564f1500512c4087114972e780818b5027ae350fdebce0814 |
| 2026-12-18T12:49:27Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 55 | i-02006f6831af | 02006f6831af9dcba3e76c79d0849199f131e79b98712edcab06becd899afd94 |
| 2026-12-18T12:49:28Z | 1 | chain_manager (`chains`) | OK | 56 | i-105882bd4dda | 105882bd4ddaf849b1258677a46c390e580049bed87753ac6cc06fac569bee9b |
| 2026-12-18T12:49:28Z | 1 | wert_pfad (`wert`) | OK | 54 | i-92cf2fc7811d | 92cf2fc7811d7c6c89d2672d4faa442864bc1a7e834f612f802ed159d31bb3bd |
| 2026-12-18T12:49:28Z | 1 | side_chain_bridge (`bridge`) | OK | 57 | i-f03558d1014b | f03558d1014b43f117c610b601f6692ac535e90ebe1bc0f80a318ade888ddb6b |
| 2026-12-18T12:49:28Z | 1 | bridge_kette (`bridgekette`) | OK | 56 | i-af14abd81f9c | af14abd81f9c79fce01fa4d0e6e9be1b525dd28c1325e528d65ee933e2498153 |
| 2026-12-18T12:49:28Z | 1 | eigentuemer (`owner`) | OK | 55 | i-36ee7c698157 | 36ee7c698157ccdad582c5b43a8454fa519d69824f4bbd9597fb2c5b4917462b |
| 2026-12-18T12:49:28Z | 1 | telegram_bot (`bot --trocken`) | OK | 57 | i-ab6e5236a8b8 | ab6e5236a8b85a8697a94da1f59a1a2680bc18e6f64c01e6a4b3f6f8a927db13 |
| 2026-12-18T12:49:28Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 56 | i-520ab7e5df35 | 520ab7e5df358e5e4c4b19517136001dcc86bd39d75be97d69e9a12abf64ee6a |
| 2026-12-18T12:49:28Z | 1 | historie (`historie`) | OK | 91 | i-52761e585831 | 52761e585831f1c3db3ad705e091b32b274a23e191668224dabdb30488de4239 |
| 2026-12-18T12:49:28Z | 1 | verzahnung (`verzahnung`) | OK | 71 | i-9c87809b6dfc | 9c87809b6dfc370b300639513f0390cc95893bb7a28f0b76094721e5d10280bb |
| 2026-12-18T12:49:28Z | 1 | seiten_status (`seiten`) | OK | 55 | i-cbb9c3931417 | cbb9c3931417b9fcdad6048c0128bdfcb7903018004d7d7062fde7f00e4b213c |
| 2026-12-18T12:49:28Z | 1 | jettons (`jettons`) | OK | 55 | i-b3729e441d11 | b3729e441d118ced2d693cdcc1d2c1138434bfe3d6eb9371bd4b55d9483ee8c8 |
| 2026-12-18T12:49:28Z | 1 | cell_kette (`kette`) | OK | 56 | i-82043c383854 | 82043c38385464a7a01ea8f940051d6a9736f77a7dddb68453f69187220b76d9 |
| 2026-12-18T12:49:28Z | 1 | frontend (`ui alle`) | OK | 55 | i-362885082e19 | 362885082e19d3991bcee55805ae15a73e1e50ec72c11fec0ed7a90f5c906796 |
| 2026-12-18T12:49:28Z | 1 | charts (`charts`) | OK | 55 | i-36b40ee13997 | 36b40ee1399708fbb52f396cc6f4acbf0f0ab654cafb518dfa1c894a6fec00fa |
| 2026-12-18T12:49:28Z | 1 | tesserakt (`tesserakt`) | OK | 54 | i-c6b112419711 | c6b1124197114a5da30f5f65af82dc99587fd0c632df689959cb3f9b73557550 |
| 2026-12-18T12:49:28Z | 1 | autopilot_plan (`auto --trocken`) | OK | 54 | i-516ae91a3528 | 516ae91a352836e4949a88420d111ab5b82a704bce51b99a7116e85e8bde7076 |
| 2026-12-18T12:49:29Z | 1 | autopilot_bau (`auto`) | OK | 134 | i-173fa3bf4888 | 173fa3bf488813df7ab0a1488eaa3a15dbd566943a1e25d391333e3debd54ae6 |
| 2026-12-18T12:49:29Z | 1 | qc_sektionen (`qc --trocken`) | OK | 57 | i-3ed976f1bbf0 | 3ed976f1bbf0ac9365ce1b0b8b94d5cc7a40a2f2c2eaa8f8827687742836d02f |
| 2026-12-18T12:49:29Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 75 | i-30e6ac34c9bd | 30e6ac34c9bd7e1b8a0b47f026503d3bc70af87fa66943b131cda1372773b054 |
| 2026-12-18T12:49:29Z | 1 | multi_cli_deploy (`qc`) | OK | 56 | i-a077f9051f02 | a077f9051f02d9cf2e9eed9d2eaf01684ac1f8ff08ecebde14ad1c07bf69d066 |
| 2026-12-18T12:49:29Z | 1 | jk_takt (`qc --puls 4`) | OK | 55 | i-99c13e4a0d41 | 99c13e4a0d41f4b4019ebadcb9449e2328675e1136616b5f9d32dc5192cdc943 |
| 2026-12-18T12:49:29Z | 1 | manifest (`manifest`) | OK | 56 | i-3014c62512e4 | 3014c62512e45c388ddd5fcf9dff19841cc4eca81342325edb4418c2303dd48c |
| 2026-12-18T22:00:38Z | 1 | durchscannen (`scan`) | OK | 123 | i-01f9d7f2c17e | 01f9d7f2c17eafd9281938a561cc617cce2f08f43ecac6f665391b29e70d72e8 |
| 2026-12-18T22:00:45Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6458 | i-224dd631a3be | 224dd631a3be092f52b93910a1a68e24e2a0256b89e814051a138feb847f64d1 |
| 2026-12-18T22:00:45Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 65 | i-9a14ff60933f | 9a14ff60933f89fa376ac3f6edb05081aa8587eebe178cf4f0a137642f014549 |
| 2026-12-18T22:00:45Z | 1 | chain_manager (`chains`) | OK | 66 | i-4dbb45508f61 | 4dbb45508f6144d8cf55f01c75b2e472ced9b13f8ab9aca69138534406367eb1 |
| 2026-12-18T22:00:45Z | 1 | wert_pfad (`wert`) | OK | 64 | i-ae2fd5125119 | ae2fd5125119e3379d8b18d0f6600697395ed375e9d0a87d86e783574cdb943d |
| 2026-12-18T22:00:45Z | 1 | side_chain_bridge (`bridge`) | OK | 65 | i-d2d5f6c26349 | d2d5f6c26349759265a5477f768847bba98c1acf220541f428c357274edf8348 |
| 2026-12-18T22:00:45Z | 1 | bridge_kette (`bridgekette`) | OK | 66 | i-49d8a5f3fb0d | 49d8a5f3fb0dd5cd61fd13de8291b9e529b118d644ca04a8eaacde5ffef95f56 |
| 2026-12-18T22:00:45Z | 1 | eigentuemer (`owner`) | OK | 66 | i-5c9f2447dee2 | 5c9f2447dee2f468bcf505d040beadd9a53a5bd1f37539aed14d5e5cc7644127 |
| 2026-12-18T22:00:45Z | 1 | telegram_bot (`bot --trocken`) | OK | 68 | i-58ba43e71872 | 58ba43e71872963be242af88d0fa59a33de118e772ccba43ba602ab3201dfc47 |
| 2026-12-18T22:00:45Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 68 | i-82eb0dd98c06 | 82eb0dd98c06276743718f5d97914176c3e3957658a44cbabb969f4bc6845cfd |
| 2026-12-18T22:00:45Z | 1 | historie (`historie`) | OK | 103 | i-fe6c215d63bc | fe6c215d63bc40a4258b2292620639c73ad83eb5e4a7b8b540e18537b9a46e42 |
| 2026-12-18T22:00:45Z | 1 | verzahnung (`verzahnung`) | OK | 86 | i-4881c840ef27 | 4881c840ef271a344306a13e5cf2527afc563a606e58dfdbfa0e73ab550fd878 |
| 2026-12-18T22:00:45Z | 1 | seiten_status (`seiten`) | OK | 66 | i-67f019b15ef0 | 67f019b15ef0ba9345d728ca6b59c73f795e3ed2a38dfa51731a8316b4d4d376 |
| 2026-12-18T22:00:45Z | 1 | jettons (`jettons`) | OK | 64 | i-7a529adc246e | 7a529adc246eda45b0a9aca2a44f6245ba686d6b3a446349b2a78178bcebd001 |
| 2026-12-18T22:00:46Z | 1 | cell_kette (`kette`) | OK | 63 | i-02ad5182bdf4 | 02ad5182bdf43bbaa1c79b5f34459eb5cc37f9d606ee140c7d0825957ee424f3 |
| 2026-12-18T22:00:46Z | 1 | frontend (`ui alle`) | OK | 65 | i-894b6548ff56 | 894b6548ff56597f9e6b2ec4e5bbbca364cff02471e16b2976b6d4050a48d87f |
| 2026-12-18T22:00:46Z | 1 | charts (`charts`) | OK | 67 | i-fb45042fba1b | fb45042fba1bbc46515a303433f523414e6aaec3ad9f7631db9824a7df884aac |
| 2026-12-18T22:00:46Z | 1 | tesserakt (`tesserakt`) | OK | 68 | i-993c6b213e68 | 993c6b213e6871049f1c1e04ff63862db1bbcc1bf856a282081eb0599027c2f4 |
| 2026-12-18T22:00:46Z | 1 | autopilot_plan (`auto --trocken`) | OK | 66 | i-15debc70d12a | 15debc70d12a0d5df6f94cc713ce0c9c41491247946c80d841a3cf7e4b5597b5 |
| 2026-12-18T22:00:46Z | 1 | autopilot_bau (`auto`) | OK | 161 | i-f2cce58ab3ee | f2cce58ab3ee593f286ed93b76c59eb1d95d7aa0cdcd1ec1205a6a9a4cfdf9bb |
| 2026-12-18T22:00:46Z | 1 | qc_sektionen (`qc --trocken`) | OK | 68 | i-7b8c29837530 | 7b8c298375300adee0ce92854665a7c4c50a02b18cfca93c8d2ee218a3a6371a |
| 2026-12-18T22:00:46Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 88 | i-587a7ae71251 | 587a7ae71251c4cbd5c07190fbc47ca6bd48752879a72452058ef0d9ab2d31d7 |
| 2026-12-18T22:00:46Z | 1 | multi_cli_deploy (`qc`) | OK | 68 | i-a0272184c675 | a0272184c675598f1912c05807dd9041e460aeb1afbeb1ccbb0892240cf41a8e |
| 2026-12-18T22:00:46Z | 1 | jk_takt (`qc --puls 4`) | OK | 65 | i-0111f155e293 | 0111f155e293edd48639dc52743abd883c364f7b13c039d475d76b095abc472f |
| 2026-12-18T22:00:46Z | 1 | manifest (`manifest`) | OK | 67 | i-50838b8b46bb | 50838b8b46bbdd6799704e7e2d5f7d5882d46ac397b34edc2710a8d0de3aa115 |
| 2026-12-19T05:15:19Z | 1 | durchscannen (`scan`) | OK | 94 | i-8ccef3b53bf8 | 8ccef3b53bf85a4ce3569a4bf7ded0bc999d6e5cc30b95377ee6e376b09f27ec |
| 2026-12-19T05:15:25Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5716 | i-058a00554329 | 058a00554329b4683e6aa52331e36a872ade368b87095d980dc665ca64a6cad6 |
| 2026-12-19T05:15:25Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 66 | i-0e94a58bbaea | 0e94a58bbaea7fd6957caf148c6ac69a074ac78088be6c2e4e7f5fd42d4a8687 |
| 2026-12-19T05:15:25Z | 1 | chain_manager (`chains`) | OK | 65 | i-342664f90335 | 342664f903356cce45dc992ba9a2217f0664c4139c1ba1bd26a473b82e1f1338 |
| 2026-12-19T05:15:25Z | 1 | wert_pfad (`wert`) | OK | 61 | i-ca984cea124c | ca984cea124c90357aeec677a26cd48c804d6dc429eb3b3d41a69654f3fc5428 |
| 2026-12-19T05:15:25Z | 1 | side_chain_bridge (`bridge`) | OK | 61 | i-e9ed49632cf1 | e9ed49632cf1dd9139d1b052dab15536a445d1bce9fd99482d1f7bd2435f4bf4 |
| 2026-12-19T05:15:25Z | 1 | bridge_kette (`bridgekette`) | OK | 62 | i-92fa5956b2a3 | 92fa5956b2a3553fac4cdee3416e5e25ae995a11fc7fc78038d0a51063e759c7 |
| 2026-12-19T05:15:25Z | 1 | eigentuemer (`owner`) | OK | 61 | i-ea43118a726a | ea43118a726ad384dfb3c55a23656e96f4954480df36cb332f37ffa461b1489b |
| 2026-12-19T05:15:25Z | 1 | telegram_bot (`bot --trocken`) | OK | 65 | i-abbb15a11adc | abbb15a11adc71116ad59258a7b18b7dc53b9053bd8b4bcfb823a97bd9ca0e84 |
| 2026-12-19T05:15:25Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 65 | i-509d2189c08b | 509d2189c08b5b54f4743fab7085d35e8cb3010d3f51f6a23cf297e4bc203f6e |
| 2026-12-19T05:15:26Z | 1 | historie (`historie`) | OK | 108 | i-5878fc738aa9 | 5878fc738aa9372d71f0bd8ee3d2d01328c31a15a136d19d192b1e46243b13a1 |
| 2026-12-19T05:15:26Z | 1 | verzahnung (`verzahnung`) | OK | 79 | i-c8e4c1059037 | c8e4c1059037bdbd586142dc6bd30c60fa5389746ea0fe421c8b064221d442a5 |
| 2026-12-19T05:15:26Z | 1 | seiten_status (`seiten`) | OK | 60 | i-05737a25474e | 05737a25474ea92e3d4305542de6e164642a7aea9a4249a89b48aba0dd2c4c11 |
| 2026-12-19T05:15:26Z | 1 | jettons (`jettons`) | OK | 60 | i-e8c083a7c88f | e8c083a7c88f8e3403b0434131c44c5ada27a8e60652d21ca1de9bf0c2550ffc |
| 2026-12-19T05:15:26Z | 1 | cell_kette (`kette`) | OK | 61 | i-79603dbd7f89 | 79603dbd7f890a647e3ccbf58c2ca4300547c50b4ce637ac0360c77f52fa0565 |
| 2026-12-19T05:15:26Z | 1 | frontend (`ui alle`) | OK | 62 | i-8a4c3798ba21 | 8a4c3798ba213bc64c8f41f33a6957db201cafec7c2ad24576ee987bc785030c |
| 2026-12-19T05:15:26Z | 1 | charts (`charts`) | OK | 62 | i-0e56b9274009 | 0e56b9274009d89896cba29be90f1aefa6001ff76307f9c57bb7b5a25378c02d |
| 2026-12-19T05:15:26Z | 1 | tesserakt (`tesserakt`) | OK | 76 | i-d73c33c61363 | d73c33c61363b3dd368180552abed1f948f00fb65d8a8374e5edb84cca99437f |
| 2026-12-19T05:15:26Z | 1 | autopilot_plan (`auto --trocken`) | OK | 74 | i-29ea9cbaf864 | 29ea9cbaf864d71bcf35a5921bf0942b9c0fefc03037a657f5a5adf9c94a7848 |
| 2026-12-19T05:15:26Z | 1 | autopilot_bau (`auto`) | OK | 153 | i-bd83cc81e178 | bd83cc81e178f687e4d72e1aae292bcb0c7ca7da6217934d98fffa2c9f3340c3 |
| 2026-12-19T05:15:26Z | 1 | qc_sektionen (`qc --trocken`) | OK | 63 | i-ec7003ba2afc | ec7003ba2afc2e9c7075ca458f16c446fa4ade7fc0ee44cb6c34e0cb9b11c56e |
| 2026-12-19T05:15:26Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 84 | i-e46a2b7dbf05 | e46a2b7dbf058cb1a8f78c1a22ca40ea4c04d095fd6b13478d77e74b54c18e94 |
| 2026-12-19T05:15:26Z | 1 | multi_cli_deploy (`qc`) | OK | 62 | i-d7e933cdba64 | d7e933cdba64e671e6e239aa26c9283db1ec698b543d084ec9e19894f35cbaa9 |
| 2026-12-19T05:15:26Z | 1 | jk_takt (`qc --puls 4`) | OK | 62 | i-d591ed548fb3 | d591ed548fb3dc28d6fc0c62318296fb269df7042a44d9444fab7b4e93061b9a |
| 2026-12-19T05:15:27Z | 1 | manifest (`manifest`) | OK | 61 | i-fcc9ac07a9db | fcc9ac07a9db9bc6e709f80c1493a03f1a4e8b30408642a1e25894542340efc6 |
| 2026-12-19T12:12:27Z | 1 | durchscannen (`scan`) | OK | 103 | i-eee3ba636c13 | eee3ba636c13442d05b8a71e7fcede804dcf670b538aad8b0cb26c873c2bf832 |
| 2026-12-19T12:12:33Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6057 | i-9c381b549706 | 9c381b549706d604dd49b1cde9d0d9edbf962bbb3f95114ce23a081d009a303f |
| 2026-12-19T12:12:34Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 76 | i-659230d612bf | 659230d612bf9daab7f1388ec1738c91246be1c1ae2635b67b501d243da6143b |
| 2026-12-19T12:12:34Z | 1 | chain_manager (`chains`) | OK | 75 | i-76eec4523ba5 | 76eec4523ba5726e0ba14c2ce3e48d9e8cb4d39d1664f563ade0efdba8fa4bef |
| 2026-12-19T12:12:34Z | 1 | wert_pfad (`wert`) | OK | 76 | i-7ce1f3f48815 | 7ce1f3f488154959b0bc79bc9e373f5d7d725029cd0f0ecf34c979aff93207e6 |
| 2026-12-19T12:12:34Z | 1 | side_chain_bridge (`bridge`) | OK | 77 | i-684903d84313 | 684903d84313155737dddee74ab7872624cf0a3678bc6c98144bb456432c25d8 |
| 2026-12-19T12:12:34Z | 1 | bridge_kette (`bridgekette`) | OK | 75 | i-c6a3a9becf50 | c6a3a9becf50c5579d578cf64f61dc479ab119ff8262a5a490e2e7532e89c4f2 |
| 2026-12-19T12:12:34Z | 1 | eigentuemer (`owner`) | OK | 77 | i-c6d9f94433c9 | c6d9f94433c9df915300a3b0ee8f679a3f91e247f1aa9b04fadb3d368db1be98 |
| 2026-12-19T12:12:34Z | 1 | telegram_bot (`bot --trocken`) | OK | 77 | i-e3dc3c96360d | e3dc3c96360d9c9b88ea5fa56487a2c3fa0318e5360ed49ebbf7704b89a53555 |
| 2026-12-19T12:12:34Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 82 | i-05caf4803d2f | 05caf4803d2f6901914007f13a7128249964dbc83dca21087828fb7e785178df |
| 2026-12-19T12:12:34Z | 1 | historie (`historie`) | OK | 129 | i-4ab3316f11d2 | 4ab3316f11d27f2711f1de949e8f63122e81b3f1f2be99ea642378e7796a8d74 |
| 2026-12-19T12:12:34Z | 1 | verzahnung (`verzahnung`) | OK | 102 | i-4c94428766b8 | 4c94428766b89eb32a9626c7707de1f4a674c1f2d28b6998ba48ec4c9a3e01d6 |
| 2026-12-19T12:12:34Z | 1 | seiten_status (`seiten`) | OK | 75 | i-91713eefe73f | 91713eefe73f0dd8cfea01ef50deef1810be3aec54ee72866694fa9272e7888f |
| 2026-12-19T12:12:34Z | 1 | jettons (`jettons`) | OK | 77 | i-c82f07592cf2 | c82f07592cf232ac3a5b5030d6fcc4143e7ecefb5c9a0082844c66a849b7507b |
| 2026-12-19T12:12:35Z | 1 | cell_kette (`kette`) | OK | 75 | i-fbe922943d7e | fbe922943d7ed5a8f4e32b66c674d88c891c975dfd0483bbfcc5d95518eb073d |
| 2026-12-19T12:12:35Z | 1 | frontend (`ui alle`) | OK | 76 | i-0769f9123ecb | 0769f9123ecbcb3f8bd11441cb20d0537c53b115cb154a0b418ed5dfe23a026f |
| 2026-12-19T12:12:35Z | 1 | charts (`charts`) | OK | 76 | i-84b9196a0287 | 84b9196a02874f645731475cc45e6f52ea62f8776428d0bc18f90665966bbc87 |
| 2026-12-19T12:12:35Z | 1 | tesserakt (`tesserakt`) | OK | 82 | i-b8bd79b27cf1 | b8bd79b27cf1a0851a36695b38d5e2061d19d8d2b20a85ad322095fe7b9753c0 |
| 2026-12-19T12:12:35Z | 1 | autopilot_plan (`auto --trocken`) | OK | 77 | i-7be3ae7f1f89 | 7be3ae7f1f89b63b0a45bd15e5d78f5db561c8a7675721e2dbbed44985037115 |
| 2026-12-19T12:12:35Z | 1 | autopilot_bau (`auto`) | OK | 187 | i-b4861fde8495 | b4861fde8495d1e8066da9e000c9cb8d0d169baf2d44001520d26465201d7bcd |
| 2026-12-19T12:12:35Z | 1 | qc_sektionen (`qc --trocken`) | OK | 78 | i-4a92eca53e66 | 4a92eca53e66cba06ba9cef4b32b6ce0e9b0e58a8db6bdb9406e630d53dd72e1 |
| 2026-12-19T12:12:35Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 106 | i-a4b47a0d7f75 | a4b47a0d7f75ff317b851fa0a78eb2ea88650f06d47553eaa007dc99dfe69d5e |
| 2026-12-19T12:12:35Z | 1 | multi_cli_deploy (`qc`) | OK | 77 | i-7fbc6f51422b | 7fbc6f51422b8dd1d8571b6c893b5c222e893f4a6bec5814acd09f78922edae7 |
| 2026-12-19T12:12:35Z | 1 | jk_takt (`qc --puls 4`) | OK | 75 | i-e03049771f49 | e03049771f49841644455d8bbf4db532456c4c4d867348453e0aad9acfbe7549 |
| 2026-12-19T12:12:35Z | 1 | manifest (`manifest`) | OK | 76 | i-6e39c8b6f26d | 6e39c8b6f26daf6a34e630ee1b443829e608a6b8e7dd10555a45d53388dc868e |
| 2026-12-19T17:08:15Z | 1 | durchscannen (`scan`) | OK | 158 | i-988ab89f2efe | 988ab89f2efe1ebb6efb44f909208b4aa88691773d9096af61e1b2e2e9f4b7db |
| 2026-12-19T17:08:22Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6207 | i-ee1970faa80b | ee1970faa80ba0dded074b7c46c2ad9915efa4258ea1226da44b5617aeb1f854 |
| 2026-12-19T17:08:22Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 73 | i-2bf85ab2f01d | 2bf85ab2f01d2e57ecc923514a5791fac2a4abd6e1be2e6546569c971364e175 |
| 2026-12-19T17:08:22Z | 1 | chain_manager (`chains`) | OK | 74 | i-5af32a5ae914 | 5af32a5ae9143cd2bc7223777f87f12d73deea18e417a9ad39d4d7eb7b7075d5 |
| 2026-12-19T17:08:22Z | 1 | wert_pfad (`wert`) | OK | 75 | i-65ca3d4ddc74 | 65ca3d4ddc747477f03d2362984ac8e84efb43191d651c1b96d0392b994e6f82 |
| 2026-12-19T17:08:22Z | 1 | side_chain_bridge (`bridge`) | OK | 77 | i-dbae8f7b555b | dbae8f7b555b4cf354ee87af58b4c6d7e66abba44995d7adc4d1b8af0a961b9e |
| 2026-12-19T17:08:22Z | 1 | bridge_kette (`bridgekette`) | OK | 78 | i-6ed3a55a47ba | 6ed3a55a47baf1d67355a7030582739529705316f72a1c274962a5f0a093a345 |
| 2026-12-19T17:08:22Z | 1 | eigentuemer (`owner`) | OK | 75 | i-8bca4f1e5591 | 8bca4f1e5591bb8104875d06069cf08b0836c0b62afdc6fdd68bf7a66ab9fa95 |
| 2026-12-19T17:08:22Z | 1 | telegram_bot (`bot --trocken`) | OK | 77 | i-438597a7ef5b | 438597a7ef5b2b991e294b1e5583e4027d30778abcc8ef204155c774e648477d |
| 2026-12-19T17:08:22Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 78 | i-b42381cf0dff | b42381cf0dffb576bd2dc7ac8c6799c8d727da4ae7405ed38b3a471785bc588c |
| 2026-12-19T17:08:22Z | 1 | historie (`historie`) | OK | 129 | i-b70c5abf33eb | b70c5abf33eb007af8851152c38d07b562a92ec10f7be578b11c4023cc6b7a98 |
| 2026-12-19T17:08:22Z | 1 | verzahnung (`verzahnung`) | OK | 98 | i-9d2281c28878 | 9d2281c288785645bfc034ee49f5de95e2e59dacc7c6d9443ecfe6037157378e |
| 2026-12-19T17:08:23Z | 1 | seiten_status (`seiten`) | OK | 74 | i-1a7e82832744 | 1a7e828327444eec5d7daca0207ea466e8fd6782c6d0c88134fbd2da3663ad79 |
| 2026-12-19T17:08:23Z | 1 | jettons (`jettons`) | OK | 75 | i-60847c4cb04f | 60847c4cb04f97888214ee08ac364f0d9b18f206bee32398b6142324631c6678 |
| 2026-12-19T17:08:23Z | 1 | cell_kette (`kette`) | OK | 76 | i-510a4d171621 | 510a4d1716218ce9c2157bd50f7790292ad6700dd4656829babd8b760e9dc1e1 |
| 2026-12-19T17:08:23Z | 1 | frontend (`ui alle`) | OK | 75 | i-aa2501d135e7 | aa2501d135e78bf7d7707bae76c65e706c78678306b472c23e73b8ca1ad89645 |
| 2026-12-19T17:08:23Z | 1 | charts (`charts`) | OK | 75 | i-88b0a4777720 | 88b0a4777720eb209b47fd6abed1008e27205c1a27cb3af63b19a8c24a4a057e |
| 2026-12-19T17:08:23Z | 1 | tesserakt (`tesserakt`) | OK | 74 | i-6da715104cb2 | 6da715104cb235bf33ebd2641eb6dadfbeaf2ec3ac9c505c213af51ae97ac113 |
| 2026-12-19T17:08:23Z | 1 | autopilot_plan (`auto --trocken`) | OK | 75 | i-87ce803ddc18 | 87ce803ddc1831a0b0e1d3f75e42afec88a0a919b6e0b3e8bb8e650308eecd9d |
| 2026-12-19T17:08:23Z | 1 | autopilot_bau (`auto`) | OK | 181 | i-e99ce623de09 | e99ce623de0904b157b6183bc0f0f0d9e36ed0247ae8c2d48ca20886d7cccc34 |
| 2026-12-19T17:08:23Z | 1 | qc_sektionen (`qc --trocken`) | OK | 77 | i-85a083423c09 | 85a083423c09fb8468d27532e8fc55483396625d9c9544bd7c32d9d44e5c6312 |
| 2026-12-19T17:08:23Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 102 | i-23d7282e9ca0 | 23d7282e9ca0c786d9a962fa9f96ab6a9dfb10a91855771bb5465934143467f8 |
| 2026-12-19T17:08:23Z | 1 | multi_cli_deploy (`qc`) | OK | 78 | i-b175d2cc57c7 | b175d2cc57c7b03e9f1b5a4764c375dc4054b6f62ed0f57da4ddabf0c570de58 |
| 2026-12-19T17:08:24Z | 1 | jk_takt (`qc --puls 4`) | OK | 73 | i-e117478cd04d | e117478cd04df6741975e65592ef2c1bbeb40d12ee9f03030adb4f9463d3ae10 |
| 2026-12-19T17:08:24Z | 1 | manifest (`manifest`) | OK | 77 | i-f304cb85d0ea | f304cb85d0ea833a9b0a73048dfa454e8a84a2bd977402e6a19d11525934c6e5 |
| 2026-12-19T21:20:45Z | 1 | durchscannen (`scan`) | OK | 196 | i-acb8842f1698 | acb8842f16987276fcc4c568a9c59c2f83535a6e7e1fa8814bf5d849345df126 |
| 2026-12-19T21:20:51Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5771 | i-0db2a11ee5ae | 0db2a11ee5ae0e996dfd24e843d2aaf9c7931d0fe825049d2ffe633c36c4e0f9 |
| 2026-12-19T21:20:51Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 91 | i-acc470d56858 | acc470d568587ac7baef20e9f09412750ec21afed375423a134d46b8690871c9 |
| 2026-12-19T21:20:51Z | 1 | chain_manager (`chains`) | OK | 92 | i-835bee32dff0 | 835bee32dff00fd6d5dbb852add22abed54dee3835d77a2bb1a5cfe5340ee50f |
| 2026-12-19T21:20:51Z | 1 | wert_pfad (`wert`) | OK | 90 | i-83f22adfbd98 | 83f22adfbd985aa55d22779ce8b817762572a9d7481008ae0bc7b7c929efa247 |
| 2026-12-19T21:20:51Z | 1 | side_chain_bridge (`bridge`) | OK | 91 | i-3b5e10bb6ade | 3b5e10bb6ade23829a0af33dec8abcbdedc46411dc9e231dde1f657657d302d4 |
| 2026-12-19T21:20:51Z | 1 | bridge_kette (`bridgekette`) | OK | 92 | i-61ffe8e6cdbf | 61ffe8e6cdbf34c03678ff04edd0da0a61792659024de16628f22e9e9c8634f2 |
| 2026-12-19T21:20:51Z | 1 | eigentuemer (`owner`) | OK | 91 | i-fe4adbc3933c | fe4adbc3933cdc6282734f3448c9622c73a198fb58421b40080b82e66930590d |
| 2026-12-19T21:20:51Z | 1 | telegram_bot (`bot --trocken`) | OK | 93 | i-53c563df976d | 53c563df976d018b7a2fafd3a54fc189defdc3533492fbae9c68cf7bd9baac3c |
| 2026-12-19T21:20:51Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 94 | i-85df4c6684bc | 85df4c6684bc6bb5e11e77a859a12638e13bf0a315fe44b5f69c9f1c0c52a796 |
| 2026-12-19T21:20:52Z | 1 | historie (`historie`) | OK | 155 | i-d0ee1f23a09d | d0ee1f23a09df2ab999de526ef9f64116e15ea09782f8e3464eb1f5582569aaa |
| 2026-12-19T21:20:52Z | 1 | verzahnung (`verzahnung`) | OK | 120 | i-5fb214449535 | 5fb214449535c640c636821506bebdc407674e8c9c035f4fa3a715be202f0c79 |
| 2026-12-19T21:20:52Z | 1 | seiten_status (`seiten`) | OK | 91 | i-d58d1993bd0f | d58d1993bd0f1215314fa0320d4be1d869d8654e6ca664dc5cefef9d6164f6a5 |
| 2026-12-19T21:20:52Z | 1 | jettons (`jettons`) | OK | 91 | i-e2be6c578f02 | e2be6c578f021896583bc79e71438d9701371248a0682493a73b86493ce3807a |
| 2026-12-19T21:20:52Z | 1 | cell_kette (`kette`) | OK | 90 | i-86f58fe94868 | 86f58fe9486857ee909513ceaea60521ccf12c9a905bee854b0efab281950883 |
| 2026-12-19T21:20:52Z | 1 | frontend (`ui alle`) | OK | 91 | i-addfda2324c4 | addfda2324c443978213c24a030d5b81c2cfd2f490e589ddb45058560115ee55 |
| 2026-12-19T21:20:52Z | 1 | charts (`charts`) | OK | 90 | i-fde3fe641af9 | fde3fe641af942513f8728bc2fefbb078ed2f04c1bab6f53d640b3e95f01dd91 |
| 2026-12-19T21:20:52Z | 1 | tesserakt (`tesserakt`) | OK | 90 | i-e1efc4d320bc | e1efc4d320bc427baa769f2a97cbd35c4dcd687c5ddd2c3ae81d813d1b53a0ff |
| 2026-12-19T21:20:52Z | 1 | autopilot_plan (`auto --trocken`) | OK | 90 | i-92e8f59eb7ef | 92e8f59eb7ef9aaab3fc4b6a707c259e204d2027f633640e1eb8327e94ca084f |
| 2026-12-19T21:20:52Z | 1 | autopilot_bau (`auto`) | OK | 232 | i-d46710e837c7 | d46710e837c7c112ab2a37999ee80debe05fedcd1c43127dd65a620679ae53b3 |
| 2026-12-19T21:20:53Z | 1 | qc_sektionen (`qc --trocken`) | OK | 91 | i-67847f48d9df | 67847f48d9df3f3e82d1643523cfecf4cab486ae2a611a86debf2c4e6d8f0a17 |
| 2026-12-19T21:20:53Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 124 | i-32267df19f75 | 32267df19f75f4b67877e3fe8a5b17c4da2508b7bb4c1e0141b7c6f1938e1d32 |
| 2026-12-19T21:20:53Z | 1 | multi_cli_deploy (`qc`) | OK | 92 | i-d19cf46952dd | d19cf46952ddf7d4b895cdb2f0db1a0360a67ed99a0702a9b50cc55ae6d2e216 |
| 2026-12-19T21:20:53Z | 1 | jk_takt (`qc --puls 4`) | OK | 91 | i-078a6cc24fd4 | 078a6cc24fd44d31a158b4ff654b23006517a0b117d07eb6dceac95a9692d3f2 |
| 2026-12-19T21:20:53Z | 1 | manifest (`manifest`) | OK | 93 | i-3f0e65633d9e | 3f0e65633d9e0ab259e90f5682a4b6fb5d961907d9d953f5565fad94cba00197 |
| 2026-12-20T05:04:00Z | 1 | durchscannen (`scan`) | OK | 161 | i-ff37dd4dc900 | ff37dd4dc9007a817ce09f1fa2d177c39a73515bde441377492b146c1e620253 |
| 2026-12-20T05:04:07Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6369 | i-c89c07cf279e | c89c07cf279e2dba1956d59a63857a5a1d27259bb1d383d623ea5f33b340c20c |
| 2026-12-20T05:04:07Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 82 | i-f81b7ba41e8f | f81b7ba41e8f45acdeaacfdee62c03541262351b8b0a5c035b5cb7f247f957e1 |
| 2026-12-20T05:04:07Z | 1 | chain_manager (`chains`) | OK | 83 | i-d450bcc0bbda | d450bcc0bbda34d0a3b296d2c998b89e3d02c0f16f3b0204e298666314404090 |
| 2026-12-20T05:04:07Z | 1 | wert_pfad (`wert`) | OK | 81 | i-1229fed6f69e | 1229fed6f69e5ae1a54a18afe205cc7fd46a4e67667d663ac02cea2d8f78242c |
| 2026-12-20T05:04:07Z | 1 | side_chain_bridge (`bridge`) | OK | 81 | i-0279979340f4 | 0279979340f4d553103704afd0a71da8a24fc8b9d7f572614aa51b0f8096cbf3 |
| 2026-12-20T05:04:07Z | 1 | bridge_kette (`bridgekette`) | OK | 81 | i-5a78b27c9e28 | 5a78b27c9e28a0ccbe2d67b19f2fb6f2957aa48c4c13f8a032359ce6cc95e930 |
| 2026-12-20T05:04:07Z | 1 | eigentuemer (`owner`) | OK | 81 | i-287c15eb9c31 | 287c15eb9c319183773e5faed44b597154ab50bc5cecbd549a27f9c418df9669 |
| 2026-12-20T05:04:07Z | 1 | telegram_bot (`bot --trocken`) | OK | 82 | i-3849f648990c | 3849f648990cc62e72cf15d2c73dd6547b770c302029b27d158b21f4d4950243 |
| 2026-12-20T05:04:07Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 83 | i-4e56f9e6c451 | 4e56f9e6c4518c823d7971dd15297d3384f26e079f77c0fb6293c6256f4962a5 |
| 2026-12-20T05:04:07Z | 1 | historie (`historie`) | OK | 125 | i-7f9b646f2236 | 7f9b646f22361f870b62b2732c963a8ef162ab73b9fdde07b3270cbc98504c7d |
| 2026-12-20T05:04:07Z | 1 | verzahnung (`verzahnung`) | OK | 106 | i-5bad3886639c | 5bad3886639c7dde36c52cc06877378761d9ea3bf1679a37b39b9bb408f03c50 |
| 2026-12-20T05:04:07Z | 1 | seiten_status (`seiten`) | OK | 81 | i-cfa24c5a3407 | cfa24c5a34071a37bbe31e278739c9ee04970116f02ca0b602f70d085db7f6aa |
| 2026-12-20T05:04:08Z | 1 | jettons (`jettons`) | OK | 80 | i-7dabf6a13509 | 7dabf6a135099828ff37f435346c6a58b8b46ce00a29e7414fefbad6237308bc |
| 2026-12-20T05:04:08Z | 1 | cell_kette (`kette`) | OK | 80 | i-2d7655da4a78 | 2d7655da4a78c397b46c65802a8ea928e2f526b0bbf82707c1bcfe41f2d8f505 |
| 2026-12-20T05:04:08Z | 1 | frontend (`ui alle`) | OK | 80 | i-d653cd3ae312 | d653cd3ae3126ba5055a30ee8c03f89aa0b04a139684f3f0577546bec31c2623 |
| 2026-12-20T05:04:08Z | 1 | charts (`charts`) | OK | 79 | i-b6cf29ef8894 | b6cf29ef889482c85c2f7d0bfb4c91fbfa8adf1badd53e089d840928edb7edd4 |
| 2026-12-20T05:04:08Z | 1 | tesserakt (`tesserakt`) | OK | 79 | i-51a60757487f | 51a60757487f6c2cea4bba554ece358c7f2698f7872f2abb3c4996d1a68f80ba |
| 2026-12-20T05:04:08Z | 1 | autopilot_plan (`auto --trocken`) | OK | 80 | i-175e2228db68 | 175e2228db68488298bda884282dab480427158454e47188a27af84169d534e0 |
| 2026-12-20T05:04:08Z | 1 | autopilot_bau (`auto`) | OK | 195 | i-a64b32630a4e | a64b32630a4e60247b0f7852ae10c5b7d6b9f65156011756389807b56dfbf90d |
| 2026-12-20T05:04:08Z | 1 | qc_sektionen (`qc --trocken`) | OK | 82 | i-d729c2e4879e | d729c2e4879eb2195a79ab1ab6c904b00e0edb276fae356dbc5599907883f85e |
| 2026-12-20T05:04:08Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 109 | i-9be64c1bca5c | 9be64c1bca5c49ac450a191712111926b6fd1ec24619c238f17db153ed131825 |
| 2026-12-20T05:04:08Z | 1 | multi_cli_deploy (`qc`) | OK | 80 | i-1ea636cc59d7 | 1ea636cc59d7404377f9baa9586ebbf5edcf15020beb7c5965a4eedb83ebb694 |
| 2026-12-20T05:04:09Z | 1 | jk_takt (`qc --puls 4`) | OK | 79 | i-bb8c1060ad44 | bb8c1060ad444cacd4833d4945ed6c4531a6f518124101eef2245450bc39ba7f |
| 2026-12-20T05:04:09Z | 1 | manifest (`manifest`) | OK | 80 | i-f6865c4041aa | f6865c4041aa2e1f5f0d1c503b69abc81f706b83430c98b35e35344dd3aee1bd |
| 2026-12-20T12:20:40Z | 1 | durchscannen (`scan`) | OK | 159 | i-4eaa8d705dec | 4eaa8d705decda79b268eaa63d72e4b21e75164e3b81233b72b2f1dac38aeb28 |
| 2026-12-20T12:20:46Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5779 | i-87a52114ee8f | 87a52114ee8f356c276a5191fd54d1edecdee99a0fc96c9ea5aa5193b2cd926b |
| 2026-12-20T12:20:46Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 95 | i-192c98f38529 | 192c98f38529a414ae07f84cacd18c27439741f6cc6a3da83a01a1b027a05eda |
| 2026-12-20T12:20:46Z | 1 | chain_manager (`chains`) | OK | 97 | i-b7615b98d597 | b7615b98d597d42471b6e652788cf4878c4e6a0c109e2798e8346f1ba7b68339 |
| 2026-12-20T12:20:46Z | 1 | wert_pfad (`wert`) | OK | 98 | i-77b53cfa8283 | 77b53cfa828311432dd0a3824188b6fcd022f2133a38796e79a5ef8d85f7e097 |
| 2026-12-20T12:20:46Z | 1 | side_chain_bridge (`bridge`) | OK | 97 | i-4d9f311c560a | 4d9f311c560a003526bb4c9e9d1c6162a90e2ad84c9cf313d4c5554110d53ad7 |
| 2026-12-20T12:20:46Z | 1 | bridge_kette (`bridgekette`) | OK | 95 | i-5ac4d520b590 | 5ac4d520b59024e7c86c1d8356b7f26ca86529f4da65cf7b2bb4a181e6666980 |
| 2026-12-20T12:20:46Z | 1 | eigentuemer (`owner`) | OK | 95 | i-6a78eec630e1 | 6a78eec630e145aebb59cf8ca03ce1eb13a8497b691c4f8dc61ad069df079b0e |
| 2026-12-20T12:20:46Z | 1 | telegram_bot (`bot --trocken`) | OK | 98 | i-4e79fdbf228c | 4e79fdbf228c1554fc13dd9d8ec15273f76814a0c50b3950586c69242b859f3e |
| 2026-12-20T12:20:46Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 98 | i-cd75e18ca9cd | cd75e18ca9cdf3636bf02a2839aefec70291988352d6cf399c4273cb2169803e |
| 2026-12-20T12:20:47Z | 1 | historie (`historie`) | OK | 160 | i-12dc02689425 | 12dc026894259d02dc2a1518d6d94604eee4f9103cf0eba27951f0bbc551914e |
| 2026-12-20T12:20:47Z | 1 | verzahnung (`verzahnung`) | OK | 126 | i-8f06d6ff428e | 8f06d6ff428e783470cbfeca3eea2c8fdbdfd8748ae204b7ff437b379eb051a0 |
| 2026-12-20T12:20:47Z | 1 | seiten_status (`seiten`) | OK | 93 | i-e7bb404cc5c6 | e7bb404cc5c6ab72c48f69ca0f74c64d1b04785d415342d7a29d2ea5b2d3df45 |
| 2026-12-20T12:20:47Z | 1 | jettons (`jettons`) | OK | 93 | i-c2a180e3fd5d | c2a180e3fd5da3d553f0ab03f42a37fd60e4c9e133a6007d5c45f835e4f86597 |
| 2026-12-20T12:20:47Z | 1 | cell_kette (`kette`) | OK | 97 | i-340455706f28 | 340455706f28e259eedf158b7939be59efcc768e325b2b7fb3c0fc59f5e6a1e1 |
| 2026-12-20T12:20:47Z | 1 | frontend (`ui alle`) | OK | 96 | i-bf683f67d100 | bf683f67d10025a00ea72122fd2fe81a3f0ce6ff7b2168ee14941e8aede7aa5f |
| 2026-12-20T12:20:47Z | 1 | charts (`charts`) | OK | 93 | i-6659dd8fda88 | 6659dd8fda88e597437e0f5c51c1a5ff8bf987a4474587bafe7370d4687ead0b |
| 2026-12-20T12:20:47Z | 1 | tesserakt (`tesserakt`) | OK | 95 | i-055e3087767f | 055e3087767ff4da8aceeb05a9d14e7810d8b7e2add1e50680f4cc84451df328 |
| 2026-12-20T12:20:47Z | 1 | autopilot_plan (`auto --trocken`) | OK | 97 | i-33b880642e02 | 33b880642e02f43a23a846bd7358a45c0b09881d5001c645fd3dafbe7fece868 |
| 2026-12-20T12:20:48Z | 1 | autopilot_bau (`auto`) | OK | 235 | i-c6d898872cbc | c6d898872cbcbdb8466c18604268a85f2030d4f1e26fd26f750779e09ebf1541 |
| 2026-12-20T12:20:48Z | 1 | qc_sektionen (`qc --trocken`) | OK | 98 | i-70bca4f4ffba | 70bca4f4ffba396e2e5cc8e304e0df6d07596983f59db4ea887cb45f7ea465a5 |
| 2026-12-20T12:20:48Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 128 | i-7b4093e39664 | 7b4093e3966492f830cd9b9b4d07f4d98914fc03cf1cab1232e3611d1fecd330 |
| 2026-12-20T12:20:48Z | 1 | multi_cli_deploy (`qc`) | OK | 96 | i-b7cab69d94e1 | b7cab69d94e1f970fb5503a9d39173fea1118c22d1b398950f303114b1e0dc2d |
| 2026-12-20T12:20:48Z | 1 | jk_takt (`qc --puls 4`) | OK | 96 | i-f5fc9890adae | f5fc9890adae5a71d618eae884fbb0a26e79cde16c2b757dc1dd9fc0438f0647 |
| 2026-12-20T12:20:48Z | 1 | manifest (`manifest`) | OK | 94 | i-ee01a15e6af3 | ee01a15e6af32c532872878f3638cc88c884a4a7032b4e2a3f9890a0a4cd67c7 |
| 2026-12-20T21:38:29Z | 1 | durchscannen (`scan`) | OK | 251 | i-9822ac27cf1e | 9822ac27cf1e9f3ba28653903b6d2ae3d7d48bac132959dda17452829ea6b85f |
| 2026-12-20T21:38:35Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6204 | i-ba45c74f7a4f | ba45c74f7a4ffeb7260330d114ec9ec2090465a4612096f20f77f88a400c601c |
| 2026-12-20T21:38:36Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 92 | i-c1a6bebf129b | c1a6bebf129be5ce0d0dddb5cc598b3b17bfdf59ea67bc12f56c76107685aca7 |
| 2026-12-20T21:38:36Z | 1 | chain_manager (`chains`) | OK | 95 | i-9fa6e84488ca | 9fa6e84488ca47cedf2f6d339be3fc815d6e90082678f2a006bec426331d2ca2 |
| 2026-12-20T21:38:36Z | 1 | wert_pfad (`wert`) | OK | 93 | i-772573363e30 | 772573363e3023b7119481de5aea7bffa5652743b1beabcc5de1770955d8788f |
| 2026-12-20T21:38:36Z | 1 | side_chain_bridge (`bridge`) | OK | 94 | i-fdd0176cc6a9 | fdd0176cc6a9c83238d62829b628946c3c88a1fafb98f5e69bd52d544755f922 |
| 2026-12-20T21:38:36Z | 1 | bridge_kette (`bridgekette`) | OK | 93 | i-b65ed2d8946b | b65ed2d8946b17b9524ad02ae2e0a20f1f60ae4413631ba6dddf8065f4593692 |
| 2026-12-20T21:38:36Z | 1 | eigentuemer (`owner`) | OK | 93 | i-4cddbac8b035 | 4cddbac8b035b9dc93f23a5431128dda60df1ca12854569e6151120942c8bccc |
| 2026-12-20T21:38:36Z | 1 | telegram_bot (`bot --trocken`) | OK | 96 | i-79278003309e | 79278003309e48dc85aac2f6da9199e8fb7f59d1170772be8f025d4469bf0e18 |
| 2026-12-20T21:38:36Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 96 | i-b8eb5d9023bc | b8eb5d9023bc23c452ec2b3782f3c0e881a5d87120c7ff1a95e7085150e3bd22 |
| 2026-12-20T21:38:36Z | 1 | historie (`historie`) | OK | 160 | i-521fa012e015 | 521fa012e015d4c50f6f84e4370821fd85603f6bcefa1b7bbb9a6363d93034e2 |
| 2026-12-20T21:38:37Z | 1 | verzahnung (`verzahnung`) | OK | 126 | i-22bbb4ff905d | 22bbb4ff905d68168a1ebd6d9a9df4b2dae2ac3bd278f42aa82e3c042c0001e8 |
| 2026-12-20T21:38:37Z | 1 | seiten_status (`seiten`) | OK | 94 | i-d97f39a9010c | d97f39a9010c01d244d9e23eb247cfb1731de6d7586288dd05a04312aeff9185 |
| 2026-12-20T21:38:37Z | 1 | jettons (`jettons`) | OK | 94 | i-e040f76effed | e040f76effed933f76dfc851ac17d03b66256c4397d4e9cacd7ad2d75cb9df15 |
| 2026-12-20T21:38:37Z | 1 | cell_kette (`kette`) | OK | 93 | i-1c1e9c604dd8 | 1c1e9c604dd8ef9086f732efcad5bb4d4a563d12a7b9c64b8abeb13e8ffc8370 |
| 2026-12-20T21:38:37Z | 1 | frontend (`ui alle`) | OK | 92 | i-347befdbea9e | 347befdbea9eb7720aadcec471c6811ffe315b34b4c79418f15977da8c155ae3 |
| 2026-12-20T21:38:37Z | 1 | charts (`charts`) | OK | 93 | i-225cb166000e | 225cb166000e0a347364dd69da2e12a9c8a40824fab35635d9bed1028e07dc36 |
| 2026-12-20T21:38:37Z | 1 | tesserakt (`tesserakt`) | OK | 96 | i-878b83ca7e9b | 878b83ca7e9b94801d97ca3576816ee39c23986964d5f12103f37f80530638a4 |
| 2026-12-20T21:38:37Z | 1 | autopilot_plan (`auto --trocken`) | OK | 96 | i-eb76b0364be9 | eb76b0364be9c5c895643f6e1ca6243d5d37d4476889ad1a519587a465ad233f |
| 2026-12-20T21:38:37Z | 1 | autopilot_bau (`auto`) | OK | 240 | i-56590b1449f4 | 56590b1449f41ad623af92b86aec234b0b21d40c05bebc991a94f3a52dd9291f |
| 2026-12-20T21:38:38Z | 1 | qc_sektionen (`qc --trocken`) | OK | 97 | i-2ab16d736277 | 2ab16d7362776592694db2a6c99fb1dd2fd3f460427edae0dac2690cbddae80d |
| 2026-12-20T21:38:38Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 134 | i-4e82c6c979ac | 4e82c6c979acbbb39e34d57066fd263b8dfd14ad34f0c85d566a3d95e323634e |
| 2026-12-20T21:38:38Z | 1 | multi_cli_deploy (`qc`) | OK | 101 | i-45df9e118249 | 45df9e118249a9f63a5828b455a6ca7f3b2921486b66c4a250e005fa9a1c69d4 |
| 2026-12-20T21:38:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 98 | i-2cc2c7d671c2 | 2cc2c7d671c22f7c46e4a6c6f8bc43035ba60ddd47dc73a5f5c3d0e0e79af89d |
| 2026-12-20T21:38:38Z | 1 | manifest (`manifest`) | OK | 99 | i-817422a528c8 | 817422a528c8d037273d453e5bebcbd4ae9272dd8d1b259d7c614ef68dd2f183 |
| 2026-12-21T05:42:57Z | 1 | durchscannen (`scan`) | OK | 140 | i-a64cac4bd746 | a64cac4bd74611f68c3b891aada9826b4bb7302c377e2ce93658678bec7ff95a |
| 2026-12-21T05:43:05Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 7667 | i-7d5715d54ef2 | 7d5715d54ef21c05e08f9ef8f2a76bbd9240c8137a32585aec49f0666797b57f |
| 2026-12-21T05:43:05Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 76 | i-d802c87220f3 | d802c87220f38e412fba2a07ae6bce50f73e563d0fe3590a5f2f02c22e0bfad0 |
| 2026-12-21T05:43:05Z | 1 | chain_manager (`chains`) | OK | 79 | i-34ef12ee7403 | 34ef12ee74039b6c5a516c237ed0dbaa4fd2b00d521b7e6b7cbf5916547380b1 |
| 2026-12-21T05:43:05Z | 1 | wert_pfad (`wert`) | OK | 78 | i-4ec93626a273 | 4ec93626a273df2945bf259fc9aae373be1f425e825ee01ff07fd7638b0ebde3 |
| 2026-12-21T05:43:05Z | 1 | side_chain_bridge (`bridge`) | OK | 76 | i-e8389467b2b0 | e8389467b2b0c4b192a30c42a30caaf7b5fcd63dcbeef746bf7e38d372047586 |
| 2026-12-21T05:43:05Z | 1 | bridge_kette (`bridgekette`) | OK | 77 | i-f95782230e1b | f95782230e1bb00efc796d7cd67bad1cb3c0e21ce37beded1cd27c98adeb2d62 |
| 2026-12-21T05:43:05Z | 1 | eigentuemer (`owner`) | OK | 78 | i-47f5e40ace4d | 47f5e40ace4d0490f6cbc09deabb3d3c008e37536e6d4b3ac548d16f550f14e9 |
| 2026-12-21T05:43:05Z | 1 | telegram_bot (`bot --trocken`) | OK | 79 | i-7d8f2190ba6e | 7d8f2190ba6e825f94c3b09ae2439decebbe865f0d602238746e48c304bba706 |
| 2026-12-21T05:43:05Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 83 | i-ab51d54284e0 | ab51d54284e0b33fbde1e2d2759af5aafec2daff55df9bd38f976e9f4bda02a5 |
| 2026-12-21T05:43:06Z | 1 | historie (`historie`) | OK | 132 | i-df3a4e82bb4d | df3a4e82bb4d40dc5fde84a88b732cdba74f2dba6717d1f593b678b80953a8a9 |
| 2026-12-21T05:43:06Z | 1 | verzahnung (`verzahnung`) | OK | 105 | i-3a3f58957f75 | 3a3f58957f75a723276e99f74cd928c58e2a53331cad46d796be3ff9ac4702e0 |
| 2026-12-21T05:43:06Z | 1 | seiten_status (`seiten`) | OK | 80 | i-1a81acfa7f09 | 1a81acfa7f097aa35a80a0df5537d4bb0556b8eb92d71e9f55ff2a9146091866 |
| 2026-12-21T05:43:06Z | 1 | jettons (`jettons`) | OK | 79 | i-c324c08b04e0 | c324c08b04e0e6f95f81c71db0a76ee94a77cf8fc63cffd227684eea3b2f4aac |
| 2026-12-21T05:43:06Z | 1 | cell_kette (`kette`) | OK | 84 | i-45044f48212e | 45044f48212edbdff9d6b2e21f04224766122d6781023e84751f6fcd0d275253 |
| 2026-12-21T05:43:06Z | 1 | frontend (`ui alle`) | OK | 81 | i-e86234c94586 | e86234c945869e784e28bf946df62c75dc0deafeba6dcd358488b5ca77e038fa |
| 2026-12-21T05:43:06Z | 1 | charts (`charts`) | OK | 81 | i-32bda2bcdecb | 32bda2bcdecb5c5491727072c2015632219c4ea4818a4ad8b2064debb778a99f |
| 2026-12-21T05:43:06Z | 1 | tesserakt (`tesserakt`) | OK | 83 | i-3f5984d7dc2a | 3f5984d7dc2afd555676fba712fe2f61ae8edee7b76b0c75d9c50d1f6456987c |
| 2026-12-21T05:43:06Z | 1 | autopilot_plan (`auto --trocken`) | OK | 81 | i-006dbd1761df | 006dbd1761df9f50fc7e951dabfd9d722677d14228f896a3dd42ce3a2816cc11 |
| 2026-12-21T05:43:06Z | 1 | autopilot_bau (`auto`) | OK | 191 | i-700212ee11ae | 700212ee11aeda0009437d3a1daf8b79e5a8127a4eda6b78a99e2841dc7cb5f0 |
| 2026-12-21T05:43:06Z | 1 | qc_sektionen (`qc --trocken`) | OK | 81 | i-56e2efc5e592 | 56e2efc5e592f129566ffbb7fcb38eb26981c7e329ffb590e3b4bafc58cd6aee |
| 2026-12-21T05:43:07Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 106 | i-b272458b3b08 | b272458b3b083ce4ce9baf7d5bfeb26c9579615cc146d8674a0721575af9a8f7 |
| 2026-12-21T05:43:07Z | 1 | multi_cli_deploy (`qc`) | OK | 83 | i-393cc049c234 | 393cc049c2344c493289ecc05d62123361cba1f0c01cb314b1f39b0dc30b8032 |
| 2026-12-21T05:43:07Z | 1 | jk_takt (`qc --puls 4`) | OK | 78 | i-0372cdbfaedf | 0372cdbfaedfb99d41395532a65173f6720dda1357e498e22e9e08b789dd47ed |
| 2026-12-21T05:43:07Z | 1 | manifest (`manifest`) | OK | 80 | i-2d96de5ed20c | 2d96de5ed20c9ee502a0ddaf4fa0d84ea71f98cf2156c738a32e8d461ca4a5bf |
| 2026-12-21T15:27:21Z | 1 | durchscannen (`scan`) | OK | 110 | i-d148a98f4a9c | d148a98f4a9c095636b7d4fd1347e4f42424c3a9f8a55edbec1afda17b617981 |
| 2026-12-21T15:27:27Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6003 | i-fb65ac0fe567 | fb65ac0fe567ad42d9a2f9ebcb1f5f01710732a277d0e2cc0b8c63633c49c0fc |
| 2026-12-21T15:27:28Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 66 | i-a23df5747342 | a23df5747342a0a603b039fb1e979e94965f3cc368cede223b3b0c6892dcc7c9 |
| 2026-12-21T15:27:28Z | 1 | chain_manager (`chains`) | OK | 66 | i-3784df9d5a84 | 3784df9d5a8428793cd44192c2a0517257cbb3f0673e53ff6802d7cd6ab8a0b3 |
| 2026-12-21T15:27:28Z | 1 | wert_pfad (`wert`) | OK | 66 | i-bce03f224b63 | bce03f224b6350c50ebeaa947c62c0f8fb0e3bbe9e84b9093986faec1e9b0333 |
| 2026-12-21T15:27:28Z | 1 | side_chain_bridge (`bridge`) | OK | 65 | i-9d4846e85f41 | 9d4846e85f4149cf10b2a0874c08fa554a816753cd530281d4b1269ebfe720a0 |
| 2026-12-21T15:27:28Z | 1 | bridge_kette (`bridgekette`) | OK | 65 | i-cb450aaaaa75 | cb450aaaaa75a5c053ea7e2fe8de97fe0a613c46d79b6fd1f5bc9516c5ab8eca |
| 2026-12-21T15:27:28Z | 1 | eigentuemer (`owner`) | OK | 66 | i-159102d191e3 | 159102d191e3cf643e074d59bc85835200cc8895da08629c67f4c11f918c69cf |
| 2026-12-21T15:27:28Z | 1 | telegram_bot (`bot --trocken`) | OK | 67 | i-90e92236cf29 | 90e92236cf296b687aa7a219b72e15edede9e8bc4fbd079a1d5ab6d9a1d122b2 |
| 2026-12-21T15:27:28Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 71 | i-54730b647926 | 54730b647926b63ea421a4e70b599ef840e336d8788f35b5efa394db452a777d |
| 2026-12-21T15:27:28Z | 1 | historie (`historie`) | OK | 104 | i-8da40ce72143 | 8da40ce7214390e9c9cc191a2d5d9164c11bda943f4976241291aa0be3bca397 |
| 2026-12-21T15:27:28Z | 1 | verzahnung (`verzahnung`) | OK | 86 | i-b9778f375154 | b9778f375154eea52b9b5d5041f83948af6a04fbf48c71a47e015d4192a40155 |
| 2026-12-21T15:27:28Z | 1 | seiten_status (`seiten`) | OK | 65 | i-446fc930d0d4 | 446fc930d0d40061ff10ea8bb4eb408d3393f48e7f538e81d98ead1bfc32bb12 |
| 2026-12-21T15:27:28Z | 1 | jettons (`jettons`) | OK | 65 | i-95243ebe53c6 | 95243ebe53c64a2aba0be6c980dbafdcffbadc618e0442a74ddeef5127ac7fc1 |
| 2026-12-21T15:27:28Z | 1 | cell_kette (`kette`) | OK | 65 | i-b90b69bcc75a | b90b69bcc75a8c9c266a2d9b1b4dec3852be8f873179d97c234b0dbb88dbb0b9 |
| 2026-12-21T15:27:28Z | 1 | frontend (`ui alle`) | OK | 65 | i-010f0854814b | 010f0854814b8713cd4f8eea4b8706c5826300a6813e77e373590ca48f9dd057 |
| 2026-12-21T15:27:29Z | 1 | charts (`charts`) | OK | 65 | i-fa62fbc2abba | fa62fbc2abba2eea7d698423fe786b263a680d82c09d8c179fece238c605e6d4 |
| 2026-12-21T15:27:29Z | 1 | tesserakt (`tesserakt`) | OK | 65 | i-cc5baa340b20 | cc5baa340b20b122ce081f4025b731b513a4b508da9d47a6ea25d1d11989cd0d |
| 2026-12-21T15:27:29Z | 1 | autopilot_plan (`auto --trocken`) | OK | 65 | i-abad9009d25b | abad9009d25bd25163f1df776c49aea49b1cd114a8ce6548abd646d625292724 |
| 2026-12-21T15:27:29Z | 1 | autopilot_bau (`auto`) | OK | 154 | i-69721efe6ee2 | 69721efe6ee2ad2b60b8f7c5845749afd3c10dcb442bbfcb18df8c2d7d9bb918 |
| 2026-12-21T15:27:29Z | 1 | qc_sektionen (`qc --trocken`) | OK | 66 | i-00b9e45af2cc | 00b9e45af2ccf5b39e7074ed414b44f099b56d00e99f26e59a9404798f157ce4 |
| 2026-12-21T15:27:29Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 89 | i-d32753fb672a | d32753fb672a5eb7d65e08fab3c3aaf5d191fd075190cf9492e9a8dce450d4b7 |
| 2026-12-21T15:27:29Z | 1 | multi_cli_deploy (`qc`) | OK | 66 | i-73338de689c7 | 73338de689c757300cea86abc90dfd6dfd13938038c96f493abf6d9c0b8b9720 |
| 2026-12-21T15:27:29Z | 1 | jk_takt (`qc --puls 4`) | OK | 65 | i-eb11b0c6a1eb | eb11b0c6a1eb9490a0e7aa1229695dbb1bc97156ef522fc3164ab6e3cfbee16c |
| 2026-12-21T15:27:29Z | 1 | manifest (`manifest`) | OK | 67 | i-7e33a0c0ad0f | 7e33a0c0ad0fbdfec8b43f3895f0abbc5db1ebfc06a0830f955a94e5f528c628 |
| 2026-12-22T00:38:32Z | 1 | durchscannen (`scan`) | OK | 95 | i-b57922d8e567 | b57922d8e567daa79215a6447932b8f6b7280e00f1cf4acd235e0aa3e93a3c67 |
| 2026-12-22T00:38:37Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5247 | i-25fbaa8d35a4 | 25fbaa8d35a4481c7a9eb3968fa03abcd65a88b11a22d7f9ca8dab978154a9b0 |
| 2026-12-22T00:38:37Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 63 | i-34daec5aaed2 | 34daec5aaed22d113dc57375691fe286a80877ec07e4c5b99fcaee3a5a2135b3 |
| 2026-12-22T00:38:37Z | 1 | chain_manager (`chains`) | OK | 61 | i-f80f70289f5e | f80f70289f5e57c4e405ea693eb1769e09446e8e820b567751bd3000d5a053aa |
| 2026-12-22T00:38:37Z | 1 | wert_pfad (`wert`) | OK | 62 | i-948c1b28f65a | 948c1b28f65a139595b543891c29973b9c7846ce96303740cba974e4c3dde8e8 |
| 2026-12-22T00:38:37Z | 1 | side_chain_bridge (`bridge`) | OK | 62 | i-7dfffd8d5dba | 7dfffd8d5dbaaabb1a5e9bb19ef41ec4b418b2d362b6fcadde8c845070837847 |
| 2026-12-22T00:38:37Z | 1 | bridge_kette (`bridgekette`) | OK | 62 | i-156328c40e38 | 156328c40e385fd84f48e1599c33ea6af1e8c2c16821d8836751184933eba8f0 |
| 2026-12-22T00:38:37Z | 1 | eigentuemer (`owner`) | OK | 70 | i-b41078b91d15 | b41078b91d15a003d2b5a3a22d040dd89d03cb57cbe5bfd61ea24fd206c99ea0 |
| 2026-12-22T00:38:38Z | 1 | telegram_bot (`bot --trocken`) | OK | 65 | i-7e6673e2df99 | 7e6673e2df99baf1426138f9de6a8d174aa65d67c0cff7916ff927e7ed815574 |
| 2026-12-22T00:38:38Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 71 | i-e91d53e6e2f5 | e91d53e6e2f52eca62e1309fb8f634d0722422addf88d4e967af6f4852f71692 |
| 2026-12-22T00:38:38Z | 1 | historie (`historie`) | OK | 110 | i-307e0c568eb4 | 307e0c568eb45a27992b3d7c745a19e8d9cb925b73e0a5f62da886e71fbc82be |
| 2026-12-22T00:38:38Z | 1 | verzahnung (`verzahnung`) | OK | 95 | i-01c0a8559ad8 | 01c0a8559ad853b45eda1cc6a8cf74eaaf5028bf6f0af500d1e45014486a3484 |
| 2026-12-22T00:38:38Z | 1 | seiten_status (`seiten`) | OK | 67 | i-8fbe83902b68 | 8fbe83902b68f49d38c8e767153d90ba45333555fec2df6718814bb96ad60dff |
| 2026-12-22T00:38:38Z | 1 | jettons (`jettons`) | OK | 69 | i-d655c2ea94e2 | d655c2ea94e2a85396f0c26e0495a7a2120c463fe68bae967fc3d6c7915aefed |
| 2026-12-22T00:38:38Z | 1 | cell_kette (`kette`) | OK | 63 | i-fd667d4ee192 | fd667d4ee19206e576b68299901032ab78c7bb7cceaaeeb0de7442cb29f0aa7c |
| 2026-12-22T00:38:38Z | 1 | frontend (`ui alle`) | OK | 71 | i-9ef737631b0d | 9ef737631b0d3566a13214ef05e0c9cde21031d5f9b81a275c367e31f6175302 |
| 2026-12-22T00:38:38Z | 1 | charts (`charts`) | OK | 72 | i-ddff29fb8b9e | ddff29fb8b9ef2b7b4aa20e098985e922130f2b087b6192f5fa11929bd1f9dd4 |
| 2026-12-22T00:38:38Z | 1 | tesserakt (`tesserakt`) | OK | 73 | i-ec17c890d7f5 | ec17c890d7f5179eafd4d2dcd447f169fd987a8695367e90f24fbf1fbb930869 |
| 2026-12-22T00:38:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 75 | i-48bf2b656722 | 48bf2b6567225893c9907d7e41a13eaa36e30a0585124b4944706d6917c2415c |
| 2026-12-22T00:38:38Z | 1 | autopilot_bau (`auto`) | OK | 182 | i-fb3db91048a5 | fb3db91048a5c91eb156ca359110031c89fc1e8945c34a797e72ee1503f432a2 |
| 2026-12-22T00:38:39Z | 1 | qc_sektionen (`qc --trocken`) | OK | 102 | i-74ab1aa11e28 | 74ab1aa11e2839c35ccd6534c83a1d8996377f32b68ea9d87d1ae1d201299df8 |
| 2026-12-22T00:38:39Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 90 | i-ae08e420f683 | ae08e420f68314e6598ae7152ca11a8b4a181b68fea27d092fc69c74b0b92e3c |
| 2026-12-22T00:38:39Z | 1 | multi_cli_deploy (`qc`) | OK | 71 | i-572de02c770c | 572de02c770c0bba1ce616775883140b0e4cd59f09d77319e1eb28b154788118 |
| 2026-12-22T00:38:39Z | 1 | jk_takt (`qc --puls 4`) | OK | 70 | i-c6b89fc39831 | c6b89fc39831920d4d7e420871207ac9293bc3b523b875d905a36995b33d7902 |
| 2026-12-22T00:38:39Z | 1 | manifest (`manifest`) | OK | 68 | i-7957a0df6c44 | 7957a0df6c44836f4626c0d625e98a1c6aa67b6ac18b367f1538e914700bc570 |
| 2026-12-22T14:04:30Z | 1 | durchscannen (`scan`) | OK | 162 | i-0fd1e5c32786 | 0fd1e5c327862fe846514235b09cd6a2b9221d1750e51121092d6260f079ce76 |
| 2026-12-22T14:04:36Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5858 | i-92e749bdb54c | 92e749bdb54cf13129af8209b1f65fd1ae2e88ee7220313aa834008365bbf19e |
| 2026-12-22T14:04:36Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 96 | i-ee3072a7b7f6 | ee3072a7b7f604dff20b969c80dee400576875fb94fed3f3a26ba0911c256257 |
| 2026-12-22T14:04:36Z | 1 | chain_manager (`chains`) | OK | 97 | i-7fb57dc965e4 | 7fb57dc965e4dda5c34d0b605a9ce1c08fe2076223953349eecbf1e752d29c4a |
| 2026-12-22T14:04:36Z | 1 | wert_pfad (`wert`) | OK | 97 | i-1a0911e2d39a | 1a0911e2d39ac5ec8d82259620b5eba2d7539636098627cc0e6fefcdf07ed975 |
| 2026-12-22T14:04:36Z | 1 | side_chain_bridge (`bridge`) | OK | 95 | i-ddbb52cb194a | ddbb52cb194aee859017a14fe1e09de3b524826903f103fea668449f1cfd311e |
| 2026-12-22T14:04:37Z | 1 | bridge_kette (`bridgekette`) | OK | 96 | i-56a3c068f5bc | 56a3c068f5bcc08bef85aafc2dcc4118857d8373d7f0384119ee6cc445021b37 |
| 2026-12-22T14:04:37Z | 1 | eigentuemer (`owner`) | OK | 99 | i-2f207e3ed19d | 2f207e3ed19d9fa55114b1506e29216972053e951290515550bf761c6d1f97d2 |
| 2026-12-22T14:04:37Z | 1 | telegram_bot (`bot --trocken`) | OK | 99 | i-9c9319d8f41b | 9c9319d8f41b31ee690acb6994accfa5003b7f471043d901444b3270b66d5809 |
| 2026-12-22T14:04:37Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 101 | i-ee478f28376f | ee478f28376f8e82154e2ea913a4e917e432defadd0556c803712275a0d5cadf |
| 2026-12-22T14:04:37Z | 1 | historie (`historie`) | OK | 164 | i-fdc57a4dbbaa | fdc57a4dbbaa34ef43b6504d0fc16560aaf73149c0f2e8fca1eef66b62b569f7 |
| 2026-12-22T14:04:37Z | 1 | verzahnung (`verzahnung`) | OK | 125 | i-03e0e0f3a53f | 03e0e0f3a53f8ee968211a306e2e708dc28a71fc335bb4a1517c1d3befb30f84 |
| 2026-12-22T14:04:37Z | 1 | seiten_status (`seiten`) | OK | 95 | i-2bce2a7b300f | 2bce2a7b300f52ad454907dab76ec0b6c084609de50ea7cbaf688e1a5fd758e8 |
| 2026-12-22T14:04:37Z | 1 | jettons (`jettons`) | OK | 94 | i-ddf030ae784f | ddf030ae784ff78228a8f71eb9a8e573c657eb80699bc192a12df1320668c7fc |
| 2026-12-22T14:04:37Z | 1 | cell_kette (`kette`) | OK | 95 | i-57738c5b6a89 | 57738c5b6a8986cb4966d57ee38f284da0cc432c47adce37afb8692de8b3739c |
| 2026-12-22T14:04:37Z | 1 | frontend (`ui alle`) | OK | 96 | i-83c4c27d6584 | 83c4c27d65845041772f76ed44fccbac4db892e20a7c9c5309f1ed26df38e247 |
| 2026-12-22T14:04:38Z | 1 | charts (`charts`) | OK | 96 | i-ad239eafe717 | ad239eafe7174b2787abd095d804312f298d3c441f7beab780f9a686dc7fc843 |
| 2026-12-22T14:04:38Z | 1 | tesserakt (`tesserakt`) | OK | 97 | i-0e444f4ec1f6 | 0e444f4ec1f63aa0fce8b47ec911a651dcdf1972283f847fc548587de74c50ae |
| 2026-12-22T14:04:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 96 | i-da45f0367aa1 | da45f0367aa1e336fb78b714173f04d86171b31b221191436046e98cd53b1374 |
| 2026-12-22T14:04:38Z | 1 | autopilot_bau (`auto`) | OK | 234 | i-673b2c868f17 | 673b2c868f178a0bdd2f59e7ec4db02f73a17c03ab484ae3e762784f9019c9a7 |
| 2026-12-22T14:04:38Z | 1 | qc_sektionen (`qc --trocken`) | OK | 97 | i-662298d4b21b | 662298d4b21b4ece543bf4f7a1c979fa9a306da6a8b7da7c4c24e7b4658bbafd |
| 2026-12-22T14:04:38Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 129 | i-1d67dac33d59 | 1d67dac33d59123c7826b0185ab23d81fc118b2c95843e0cdc893b4d07157fd4 |
| 2026-12-22T14:04:38Z | 1 | multi_cli_deploy (`qc`) | OK | 99 | i-64fd75b62a86 | 64fd75b62a861051d8c10a08327bf1d205b6c6dd18e6f861e4ae19a105248cd4 |
| 2026-12-22T14:04:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 98 | i-25dfde813822 | 25dfde8138229aba11009c7804db6897656ac3ab3adccb704d7ed7d0950c92f9 |
| 2026-12-22T14:04:39Z | 1 | manifest (`manifest`) | OK | 97 | i-0320b8a3fcbd | 0320b8a3fcbd3bfcfea1b2cbec6df2285786df89be9931b686c19077ffe992b9 |
| 2026-12-22T23:09:13Z | 1 | durchscannen (`scan`) | OK | 86 | i-751418a69fed | 751418a69fed7102de4a697f44c0bfc6d68e6aa57dc6218bb6c6057fc363409b |
| 2026-12-22T23:09:19Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5993 | i-8f45d91dc0ac | 8f45d91dc0ac64de09bd3b645067476d4818253b293cdca77067af9abc1078d0 |
| 2026-12-22T23:09:19Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 55 | i-81f355719366 | 81f355719366eea1ce569d1f9b5df0868e920d02d67589e4f14c4ce89bb906ce |
| 2026-12-22T23:09:19Z | 1 | chain_manager (`chains`) | OK | 55 | i-1957c2dfcbd4 | 1957c2dfcbd41ef683708808cc7f046f98b019468e900149fe32669e096e26e9 |
| 2026-12-22T23:09:19Z | 1 | wert_pfad (`wert`) | OK | 54 | i-400350aec2d5 | 400350aec2d51582af398b760c93ee6986b3a178241b0b2cfc0fa5c482958b0c |
| 2026-12-22T23:09:19Z | 1 | side_chain_bridge (`bridge`) | OK | 54 | i-eeb9783af4fb | eeb9783af4fb6ae9ff5d237e3bda366f3a7d3f117e73c3e7024370ddd8acb405 |
| 2026-12-22T23:09:19Z | 1 | bridge_kette (`bridgekette`) | OK | 54 | i-c92b1e8c1eb2 | c92b1e8c1eb27ac0ab066f4521d53cce18dbba1b7a30a6a94c7de9be1e1b229f |
| 2026-12-22T23:09:19Z | 1 | eigentuemer (`owner`) | OK | 55 | i-2e99b4ec70c2 | 2e99b4ec70c216602adba30d63c14c8cb1318833983a021c5969559a2a0766a1 |
| 2026-12-22T23:09:19Z | 1 | telegram_bot (`bot --trocken`) | OK | 61 | i-6f6d3fd06384 | 6f6d3fd06384f5feb8a3739a266000c48f9ff601c856c64ee3ce64723356e432 |
| 2026-12-22T23:09:19Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 56 | i-4261ebdfacf8 | 4261ebdfacf8229f9703285a1f46b18b9c7ff751540bfe82ab2066636696f3a2 |
| 2026-12-22T23:09:19Z | 1 | historie (`historie`) | OK | 94 | i-6ea6ba78b248 | 6ea6ba78b248e583fe68b4460f8b6445940309d0abd756b44e495937b70d11ce |
| 2026-12-22T23:09:19Z | 1 | verzahnung (`verzahnung`) | OK | 73 | i-248b5e49e127 | 248b5e49e127e7b2d828c2284c7c3f73860cea31bd8acf81b443fe12750ad46a |
| 2026-12-22T23:09:19Z | 1 | seiten_status (`seiten`) | OK | 55 | i-e6286df11ed9 | e6286df11ed97679df6b9a5ef41c522140d6eeafd17b2cc339888ac91031c57b |
| 2026-12-22T23:09:19Z | 1 | jettons (`jettons`) | OK | 54 | i-df2e9cb5572f | df2e9cb5572f88e3e6d3dee0427cfc627f6a6d5a6fb2e877b7c9c6b7a462fc92 |
| 2026-12-22T23:09:20Z | 1 | cell_kette (`kette`) | OK | 54 | i-f4a05c0609ec | f4a05c0609ec15043a56f9f104489fba0d5dde272d56674f84efdc6090cc13c5 |
| 2026-12-22T23:09:20Z | 1 | frontend (`ui alle`) | OK | 55 | i-a24089840082 | a24089840082dd3da1f66754b889198da3177c41d7a254762e0e08423ee31651 |
| 2026-12-22T23:09:20Z | 1 | charts (`charts`) | OK | 55 | i-5eb2bef8e533 | 5eb2bef8e5330a0b7a44aea07b9fc173e07cb2a5ad91af75ce6f9a194999dfe7 |
| 2026-12-22T23:09:20Z | 1 | tesserakt (`tesserakt`) | OK | 54 | i-8c1de08d2215 | 8c1de08d2215ba205fe81db11624c124afb3ba252d806351f58effa33ed16614 |
| 2026-12-22T23:09:20Z | 1 | autopilot_plan (`auto --trocken`) | OK | 54 | i-456198ac9fe8 | 456198ac9fe83257d4e7f8e9fa6b2fea6d6ea74831b3905af870d7e63c921c27 |
| 2026-12-22T23:09:20Z | 1 | autopilot_bau (`auto`) | OK | 134 | i-a3d259f2906e | a3d259f2906e54cdf42db8d795fde17bd4aa89c27eea1055276f882c9bccfd91 |
| 2026-12-22T23:09:20Z | 1 | qc_sektionen (`qc --trocken`) | OK | 57 | i-1b62e62be91d | 1b62e62be91d23bae3584af17ed14b084e1602fff908b48bd72075a8f2d474e2 |
| 2026-12-22T23:09:20Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 76 | i-d9acaba00368 | d9acaba00368d6925f8d244d4cc65a9e069eb5817b8995ea52546b02897192c8 |
| 2026-12-22T23:09:20Z | 1 | multi_cli_deploy (`qc`) | OK | 57 | i-929b4a0be726 | 929b4a0be72646f98f5c1fccd8e365d9aa8b0775ed96f21bebcd9a21c6c2b791 |
| 2026-12-22T23:09:20Z | 1 | jk_takt (`qc --puls 4`) | OK | 55 | i-9a54a9f1b3ff | 9a54a9f1b3ffd0a2d7a3fc9afe1a34ba8d0b9a117dd78ddbd4fcf39e3fd5cfd8 |
| 2026-12-22T23:09:20Z | 1 | manifest (`manifest`) | OK | 55 | i-2a31f8ac04b5 | 2a31f8ac04b5182d8eca73e90d58c9f42f0468575b037f65aed29fd9d6b0628f |
| 2026-12-23T06:03:15Z | 1 | durchscannen (`scan`) | OK | 131 | i-477098dd645b | 477098dd645b6cc8a64f197c4267451b3b51d6ecc4ae9dc403e50c665981adfa |
| 2026-12-23T06:03:21Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6296 | i-cc62ba9c8f56 | cc62ba9c8f5689caaada9a7c8f97e7b4c73d7c09a2267e5db95f25b611ce9c86 |
| 2026-12-23T06:03:21Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 74 | i-9c7189793c92 | 9c7189793c9214d9a6ee637a9a8845515dddd426a04fe5bc2e54ab42f0050481 |
| 2026-12-23T06:03:22Z | 1 | chain_manager (`chains`) | OK | 75 | i-663070e42f8c | 663070e42f8cc8465fd9039018eaec71360fa779a7fdb1592078ae3dd155c584 |
| 2026-12-23T06:03:22Z | 1 | wert_pfad (`wert`) | OK | 76 | i-db8e0f86ea4c | db8e0f86ea4c201b58d23705fb8ba69a95123313d79497cb4a1476774159d260 |
| 2026-12-23T06:03:22Z | 1 | side_chain_bridge (`bridge`) | OK | 76 | i-6f74af63c15f | 6f74af63c15f4d8d7add748fb89c28a5d0e64aea7dca25ddd76990a2ba034a78 |
| 2026-12-23T06:03:22Z | 1 | bridge_kette (`bridgekette`) | OK | 78 | i-b476c44ba32b | b476c44ba32b7cc056f529e3b5aba1799d9ff2bcd9442e064e8cedae9a16b286 |
| 2026-12-23T06:03:22Z | 1 | eigentuemer (`owner`) | OK | 80 | i-aed8bd1ea47e | aed8bd1ea47e22b62afaefa328a3c10bc2981fe225c8ac8e12c9af5459a93237 |
| 2026-12-23T06:03:22Z | 1 | telegram_bot (`bot --trocken`) | OK | 77 | i-fefd51126727 | fefd511267275789995e4a5e5f885a96b960b0d8c60c9ebff7bb1e65cf1824cc |
| 2026-12-23T06:03:22Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 78 | i-ed850f5a258c | ed850f5a258c669b33098834407a277a69c796adf681bd1df983454d06b78e82 |
| 2026-12-23T06:03:22Z | 1 | historie (`historie`) | OK | 130 | i-4853e2a8b0ce | 4853e2a8b0ce8bceff1560b2c9f5eec8ba87e941b382a8850955a95e23469b57 |
| 2026-12-23T06:03:22Z | 1 | verzahnung (`verzahnung`) | OK | 101 | i-3624b241fcbc | 3624b241fcbc8d469a8b71e8b1dacf8637d9f6872e5b174306ba0d2fa223ef63 |
| 2026-12-23T06:03:22Z | 1 | seiten_status (`seiten`) | OK | 77 | i-8eb60c0778be | 8eb60c0778be5e62f2365f66f08ee012105a1b5494008cf43f1e8b059e71b707 |
| 2026-12-23T06:03:22Z | 1 | jettons (`jettons`) | OK | 77 | i-223822a7214a | 223822a7214ac0bc42bfd4019c953b0a44e213c5f9a07d3461cede9ce2a0d3ec |
| 2026-12-23T06:03:22Z | 1 | cell_kette (`kette`) | OK | 76 | i-de763b3f9e64 | de763b3f9e64c419d2b17ac7a1fe47ccdf82f10fc7bf070a989f3c879848e4e4 |
| 2026-12-23T06:03:23Z | 1 | frontend (`ui alle`) | OK | 75 | i-351f4a009341 | 351f4a009341a78050421785c3958800a16e746c32cc7daf26ba4ebd7110c1a2 |
| 2026-12-23T06:03:23Z | 1 | charts (`charts`) | OK | 78 | i-60ea4c0ce95b | 60ea4c0ce95bc5f816ee1679cb6acf9b812af5ef410c1848e37f7b096bca51c8 |
| 2026-12-23T06:03:23Z | 1 | tesserakt (`tesserakt`) | OK | 76 | i-876d484fb0cb | 876d484fb0cbc6f97fc381c43205f45bb928c1c3caf3a26c32193e8e0057f653 |
| 2026-12-23T06:03:23Z | 1 | autopilot_plan (`auto --trocken`) | OK | 75 | i-3049901cc9dc | 3049901cc9dc50cd0faea9d4dabe52a3766e2e1604a15b22700c83120ebb689b |
| 2026-12-23T06:03:23Z | 1 | autopilot_bau (`auto`) | OK | 185 | i-19d177c3cfb7 | 19d177c3cfb7786498b212d2ef10967e77b8f6d08a0b9aa70ea691a9c1bae0d1 |
| 2026-12-23T06:03:23Z | 1 | qc_sektionen (`qc --trocken`) | OK | 76 | i-4ac6ccf601c4 | 4ac6ccf601c47f36b69dc4790a8f8fb08cb89db962d026953132e705b5baef0f |
| 2026-12-23T06:03:23Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 105 | i-72c5555aea17 | 72c5555aea172dfa189225529ad6203250c52c9f9f9029061fce3d89db7cc590 |
| 2026-12-23T06:03:23Z | 1 | multi_cli_deploy (`qc`) | OK | 78 | i-d13219d764c7 | d13219d764c70129e882c60a7d6a80fb58314e9432df95515a7bec665fe56915 |
| 2026-12-23T06:03:23Z | 1 | jk_takt (`qc --puls 4`) | OK | 75 | i-95982e0d204b | 95982e0d204b9c32b28e123a1f20257ccb5307d88e7dfeebd6d0523fda6c073d |
| 2026-12-23T06:03:23Z | 1 | manifest (`manifest`) | OK | 76 | i-06f329612efa | 06f329612efa72fa7d65a2a14424d60bfb933c216fd5f0ecc2154eaf29552104 |
| 2026-12-23T13:51:38Z | 1 | durchscannen (`scan`) | OK | 86 | i-8ad7ee961f72 | 8ad7ee961f72414bb9762087e6e367f2af3baa7077233bc4b07442f0292b0418 |
| 2026-12-23T13:51:44Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6379 | i-3911cbf79cad | 3911cbf79cadc2413b9573fdad94d9532b471632df7921baae997eecfdf9b603 |
| 2026-12-23T13:51:44Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 61 | i-5810aa50072b | 5810aa50072b7c67b3c53d2fd0e907f9433f00364ef58f67af3dcd67442321da |
| 2026-12-23T13:51:44Z | 1 | chain_manager (`chains`) | OK | 59 | i-4932fd4c641b | 4932fd4c641bd7f25edd553a56c59dfdfac7f43fef86adb0a8eed156ce50c8de |
| 2026-12-23T13:51:45Z | 1 | wert_pfad (`wert`) | OK | 58 | i-40326e29a4aa | 40326e29a4aa09502c6fafa439d52f1d3911534247c64936a54d5e9458bdc148 |
| 2026-12-23T13:51:45Z | 1 | side_chain_bridge (`bridge`) | OK | 58 | i-d8db63a81531 | d8db63a8153183c0dfda185220442d32837b40663a8b585c9e5fa2193131dd09 |
| 2026-12-23T13:51:45Z | 1 | bridge_kette (`bridgekette`) | OK | 60 | i-cd1071b0dadc | cd1071b0dadc37bb52a8d0e1950d2eb35a4446c4cc0808ebe3b06ab10de28859 |
| 2026-12-23T13:51:45Z | 1 | eigentuemer (`owner`) | OK | 60 | i-7624af353f7e | 7624af353f7e3d74b1cf64192fd513823fd97eef416e696076aa55fd1c2be748 |
| 2026-12-23T13:51:45Z | 1 | telegram_bot (`bot --trocken`) | OK | 60 | i-8cb1325da796 | 8cb1325da7965d37c24f22a0b14372b0490057fc1775cd144ece6376c5f1503d |
| 2026-12-23T13:51:45Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 62 | i-5c3f00269da6 | 5c3f00269da64fea7bf22260b8f21009846dee1e1bf6eba0f72c16d97445bd17 |
| 2026-12-23T13:51:45Z | 1 | historie (`historie`) | OK | 106 | i-ec53b3f0c1ce | ec53b3f0c1cec2458c9bee6d9e0667615cf413a1ce81f69874c8e8734e1966f0 |
| 2026-12-23T13:51:45Z | 1 | verzahnung (`verzahnung`) | OK | 78 | i-d9de2a88696f | d9de2a88696f8edc3e448fbfaeb18f70b98300e88c43f5413342e833d9f40c68 |
| 2026-12-23T13:51:45Z | 1 | seiten_status (`seiten`) | OK | 60 | i-ea7e2d39ce9e | ea7e2d39ce9ecdcd1c183e289edd20358ea9668a809e0abbdd9a2e2573d70eee |
| 2026-12-23T13:51:45Z | 1 | jettons (`jettons`) | OK | 61 | i-bc03a4a1fe7e | bc03a4a1fe7e5b21528187ea7dcb52a232bcea503d1abf034d965d20778940ed |
| 2026-12-23T13:51:45Z | 1 | cell_kette (`kette`) | OK | 61 | i-9bb8be5dcba7 | 9bb8be5dcba718c4525c6ae83414a4429d65c8cb38007b685b9f20865c79bc28 |
| 2026-12-23T13:51:45Z | 1 | frontend (`ui alle`) | OK | 62 | i-4add5fe7ad73 | 4add5fe7ad73af46e8c184b53bbdf3beb2c2dd974ed6b9b3a4ae48a3eb5dd1ab |
| 2026-12-23T13:51:45Z | 1 | charts (`charts`) | OK | 62 | i-f28e096d6c1f | f28e096d6c1f6f8ca77f1f582bbdfa17b85db7ad2a54d62868228e9a59e2ac3e |
| 2026-12-23T13:51:45Z | 1 | tesserakt (`tesserakt`) | OK | 61 | i-9887d3f82514 | 9887d3f82514823a1d84337508ab3be9ccb6db603230a569d513eac1bdbc55d1 |
| 2026-12-23T13:51:45Z | 1 | autopilot_plan (`auto --trocken`) | OK | 60 | i-50887dbf94a1 | 50887dbf94a165c6e8bfa5f3324468c148ca3ae0cce3a1513ea4f2752943f094 |
| 2026-12-23T13:51:46Z | 1 | autopilot_bau (`auto`) | OK | 145 | i-5dbce460a6ac | 5dbce460a6acf7eb3c6b93548319f37e6615778d2bee4d4500848a14e44ca9ad |
| 2026-12-23T13:51:46Z | 1 | qc_sektionen (`qc --trocken`) | OK | 61 | i-d779f96da022 | d779f96da0222062f147a10294f01922f583c8ad23a323f4746dcc932dbcad8e |
| 2026-12-23T13:51:46Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 84 | i-a8c4635c9996 | a8c4635c99965b0e977dc945c8f90f6ca334798a7c122f41fc8ee1e8ee5134e0 |
| 2026-12-23T13:51:46Z | 1 | multi_cli_deploy (`qc`) | OK | 63 | i-d03379285e29 | d03379285e29cbdbdef248ca0fc10b2b4a1eac169838ec04a6da5971b76e2304 |
| 2026-12-23T13:51:46Z | 1 | jk_takt (`qc --puls 4`) | OK | 66 | i-686ed36a519f | 686ed36a519f4f2ebf1f4ed706713dd776003c7ee16280b1d141f79dec8d3205 |
| 2026-12-23T13:51:46Z | 1 | manifest (`manifest`) | OK | 65 | i-c9577a6de939 | c9577a6de93994f9b0d86191ec9c7d1704f9db6ef5e1f086a68f7b13296881a5 |
| 2026-12-23T22:58:28Z | 1 | durchscannen (`scan`) | OK | 102 | i-46377d3094df | 46377d3094dff58142a468b9e7de21ff7a680cf4fbd38670001c997546576140 |
| 2026-12-23T22:58:35Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6496 | i-cf3a0a8efd52 | cf3a0a8efd520b17bb2fef6da676ef8bee762e8f7db189b5fdf85c7bffcce003 |
| 2026-12-23T22:58:35Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 70 | i-4e0498641245 | 4e0498641245e94aa977837fdd27ed77f29b283783ddf647a1a6a05cf18d9cb7 |
| 2026-12-23T22:58:35Z | 1 | chain_manager (`chains`) | OK | 69 | i-5862ee1f39d4 | 5862ee1f39d421536e800e4a0ec435229ef609204df3475b29b5bc55be233a16 |
| 2026-12-23T22:58:35Z | 1 | wert_pfad (`wert`) | OK | 68 | i-8ce2c6f611d0 | 8ce2c6f611d071f2a2ec0b4b936f60d4a04f3d3df34b90c157a2bb963e5848fd |
| 2026-12-23T22:58:35Z | 1 | side_chain_bridge (`bridge`) | OK | 69 | i-9dd5097b0119 | 9dd5097b01198a8d28a1e7ad552a4a0c3901c1d0dbc0c4023b346897f20b3e78 |
| 2026-12-23T22:58:35Z | 1 | bridge_kette (`bridgekette`) | OK | 79 | i-c033caebef1b | c033caebef1b6b663b6bdb2eb60ed7b5d1cfb64d33a6c26484cd75265bc01637 |
| 2026-12-23T22:58:35Z | 1 | eigentuemer (`owner`) | OK | 77 | i-aeaffb71a2aa | aeaffb71a2aad92dbb2d088f4256f209933ea4fc250b703b80ca400324b13fe8 |
| 2026-12-23T22:58:35Z | 1 | telegram_bot (`bot --trocken`) | OK | 76 | i-a24b747b733c | a24b747b733c63c6704532d43934f52441ef777a442d10c4c3752c03c31a2ab5 |
| 2026-12-23T22:58:35Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 76 | i-397555cb63b7 | 397555cb63b7101f2af1f1b293a36d450a89b3d950ea4e229646172a7d31746d |
| 2026-12-23T22:58:35Z | 1 | historie (`historie`) | OK | 104 | i-25d3ec4edc0b | 25d3ec4edc0beebdc92648d8c995d333b9c0817210bb736558fce9ae86322529 |
| 2026-12-23T22:58:36Z | 1 | verzahnung (`verzahnung`) | OK | 89 | i-bd5fb0047ae9 | bd5fb0047ae9c7c62dda2519faca4500f6264040a20c6865ff69460a91c25afa |
| 2026-12-23T22:58:36Z | 1 | seiten_status (`seiten`) | OK | 68 | i-4e6c9e13864b | 4e6c9e13864b49c3d766b18763ac77cf1a20503b49d3e0d4bb09a516474e47ea |
| 2026-12-23T22:58:36Z | 1 | jettons (`jettons`) | OK | 68 | i-86fb5162d938 | 86fb5162d938aed47224c229aa4c940d81d4cdf713beb4aaa51e2068df957d7e |
| 2026-12-23T22:58:36Z | 1 | cell_kette (`kette`) | OK | 66 | i-dad0d5be9e47 | dad0d5be9e47da9e07960177af89943c9786068da7cfbca6fcda0fd2cdef3a36 |
| 2026-12-23T22:58:36Z | 1 | frontend (`ui alle`) | OK | 68 | i-2d5cf1735c9a | 2d5cf1735c9a29b5e564afd24f00c61e7fa248bde89ba647f35ae0bc0138d01c |
| 2026-12-23T22:58:36Z | 1 | charts (`charts`) | OK | 66 | i-03b93e042604 | 03b93e042604c04c3558f2143bad4ff99f46d9f63edd162f34a80e6fa205c9fa |
| 2026-12-23T22:58:36Z | 1 | tesserakt (`tesserakt`) | OK | 65 | i-a5be7d93a7c8 | a5be7d93a7c886e22c37e2898d639a46ccad4896b60471585533a003a8b74d25 |
| 2026-12-23T22:58:36Z | 1 | autopilot_plan (`auto --trocken`) | OK | 67 | i-71d2559193db | 71d2559193dbdf47294d5097b6db6d38ef49927301798ffecd00a7d9185db3bf |
| 2026-12-23T22:58:36Z | 1 | autopilot_bau (`auto`) | OK | 162 | i-f7ae5f18f11b | f7ae5f18f11b56f1c503de3e1662504b81c8eb12d7a63655f3daef386761ba5d |
| 2026-12-23T22:58:36Z | 1 | qc_sektionen (`qc --trocken`) | OK | 66 | i-928fdb7515fa | 928fdb7515fa795566abeae4e55611f58ea892dc1004505e97158a9903cf5c1d |
| 2026-12-23T22:58:36Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 90 | i-5a1d987c8b1a | 5a1d987c8b1af656af93d1687d88e803e440cb726f9cb29d2800119bc4f033cc |
| 2026-12-23T22:58:36Z | 1 | multi_cli_deploy (`qc`) | OK | 67 | i-792368266553 | 792368266553f5b1fa7606b8834bb4f92d59713a7a104281004247b31260dc13 |
| 2026-12-23T22:58:36Z | 1 | jk_takt (`qc --puls 4`) | OK | 66 | i-be48cf841c41 | be48cf841c413fde5b0dca71eb9aff5d189f56336eda2eed303e9df691658c3d |
| 2026-12-23T22:58:37Z | 1 | manifest (`manifest`) | OK | 66 | i-3caf9532fd9d | 3caf9532fd9d5d77aba7b4835344d341caa976d092a1d85e092596e72a905929 |
| 2026-12-24T06:08:31Z | 1 | durchscannen (`scan`) | OK | 150 | i-86256edf5773 | 86256edf5773911a7a8ed5ce4d1b3ea44447161950fd79f91f31483a2dc75f64 |
| 2026-12-24T06:08:37Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6038 | i-c413cfbadc26 | c413cfbadc263f15998dd36e891026ecbb2f120811beac93c64a0164e3f7ed13 |
| 2026-12-24T06:08:37Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 57 | i-8d4e7c372eac | 8d4e7c372eacb37e4b41d74eccfbc0950f805900b8e1ff14b8d85448b9277f19 |
| 2026-12-24T06:08:37Z | 1 | chain_manager (`chains`) | OK | 58 | i-418bec66eecb | 418bec66eecbfcf7b40fe67719ebf5cd1bbe87fa6534ef26e5976faad2e18e59 |
| 2026-12-24T06:08:37Z | 1 | wert_pfad (`wert`) | OK | 57 | i-516f68bfccab | 516f68bfccab76454b74567eb4cebaa67a737368154d2deef71d63172e15dc07 |
| 2026-12-24T06:08:37Z | 1 | side_chain_bridge (`bridge`) | OK | 56 | i-51305387b63a | 51305387b63a9e31c84807396e6ffd7abfc90f689ebb4a13a995b50de222ba64 |
| 2026-12-24T06:08:37Z | 1 | bridge_kette (`bridgekette`) | OK | 65 | i-5e805e8bff33 | 5e805e8bff33c2a3deb79d9b14c0648f477f3c1c468fcd31f984126f732e19ba |
| 2026-12-24T06:08:37Z | 1 | eigentuemer (`owner`) | OK | 61 | i-a0c344173275 | a0c344173275879e5f40d2b38f66392e23c93fe98985e91dc504a6cc18d95edf |
| 2026-12-24T06:08:37Z | 1 | telegram_bot (`bot --trocken`) | OK | 59 | i-0fb47b0a1ac4 | 0fb47b0a1ac4a1ccad26b187eccbc96fce2e58bdf7ea0e325e6ba67b14e5bbcb |
| 2026-12-24T06:08:37Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 59 | i-983d410c214e | 983d410c214ee450f7f8cda6a70d131d68e3f1e204b106e36e149ffb3e494cc9 |
| 2026-12-24T06:08:38Z | 1 | historie (`historie`) | OK | 98 | i-abb9779836c2 | abb9779836c2c0f99700aec2d142d135570f8418a4d43a4ff631b352b1bc94ca |
| 2026-12-24T06:08:38Z | 1 | verzahnung (`verzahnung`) | OK | 78 | i-5806e6eb4001 | 5806e6eb40017793d226a04d0dd2a2c82f13d09c6942b282b335253c35d74cee |
| 2026-12-24T06:08:38Z | 1 | seiten_status (`seiten`) | OK | 60 | i-4b53fa4360ad | 4b53fa4360ad6ab21fd5c649882f51e66b74d4e3333c12bc1b5cd702752ecfd0 |
| 2026-12-24T06:08:38Z | 1 | jettons (`jettons`) | OK | 61 | i-9ef68b098734 | 9ef68b0987340e76c85f696e7c645f8b02b266cd1614742d5d153a8b8d40fd26 |
| 2026-12-24T06:08:38Z | 1 | cell_kette (`kette`) | OK | 58 | i-08f197bd9504 | 08f197bd95040f34a38516cc27dba46b39a81adfdd759bdd083b9b7febceed5d |
| 2026-12-24T06:08:38Z | 1 | frontend (`ui alle`) | OK | 58 | i-69e4cb2ac1cf | 69e4cb2ac1cf659e0cb0512a5b1555fa64b567afc46d3266144991dfdb25d6e3 |
| 2026-12-24T06:08:38Z | 1 | charts (`charts`) | OK | 57 | i-04c943465ad4 | 04c943465ad43906a3054a903fd309beb2bfc2cb0bcdda272c33a2bf63e8902e |
| 2026-12-24T06:08:38Z | 1 | tesserakt (`tesserakt`) | OK | 57 | i-034e8eb2cfc3 | 034e8eb2cfc3804c3eb3268ddb6764d26645e4f572b87eb8d128585919236e0f |
| 2026-12-24T06:08:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 58 | i-99132e4e9100 | 99132e4e910074180dd8396722aa31940edbc5ace80e76435c47706e0e32a018 |
| 2026-12-24T06:08:38Z | 1 | autopilot_bau (`auto`) | OK | 138 | i-21da3c88522d | 21da3c88522dcddcaca34879725a64bd8ae27d7a454d3c1a2a103a6b11716d16 |
| 2026-12-24T06:08:38Z | 1 | qc_sektionen (`qc --trocken`) | OK | 58 | i-846dd4b2445c | 846dd4b2445cfee610368e3ed805b144d37ebd198b7e478eb87f5294fc835a58 |
| 2026-12-24T06:08:38Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 76 | i-298081cfc9c6 | 298081cfc9c6afa97d13b168c9e792e6bcbd04551d9f2b8a7770fabdd027bb37 |
| 2026-12-24T06:08:38Z | 1 | multi_cli_deploy (`qc`) | OK | 57 | i-a8afdf6f093b | a8afdf6f093b5a7359080073a6b0ce1257a4dd7e730df0b57f1b242ab65c5080 |
| 2026-12-24T06:08:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 56 | i-8b8bdcf4a929 | 8b8bdcf4a929af496cbf22b640e2e8cc8a632cacd681c61930f37eb84da618d3 |
| 2026-12-24T06:08:39Z | 1 | manifest (`manifest`) | OK | 58 | i-f62d8d4d8421 | f62d8d4d84217a454629716fef05422f245d7fda346a0196c773f6a75dfa5ffc |
| 2026-12-24T13:55:38Z | 1 | durchscannen (`scan`) | OK | 138 | i-a891428cde0f | a891428cde0f825616662b4b0b269dc6aec03f27d1331523d9038bdcc5d70782 |
| 2026-12-24T13:55:44Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5612 | i-becd0b9e9ba6 | becd0b9e9ba64bba91865cb04ed5804969f5d58427b7ea9773f9e74e9fe47c20 |
| 2026-12-24T13:55:44Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 75 | i-67464a263b6b | 67464a263b6badfea5cc78d6c3c3836a0c768d641e56208e8767c73a65e0c3fa |
| 2026-12-24T13:55:44Z | 1 | chain_manager (`chains`) | OK | 77 | i-a5811ce3e07e | a5811ce3e07ed9789b9de1adc5a9405d6aa40b0122d17ded96d21d57c3fd1944 |
| 2026-12-24T13:55:44Z | 1 | wert_pfad (`wert`) | OK | 76 | i-39f341580b37 | 39f341580b37b146483d3f5aa1f2b9da72421cdbcfc661c2d8dcf53d1e29d085 |
| 2026-12-24T13:55:44Z | 1 | side_chain_bridge (`bridge`) | OK | 75 | i-8ee465d8c017 | 8ee465d8c0177c45aa7246f459c42ca7135c223d4e3c63cda51e9ce9112e83c5 |
| 2026-12-24T13:55:44Z | 1 | bridge_kette (`bridgekette`) | OK | 78 | i-bf77ee7f586a | bf77ee7f586a3275f3fec824b19050c742c4cf4a8ece2df5c71c5febda5f922c |
| 2026-12-24T13:55:44Z | 1 | eigentuemer (`owner`) | OK | 76 | i-75cbf20afcbd | 75cbf20afcbdd2a654ecc3ecc849979030a3a6c315c807eb71a60f51b9007837 |
| 2026-12-24T13:55:44Z | 1 | telegram_bot (`bot --trocken`) | OK | 77 | i-d0e3494f6cc4 | d0e3494f6cc4677767cc2da91f7cbfa9817433bc193717a8007b7d6d906370d8 |
| 2026-12-24T13:55:44Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 82 | i-f11ec487eebe | f11ec487eebe1ad0a706db6eafd1a5ed6c6c3813c24dbfbc1ebefa96333646fc |
| 2026-12-24T13:55:45Z | 1 | historie (`historie`) | OK | 125 | i-54e6e3be1e03 | 54e6e3be1e03f6dd010bc38fdb1d5fb07544de78d19d273021085be667680726 |
| 2026-12-24T13:55:45Z | 1 | verzahnung (`verzahnung`) | OK | 95 | i-92a4a83a9456 | 92a4a83a9456e5b14cc17b2eebfe47556298c245467e8ed0724bce71419d0161 |
| 2026-12-24T13:55:45Z | 1 | seiten_status (`seiten`) | OK | 76 | i-e1791521b435 | e1791521b435db2edde3010ea78d72c972ec836445fc5e753a8c9ec028be17c2 |
| 2026-12-24T13:55:45Z | 1 | jettons (`jettons`) | OK | 76 | i-b32d06de0996 | b32d06de099629bc29c8c29eeeef1896a5e275fd6a75a0b1019fe39c87e840bc |
| 2026-12-24T13:55:45Z | 1 | cell_kette (`kette`) | OK | 76 | i-de16ab80087b | de16ab80087b780f0294c977688587f5a7c955d9eb532ad5a215b7c5275b4a23 |
| 2026-12-24T13:55:45Z | 1 | frontend (`ui alle`) | OK | 74 | i-2345155159bc | 2345155159bc6a683c944777b143966c4ea836c725a0d01aa4edc1fcc41141dd |
| 2026-12-24T13:55:45Z | 1 | charts (`charts`) | OK | 72 | i-80fbe6723c16 | 80fbe6723c1628dc08a3fe74f84bfcfa09ad01629e3b3189f6f128127ca1b75e |
| 2026-12-24T13:55:45Z | 1 | tesserakt (`tesserakt`) | OK | 71 | i-86154b95a2a0 | 86154b95a2a02a8d56bfe484c351905d61a98b42f33d37dfe11eb7f876d8ddcd |
| 2026-12-24T13:55:45Z | 1 | autopilot_plan (`auto --trocken`) | OK | 74 | i-068fc187a3c6 | 068fc187a3c62e092c5d7b48da0f98a03ed048b032ba6b77f868131b96a577db |
| 2026-12-24T13:55:45Z | 1 | autopilot_bau (`auto`) | OK | 169 | i-e896d867e095 | e896d867e095304bab9022a4419adbc8e72c98c311338d0a84f7a60905c530ff |
| 2026-12-24T13:55:45Z | 1 | qc_sektionen (`qc --trocken`) | OK | 74 | i-65b4ed0f6c97 | 65b4ed0f6c971cdb9da2ded767fc23852a5bf260c0cbc060493c24e79957da6a |
| 2026-12-24T13:55:46Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 93 | i-edd7ed87890e | edd7ed87890e85c634d8ff74a853601b4d38ddc3f106697290076d055632ae4b |
| 2026-12-24T13:55:46Z | 1 | multi_cli_deploy (`qc`) | OK | 74 | i-c3b8c09f67ce | c3b8c09f67ce4005f523328e1ec98d5ce0cb547adddfc20b1581aaa3e7e53b42 |
| 2026-12-24T13:55:46Z | 1 | jk_takt (`qc --puls 4`) | OK | 72 | i-c30925cad779 | c30925cad7791cca0868ae7c5af70ecc3a7ce6bdaf0ae61cbc1e76ce24ecd85f |
| 2026-12-24T13:55:46Z | 1 | manifest (`manifest`) | OK | 76 | i-ea645b4713ed | ea645b4713ed8f3fa9b6317543fd594af79e674b71186e565245804f44b8de4a |
| 2026-12-24T22:57:25Z | 1 | durchscannen (`scan`) | OK | 132 | i-fade0578b7a7 | fade0578b7a75935ccfed9d92da24992b941836c2257aed0752663fe82be3081 |
| 2026-12-24T22:57:31Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5941 | i-635b0bcbd1b3 | 635b0bcbd1b3679f204ed3493de732c1efc15b9e50f019a069c606a6ad4a2c70 |
| 2026-12-24T22:57:31Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 90 | i-87415b877804 | 87415b877804b78850e2f0728fba817f87cf4bacc133d07b28a4f0b0a72ec2eb |
| 2026-12-24T22:57:31Z | 1 | chain_manager (`chains`) | OK | 92 | i-c27250480d26 | c27250480d2613a7367b904e94e0cf7b4eb34053e61d874035c6fa401fef7cc0 |
| 2026-12-24T22:57:31Z | 1 | wert_pfad (`wert`) | OK | 91 | i-462d194d6bfa | 462d194d6bfab85cbe9bf308b4fd64c6c808c0aeb17bc7c17ccfd10507825052 |
| 2026-12-24T22:57:31Z | 1 | side_chain_bridge (`bridge`) | OK | 91 | i-a70583ddfc28 | a70583ddfc28309a71309c01d5de87a5e7f6628ad4a84f82b83b022e221747e9 |
| 2026-12-24T22:57:31Z | 1 | bridge_kette (`bridgekette`) | OK | 93 | i-1d4f90083f83 | 1d4f90083f839f54397e00e0fd16cf85af9df6e987087ea08bf402c10fb482f0 |
| 2026-12-24T22:57:31Z | 1 | eigentuemer (`owner`) | OK | 92 | i-6f439d380032 | 6f439d38003249a690bad25f11abc4ff4f841f2c9583cbef8ccfa3dd1ee4916a |
| 2026-12-24T22:57:31Z | 1 | telegram_bot (`bot --trocken`) | OK | 95 | i-c23fe58e640c | c23fe58e640c718e3776bcc11ad38574b212f340a2ca0f575b95d7edee749a9f |
| 2026-12-24T22:57:31Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 95 | i-9f591f4a82da | 9f591f4a82daea216595522ec6fc946569f8ba2afc5bf396414b66b9f60c6541 |
| 2026-12-24T22:57:32Z | 1 | historie (`historie`) | OK | 146 | i-4bd39cc93bd6 | 4bd39cc93bd6807c998fdca14063cfdac4ba065cf0f84c4a128126c2cbbc18aa |
| 2026-12-24T22:57:32Z | 1 | verzahnung (`verzahnung`) | OK | 119 | i-60d301a790dd | 60d301a790dda7b997925321f718079629465d66418908f2dbc7eb670a003610 |
| 2026-12-24T22:57:32Z | 1 | seiten_status (`seiten`) | OK | 91 | i-127df0655c8b | 127df0655c8b7e43d9ec4472afced0dbbb5e8d5eac56248d3c6d3368bd2a3e9a |
| 2026-12-24T22:57:32Z | 1 | jettons (`jettons`) | OK | 90 | i-4a287e1b3809 | 4a287e1b3809fc7b7cc37c69b9ae9830992f8920cc2c2f38710f17fca0da5ad4 |
| 2026-12-24T22:57:32Z | 1 | cell_kette (`kette`) | OK | 91 | i-adb45bae5157 | adb45bae5157c5555c1e0d45312d8ca3a761198d0b31f31b17f45ab1e177b878 |
| 2026-12-24T22:57:32Z | 1 | frontend (`ui alle`) | OK | 90 | i-dcc61269c7d3 | dcc61269c7d36f8229160ac421c97fb81aad0eba2029b9482945c30f1b0b065b |
| 2026-12-24T22:57:32Z | 1 | charts (`charts`) | OK | 92 | i-9dda38a8a473 | 9dda38a8a473aa488fe447677012cb650995c078487e926838a1faed949b8d66 |
| 2026-12-24T22:57:32Z | 1 | tesserakt (`tesserakt`) | OK | 92 | i-36f31536ce58 | 36f31536ce581f83069e25a37493f735deacc885a2873cb4beff00af8c2211a6 |
| 2026-12-24T22:57:32Z | 1 | autopilot_plan (`auto --trocken`) | OK | 91 | i-e909f33ee1f6 | e909f33ee1f67fd3975fc2c48186facdead174b79dc57391e2b86084c9a62472 |
| 2026-12-24T22:57:33Z | 1 | autopilot_bau (`auto`) | OK | 218 | i-956c03439737 | 956c03439737a45d58464927f726d7ff9f681906d98dcf5703980836bbde8239 |
| 2026-12-24T22:57:33Z | 1 | qc_sektionen (`qc --trocken`) | OK | 92 | i-ea7c16aeaa73 | ea7c16aeaa730c1e32ff622efcc1d6659b28c35aed66f6c610e0a2b3882b344e |
| 2026-12-24T22:57:33Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 123 | i-7d32cf82c868 | 7d32cf82c868b989a7f103ddff21a67009868d460ea349398832d290d82c56a2 |
| 2026-12-24T22:57:33Z | 1 | multi_cli_deploy (`qc`) | OK | 94 | i-987b372bf5a5 | 987b372bf5a5fd7c2f64ea9b068fe142a8f89f254dfa6c08bdbba6cb63a9c4f7 |
| 2026-12-24T22:57:33Z | 1 | jk_takt (`qc --puls 4`) | OK | 92 | i-c4eca1fd53ef | c4eca1fd53efaf6f401117f9e2af0238bd50319893103f6d5da80cdba741fb5e |
| 2026-12-24T22:57:33Z | 1 | manifest (`manifest`) | OK | 93 | i-089a168e7a21 | 089a168e7a21ce8d33e468346ba60dc1f20533ef4b604f914352f8e07fa1d1d2 |
| 2026-12-25T06:03:31Z | 1 | durchscannen (`scan`) | OK | 136 | i-58e9d5806e5a | 58e9d5806e5a0919c7359e32506c856ccc989154a205616a251e06bb9170a1f3 |
| 2026-12-25T06:03:37Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5393 | i-04518e5f1a04 | 04518e5f1a042db243dab82f1b30d7d0d065bb95d4869a9bb8940474ce60b32b |
| 2026-12-25T06:03:37Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 74 | i-f223420aca55 | f223420aca55b1b5d005f9b8b1a3455aaab87e7123ec449669181769921e7fd3 |
| 2026-12-25T06:03:37Z | 1 | chain_manager (`chains`) | OK | 77 | i-d407d146fab1 | d407d146fab1190dfeb9586574752e9c54d6d4d76314546339417f33caaa6782 |
| 2026-12-25T06:03:37Z | 1 | wert_pfad (`wert`) | OK | 74 | i-205f969adc32 | 205f969adc32c4370d3eb0103900b1d5f63a83cc7ee67b0fd16ee55f411edb8a |
| 2026-12-25T06:03:37Z | 1 | side_chain_bridge (`bridge`) | OK | 75 | i-89a7371d372e | 89a7371d372e2c2889abfaec09edfd762c558a6de44b7864d251b7d9e53c8b00 |
| 2026-12-25T06:03:37Z | 1 | bridge_kette (`bridgekette`) | OK | 75 | i-19c6b16e8dc2 | 19c6b16e8dc25280c6bfc5445ed19eacd73159557169068b59a67cc74d5434f8 |
| 2026-12-25T06:03:37Z | 1 | eigentuemer (`owner`) | OK | 75 | i-7fd21049e883 | 7fd21049e883efcfeffb7064fa4fa3d8767ab597cd9f6e68bbef9ff5c5349907 |
| 2026-12-25T06:03:37Z | 1 | telegram_bot (`bot --trocken`) | OK | 77 | i-d64f49d8ac62 | d64f49d8ac62bec05071d2ab39a5e2a25f1d8d8b9029e17915b35e757f7b5e76 |
| 2026-12-25T06:03:37Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 79 | i-75089815bb16 | 75089815bb165baf8da65ed2d06d9ed40bd643f0b0bfa09251e8a133bf0af702 |
| 2026-12-25T06:03:37Z | 1 | historie (`historie`) | OK | 128 | i-47f760c967f8 | 47f760c967f80c77fa249c1850a9d4f0f8c0556eea8d8ec5286557ba5e92fb75 |
| 2026-12-25T06:03:37Z | 1 | verzahnung (`verzahnung`) | OK | 99 | i-ccb197d3122c | ccb197d3122c359595eb35de9ac5caccc0c54b0d59e29ca230a128e65634ccef |
| 2026-12-25T06:03:37Z | 1 | seiten_status (`seiten`) | OK | 73 | i-97b02fcc7aae | 97b02fcc7aae5722634310b09c96a7b98ed1db2e30833b345d057491e3ba6756 |
| 2026-12-25T06:03:38Z | 1 | jettons (`jettons`) | OK | 73 | i-6d3b6d2cf4d0 | 6d3b6d2cf4d0dc5b567a7762bfdb6a8edba64042d0fe862a7c766c9f5dcb0757 |
| 2026-12-25T06:03:38Z | 1 | cell_kette (`kette`) | OK | 75 | i-eda6882c8f95 | eda6882c8f95a1bd5372a7db2f08e7ec4b0ff9fd9a79cde6cbd5bdeaa4c29193 |
| 2026-12-25T06:03:38Z | 1 | frontend (`ui alle`) | OK | 75 | i-47aadfebeabc | 47aadfebeabc5b449719ac98b353d6d16d29d7d4ec88b41455f7abf88907979b |
| 2026-12-25T06:03:38Z | 1 | charts (`charts`) | OK | 76 | i-be56b3824e3a | be56b3824e3a4d0f7084e10452d5c02d2d184a9fe0ff981039354588a71ad013 |
| 2026-12-25T06:03:38Z | 1 | tesserakt (`tesserakt`) | OK | 75 | i-ff01da19cbaa | ff01da19cbaa504f0ce6ce8283f978576bb869314632403b02645407a127f04c |
| 2026-12-25T06:03:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 76 | i-3a7827560f29 | 3a7827560f294ec397043bb8be43fa3cdf4d41a812c1aa3db3762310e56974c6 |
| 2026-12-25T06:03:38Z | 1 | autopilot_bau (`auto`) | OK | 185 | i-1f6e18072655 | 1f6e18072655c654b91806f5485cbb3d4795275a5a64091067a4856e3b018e72 |
| 2026-12-25T06:03:38Z | 1 | qc_sektionen (`qc --trocken`) | OK | 76 | i-6064487a756a | 6064487a756af1455e86e218b77f76c4198926f6e8b8e0c5f90996d60d209fca |
| 2026-12-25T06:03:38Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 104 | i-4408f4c2d428 | 4408f4c2d428e4dc78b2739c2bda3be77549e27795f1b8fa1d8bca6401057860 |
| 2026-12-25T06:03:38Z | 1 | multi_cli_deploy (`qc`) | OK | 81 | i-6a23909d8e7a | 6a23909d8e7a9eec9e6d36c663871994d0a47e1ffcce475903d8467bbb21b0cb |
| 2026-12-25T06:03:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 80 | i-92f2b4435c40 | 92f2b4435c40304b35dc112db574f0a605d29f599a2b870cd5c0642eefe4b6ce |
| 2026-12-25T06:03:39Z | 1 | manifest (`manifest`) | OK | 91 | i-4732995affa5 | 4732995affa51a6d923030a8ef83e148a20823fd8be23a921bfa0f5cbcb51f9f |
| 2026-12-25T13:50:08Z | 1 | durchscannen (`scan`) | OK | 167 | i-228ffc46d442 | 228ffc46d442e6bb6da42b61c1633512fcf9d0fa06450110d9037233f782a41d |
| 2026-12-25T13:50:15Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 7134 | i-633a0646cd44 | 633a0646cd443b4c148ff10d383fabb2053c8c5e85136fe88d145304e0e746eb |
| 2026-12-25T13:50:15Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 92 | i-17d6460d87e0 | 17d6460d87e02a3d5fa8d14dcb47168161554837cf9f36ebad69ae1469b3160a |
| 2026-12-25T13:50:15Z | 1 | chain_manager (`chains`) | OK | 92 | i-0574ba4287ca | 0574ba4287caac4cc302035e4c94fab5b69000808915f4b848a6c84f6f812a97 |
| 2026-12-25T13:50:15Z | 1 | wert_pfad (`wert`) | OK | 90 | i-3466a4b63680 | 3466a4b636800726a75278f21800972c1d2879213a60d4e869ff078c81770c10 |
| 2026-12-25T13:50:15Z | 1 | side_chain_bridge (`bridge`) | OK | 91 | i-4df8c7646a64 | 4df8c7646a646090d33864b8d85a706997817e415cf89a93b3247e8efc6e1f41 |
| 2026-12-25T13:50:15Z | 1 | bridge_kette (`bridgekette`) | OK | 91 | i-b39e14df4911 | b39e14df491142b80e9221db06c403baefae81e5e3a439176e36b6641e11be32 |
| 2026-12-25T13:50:16Z | 1 | eigentuemer (`owner`) | OK | 91 | i-0a84edaa652b | 0a84edaa652bc11083d19732cfe840e5df4cfcf53e2f6134e44608d42b2cb799 |
| 2026-12-25T13:50:16Z | 1 | telegram_bot (`bot --trocken`) | OK | 95 | i-247dbed93b56 | 247dbed93b56bfd15883805b130162bafa8760d277fa29f0f978bd9a32b0b69b |
| 2026-12-25T13:50:16Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 94 | i-c0927ca5dd21 | c0927ca5dd21324227a0d98425503a6eeacae56e82269d7c28451f5cddd6dadd |
| 2026-12-25T13:50:16Z | 1 | historie (`historie`) | OK | 145 | i-435cafda579e | 435cafda579eb5735dcdefe84f83207ca3559f6b32e3dac98f668753f47dab60 |
| 2026-12-25T13:50:16Z | 1 | verzahnung (`verzahnung`) | OK | 119 | i-ab3713be42fd | ab3713be42fdc71b5a1df7839690effb54053faf11485c43d119ca7cb18db4d7 |
| 2026-12-25T13:50:16Z | 1 | seiten_status (`seiten`) | OK | 91 | i-4f5ef15df99c | 4f5ef15df99c251e4188eb9fdcccfb12fd1d2c96cd10aeef6d4757c88880bdbf |
| 2026-12-25T13:50:16Z | 1 | jettons (`jettons`) | OK | 94 | i-e7f92d51fac5 | e7f92d51fac5ff166dccc0da9e8924a2f9d0e4f0804efb44e254ec52977ccf87 |
| 2026-12-25T13:50:16Z | 1 | cell_kette (`kette`) | OK | 90 | i-f311609a8841 | f311609a8841c2fb671c56c929f8cc81770d930d3279f08ed623da75f50a3d26 |
| 2026-12-25T13:50:16Z | 1 | frontend (`ui alle`) | OK | 90 | i-e9a1c74b7b63 | e9a1c74b7b6393918274aef929cfe027c6470343ce7ea1ca53254aed4718c67b |
| 2026-12-25T13:50:16Z | 1 | charts (`charts`) | OK | 90 | i-b5cc56e56731 | b5cc56e56731832b92ff696213a14fc7b2a6ffa9c7fa0163ab857309f02cde8b |
| 2026-12-25T13:50:17Z | 1 | tesserakt (`tesserakt`) | OK | 90 | i-1dca84bc3bd5 | 1dca84bc3bd5043038830cc2b42edb7056d67c893093bca17bf36fcfb4fa6535 |
| 2026-12-25T13:50:17Z | 1 | autopilot_plan (`auto --trocken`) | OK | 94 | i-897cd86bd291 | 897cd86bd2915c025f9fcd043b269a9018c7a0c0c28f6a2037b20ec3216dec1a |
| 2026-12-25T13:50:17Z | 1 | autopilot_bau (`auto`) | OK | 217 | i-7dcd19db1d54 | 7dcd19db1d5471b570400f47817f433f5ee260ad01dc2116a7aa1c6d8c9565a0 |
| 2026-12-25T13:50:17Z | 1 | qc_sektionen (`qc --trocken`) | OK | 91 | i-5606c41a73ed | 5606c41a73ed6e9b8a63615cca64d7f1348f32ea35885d83286a75efa84e7197 |
| 2026-12-25T13:50:17Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 122 | i-0e80d6d55fe0 | 0e80d6d55fe0edaecc7198726eb63678b6a3f450b6e5b43adc2a132a1fe0138a |
| 2026-12-25T13:50:17Z | 1 | multi_cli_deploy (`qc`) | OK | 94 | i-d439227e7d21 | d439227e7d216acf1f7fdebd76fda10463674730709a18c493605b08f6096e43 |
| 2026-12-25T13:50:17Z | 1 | jk_takt (`qc --puls 4`) | OK | 91 | i-f8b5ea7d8f1d | f8b5ea7d8f1d5a56dafcee5699561dc6c77899f9fbbcc191dc01d1e24bbe95f2 |
| 2026-12-25T13:50:17Z | 1 | manifest (`manifest`) | OK | 91 | i-9c5a4ca1adaf | 9c5a4ca1adafe05f6d3c90fe8817d59bf6fe3d6f1e3c8535da1ca06afc536c36 |
| 2026-12-25T22:57:33Z | 1 | durchscannen (`scan`) | OK | 141 | i-8adb848f1d03 | 8adb848f1d03d6212681fec26db0a3e1a407722de0625599497b6c15bde16153 |
| 2026-12-25T22:57:39Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6120 | i-c6b9e67b1db6 | c6b9e67b1db6a2184bc5090e9ced3c146e737481b127bf7fea8d8f5fb0ba4d38 |
| 2026-12-25T22:57:39Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 63 | i-07d51097f734 | 07d51097f7347418d72f382dc95193d24b2037ab6cb2f29d12ed1eb485af6273 |
| 2026-12-25T22:57:39Z | 1 | chain_manager (`chains`) | OK | 61 | i-853160570264 | 85316057026428f2ff32c9d23ef4bbc5977d35ea8b95dea2e64014c154cce1e6 |
| 2026-12-25T22:57:40Z | 1 | wert_pfad (`wert`) | OK | 63 | i-fba68cf87747 | fba68cf87747059176503ff70ae27871fd4f5355d3daaa225d21bfe1b25b1ecb |
| 2026-12-25T22:57:40Z | 1 | side_chain_bridge (`bridge`) | OK | 67 | i-ef8c7ed3ef5f | ef8c7ed3ef5f442532039ca128cc1685f24ff6a4012c6047062bed48fb93ad91 |
| 2026-12-25T22:57:40Z | 1 | bridge_kette (`bridgekette`) | OK | 65 | i-b6dd62b3676f | b6dd62b3676f25a2218a45f96c71500101ef85107e9d18e63a731a1bc673f52e |
| 2026-12-25T22:57:40Z | 1 | eigentuemer (`owner`) | OK | 64 | i-aa4e2c0220bd | aa4e2c0220bda92793bd7ca0ebdb314c1fec210de183f7716564c314ea495438 |
| 2026-12-25T22:57:40Z | 1 | telegram_bot (`bot --trocken`) | OK | 66 | i-2a93396fcade | 2a93396fcadeeb0c454341d6d2a2f212c4706ee04f18b1ac1a37a05a37c8d98c |
| 2026-12-25T22:57:40Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 67 | i-df46351a5a3c | df46351a5a3c1e3f982e3b9ab9bdf9df7e91ef9439f0c554926d3c7a97a49e1f |
| 2026-12-25T22:57:40Z | 1 | historie (`historie`) | OK | 111 | i-ecaa49ca78c9 | ecaa49ca78c998df7bfda17b1344331bca608cde44be2e0426d973640a8202ed |
| 2026-12-25T22:57:40Z | 1 | verzahnung (`verzahnung`) | OK | 83 | i-8f37e941cf4a | 8f37e941cf4a88463170f7c1d0733720e279c0ad552e5394d34bc5bb24f96f20 |
| 2026-12-25T22:57:40Z | 1 | seiten_status (`seiten`) | OK | 66 | i-f608b23195b0 | f608b23195b077d22152fa30aa3da18da29b6897af817440decb064f06b30878 |
| 2026-12-25T22:57:40Z | 1 | jettons (`jettons`) | OK | 65 | i-4dbe6a489c69 | 4dbe6a489c6947d9e1afc577ac98412b5cf489aa680c5460e7957dccc9ca4a28 |
| 2026-12-25T22:57:40Z | 1 | cell_kette (`kette`) | OK | 64 | i-64d16904b7c0 | 64d16904b7c079446a3dbb576a9ee8ca4393a108dd476cc7c868c9cf7034a95e |
| 2026-12-25T22:57:40Z | 1 | frontend (`ui alle`) | OK | 64 | i-4b4856eeeba9 | 4b4856eeeba98aa0e29fb2528027f1a953e45a46983ed86f4660c968b2ccfa4f |
| 2026-12-25T22:57:40Z | 1 | charts (`charts`) | OK | 64 | i-37592cbb7296 | 37592cbb72966768195d4992d03ef1571c39d093a75826bf2a8b04cb933673e4 |
| 2026-12-25T22:57:40Z | 1 | tesserakt (`tesserakt`) | OK | 65 | i-0061c31654ef | 0061c31654ef1770ed61304c4767297f46a0f7770d5cb9b1dab4a8d18d7416b9 |
| 2026-12-25T22:57:41Z | 1 | autopilot_plan (`auto --trocken`) | OK | 67 | i-502730d19d26 | 502730d19d26c991b0482fdb42b09a02c792957794eb863e1c99f47f532088e7 |
| 2026-12-25T22:57:41Z | 1 | autopilot_bau (`auto`) | OK | 154 | i-248993a94ffe | 248993a94ffeb7f642548ba7533e0f9eb626ace5e372cda6357fb65e5b0675cd |
| 2026-12-25T22:57:41Z | 1 | qc_sektionen (`qc --trocken`) | OK | 63 | i-bd9841837027 | bd98418370272b273b2bd5188d531282016a503b380adff32384170ab889aed5 |
| 2026-12-25T22:57:41Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 85 | i-4f3d8be49f70 | 4f3d8be49f70df192a80dd1d012915c8b7002464559ea7b5e99aa5f95fa2ed8c |
| 2026-12-25T22:57:41Z | 1 | multi_cli_deploy (`qc`) | OK | 61 | i-6e53e189520b | 6e53e189520ba76685d3cfe57c5e039c1d1b4f939236e3d4680516a416d8ece9 |
| 2026-12-25T22:57:41Z | 1 | jk_takt (`qc --puls 4`) | OK | 62 | i-b141f7b7a825 | b141f7b7a8259e62b4b1d485e7c214fadc6290c59d7c17d1816e8367c85141c4 |
| 2026-12-25T22:57:41Z | 1 | manifest (`manifest`) | OK | 62 | i-c39c501973f7 | c39c501973f783c5a2d71663c73bf8deeb3edef90c50c9b793be29e284b97807 |
| 2026-12-26T05:55:47Z | 1 | durchscannen (`scan`) | OK | 167 | i-5f342b6caabc | 5f342b6caabc5bbae60104c6ab692f65053caf6a501d328134485353172a4479 |
| 2026-12-26T05:55:54Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6358 | i-3ba4ade498f3 | 3ba4ade498f3d40dc6cd6efe637ba33d86385c71a82a8b258b0a76a1bca5421f |
| 2026-12-26T05:55:54Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 98 | i-2d5c09a53daf | 2d5c09a53daf12673770a1e022bb79cc11156d05f7b0308ecaa75b26bb106bf0 |
| 2026-12-26T05:55:54Z | 1 | chain_manager (`chains`) | OK | 101 | i-cf6113ff7a0f | cf6113ff7a0fa7c327a9d5dd870618620247089d15db1da0a094a3e76cd4aed5 |
| 2026-12-26T05:55:54Z | 1 | wert_pfad (`wert`) | OK | 98 | i-ccc5b37b09b1 | ccc5b37b09b1e28e5eb2d68050ba17952c189c14a500cbf1d8bc7bb0a619d9b4 |
| 2026-12-26T05:55:54Z | 1 | side_chain_bridge (`bridge`) | OK | 96 | i-dc897fbfd24e | dc897fbfd24eae7bd7ad22b08f86bb521c4fb7def303deb1b5cf9920ccab833f |
| 2026-12-26T05:55:54Z | 1 | bridge_kette (`bridgekette`) | OK | 96 | i-fe0ac7a7b534 | fe0ac7a7b534a47b36d60729a1484374379d3b4d653a02cb5403acd4e05e4b34 |
| 2026-12-26T05:55:54Z | 1 | eigentuemer (`owner`) | OK | 99 | i-e56f52cfd768 | e56f52cfd768dba792829e87d954329f3eeb4d5d598de51ac528004c51951ec7 |
| 2026-12-26T05:55:55Z | 1 | telegram_bot (`bot --trocken`) | OK | 99 | i-8cb7b901e8cd | 8cb7b901e8cdb68c2c6f75d56b701e713a0bfc5d484867bafbb14f05f0bf3610 |
| 2026-12-26T05:55:55Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 101 | i-56d052a5c62e | 56d052a5c62eae6ec2f2300f50c55e0d1a51e79186ae58f17592dff35992e55b |
| 2026-12-26T05:55:55Z | 1 | historie (`historie`) | OK | 169 | i-ed3c215f57a4 | ed3c215f57a437889bbce8bc289a4cc5a2197dc296716f672a9192d34bf46c6f |
| 2026-12-26T05:55:55Z | 1 | verzahnung (`verzahnung`) | OK | 131 | i-10b454e51e1a | 10b454e51e1addfe848ef8e1fa9d4b049e930b99cbacc1aec6fe5fc0e8336388 |
| 2026-12-26T05:55:55Z | 1 | seiten_status (`seiten`) | OK | 98 | i-e7746a5a4189 | e7746a5a418981551e952eb20834c09e71e2c4a13c1800101466ce9c568160db |
| 2026-12-26T05:55:55Z | 1 | jettons (`jettons`) | OK | 97 | i-d89e5535e235 | d89e5535e235dacfb4c2c60d01001e359eacbb683caaad948b23eae387339cae |
| 2026-12-26T05:55:55Z | 1 | cell_kette (`kette`) | OK | 96 | i-c0778e91597c | c0778e91597c10d81b7cdcf527d06d389e343c526d506f0a0219ec031e96a436 |
| 2026-12-26T05:55:55Z | 1 | frontend (`ui alle`) | OK | 96 | i-68003e452620 | 68003e452620a7b770427d747f4758ea2db8c8218a18f154764031bd503562a5 |
| 2026-12-26T05:55:55Z | 1 | charts (`charts`) | OK | 103 | i-3537221d4088 | 3537221d4088d3c7701a2ab2ad8be17cd00e4f45a6e7518328922db1e931b956 |
| 2026-12-26T05:55:55Z | 1 | tesserakt (`tesserakt`) | OK | 97 | i-5fbc98274030 | 5fbc982740302688a42c1bdb1019d1291357cda93ab4cac09a47dbee112b2337 |
| 2026-12-26T05:55:56Z | 1 | autopilot_plan (`auto --trocken`) | OK | 100 | i-e4be90d86f96 | e4be90d86f9633dfe505d19603e4cdd2aae92f9fa8063a95c90a00c83ee44fa3 |
| 2026-12-26T05:55:56Z | 1 | autopilot_bau (`auto`) | OK | 239 | i-ac8121f6fd2c | ac8121f6fd2c57ae414fd475f423cdf6962906441a716e4c2d09af8be427f5ac |
| 2026-12-26T05:55:56Z | 1 | qc_sektionen (`qc --trocken`) | OK | 96 | i-d298e714a9be | d298e714a9beae9ef7697f3ee4efd88cd16169ef149283b687e8c4680b5dd796 |
| 2026-12-26T05:55:56Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 135 | i-7dc00737e7de | 7dc00737e7debc6ca5e92cb8f059b8d6f3371bf449f96c1bc0b1a581250d6f52 |
| 2026-12-26T05:55:56Z | 1 | multi_cli_deploy (`qc`) | OK | 101 | i-af6699a00443 | af6699a00443f657afdec97dc574608086c8681fc2a6f9671ec9409df5b77a3b |
| 2026-12-26T05:55:56Z | 1 | jk_takt (`qc --puls 4`) | OK | 95 | i-da1e1c6458b2 | da1e1c6458b22f4085089b1bea77d4bbf5e75a701eec7a12ad2c47cd61698cf9 |
| 2026-12-26T05:55:56Z | 1 | manifest (`manifest`) | OK | 97 | i-c61e227e5a90 | c61e227e5a9042abce597102e26273a4981035d72d952d25231713a42bde7677 |
| 2026-12-26T13:07:22Z | 1 | durchscannen (`scan`) | OK | 189 | i-1ff8ca622a65 | 1ff8ca622a65e83231898aaba6388a5d744f48ee94f6c55a4d4f57dda3782cf1 |
| 2026-12-26T13:07:29Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 7086 | i-ab86607990e5 | ab86607990e5139433e94b95a5c41e4d8c16573564d8f6de938ce2fb88c60a95 |
| 2026-12-26T13:07:29Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 140 | i-cf25c8ef402e | cf25c8ef402e6c7c917844aa5053e063d7a59521eed407b2bb5299ab7c3bd96d |
| 2026-12-26T13:07:29Z | 1 | chain_manager (`chains`) | OK | 143 | i-68943f19832f | 68943f19832f5f1bdd19987c77be4241fdb871acc1dc032ec9b458d1978bc111 |
| 2026-12-26T13:07:29Z | 1 | wert_pfad (`wert`) | OK | 141 | i-27d68e88e7aa | 27d68e88e7aa690784e0622efd07dc85e1cd6a61387631761581ad8bd072503e |
| 2026-12-26T13:07:29Z | 1 | side_chain_bridge (`bridge`) | OK | 142 | i-107e9f9dd81f | 107e9f9dd81f79b21d7159f452d177b5c4c6e9cc31bda871d4cda79187280d46 |
| 2026-12-26T13:07:29Z | 1 | bridge_kette (`bridgekette`) | OK | 150 | i-dafbe1e66731 | dafbe1e66731fa11421d718c09a15381279e2f7b60984f7b0c52f37e5d16eb8e |
| 2026-12-26T13:07:30Z | 1 | eigentuemer (`owner`) | OK | 149 | i-d00de9abeec0 | d00de9abeec03d7ba71cbb2c9aa3e5eb31c98a0d8913eb3464879dc7311f26ce |
| 2026-12-26T13:07:30Z | 1 | telegram_bot (`bot --trocken`) | OK | 138 | i-30420b7f3f72 | 30420b7f3f72bea0bbf1349643c394b1ed03892e3ecf06fa822b7176b71f8888 |
| 2026-12-26T13:07:30Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 143 | i-bfde2f2abea4 | bfde2f2abea4f97606d1123b5eb813adbe4499e953b8f4b18646bcd4fae505d9 |
| 2026-12-26T13:07:30Z | 1 | historie (`historie`) | OK | 250 | i-adb90ec5a5d3 | adb90ec5a5d3936125630cff87e8ee7b188cf347ded50d6f3ae49bc91c70bbb9 |
| 2026-12-26T13:07:30Z | 1 | verzahnung (`verzahnung`) | OK | 186 | i-24c97327c9cc | 24c97327c9cc705332ea5e364b310d69e01398684e5b0e9518a4a30133bbd498 |
| 2026-12-26T13:07:30Z | 1 | seiten_status (`seiten`) | OK | 135 | i-5bee4c025a95 | 5bee4c025a951ee57fd71c1462bfc74cafcdda12dbd0269dc21e90fc24974dcc |
| 2026-12-26T13:07:31Z | 1 | jettons (`jettons`) | OK | 105 | i-2a06066d5b8b | 2a06066d5b8b9e8c32ca5bbf2f72cd174bb928b247e2f167f549bc7923774ac2 |
| 2026-12-26T13:07:31Z | 1 | cell_kette (`kette`) | OK | 103 | i-f4d69362a28b | f4d69362a28b8deca17e93a4c65a9d761d673d141551d6c3ff08681c388de93b |
| 2026-12-26T13:07:31Z | 1 | frontend (`ui alle`) | OK | 105 | i-b6b2bce23107 | b6b2bce231072712cf29973b53bc03453fccfe84e5c50e99a6d122fce9d6e118 |
| 2026-12-26T13:07:31Z | 1 | charts (`charts`) | OK | 107 | i-4474c10c9a2c | 4474c10c9a2cb8f25f545180afac899d0ef7949a309b66702ace1f0845c36d91 |
| 2026-12-26T13:07:31Z | 1 | tesserakt (`tesserakt`) | OK | 102 | i-c16a42ae28e4 | c16a42ae28e4d375254844650c107fb4321275d39dd7f857f3ef97e3a0e68b7f |
| 2026-12-26T13:07:31Z | 1 | autopilot_plan (`auto --trocken`) | OK | 105 | i-6b0629bc1727 | 6b0629bc1727d472fad0f3efca8d82ad6e7b2e40c9d60194d3d440803d77d6e8 |
| 2026-12-26T13:07:31Z | 1 | autopilot_bau (`auto`) | OK | 248 | i-8f6fe5ac229a | 8f6fe5ac229a37120caf49238138412dd0b0d5e8706ace02f4dfae2419ce7db6 |
| 2026-12-26T13:07:31Z | 1 | qc_sektionen (`qc --trocken`) | OK | 102 | i-3944a8fe697e | 3944a8fe697e7d22aa89870b7af3abb970c61e0114366f19138523ca1b6e2a92 |
| 2026-12-26T13:07:32Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 142 | i-1054c62e8b4c | 1054c62e8b4c3ba7b91da3a4cdf0c649d219d964e9b3774749ddda05e1e47013 |
| 2026-12-26T13:07:32Z | 1 | multi_cli_deploy (`qc`) | OK | 104 | i-9cc8cb260221 | 9cc8cb2602218f0dc8f8c4eb1ac662ec20105a4f8ba721bcd77a4b9984048d7e |
| 2026-12-26T13:07:32Z | 1 | jk_takt (`qc --puls 4`) | OK | 101 | i-368b24e69270 | 368b24e69270c9e9a82a5dd02256ac57f80a67910f0568365fa4003fcf7c354a |
| 2026-12-26T13:07:32Z | 1 | manifest (`manifest`) | OK | 110 | i-de2b9ff529c5 | de2b9ff529c56635dd36e17d59ba9b24e9b1d05e4aa4bc5a3e63e0e8a40924f3 |
| 2026-12-26T21:52:00Z | 1 | durchscannen (`scan`) | OK | 135 | i-97981212ab04 | 97981212ab0477f2a7f0d9861715230e7c61ce13fc6ca7e5e5fbf072c87c727a |
| 2026-12-26T21:52:06Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6014 | i-18980ea3b573 | 18980ea3b5736ea5b16ff9156d420b960529c1ef339b48577195f38df4933788 |
| 2026-12-26T21:52:06Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 90 | i-d5fee4b6b9e2 | d5fee4b6b9e2a6e0e317a1646baed4ac1e219842f71c24f70bcfae5efe61c73c |
| 2026-12-26T21:52:06Z | 1 | chain_manager (`chains`) | OK | 90 | i-f8423d4fa6a1 | f8423d4fa6a121fa98c1a5521666ee0ee3994ae7e5872b1d77549009a2da57b3 |
| 2026-12-26T21:52:06Z | 1 | wert_pfad (`wert`) | OK | 92 | i-a55af7bf17b9 | a55af7bf17b9504ea65f09355fe6c6ad6dbbd27b6aaaa6d1f3085018ace46502 |
| 2026-12-26T21:52:06Z | 1 | side_chain_bridge (`bridge`) | OK | 126 | i-ab2907ffe80d | ab2907ffe80d207c4155a6281fc6ba6e0a3f2ce81b164faea36cc81edad75365 |
| 2026-12-26T21:52:06Z | 1 | bridge_kette (`bridgekette`) | OK | 102 | i-5a339e5a9b64 | 5a339e5a9b6409bcb344a8153668024dd5692ebf736293bfe9521114469afc88 |
| 2026-12-26T21:52:06Z | 1 | eigentuemer (`owner`) | OK | 91 | i-f1e6cd4f8ab5 | f1e6cd4f8ab5e5d0f4810d791a293a37cf2124c18cde33e8a3bb7d689d8c3426 |
| 2026-12-26T21:52:06Z | 1 | telegram_bot (`bot --trocken`) | OK | 93 | i-0ac1d3151124 | 0ac1d3151124d3f4b5f0f1f72c4dd0f5dd280596ab846151745309f98b7601a4 |
| 2026-12-26T21:52:07Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 95 | i-eacdb47fce49 | eacdb47fce496f6932bd5d06ee351718a84b7b92af383a2c5331694e18870675 |
| 2026-12-26T21:52:07Z | 1 | historie (`historie`) | OK | 152 | i-f2976136ee35 | f2976136ee35f3f1a00a207b2a6ef2190dadd767fc3c457ead6240ffeefdd6d5 |
| 2026-12-26T21:52:07Z | 1 | verzahnung (`verzahnung`) | OK | 121 | i-6aecc05a180b | 6aecc05a180ba1dff8f98ce412b3a2855fe6e5c8d2217036fb98b8a6aad4a9e8 |
| 2026-12-26T21:52:07Z | 1 | seiten_status (`seiten`) | OK | 91 | i-cfb544d50e78 | cfb544d50e78baf532e45d8a488e5f73e1ba9aafa67349a9652a0ea963d571b2 |
| 2026-12-26T21:52:07Z | 1 | jettons (`jettons`) | OK | 91 | i-6e3a60c1a60a | 6e3a60c1a60a6dded047a7814e7773d952b34b191fc7d48415a7ccf56f910905 |
| 2026-12-26T21:52:07Z | 1 | cell_kette (`kette`) | OK | 91 | i-625c8d365b08 | 625c8d365b0896eaaa11a14685a2af91e3ab0b51e789e9cbcd5a67e130ea1fb4 |
| 2026-12-26T21:52:07Z | 1 | frontend (`ui alle`) | OK | 90 | i-81fe9e62f0dc | 81fe9e62f0dc7021e12e365963a14372cf97c89d8c23d587b9ada5b18dc7a21a |
| 2026-12-26T21:52:07Z | 1 | charts (`charts`) | OK | 91 | i-4f651444f2da | 4f651444f2daaca2186c47431f900fbc8ed7eb3bba365f64b7327e117826e6a5 |
| 2026-12-26T21:52:07Z | 1 | tesserakt (`tesserakt`) | OK | 92 | i-513e5e60693c | 513e5e60693ccd2b0093f70480126c6cd5939cc799b230e31fc079245e152814 |
| 2026-12-26T21:52:07Z | 1 | autopilot_plan (`auto --trocken`) | OK | 89 | i-0add5564738e | 0add5564738e5198f692c1bc208f06419bc6d4a5912ca4b7173582e0ed72b877 |
| 2026-12-26T21:52:08Z | 1 | autopilot_bau (`auto`) | OK | 218 | i-01b0fb4d56f8 | 01b0fb4d56f8139c82fcd0ec0689d35550a1c9d5acc0e9941408f9af7fbd16b8 |
| 2026-12-26T21:52:08Z | 1 | qc_sektionen (`qc --trocken`) | OK | 92 | i-3f88e074f0bc | 3f88e074f0bc90f96aa21de543cdba10c275b1fe9da754a9bac0a16731e30889 |
| 2026-12-26T21:52:08Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 123 | i-b09e58687871 | b09e5868787178f5921fe2a580def0d3c6cc9dc3e25319001bf0ad648cf13bec |
| 2026-12-26T21:52:08Z | 1 | multi_cli_deploy (`qc`) | OK | 91 | i-0186f437193d | 0186f437193db045cb247149c8c07139705854244ea1e3531c1bb79f6c59bbd0 |
| 2026-12-26T21:52:08Z | 1 | jk_takt (`qc --puls 4`) | OK | 90 | i-3a41098c05ef | 3a41098c05ef0fbc942ec47ab138e15951e7a97874c41789aaf66b5a0a3b4a1a |
| 2026-12-26T21:52:08Z | 1 | manifest (`manifest`) | OK | 92 | i-2f6622bbd398 | 2f6622bbd398a097e42f014f9275b4206347093f6bec8051ae0de0ffffa35d0d |
| 2026-12-27T05:48:17Z | 1 | durchscannen (`scan`) | OK | 106 | i-8cd1ae6eb4bd | 8cd1ae6eb4bd344dadd9a11cd985da526f9061f54a4b433f8f6b971a0d11c5f5 |
| 2026-12-27T05:48:23Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6397 | i-573ff83019c8 | 573ff83019c8a2157bb8a4f611ea87a169bcb4aaf1851136833f8295b2da9cd9 |
| 2026-12-27T05:48:23Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 75 | i-0af4b619efb4 | 0af4b619efb493b0793dbba25e1f962980265d0a08ea0a03e48b257d68de9c76 |
| 2026-12-27T05:48:23Z | 1 | chain_manager (`chains`) | OK | 76 | i-19da96c09b01 | 19da96c09b01c1f0e3412260b850a6b3dd4f35db3fc6954741d5bf7a72f1f204 |
| 2026-12-27T05:48:23Z | 1 | wert_pfad (`wert`) | OK | 77 | i-3500ea3e983e | 3500ea3e983ea1dc297a041d1f00f16c30a8b6aa3ee996cc20522bb19a100ea1 |
| 2026-12-27T05:48:24Z | 1 | side_chain_bridge (`bridge`) | OK | 76 | i-a08f8f59103c | a08f8f59103cde454316f19a3aef61bf784e8e8bff8f1657d9ec1abc17b90238 |
| 2026-12-27T05:48:24Z | 1 | bridge_kette (`bridgekette`) | OK | 76 | i-a6a3862adcef | a6a3862adceffc3a8d69b38ab0cf39e960c18d37ab6b11b5b04f03cef4686ea0 |
| 2026-12-27T05:48:24Z | 1 | eigentuemer (`owner`) | OK | 75 | i-4890a54c5191 | 4890a54c5191c881c5029b157116dc53aa92ea38993271c72be16705459f7f13 |
| 2026-12-27T05:48:24Z | 1 | telegram_bot (`bot --trocken`) | OK | 79 | i-1d267230d104 | 1d267230d104bc2b083af994de9e25d697f044885385d4411fe57122a9dd2062 |
| 2026-12-27T05:48:24Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 81 | i-0c2caa098a02 | 0c2caa098a020f1ba16f5e575b2b8d74a6410b2a5fa84d9664825162e6578cf2 |
| 2026-12-27T05:48:24Z | 1 | historie (`historie`) | OK | 134 | i-cef3c5493aea | cef3c5493aea674aa9a53faede89ad7a2b62aa0b3d44054867da088ae682b41d |
| 2026-12-27T05:48:24Z | 1 | verzahnung (`verzahnung`) | OK | 102 | i-884db6b7c233 | 884db6b7c23320f6800f68b0e38af8773dd6b7858c3c8162e65fd17b610a29a9 |
| 2026-12-27T05:48:24Z | 1 | seiten_status (`seiten`) | OK | 76 | i-8e4b405f00ce | 8e4b405f00ce5c336884f830e53c74ba80c44c3a5c1c6def2714c2550a451804 |
| 2026-12-27T05:48:24Z | 1 | jettons (`jettons`) | OK | 78 | i-6aac86a867ef | 6aac86a867efb6a315046facb4985843e335e016c68d3317c4952b7421421f12 |
| 2026-12-27T05:48:24Z | 1 | cell_kette (`kette`) | OK | 76 | i-af162203f3f3 | af162203f3f36081536e490bfa6bc6435dc87ac6d5e8ec8bdb8f6a71cd8c3513 |
| 2026-12-27T05:48:24Z | 1 | frontend (`ui alle`) | OK | 75 | i-16d0804e3a8e | 16d0804e3a8efe37b778729262506c7e8c421bc6fa9922562325e2e24e7a2812 |
| 2026-12-27T05:48:25Z | 1 | charts (`charts`) | OK | 75 | i-0d1b4dc17db3 | 0d1b4dc17db34be28e58d057f068dc24c24722e365b0f204cfe0c006130e3f1a |
| 2026-12-27T05:48:25Z | 1 | tesserakt (`tesserakt`) | OK | 77 | i-27b9ed89305e | 27b9ed89305eedcedec3bd6d717b5f22144223ce4f0c94c10e1f6a6cf3b25925 |
| 2026-12-27T05:48:25Z | 1 | autopilot_plan (`auto --trocken`) | OK | 76 | i-05e501360ffa | 05e501360ffa4a575bec8cc7a5f675c3c0b2a25cd5194f087f5f4686942d855e |
| 2026-12-27T05:48:25Z | 1 | autopilot_bau (`auto`) | OK | 188 | i-d9b9b90d15ae | d9b9b90d15ae44063b1feb4487791099bcac5f907805b26bc9aa9322dc9c3fe2 |
| 2026-12-27T05:48:25Z | 1 | qc_sektionen (`qc --trocken`) | OK | 76 | i-9404ccb3c4dd | 9404ccb3c4dd01f402d7f6ee5bb64daeb0aa263fd6f1853070d45210a991ba81 |
| 2026-12-27T05:48:25Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 109 | i-83e410c92907 | 83e410c9290786cc2bf3dc15678d798d89a1a5b7956c10ef70de238b91c079c6 |
| 2026-12-27T05:48:25Z | 1 | multi_cli_deploy (`qc`) | OK | 79 | i-7ef141fecc2b | 7ef141fecc2b450e707f82acb8b3905fa94b409549a47eb31c8f9aafcbacb2f8 |
| 2026-12-27T05:48:25Z | 1 | jk_takt (`qc --puls 4`) | OK | 82 | i-66ea994484a0 | 66ea994484a08d40d4d50444be42821958a37da94cc5eacbb1eeebbe27225e6d |
| 2026-12-27T05:48:25Z | 1 | manifest (`manifest`) | OK | 82 | i-1a59debc86b3 | 1a59debc86b31a5a710e0fb53dd25649480b303fc42e2e65bad4d31ef34f2e5e |
| 2026-12-27T13:21:02Z | 1 | durchscannen (`scan`) | OK | 110 | i-00cd12495ad4 | 00cd12495ad4da87b00fe921bac796313d0b44238ee32e9dd5aba93ef648df8f |
| 2026-12-27T13:21:08Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5876 | i-e25c83bf23e1 | e25c83bf23e1547577f2f4dcf8852a4d8e19204ece2795b34062593acff41d5a |
| 2026-12-27T13:21:08Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 67 | i-05a531750dd0 | 05a531750dd0e07cfbe5e1334f0b75747ef15fbd6b7dd76a065a62149e9eacb1 |
| 2026-12-27T13:21:08Z | 1 | chain_manager (`chains`) | OK | 66 | i-5ecec7b08c46 | 5ecec7b08c46736f909e8171ace987cf6c52c0738cb9b8fe737c9e68801e7fae |
| 2026-12-27T13:21:08Z | 1 | wert_pfad (`wert`) | OK | 66 | i-017796eaa1ae | 017796eaa1aea699e5ac6b363caab545bd5fc62032cc2205bc8311eb07801163 |
| 2026-12-27T13:21:08Z | 1 | side_chain_bridge (`bridge`) | OK | 66 | i-87b760384609 | 87b7603846099b3118d945246c1015d350f032113479c95f6c96ddaaee3c4049 |
| 2026-12-27T13:21:08Z | 1 | bridge_kette (`bridgekette`) | OK | 68 | i-69025996f885 | 69025996f885d87a381f3df5fc5ceb451fd64c9bcb9fd370282ce0cb9ba38d7f |
| 2026-12-27T13:21:08Z | 1 | eigentuemer (`owner`) | OK | 68 | i-bdeace33fa37 | bdeace33fa378f93a3057fb10f7e971eeb78cfb094d8bc7dc88cd41639977694 |
| 2026-12-27T13:21:08Z | 1 | telegram_bot (`bot --trocken`) | OK | 69 | i-3dc53019a312 | 3dc53019a31266b750baa0a3da58e3bae2e5b9fab29ed23b721db92b441e4b0c |
| 2026-12-27T13:21:09Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 69 | i-dc1a1f43a385 | dc1a1f43a38541da64448971de36c273e2809544875568ed0e66b31af7065d62 |
| 2026-12-27T13:21:09Z | 1 | historie (`historie`) | OK | 108 | i-abb16499f69a | abb16499f69a20fe2e5f65999c11764c3331a97a9381a01a06a1901cd4b2c9ac |
| 2026-12-27T13:21:09Z | 1 | verzahnung (`verzahnung`) | OK | 89 | i-d85cecf6230f | d85cecf6230ffc2351da5554997931ea200565b770ee865e378f648d2bf2d084 |
| 2026-12-27T13:21:09Z | 1 | seiten_status (`seiten`) | OK | 69 | i-250cc09c99c3 | 250cc09c99c35128a34fdc191bb7b38087e3d4a9f2f444e7f1050381cc247d79 |
| 2026-12-27T13:21:09Z | 1 | jettons (`jettons`) | OK | 75 | i-3ff8a965c8b5 | 3ff8a965c8b5fe0977c5812503c3a3870ec011b0201bb544ea85a282915b7bb5 |
| 2026-12-27T13:21:09Z | 1 | cell_kette (`kette`) | OK | 76 | i-0b4bc79dca25 | 0b4bc79dca25476bbc786373c366ec9a42cd05dca7595b198be6fae2920548da |
| 2026-12-27T13:21:09Z | 1 | frontend (`ui alle`) | OK | 73 | i-5cadedaf5ce9 | 5cadedaf5ce97cdd53f2584ed6d3ee1dda0739a4d3c196194193849f3ba9c45a |
| 2026-12-27T13:21:09Z | 1 | charts (`charts`) | OK | 73 | i-7d1e3e198ab6 | 7d1e3e198ab65361f0728e09dedb15ba44b3b9e2ca89896a3d9706949801122e |
| 2026-12-27T13:21:09Z | 1 | tesserakt (`tesserakt`) | OK | 68 | i-a261474eea23 | a261474eea231dcde3bb22e3351f17d0d5cfe3a3c253333386c0166c97e70c44 |
| 2026-12-27T13:21:09Z | 1 | autopilot_plan (`auto --trocken`) | OK | 67 | i-a08ee7c5c778 | a08ee7c5c778dc09648f98d8ad05314710cf7e33ed1490e419fd48f24cde7d9e |
| 2026-12-27T13:21:09Z | 1 | autopilot_bau (`auto`) | OK | 161 | i-eb9ea98d5d2c | eb9ea98d5d2c72c58aaeef57649fd85dac24afe18fc1c4345cae1fd7fa82d2a6 |
| 2026-12-27T13:21:09Z | 1 | qc_sektionen (`qc --trocken`) | OK | 68 | i-f9f6a0f2581e | f9f6a0f2581e028d837cb43a71f96f08604e87034bc23a5d08d7a08be82afcf4 |
| 2026-12-27T13:21:10Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 93 | i-a06ba11f7116 | a06ba11f71162707ab589df43146c735efd9824130ba3eb8d8a4a98706488445 |
| 2026-12-27T13:21:10Z | 1 | multi_cli_deploy (`qc`) | OK | 68 | i-983d63d9d330 | 983d63d9d3303ae7e15ce2c86290bc0e31488e254b6e3955dfa707c8bb83842f |
| 2026-12-27T13:21:10Z | 1 | jk_takt (`qc --puls 4`) | OK | 66 | i-3b0e5241afab | 3b0e5241afab37a4d86c475b01b0cebd4261f45b89fe545cac614d86ce14a937 |
| 2026-12-27T13:21:10Z | 1 | manifest (`manifest`) | OK | 67 | i-e19a74c3d238 | e19a74c3d2385646ede508ffc3ad21cf1af38d189ce883771f21a9e1bfe70c44 |
| 2026-12-27T22:18:26Z | 1 | durchscannen (`scan`) | OK | 181 | i-bfb0e5e4ebdc | bfb0e5e4ebdc876a420de145baec4e717ea95d806be73bd06984aabdad92cd81 |
| 2026-12-27T22:18:32Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5796 | i-1a6b6feb0ca0 | 1a6b6feb0ca0c97f9048af11ed807e90b7972308b2bf0a93729fb1587ceecd3f |
| 2026-12-27T22:18:32Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 91 | i-0f16180d435b | 0f16180d435bdb1ce749de902749dc8f00466f5154f27581945136e3ecd8f005 |
| 2026-12-27T22:18:32Z | 1 | chain_manager (`chains`) | OK | 92 | i-2a989e39d590 | 2a989e39d590108459799d648c5ec3ab2305030cec956c88d4c4866b8969a9c7 |
| 2026-12-27T22:18:32Z | 1 | wert_pfad (`wert`) | OK | 90 | i-8645b5f59c6b | 8645b5f59c6be8de29fdb5beb12dbcb3fd85686d27731820b4cc61e089cf41e6 |
| 2026-12-27T22:18:32Z | 1 | side_chain_bridge (`bridge`) | OK | 92 | i-3fd508edbb01 | 3fd508edbb0127818043b684ef84de0cc6c77868f583f0d55b83d59d45efc013 |
| 2026-12-27T22:18:32Z | 1 | bridge_kette (`bridgekette`) | OK | 92 | i-0f0add772139 | 0f0add772139d1b9d2609c0ea74f77913726a7c5ad8e38108f5eaa928907a67b |
| 2026-12-27T22:18:32Z | 1 | eigentuemer (`owner`) | OK | 92 | i-19da874cf2c7 | 19da874cf2c73bada17b7a196885d4e455fe838d450cd04e067e9a6419dcc88d |
| 2026-12-27T22:18:32Z | 1 | telegram_bot (`bot --trocken`) | OK | 92 | i-1b49ce7a5bbb | 1b49ce7a5bbbad87df45eae942b8d3306bb4f14777f361e9be4461dd5f003e99 |
| 2026-12-27T22:18:33Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 98 | i-f18c7986d31d | f18c7986d31d4d21bde6fc7f755032448f5e53db80fe63a7639640635bf6a97b |
| 2026-12-27T22:18:33Z | 1 | historie (`historie`) | OK | 164 | i-0f5f82093d81 | 0f5f82093d81db79bfb54c36cf58f95db60817b55957d7556e2cfb0d302aa0ea |
| 2026-12-27T22:18:33Z | 1 | verzahnung (`verzahnung`) | OK | 123 | i-ac93f1d8fe61 | ac93f1d8fe6124350342b0a0b6df00aa2db12e6d4b727a2baa8e062b0241121a |
| 2026-12-27T22:18:33Z | 1 | seiten_status (`seiten`) | OK | 91 | i-e9b86bb4b908 | e9b86bb4b908c9c76dcd094fa53de8b402b6d8a9b796f502c49b02337a3e1cbc |
| 2026-12-27T22:18:33Z | 1 | jettons (`jettons`) | OK | 91 | i-57b54f7eb817 | 57b54f7eb817d8be2f7a702c95e515ca4481b54b9252cf3bc99a5573ba78f9be |
| 2026-12-27T22:18:33Z | 1 | cell_kette (`kette`) | OK | 90 | i-fa580671ba66 | fa580671ba66377d7d7ccfc0928be9d55b4a0141a0f85540024beb10dab5e218 |
| 2026-12-27T22:18:33Z | 1 | frontend (`ui alle`) | OK | 91 | i-f253bf426996 | f253bf42699693ff8ae85dc12b03afca928a4fe11cf32cbdc2c4e1e345696fb3 |
| 2026-12-27T22:18:33Z | 1 | charts (`charts`) | OK | 91 | i-98b07782736c | 98b07782736c464ef6336561b264762635f017311ba5d8ea1573c7ac3b7c7692 |
| 2026-12-27T22:18:33Z | 1 | tesserakt (`tesserakt`) | OK | 90 | i-57c8a4ab98b6 | 57c8a4ab98b69728dd4565647c1d53ad3b75fe31d6522d709bb5413447737657 |
| 2026-12-27T22:18:34Z | 1 | autopilot_plan (`auto --trocken`) | OK | 90 | i-58613a6ff969 | 58613a6ff969050808aa1f46a4cc645fbeec814e422d813791a7f4acfbe71ca8 |
| 2026-12-27T22:18:34Z | 1 | autopilot_bau (`auto`) | OK | 232 | i-8c4d51d9ad14 | 8c4d51d9ad14c62f737f937fd7ce007021a99a2110f8881eda218a3aa523b1c8 |
| 2026-12-27T22:18:34Z | 1 | qc_sektionen (`qc --trocken`) | OK | 92 | i-4ab91bd99e39 | 4ab91bd99e395ba86a3098ce0523723f4123c3049ab79e7de6247ba52855658a |
| 2026-12-27T22:18:34Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 130 | i-a33e4dd88f42 | a33e4dd88f425418cfef2ae0b314f9e04e6f1f85c60cd54f03bbf3f343f73ec3 |
| 2026-12-27T22:18:34Z | 1 | multi_cli_deploy (`qc`) | OK | 95 | i-3fe5f500d417 | 3fe5f500d417d25d9b710d8bcf689969d13d3ee2d4aea1583fc26f6581aaa9cc |
| 2026-12-27T22:18:34Z | 1 | jk_takt (`qc --puls 4`) | OK | 90 | i-5b30f4bb9b30 | 5b30f4bb9b30c390c35c67b21065d87d69a4155fd96e847237cd0796a072e576 |
| 2026-12-27T22:18:34Z | 1 | manifest (`manifest`) | OK | 93 | i-b0684c27ae6e | b0684c27ae6e1c46cf1ce0ddcb13186fb5bcba847ebc9a51b5fca44877b9e2df |
| 2026-12-28T06:39:53Z | 1 | durchscannen (`scan`) | OK | 106 | i-7c40a0348fc6 | 7c40a0348fc61136f7d77b72cfec8bdd9e4bc0443924f204f7e170c365c4e3a4 |
| 2026-12-28T06:39:58Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5523 | i-5d45ee804a1a | 5d45ee804a1a00dd1b0ce3e144147d98bd99484a39636a11b597f612cb954bd4 |
| 2026-12-28T06:39:58Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 57 | i-028bf9c82ecd | 028bf9c82ecde826ab706470fb9d8d14e182efc1299781abf2a36b0709222068 |
| 2026-12-28T06:39:58Z | 1 | chain_manager (`chains`) | OK | 57 | i-837dcdcb9c99 | 837dcdcb9c99e730c5f5af640ad24ce0ffc646ea48d2e0a7ff0299e4b5de8c63 |
| 2026-12-28T06:39:58Z | 1 | wert_pfad (`wert`) | OK | 57 | i-4016190224b5 | 4016190224b57af7d95d6c5de5cfddff859f47adeb7ac7a994c7101569654151 |
| 2026-12-28T06:39:58Z | 1 | side_chain_bridge (`bridge`) | OK | 61 | i-74a76a3e7774 | 74a76a3e77744e13ab3b0d3b28152449703a9afcfeb998939b15de81c641b777 |
| 2026-12-28T06:39:58Z | 1 | bridge_kette (`bridgekette`) | OK | 60 | i-7897a9842764 | 7897a9842764df986381aa32dfb16739e8cae555b5652cb0c0395db81bd13ce1 |
| 2026-12-28T06:39:58Z | 1 | eigentuemer (`owner`) | OK | 57 | i-b517bd9a1b50 | b517bd9a1b507427dcc38901a89a15d605c66da5852c61307949531b4a8870c9 |
| 2026-12-28T06:39:59Z | 1 | telegram_bot (`bot --trocken`) | OK | 58 | i-7a581dfd3859 | 7a581dfd385972a66149b4db23f89a04d15dcd14654a4afc30c1add95e58d68b |
| 2026-12-28T06:39:59Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 59 | i-37484dc489e7 | 37484dc489e72b58c0ef10b78f6491b0589d5a004a9fc9b2d5e61be18eff9a1f |
| 2026-12-28T06:39:59Z | 1 | historie (`historie`) | OK | 97 | i-1d7e8b2ac74b | 1d7e8b2ac74bc476ac09955f2a836b21135c0f64384eec3a24c6ef3f0179dc88 |
| 2026-12-28T06:39:59Z | 1 | verzahnung (`verzahnung`) | OK | 79 | i-757609c7fe21 | 757609c7fe218f310a0332bf41b9d148d931fe5a0d8b31f7f0316a4309c71623 |
| 2026-12-28T06:39:59Z | 1 | seiten_status (`seiten`) | OK | 57 | i-7dafe5441784 | 7dafe54417846390291572f7301775a89c00d7f27344b6bf7a6260bbb7e36c1f |
| 2026-12-28T06:39:59Z | 1 | jettons (`jettons`) | OK | 58 | i-5ba2f023c768 | 5ba2f023c76823ee41428b6d5325368440d65e79452759b38ee07c2a43c3010e |
| 2026-12-28T06:39:59Z | 1 | cell_kette (`kette`) | OK | 58 | i-8db049ce3beb | 8db049ce3beb001ebf9b96173d8b45ed4375c60868938b6b8470099e7dfd3029 |
| 2026-12-28T06:39:59Z | 1 | frontend (`ui alle`) | OK | 59 | i-7c22714fbe50 | 7c22714fbe50d7acd257bb6bc2abbf868224a98027f5eb56deb7770ab6516ba4 |
| 2026-12-28T06:39:59Z | 1 | charts (`charts`) | OK | 61 | i-460cebfacbc4 | 460cebfacbc434cbe0409be1957621cf8f1a277c826796739ec4e5f947d059e2 |
| 2026-12-28T06:39:59Z | 1 | tesserakt (`tesserakt`) | OK | 59 | i-775ef3bde836 | 775ef3bde83676256eb4e8527df008515d1529bd7a5eebcfc3b5e10d3cef99f7 |
| 2026-12-28T06:39:59Z | 1 | autopilot_plan (`auto --trocken`) | OK | 60 | i-a1fadd8a9f62 | a1fadd8a9f622e4411471507882bc61040f2a5ca10f7507d432357359253b751 |
| 2026-12-28T06:39:59Z | 1 | autopilot_bau (`auto`) | OK | 142 | i-01633f9bf697 | 01633f9bf6974d34eecb76c1f02415c07f9f31492228752ddac0cc513b4b5919 |
| 2026-12-28T06:39:59Z | 1 | qc_sektionen (`qc --trocken`) | OK | 57 | i-5bc1d36bd118 | 5bc1d36bd118e6aee7fc6bf8c21a6cd49822fcac9aca11dd756729c500be318a |
| 2026-12-28T06:39:59Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 79 | i-9da92556e87a | 9da92556e87abba48e535d2780f3a8e6ff00f5938bedd01ced82ec810bcd567e |
| 2026-12-28T06:40:00Z | 1 | multi_cli_deploy (`qc`) | OK | 58 | i-2a46edb2d900 | 2a46edb2d9003d5c027bb46152ea2c5a02f7df3ed677cba4629d73b377609da0 |
| 2026-12-28T06:40:00Z | 1 | jk_takt (`qc --puls 4`) | OK | 62 | i-a5620bd25ef9 | a5620bd25ef92c60d33167e94fa9b98b1aa66f2210e3cb13c31a4d0f722e346d |
| 2026-12-28T06:40:00Z | 1 | manifest (`manifest`) | OK | 60 | i-bd799b224b5c | bd799b224b5c4b13b6a7f71f03a2da1eaf8a3d78333d847bb217f5bcfccb2149 |
| 2026-12-28T22:30:00Z | 1 | durchscannen (`scan`) | OK | 198 | i-b27f81164f57 | b27f81164f57d5a11f97cb5a50e77f2969c96eb80a0fa69c6d3f2d9511818063 |
| 2026-12-28T22:30:05Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5766 | i-ab808dcf45b0 | ab808dcf45b0840ca96e835c07887405c1faa81eada63423c526f408a93247ee |
| 2026-12-28T22:30:06Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 93 | i-1b52ebe29936 | 1b52ebe29936012295e578144eacb8be7c319967809ec616aaf8da91052fe902 |
| 2026-12-28T22:30:06Z | 1 | chain_manager (`chains`) | OK | 96 | i-55f3c04ba411 | 55f3c04ba411ad7ce288b971b891913993fb9621f1cdb678b87c565272836415 |
| 2026-12-28T22:30:06Z | 1 | wert_pfad (`wert`) | OK | 95 | i-2117c51f975c | 2117c51f975ce73eec693979898534942192f3b6891bba89eca5a66f968d0c0b |
| 2026-12-28T22:30:06Z | 1 | side_chain_bridge (`bridge`) | OK | 100 | i-4e1d9dde299d | 4e1d9dde299d9d8bbb331be5b2705f52399d9466216a9030cdbc0861fd0774d6 |
| 2026-12-28T22:30:06Z | 1 | bridge_kette (`bridgekette`) | OK | 96 | i-2c833fcbb6f3 | 2c833fcbb6f32be7d95d57ebfeecd108a331fbf90035efb987ea5ee8998fda58 |
| 2026-12-28T22:30:06Z | 1 | eigentuemer (`owner`) | OK | 95 | i-febe839453f6 | febe839453f604a4ff3a4b35f82dc66824e1508389168ad7d7648bc2209b0700 |
| 2026-12-28T22:30:06Z | 1 | telegram_bot (`bot --trocken`) | OK | 95 | i-48c0fd7bde76 | 48c0fd7bde76593ca4dc84eb72e31d81154f961f0cf3f5d45c7abdafe7a8f1e0 |
| 2026-12-28T22:30:06Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 98 | i-4469aa1a0a93 | 4469aa1a0a9318aa8baf074be060a7b1739d8125837a384eeeee60aebf3f2771 |
| 2026-12-28T22:30:06Z | 1 | historie (`historie`) | OK | 171 | i-ac8eff4bfc18 | ac8eff4bfc18369cc59e542ae53c6e814a7b817c31fb6bd400c6525c91ddf2d9 |
| 2026-12-28T22:30:07Z | 1 | verzahnung (`verzahnung`) | OK | 130 | i-174cdf59a8e3 | 174cdf59a8e3975440254b73fa7075e25038788b637b28618a090c3d1774aebe |
| 2026-12-28T22:30:07Z | 1 | seiten_status (`seiten`) | OK | 95 | i-733493ca0c9e | 733493ca0c9e477031950e3e69c1c69e037388cbcea18b28e50752ca77642127 |
| 2026-12-28T22:30:07Z | 1 | jettons (`jettons`) | OK | 100 | i-b0d4005e1a3d | b0d4005e1a3d88e308e16c9a70398c7c7f2a2b7d1e74a49098ab466825754354 |
| 2026-12-28T22:30:07Z | 1 | cell_kette (`kette`) | OK | 95 | i-d6a452abe5b0 | d6a452abe5b0d4f3c3d9fa9382121b540ebe5303c9775b8295b33bb29bfc56f5 |
| 2026-12-28T22:30:07Z | 1 | frontend (`ui alle`) | OK | 95 | i-035126b05553 | 035126b055532c6d6b9620431ea6ad8bfab1a8f7f2e8da86383e0b416c88b945 |
| 2026-12-28T22:30:07Z | 1 | charts (`charts`) | OK | 97 | i-037252594648 | 037252594648f87354db0a55ae2ef4dbe49b873418d388ff75257a8f23edb634 |
| 2026-12-28T22:30:07Z | 1 | tesserakt (`tesserakt`) | OK | 94 | i-98431cfe72e3 | 98431cfe72e3f7315bb0b1dd85b380d7d52246098b340d270fc16d85506c5258 |
| 2026-12-28T22:30:07Z | 1 | autopilot_plan (`auto --trocken`) | OK | 94 | i-bb20f97a0d8c | bb20f97a0d8ce96fd48bedea15ddbf2e836c412b8e50dca3546866b736d22b4c |
| 2026-12-28T22:30:07Z | 1 | autopilot_bau (`auto`) | OK | 241 | i-c3c6c5662193 | c3c6c5662193de55ec3f6632f1bacb6e49c74dcd306a0c58bfcf581358a5b886 |
| 2026-12-28T22:30:08Z | 1 | qc_sektionen (`qc --trocken`) | OK | 99 | i-c0a90ec70cff | c0a90ec70cffea0e8c0af7969fa8b8a86c461955bbc0623958e296d1f6aea2e2 |
| 2026-12-28T22:30:08Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 134 | i-5bcb2927a242 | 5bcb2927a242b25e70299a5c1c3339b88e03f4f5f3a485fa8c8d93612518c2dc |
| 2026-12-28T22:30:08Z | 1 | multi_cli_deploy (`qc`) | OK | 96 | i-94823bc66d83 | 94823bc66d83c0cd69a2f2a92e066fd4b56739757a4a94096b58d962f1487e41 |
| 2026-12-28T22:30:08Z | 1 | jk_takt (`qc --puls 4`) | OK | 99 | i-8f2afed488a2 | 8f2afed488a2f05672542229f6a2277981a4f679072b9e080262abc09166589a |
| 2026-12-28T22:30:08Z | 1 | manifest (`manifest`) | OK | 96 | i-17764de7e686 | 17764de7e686f3cb7c7a2076c4f89a8d3d114b559cc26a82c6ee2cd31cf0a257 |
| 2026-12-29T07:11:04Z | 1 | durchscannen (`scan`) | OK | 140 | i-8ce505d5f4f1 | 8ce505d5f4f10ce9bc06f7bb1163bf3e8f371692263888c03b2f53e41971e659 |
| 2026-12-29T07:11:10Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5951 | i-38db7832e829 | 38db7832e829b10bf3959bd8cbd4ab29324d5781b79cbbb422b140efe04848db |
| 2026-12-29T07:11:10Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 79 | i-47554961d57f | 47554961d57f7d1c93b6bcba50b608223995021b27fafe4182c72653778ddf5f |
| 2026-12-29T07:11:10Z | 1 | chain_manager (`chains`) | OK | 79 | i-4beb5932df3e | 4beb5932df3ed2457c443c9d97055335fa8ba2cf07225714c8421d0d99bf5a92 |
| 2026-12-29T07:11:10Z | 1 | wert_pfad (`wert`) | OK | 76 | i-143c125d4198 | 143c125d419880ae56a172355f9078e941fa691f577c0031e900ea504563b7d7 |
| 2026-12-29T07:11:10Z | 1 | side_chain_bridge (`bridge`) | OK | 77 | i-d34834cea579 | d34834cea579c96ddfeb96143fc4be7dced3a8e3794bd283da46270e6af7690e |
| 2026-12-29T07:11:10Z | 1 | bridge_kette (`bridgekette`) | OK | 78 | i-52074679b9d3 | 52074679b9d3b51b833e4126b4ab9a4a78d39c7cf120d1a50d83c35137fb35b4 |
| 2026-12-29T07:11:10Z | 1 | eigentuemer (`owner`) | OK | 80 | i-e25dbf553542 | e25dbf5535422a3bf0f555c49f038c73a178efafc97fa13cd23eecc8e5f69365 |
| 2026-12-29T07:11:10Z | 1 | telegram_bot (`bot --trocken`) | OK | 80 | i-4f2458cda714 | 4f2458cda714090ccab81c3285d57c611818abbbc3dcbcd66472ee891088c76a |
| 2026-12-29T07:11:10Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 81 | i-58b7fd3e2e5e | 58b7fd3e2e5eef580b406d80b4757ec9ac7e7396d1310e5cb45f2c02828e3933 |
| 2026-12-29T07:11:11Z | 1 | historie (`historie`) | OK | 138 | i-0b681aa6e861 | 0b681aa6e8613cc5aa78520486559f25cd8758229e2c07860c332a65b2761f00 |
| 2026-12-29T07:11:11Z | 1 | verzahnung (`verzahnung`) | OK | 106 | i-500876721b91 | 500876721b914abdaee9a93c6a3db8ec4d71ed3b45bb1d2b4b20d6541b5fae58 |
| 2026-12-29T07:11:11Z | 1 | seiten_status (`seiten`) | OK | 82 | i-b8aaabbdb707 | b8aaabbdb707a357884b8cf5c8b5b60b6bd2e307f9dde2b37471fbaf3b6b15df |
| 2026-12-29T07:11:11Z | 1 | jettons (`jettons`) | OK | 79 | i-c6b5c41feb2a | c6b5c41feb2af66bbf38d3e69cc30916c8e1b96c5da96a7c404f93bff434e0c1 |
| 2026-12-29T07:11:11Z | 1 | cell_kette (`kette`) | OK | 82 | i-bb680f8fcef5 | bb680f8fcef579b413221d040fff0a6a27e2251a4cb6a395ae4623338e7db40a |
| 2026-12-29T07:11:11Z | 1 | frontend (`ui alle`) | OK | 81 | i-08cd7d3e35a9 | 08cd7d3e35a92ba1a11122b117369bb6811492f2eb87b0f6cda0c77f22ef79c9 |
| 2026-12-29T07:11:11Z | 1 | charts (`charts`) | OK | 78 | i-dcf977106309 | dcf9771063096a32173df0ec984df0acf2d2867ae0ce2728cfe001e203a989bc |
| 2026-12-29T07:11:11Z | 1 | tesserakt (`tesserakt`) | OK | 79 | i-42f0ff0e51d3 | 42f0ff0e51d396ab9cacfc1a26f7bb30e5367f149d1a57da7000ff374af332d4 |
| 2026-12-29T07:11:11Z | 1 | autopilot_plan (`auto --trocken`) | OK | 78 | i-73963e6ae43c | 73963e6ae43c93c2ddde5a80c1d58d67962aadb663d4cc7f3188dbc3b72429c0 |
| 2026-12-29T07:11:11Z | 1 | autopilot_bau (`auto`) | OK | 187 | i-05236b8167c5 | 05236b8167c54472677f59369233c7993aa604b98e04265c80b5f4fd757c57c9 |
| 2026-12-29T07:11:12Z | 1 | qc_sektionen (`qc --trocken`) | OK | 76 | i-6220cb9a3ed5 | 6220cb9a3ed5613008574850c75c1e3c8460b0badb34b7ed5b3a059d0a57070d |
| 2026-12-29T07:11:12Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 108 | i-934005686330 | 9340056863301967ee0a6fbe217f0ae7a540f85ca155d7deedadaa5027ec6793 |
| 2026-12-29T07:11:12Z | 1 | multi_cli_deploy (`qc`) | OK | 79 | i-faa93eedb248 | faa93eedb24831fba7fbff1bc7bc0ab0c2a7b8b1660b0d00e2b986e6debfb2ef |
| 2026-12-29T07:11:12Z | 1 | jk_takt (`qc --puls 4`) | OK | 82 | i-463dab1aa627 | 463dab1aa627fcad7a7f3d58027f88f72df14a2b31cb3b99aaf94c4654ba056f |
| 2026-12-29T07:11:12Z | 1 | manifest (`manifest`) | OK | 82 | i-4cf4e7d9ed9f | 4cf4e7d9ed9fe08050ae5f9857ef961ce786bd1cc236f3f509c9904933730fe0 |
| 2026-12-29T19:59:03Z | 1 | durchscannen (`scan`) | OK | 87 | i-33edef883d77 | 33edef883d775d37787cd4d0c1fe7417d2ca9103f4f56eeab8c1d351f14859b9 |
| 2026-12-29T19:59:09Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5899 | i-6648977df606 | 6648977df60622a3ef5a3c69793e782cd42de7258c386889f996c2424cc18f46 |
| 2026-12-29T19:59:09Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 70 | i-8b69036eb555 | 8b69036eb5555fa74322a8d38eb325a8a66d7cfb26a84d3708df12f8340dcefc |
| 2026-12-29T19:59:09Z | 1 | chain_manager (`chains`) | OK | 65 | i-0d7cd073b390 | 0d7cd073b3909901ea0594a56d334649fb30678eb9c97818161469c77977251b |
| 2026-12-29T19:59:09Z | 1 | wert_pfad (`wert`) | OK | 61 | i-2f449189642f | 2f449189642fcc135c2c7958e4f64c02a40d629ee64c44be44ae723623a2d2c7 |
| 2026-12-29T19:59:09Z | 1 | side_chain_bridge (`bridge`) | OK | 63 | i-66a1997d375e | 66a1997d375e0beba50c51c3a4c4b72b9ac3eeacd3561cba8dc1153c7fe18b26 |
| 2026-12-29T19:59:09Z | 1 | bridge_kette (`bridgekette`) | OK | 64 | i-362a89cf7ed1 | 362a89cf7ed17edf598c6a1e65cf210cdcb2fb9846dc08fbadced5792980750f |
| 2026-12-29T19:59:10Z | 1 | eigentuemer (`owner`) | OK | 63 | i-5f4357935e13 | 5f4357935e133cb431dea0b744f647e751936a7b2df2a7470d95d01060771588 |
| 2026-12-29T19:59:10Z | 1 | telegram_bot (`bot --trocken`) | OK | 64 | i-c1b6697d210c | c1b6697d210cb6441cfaf962cddec243d288abf4af0ad39637a0494774b2df10 |
| 2026-12-29T19:59:10Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 65 | i-9d5fc79f5638 | 9d5fc79f5638fd3671b5fb50b2ecbb59c6495588504319ac9c7fdf56555618cb |
| 2026-12-29T19:59:10Z | 1 | historie (`historie`) | OK | 107 | i-a81af6cb3ceb | a81af6cb3ceb17d1d31938b6c8e813b374b4f7d7f0b3340df89c232e3eb3b029 |
| 2026-12-29T19:59:10Z | 1 | verzahnung (`verzahnung`) | OK | 84 | i-6424e857b02e | 6424e857b02e77cd2ecb781bb6b35d37befb64b62d5ef5dc6aefb61d4b5247a5 |
| 2026-12-29T19:59:10Z | 1 | seiten_status (`seiten`) | OK | 65 | i-05cb4efc8157 | 05cb4efc81576466d859a84ff9d2ae39d9b08382c797762d3771c1bc09eb08d3 |
| 2026-12-29T19:59:10Z | 1 | jettons (`jettons`) | OK | 62 | i-a5c625d1f8c8 | a5c625d1f8c86ce5049f9b628e84ca044e74a134e38d7ca23d3edd6f922ff53e |
| 2026-12-29T19:59:10Z | 1 | cell_kette (`kette`) | OK | 62 | i-e531c8584e08 | e531c8584e08ba602596a23aec8f5dec9754c035568d5092f281da5c2455e522 |
| 2026-12-29T19:59:10Z | 1 | frontend (`ui alle`) | OK | 63 | i-eda1302dffc4 | eda1302dffc4ef1bbde32a2d3444c2e15cfd008aeea304ad9f7763cc5b1efacd |
| 2026-12-29T19:59:10Z | 1 | charts (`charts`) | OK | 63 | i-4d0d60ee5dc7 | 4d0d60ee5dc777da96fc5f141432b2142ffc22aa259db751ad850e0510c5a2e8 |
| 2026-12-29T19:59:10Z | 1 | tesserakt (`tesserakt`) | OK | 64 | i-da79dd29f272 | da79dd29f2727e391f83a15fe657ab7032594bad1e212177ccda44741d0ac9dd |
| 2026-12-29T19:59:10Z | 1 | autopilot_plan (`auto --trocken`) | OK | 79 | i-dd1da092b27b | dd1da092b27b3846d992bcd15cf83cf846271f29da8b2d1a1eb16f12728e3176 |
| 2026-12-29T19:59:10Z | 1 | autopilot_bau (`auto`) | OK | 175 | i-859327f82a26 | 859327f82a26267c0e41ec534e96497b5afea35d9b9253d4aa5b698a50b434b8 |
| 2026-12-29T19:59:11Z | 1 | qc_sektionen (`qc --trocken`) | OK | 61 | i-e23bf8700cb0 | e23bf8700cb030f5c21aa33c22f82f2929d7194c1986c891e92def5770e4f72c |
| 2026-12-29T19:59:11Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 83 | i-4753f5ef89d1 | 4753f5ef89d1789dc6b0114e3f1ecfac82b72d2ada925e41ca62c69b74184d9e |
| 2026-12-29T19:59:11Z | 1 | multi_cli_deploy (`qc`) | OK | 61 | i-ba01572bc699 | ba01572bc699b048617da6a4fc490ba5ac8dfd37c67df36e1394bfe41f921956 |
| 2026-12-29T19:59:11Z | 1 | jk_takt (`qc --puls 4`) | OK | 60 | i-fc9e79277be9 | fc9e79277be94318334086375d35e6dc8e6e536591dc9019f2cf8fc72c0a1ac6 |
| 2026-12-29T19:59:11Z | 1 | manifest (`manifest`) | OK | 61 | i-47431db5ea17 | 47431db5ea176333391a2e7f4db5d5bc3aa562f259d393ac5cb5e3fd29a17c86 |
| 2026-12-30T06:33:06Z | 1 | durchscannen (`scan`) | OK | 151 | i-245b7428107c | 245b7428107cc0485b09bb9fdbd75e89d796d1107740d28177e396add16130c3 |
| 2026-12-30T06:33:11Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5465 | i-fa9077de4ab6 | fa9077de4ab6392c8a98adca7685fce59a8fbe89d37762666da02a164d1b4990 |
| 2026-12-30T06:33:12Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 83 | i-8f787f57e545 | 8f787f57e5452a4ce3e9a32b43732b16b6532f7d6a22e653efcb38f22937f106 |
| 2026-12-30T06:33:12Z | 1 | chain_manager (`chains`) | OK | 83 | i-0ece539b5832 | 0ece539b5832df9eb6c25ee7968e623d206ee1e5135800ae1ad48cc0103019a2 |
| 2026-12-30T06:33:12Z | 1 | wert_pfad (`wert`) | OK | 82 | i-3a9f603fa54d | 3a9f603fa54d8f58893d3bf356a38496cc4fe6f006b17d60176137dd43bc42c0 |
| 2026-12-30T06:33:12Z | 1 | side_chain_bridge (`bridge`) | OK | 82 | i-879e79578cef | 879e79578cef5df94950407d6f07f7711ad91150fb5386ea426fcf49698c59af |
| 2026-12-30T06:33:12Z | 1 | bridge_kette (`bridgekette`) | OK | 83 | i-ac6bd29be572 | ac6bd29be5724b2da41f833786fb5e23e536904904fa58cc11bb1ee0e6fa9b97 |
| 2026-12-30T06:33:12Z | 1 | eigentuemer (`owner`) | OK | 84 | i-11ee0b4781a5 | 11ee0b4781a577cb54246b852d155e181e155047549b2d9d10fe6c13c25ee69b |
| 2026-12-30T06:33:12Z | 1 | telegram_bot (`bot --trocken`) | OK | 86 | i-767d2d138c6a | 767d2d138c6ab12af6ed0e89f2f9f28f262e5a27ef80e035ad132f8b5055a2b4 |
| 2026-12-30T06:33:12Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 86 | i-42df8137c172 | 42df8137c172b61b9f45c99a7181809a90240a4143855cff3bec119138ffafa8 |
| 2026-12-30T06:33:12Z | 1 | historie (`historie`) | OK | 144 | i-236b3cab8dba | 236b3cab8dbafccff578e0fca25aef534df14edc4dd230d43cc69e47f16bed81 |
| 2026-12-30T06:33:12Z | 1 | verzahnung (`verzahnung`) | OK | 113 | i-4a52c7cac4f3 | 4a52c7cac4f344dd693eef9d20b0eadb3ad35940ed2bae4291033567d75434d0 |
| 2026-12-30T06:33:12Z | 1 | seiten_status (`seiten`) | OK | 83 | i-b63d79750c83 | b63d79750c83d5260876533f0415353a5821c9e9c47e6c4469f2253b3f267768 |
| 2026-12-30T06:33:13Z | 1 | jettons (`jettons`) | OK | 83 | i-26432c95978d | 26432c95978deca2d49c22988da75fb4b0c97993a86f0222357cfab638dd9880 |
| 2026-12-30T06:33:13Z | 1 | cell_kette (`kette`) | OK | 83 | i-77ab2b380823 | 77ab2b380823dfdd59e1bd0c06601ace0d4c8ded5b80fcf455e829d14f8dfa04 |
| 2026-12-30T06:33:13Z | 1 | frontend (`ui alle`) | OK | 84 | i-450e58758fb7 | 450e58758fb77cf406df36935d10ed701e1ee995309198b2abd18e024805c704 |
| 2026-12-30T06:33:13Z | 1 | charts (`charts`) | OK | 82 | i-601d10c4554b | 601d10c4554b40436f76c568b83ca80577e60fcbf5cc944f9f0e1bfa81c997c3 |
| 2026-12-30T06:33:13Z | 1 | tesserakt (`tesserakt`) | OK | 83 | i-db02ef578da0 | db02ef578da085dd5350f357c72847b5476685f2666963277091b78833691af9 |
| 2026-12-30T06:33:13Z | 1 | autopilot_plan (`auto --trocken`) | OK | 85 | i-085fe122ffba | 085fe122ffba7379b003b2508cba982b3be04746b3542605e1e06f14270865f6 |
| 2026-12-30T06:33:13Z | 1 | autopilot_bau (`auto`) | OK | 204 | i-395f0abd6c4f | 395f0abd6c4f2976b96c0bbe8880ec54ce0afbba1ed23b0da1a652de2bca25fc |
| 2026-12-30T06:33:13Z | 1 | qc_sektionen (`qc --trocken`) | OK | 84 | i-16cd182d431e | 16cd182d431e89666558946b5135d55f2e72be235fcad738844d9fd778a4f52e |
| 2026-12-30T06:33:13Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 119 | i-2a48f323fede | 2a48f323fede8b2490be04f678b307b2d039fc7bb08d8df198d7e55672143fcc |
| 2026-12-30T06:33:13Z | 1 | multi_cli_deploy (`qc`) | OK | 86 | i-2c7e07d24c9f | 2c7e07d24c9f7e293e10f411cf2de1e5401b7c6836ef0eae42248b1aa45e9872 |
| 2026-12-30T06:33:14Z | 1 | jk_takt (`qc --puls 4`) | OK | 84 | i-26acc727a0ca | 26acc727a0ca68d87adca032f976b54039ac1a016610d0ce8a515b2032bfd142 |
| 2026-12-30T06:33:14Z | 1 | manifest (`manifest`) | OK | 87 | i-32254861a198 | 32254861a198b63cadf6dd93a7e8a2e29b5569620852892491fb99b7f9c163bf |
| 2026-12-30T19:34:46Z | 1 | durchscannen (`scan`) | OK | 135 | i-a20b4f4cc92f | a20b4f4cc92f7dfa38231f2d37142435acc2ea169bf01960490fa23bf7401033 |
| 2026-12-30T19:34:52Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6417 | i-4f4a7d6f0463 | 4f4a7d6f0463af9928c908357db14e4313af2dbfe7e2629e7e58970aa96b29e7 |
| 2026-12-30T19:34:53Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 71 | i-83560c66a737 | 83560c66a737f339d8f22de357aca4b6620aac2e30cc358478e9ee2b404fa68c |
| 2026-12-30T19:34:53Z | 1 | chain_manager (`chains`) | OK | 70 | i-0efe91a4affb | 0efe91a4affb45a4fa33eb78e91b2d1db0966b9eda6f334428ee0cd17168b7aa |
| 2026-12-30T19:34:53Z | 1 | wert_pfad (`wert`) | OK | 71 | i-8bf8708666a7 | 8bf8708666a79f45daeb361907a6e5d21c29f3995ea5c945955957d3953270a1 |
| 2026-12-30T19:34:53Z | 1 | side_chain_bridge (`bridge`) | OK | 70 | i-189b4316f1d3 | 189b4316f1d3c0adf959d734274e9dc8bec23fa1ffa843ae4100880fea987bd1 |
| 2026-12-30T19:34:53Z | 1 | bridge_kette (`bridgekette`) | OK | 72 | i-84e4d1ea744d | 84e4d1ea744d5ba3687d0a0d49320821400c8e7434b86a4489fd2ec9d31cb348 |
| 2026-12-30T19:34:53Z | 1 | eigentuemer (`owner`) | OK | 74 | i-7f673d12f4b5 | 7f673d12f4b5e9c0e680918601347f0581fc6c7bda3031b26dd3d943e16017a5 |
| 2026-12-30T19:34:53Z | 1 | telegram_bot (`bot --trocken`) | OK | 76 | i-2137f3cffde7 | 2137f3cffde702623af50512ce6fd32df0bdb719657f6ac024e89f0fde02e963 |
| 2026-12-30T19:34:53Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 80 | i-9ead3307b7d6 | 9ead3307b7d6da76d9d8425302f1be0a68cc4e05510335ab828c26c85c6bce8d |
| 2026-12-30T19:34:53Z | 1 | historie (`historie`) | OK | 124 | i-24f8bea8e2c1 | 24f8bea8e2c15877b59182f9e1ff2b89fcc1133967e8e7bf7f4990c6c1fbcbc8 |
| 2026-12-30T19:34:53Z | 1 | verzahnung (`verzahnung`) | OK | 97 | i-65ca8a13b0e3 | 65ca8a13b0e35205437de34892232cbb0286dfad537f2e87ff064b41fc19519d |
| 2026-12-30T19:34:53Z | 1 | seiten_status (`seiten`) | OK | 74 | i-dbf7d260ce60 | dbf7d260ce60a6f324ba00213b912b28b805a2186a9d578026649e7e5be05b18 |
| 2026-12-30T19:34:53Z | 1 | jettons (`jettons`) | OK | 75 | i-39719191ffd5 | 39719191ffd50875c5adcfd67783ef5d4bc53e304ea76c9fe72d325e02cfb537 |
| 2026-12-30T19:34:53Z | 1 | cell_kette (`kette`) | OK | 74 | i-8313b889cead | 8313b889ceadc9dab1bdfd9fb76a1450d8702bc674624846eb93b4ac9d5d934a |
| 2026-12-30T19:34:54Z | 1 | frontend (`ui alle`) | OK | 75 | i-4cdb145cc9f7 | 4cdb145cc9f75a37dfea5002cef97ca734d8d6ea5ab4b0440668de0cbcee80e5 |
| 2026-12-30T19:34:54Z | 1 | charts (`charts`) | OK | 75 | i-29224938df3f | 29224938df3fa71061c493d23fc28fa247343ef7bf8467b74bbc067247e3ca71 |
| 2026-12-30T19:34:54Z | 1 | tesserakt (`tesserakt`) | OK | 76 | i-37d8ddda0559 | 37d8ddda0559494d64ffde4e0d26f934019c693b1314abb0d5ccbe2bfbaa83a3 |
| 2026-12-30T19:34:54Z | 1 | autopilot_plan (`auto --trocken`) | OK | 74 | i-008ee52f0750 | 008ee52f07504cfcbcd81649c91b9654b66e355d50582b250b9e059dc41b6602 |
| 2026-12-30T19:34:54Z | 1 | autopilot_bau (`auto`) | OK | 166 | i-4722e708c21a | 4722e708c21a58cde03263ddc445bc9f66b774cd7a3ab52fc5f1337b9bafd8c9 |
| 2026-12-30T19:34:54Z | 1 | qc_sektionen (`qc --trocken`) | OK | 77 | i-cee8b3da2510 | cee8b3da251007ec6855b53907a01f0f749fd265fdb3db42b04f8272ab719cbe |
| 2026-12-30T19:34:54Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 97 | i-891e39eb30d1 | 891e39eb30d19a1fe52fdbf28dbff1d57c1528c130cc2e81f3e62ab607b48e29 |
| 2026-12-30T19:34:54Z | 1 | multi_cli_deploy (`qc`) | OK | 72 | i-048169c1e9b7 | 048169c1e9b730c4872acc57a952de2e0663c5ceef356ac38ba6de36bc612f58 |
| 2026-12-30T19:34:54Z | 1 | jk_takt (`qc --puls 4`) | OK | 74 | i-9ae279ca44d2 | 9ae279ca44d261f25007b7971bae23d2e6ceda3d3fa009788b23de6f7758b085 |
| 2026-12-30T19:34:54Z | 1 | manifest (`manifest`) | OK | 75 | i-9dd1bfeda561 | 9dd1bfeda5614d04f0cb6e5de10cd6c31484dfc97800bedb96dda6e85132b185 |
| 2026-12-31T06:25:31Z | 1 | durchscannen (`scan`) | OK | 120 | i-3b0b1b2f1c78 | 3b0b1b2f1c78d2078433754986879afb771579b4e274bc58f2b4f39862d49cdd |
| 2026-12-31T06:25:36Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5397 | i-69e151e8a5c2 | 69e151e8a5c246950f52fdcf70e6eca545e99ebcbb05e3c6b3c66b050a97be80 |
| 2026-12-31T06:25:36Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 79 | i-1557f24d494b | 1557f24d494b7534eecc4f984393523459ffef03a7f585f37ca05d7875ab82e5 |
| 2026-12-31T06:25:37Z | 1 | chain_manager (`chains`) | OK | 68 | i-06723e0d3918 | 06723e0d3918a4fbf93bdcdc436133f65e0a33178bdcec7c50904d734e6b661d |
| 2026-12-31T06:25:37Z | 1 | wert_pfad (`wert`) | OK | 72 | i-8c71764191ab | 8c71764191aba30a0242685d53e34ab86d24aa6b95f55b9071fce783d5f0d05f |
| 2026-12-31T06:25:37Z | 1 | side_chain_bridge (`bridge`) | OK | 71 | i-4c48fa17b3e0 | 4c48fa17b3e09a79e1060a2b9e979137ffc519ca97d226a63fe52e8707a1f6cb |
| 2026-12-31T06:25:37Z | 1 | bridge_kette (`bridgekette`) | OK | 69 | i-44ce611109c9 | 44ce611109c9bca3b18753ba6fb514a725fe170cd895734df360bb1ca9a14fd0 |
| 2026-12-31T06:25:37Z | 1 | eigentuemer (`owner`) | OK | 68 | i-7d47c9ff7019 | 7d47c9ff70193393dd7935aaa674cd920eeed95de3d7c417ce15df46bd5e8b62 |
| 2026-12-31T06:25:37Z | 1 | telegram_bot (`bot --trocken`) | OK | 70 | i-f869f809f8f6 | f869f809f8f6d30637b90a24c1de3dbc6bd98eeecc9a932e88d445351845a988 |
| 2026-12-31T06:25:37Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 69 | i-c055b48b1dbe | c055b48b1dbe78d7b6e4990372dfd9df427b2a9bd70dfeb621f2272434b60e4b |
| 2026-12-31T06:25:37Z | 1 | historie (`historie`) | OK | 116 | i-4b99ecefd7e7 | 4b99ecefd7e7ed024a857b1416fb818ce96ae0ba6831f701b3888741f3769c30 |
| 2026-12-31T06:25:37Z | 1 | verzahnung (`verzahnung`) | OK | 90 | i-1c4707efce46 | 1c4707efce4692cb9d9ebd18da68f63758aaf90b3a178dbdb48e2a3bb013fe29 |
| 2026-12-31T06:25:37Z | 1 | seiten_status (`seiten`) | OK | 67 | i-876948b8dfa3 | 876948b8dfa336613c64da93a28bc38653c7a8a2f751c37c4ffc0aba106cec01 |
| 2026-12-31T06:25:37Z | 1 | jettons (`jettons`) | OK | 67 | i-9c5f75acc5db | 9c5f75acc5db9dedf8e0278959cb1a8cd8f6f28d50c36f9de7e538fe7a0a5b5a |
| 2026-12-31T06:25:37Z | 1 | cell_kette (`kette`) | OK | 67 | i-cf6f9bd1d5e0 | cf6f9bd1d5e059144eb8e3b6bcca5336debc1a1be2bab022f28fecb03787b3cb |
| 2026-12-31T06:25:37Z | 1 | frontend (`ui alle`) | OK | 67 | i-0b3e626a32df | 0b3e626a32df630cb9fe5c4f835fd944c6db1e791f8e918ff41fbd35399436f0 |
| 2026-12-31T06:25:38Z | 1 | charts (`charts`) | OK | 66 | i-7d0cc60d07f2 | 7d0cc60d07f202f6d9e630615a743d8d4c54f44d4fb078532acf4b5f2cb58dc6 |
| 2026-12-31T06:25:38Z | 1 | tesserakt (`tesserakt`) | OK | 67 | i-bacf5c040f24 | bacf5c040f24a013c9d6ec804225d4849fbf609c66e0d54370b49efea1d97df7 |
| 2026-12-31T06:25:38Z | 1 | autopilot_plan (`auto --trocken`) | OK | 67 | i-b21d7ce21c87 | b21d7ce21c8769d43d83d61ef493d6988a497e0b73d69adfb78d95cf40f114bc |
| 2026-12-31T06:25:38Z | 1 | autopilot_bau (`auto`) | OK | 165 | i-7ac4dea84e89 | 7ac4dea84e89391d0507250952ec90c724e355904a5e777526764aac9a3c0817 |
| 2026-12-31T06:25:38Z | 1 | qc_sektionen (`qc --trocken`) | OK | 69 | i-3d7d9bd39cdf | 3d7d9bd39cdfdae23743a81d00bc44a23a0ff92dd07dbdca94c83170d9957840 |
| 2026-12-31T06:25:38Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 92 | i-635f829f2630 | 635f829f2630c1b8833ebeeba45cb9775eb07ef282f22b238e5cdb8fa8f2b4f6 |
| 2026-12-31T06:25:38Z | 1 | multi_cli_deploy (`qc`) | OK | 69 | i-0451ce88f237 | 0451ce88f2374abf38f81e10f5ecfe078fbbfc1f3511f42d4665cdd289385f7a |
| 2026-12-31T06:25:38Z | 1 | jk_takt (`qc --puls 4`) | OK | 68 | i-5f5c16b15e38 | 5f5c16b15e3834259da0da4457d26f5d69f4b84bcf3c85b861b354ede5b17a5f |
| 2026-12-31T06:25:38Z | 1 | manifest (`manifest`) | OK | 70 | i-841e6b19ba40 | 841e6b19ba40baf3099d26194a56ab22399d85bfd12db7175ffccc65a60a398f |
| 2026-12-31T19:52:28Z | 1 | durchscannen (`scan`) | OK | 124 | i-f08345b89ab9 | f08345b89ab9518c553b4418a64d43f0094cf5a3a92058d95c1183622eaeba6d |
| 2026-12-31T19:52:34Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 6311 | i-0ab58b43ebcb | 0ab58b43ebcbc0a66b3ed74cbd041ac5d18d5b8d76c9546e9858f01d80847f63 |
| 2026-12-31T19:52:34Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 72 | i-cf103a2f6e79 | cf103a2f6e790abcd1b5e54bbed61b25d76d2600d510021d1dfb95aebf7657a3 |
| 2026-12-31T19:52:34Z | 1 | chain_manager (`chains`) | OK | 75 | i-24c044f43092 | 24c044f4309258bc7aa9f386fae15d49672b9929f8428d382420f6a57c92db72 |
| 2026-12-31T19:52:34Z | 1 | wert_pfad (`wert`) | OK | 74 | i-d6a121900919 | d6a12190091992cb4b3d8f7073c02dca64d0486d569e0beda31e9d34ed803817 |
| 2026-12-31T19:52:34Z | 1 | side_chain_bridge (`bridge`) | OK | 73 | i-a3c00e21d817 | a3c00e21d8179517f5161fda234edaf900fba0f05bff5b1ec0e6bc8e14b206b7 |
| 2026-12-31T19:52:34Z | 1 | bridge_kette (`bridgekette`) | OK | 76 | i-9134b7e2ef7d | 9134b7e2ef7dd31b77f1b332ce4617a8120787f5ede648e723436c8897bd95f2 |
| 2026-12-31T19:52:34Z | 1 | eigentuemer (`owner`) | OK | 77 | i-014f53136e10 | 014f53136e10b18764783a1f303d78516009e9345d9d01b03cfd5922206eec81 |
| 2026-12-31T19:52:35Z | 1 | telegram_bot (`bot --trocken`) | OK | 78 | i-43ed88d32701 | 43ed88d3270108f9e9c039609c53ea6673fc179ebe5baa990670a84b835a74fe |
| 2026-12-31T19:52:35Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 78 | i-335d0b6627cd | 335d0b6627cd80ccebc0cd3a4dd9691e9fe6e44a06c02e5e58e340bbc4e9a0c7 |
| 2026-12-31T19:52:35Z | 1 | historie (`historie`) | OK | 130 | i-89d2f3d2cfad | 89d2f3d2cfad89610f73afc6a53c2181835c06e4b6a9d2b5c7bf9c692b4fa7e2 |
| 2026-12-31T19:52:35Z | 1 | verzahnung (`verzahnung`) | OK | 102 | i-0233c6991459 | 0233c69914591e89cafe442c318e9ecf3b8dc5351bff762877b5e125c889cda3 |
| 2026-12-31T19:52:35Z | 1 | seiten_status (`seiten`) | OK | 79 | i-b508a91a2394 | b508a91a239459c684ab39c058441e110331f46d50f9825029c837ab06a5c261 |
| 2026-12-31T19:52:35Z | 1 | jettons (`jettons`) | OK | 73 | i-d26dedf99d8f | d26dedf99d8fb17c28bab6c9292e575ae97960887aee8d96e23a533b3a3d2834 |
| 2026-12-31T19:52:35Z | 1 | cell_kette (`kette`) | OK | 72 | i-ec3b1c9da9e7 | ec3b1c9da9e7d1cd9dc91ef9630c80d84ee77897e42d878829aeb948cd9e1d6b |
| 2026-12-31T19:52:35Z | 1 | frontend (`ui alle`) | OK | 72 | i-4ab4f925017d | 4ab4f925017d42740a4ffa8ff17bad98b7d21d7b6df6391596f6f4266e9df39c |
| 2026-12-31T19:52:35Z | 1 | charts (`charts`) | OK | 73 | i-427662e66a21 | 427662e66a211056f10d968cdcbba158390cbadcfc8e5382451289ba2877947b |
| 2026-12-31T19:52:35Z | 1 | tesserakt (`tesserakt`) | OK | 74 | i-427a707acdad | 427a707acdad06dffbc82da2db200270de6116a6bfea45586231c8c6783ee0c8 |
| 2026-12-31T19:52:35Z | 1 | autopilot_plan (`auto --trocken`) | OK | 73 | i-93bb04d7f8ba | 93bb04d7f8ba7d31e58587f3b43c72b2c4bfa13d4d857323e9be1767a1f931bf |
| 2026-12-31T19:52:36Z | 1 | autopilot_bau (`auto`) | OK | 181 | i-e68e437b07d7 | e68e437b07d736c622947c1dbb00c3985bbb880b5858b5ce41552a0516942c68 |
| 2026-12-31T19:52:36Z | 1 | qc_sektionen (`qc --trocken`) | OK | 75 | i-715ae7a83b4f | 715ae7a83b4fdf4012bb239913a2158b587e01e766cd4234005458c524311cd3 |
| 2026-12-31T19:52:36Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 103 | i-27b53914b99c | 27b53914b99c676946dd8f310b0a45f33be8cbf59a1efa6e7970176f76b6a962 |
| 2026-12-31T19:52:36Z | 1 | multi_cli_deploy (`qc`) | OK | 78 | i-db71ee19d2ac | db71ee19d2ac218c7ab8c40e48057377a16e80baf03a760f1a1b4d972f3845b5 |
| 2026-12-31T19:52:36Z | 1 | jk_takt (`qc --puls 4`) | OK | 76 | i-baedb5450474 | baedb545047460b158deb84096edaab7e17fd835a75d8f85422ea827dbc34557 |
| 2026-12-31T19:52:36Z | 1 | manifest (`manifest`) | OK | 76 | i-4459bda479dc | 4459bda479dc9422015fae85b63c531a5a0ee01d4cf38aa13bb1f8447858cac2 |
| 2027-01-01T06:57:35Z | 1 | durchscannen (`scan`) | OK | 136 | i-a6a03b3ab717 | a6a03b3ab717ead47c0e9bf758fed27836fa93587d860a4aef6030fef10d15a8 |
| 2027-01-01T06:57:41Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5764 | i-e61a0a0fb5a6 | e61a0a0fb5a65fbf4ca2a4dfb72b87eac9082d15d1434db838ce85e3cd183fb4 |
| 2027-01-01T06:57:41Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 89 | i-4d8e458e207f | 4d8e458e207f44ec1cd149ef5924bae9f4f9346053903a39dc1ca86068ff5019 |
| 2027-01-01T06:57:41Z | 1 | chain_manager (`chains`) | OK | 90 | i-fc5f94b54325 | fc5f94b543258c45cc25f659ca5913c7bb382eb1ca85a4a856175475ca8de639 |
| 2027-01-01T06:57:41Z | 1 | wert_pfad (`wert`) | OK | 93 | i-a0208c157e38 | a0208c157e388d106f460c7f6e50cad02f1fd7ad0f034549f139082a182b26f6 |
| 2027-01-01T06:57:41Z | 1 | side_chain_bridge (`bridge`) | OK | 88 | i-a909180339f6 | a909180339f64b90a80230693beedd6db7687676ceacd9dbc2eb314e828c5e21 |
| 2027-01-01T06:57:41Z | 1 | bridge_kette (`bridgekette`) | OK | 89 | i-38f12a2af112 | 38f12a2af1122864ba356ed64c7c35c2663e47aecfe2fa88d6d83f7cf2211950 |
| 2027-01-01T06:57:42Z | 1 | eigentuemer (`owner`) | OK | 90 | i-e420947161a5 | e420947161a50f1e07f9cd1f8a045cee667160b5a0b86ac657615d1b6ae3fdfa |
| 2027-01-01T06:57:42Z | 1 | telegram_bot (`bot --trocken`) | OK | 91 | i-6ec1f866ff54 | 6ec1f866ff543a088fdaff270e8dabcc623fc0bfc4ec14c06abba2f30f088b89 |
| 2027-01-01T06:57:42Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 91 | i-f416b8b11acf | f416b8b11acfea224fc5723052927306c51e6e6b4d16096ec1fe1dcf5792edcf |
| 2027-01-01T06:57:42Z | 1 | historie (`historie`) | OK | 146 | i-d568d3b33dcf | d568d3b33dcf2396a596055f89a8327e65dfdda64b115ee7ebd61a289e9d8d90 |
| 2027-01-01T06:57:42Z | 1 | verzahnung (`verzahnung`) | OK | 121 | i-312f56283276 | 312f562832769fdbb22a0cf1842e67f4b81916e8964e2c5b40829442ac34fb49 |
| 2027-01-01T06:57:42Z | 1 | seiten_status (`seiten`) | OK | 88 | i-6bc6cf7741f5 | 6bc6cf7741f5a2404c78028ad9508d27e98535837786bf1526fc2618b4e1007f |
| 2027-01-01T06:57:42Z | 1 | jettons (`jettons`) | OK | 87 | i-886ca41911fa | 886ca41911fa72ce6214d1729f609b77843a5dabda2dcfb62376fd27e1116fcf |
| 2027-01-01T06:57:42Z | 1 | cell_kette (`kette`) | OK | 87 | i-954340a162f7 | 954340a162f73d7c4a69c2d5d3440a8d31b564b05be90e746500dc85839b6ad6 |
| 2027-01-01T06:57:42Z | 1 | frontend (`ui alle`) | OK | 89 | i-adcae0ffafd0 | adcae0ffafd0c6ce1c8a8d8598268b191e6c3adf715fe28f7b4a4ba600c6d823 |
| 2027-01-01T06:57:42Z | 1 | charts (`charts`) | OK | 89 | i-11a4414e9b57 | 11a4414e9b57a70d5ba064d4ae38782197e480eb19dbbc0946fd72e86f0b0b05 |
| 2027-01-01T06:57:43Z | 1 | tesserakt (`tesserakt`) | OK | 90 | i-4c381fcd28be | 4c381fcd28beb805db49c91b4839dc620b6f7ba5bd21f21266f8f23231cb1870 |
| 2027-01-01T06:57:43Z | 1 | autopilot_plan (`auto --trocken`) | OK | 88 | i-b57a2d590a70 | b57a2d590a70ab8a875f3e323f1c42d987602896541e7cce087616c6e55a0ec9 |
| 2027-01-01T06:57:43Z | 1 | autopilot_bau (`auto`) | OK | 215 | i-a0502ecf4cde | a0502ecf4cdefd4c11f6a6ecd9245e6bfd3d9e2f7b7e3648b00aeb45284d9478 |
| 2027-01-01T06:57:43Z | 1 | qc_sektionen (`qc --trocken`) | OK | 88 | i-03a722f382a0 | 03a722f382a096637cde73e7238d924e3d2510926d71bc80f46c47229c599374 |
| 2027-01-01T06:57:43Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 129 | i-7f51d772e363 | 7f51d772e36372e1cfdd91083e77b979cc293e418f5f19ffaee92d13c4e46b4a |
| 2027-01-01T06:57:43Z | 1 | multi_cli_deploy (`qc`) | OK | 92 | i-c72219784cca | c72219784ccaa2b229de97fe05c4ee2428a51142e62a5c89b7fff56d2bc78ff3 |
| 2027-01-01T06:57:43Z | 1 | jk_takt (`qc --puls 4`) | OK | 88 | i-43681db7f86d | 43681db7f86de77adb0b9f8c736cc9fcc1ae7f0a31fd6cef45db16dba6fae8c7 |
| 2027-01-01T06:57:43Z | 1 | manifest (`manifest`) | OK | 90 | i-81c84174dabf | 81c84174dabf4710505e09e96158f4e74a464f809a92172360b2f7b5d9110604 |
| 2027-01-02T06:21:40Z | 1 | durchscannen (`scan`) | OK | 83 | i-41677a10a343 | 41677a10a343b779695ac0846201e85d46d4a98cbc99d2910d46bf9f23a5e51e |
| 2027-01-02T06:21:45Z | 1 | tests (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3 -m unittest discover -s tests`) | OK | 5052 | i-0503ab252370 | 0503ab252370aca0dbc383a18130ee671fedd73166911545a7a844f0bafa3f3c |
| 2027-01-02T06:21:45Z | 1 | cell_cloud (`cellcloud --sperrungen 2 --mieten 4`) | OK | 56 | i-9dce1a0ca491 | 9dce1a0ca491daea9049da179d097060b117cd27538579ff469fbd3c1f728071 |
| 2027-01-02T06:21:46Z | 1 | chain_manager (`chains`) | OK | 56 | i-6c77c32bc10f | 6c77c32bc10f00b5630ba0baf52b08c712b549f53a2bc9b6e5613b3be311aa1b |
| 2027-01-02T06:21:46Z | 1 | wert_pfad (`wert`) | OK | 56 | i-e5045a33f241 | e5045a33f241be8a0712087bc71522c65977028eb1ffba68d8bd294df5fae855 |
| 2027-01-02T06:21:46Z | 1 | side_chain_bridge (`bridge`) | OK | 55 | i-b35bbadfc655 | b35bbadfc65527b00453f81b4c9106758c7dca36237845078ee15acfca696756 |
| 2027-01-02T06:21:46Z | 1 | bridge_kette (`bridgekette`) | OK | 55 | i-d9d70cc338bc | d9d70cc338bc929fccf10dfd2807474f4c73f5e16c32f2dc44e3b46cbced738e |
| 2027-01-02T06:21:46Z | 1 | eigentuemer (`owner`) | OK | 54 | i-624cfba58fdf | 624cfba58fdfc0cdad235a5aeb49190b5f11926a021b87159c66e1acd14612ae |
| 2027-01-02T06:21:46Z | 1 | telegram_bot (`bot --trocken`) | OK | 55 | i-49ef5d3a8956 | 49ef5d3a895617114e0f4bc7d40904f1878b8aa0c0fcb5ce27310de8e00af752 |
| 2027-01-02T06:21:46Z | 1 | tonviewer (`tonviewer --trocken`) | OK | 57 | i-12655954470b | 12655954470b5747722870190c391a76ed283ba1b3cd9bd89d10561bf3fd7616 |
| 2027-01-02T06:21:46Z | 1 | historie (`historie`) | OK | 98 | i-d5daab889846 | d5daab8898464410bec550d7acd89d661c558bbc5e7aa89eeff56e07aa4262df |
| 2027-01-02T06:21:46Z | 1 | verzahnung (`verzahnung`) | OK | 76 | i-2627eddb45cf | 2627eddb45cfb498464683145e0b77adf5955dc63b20e3e4b8327e662950ea5b |
| 2027-01-02T06:21:46Z | 1 | seiten_status (`seiten`) | OK | 57 | i-0e41b31e0f67 | 0e41b31e0f671d78d9373dd5646b8a31bb710ff5d4a1dcfd5e1a66437067d622 |
| 2027-01-02T06:21:46Z | 1 | jettons (`jettons`) | OK | 57 | i-88ced6bcd9e8 | 88ced6bcd9e80b799121a244cd479ac4be6722ae3c21451a31b0a89e7d0611c7 |
| 2027-01-02T06:21:46Z | 1 | cell_kette (`kette`) | OK | 56 | i-6a4dfdbdc5cc | 6a4dfdbdc5cc9dff64300e7f32aa1b1de5269685bfef5bcf75978581bab17b05 |
| 2027-01-02T06:21:46Z | 1 | frontend (`ui alle`) | OK | 55 | i-c0c799a3ec6b | c0c799a3ec6b316f62643e5dce6ba5c8583f2b10c66afd40da8c9e3ea3f60c6c |
| 2027-01-02T06:21:46Z | 1 | charts (`charts`) | OK | 55 | i-a310e70d4bfe | a310e70d4bfecbf58bb0ea1d00e2170a213322b5d6ec3e7374e06c4c8bf8dd1c |
| 2027-01-02T06:21:46Z | 1 | tesserakt (`tesserakt`) | OK | 56 | i-9812fd56ae31 | 9812fd56ae313a61d41fe067a86b6a57e6d3fd340cbf1378d65befb32a25d49b |
| 2027-01-02T06:21:46Z | 1 | autopilot_plan (`auto --trocken`) | OK | 55 | i-54db71eb8c2f | 54db71eb8c2fc476554595496b91c2bc7f87e6ff6ef8d8f822b173a1017baaea |
| 2027-01-02T06:21:47Z | 1 | autopilot_bau (`auto`) | OK | 140 | i-ba879e0ab327 | ba879e0ab327f237d8143d3007b822ef68f01a85e6125d281fff72e3f371f3a8 |
| 2027-01-02T06:21:47Z | 1 | qc_sektionen (`qc --trocken`) | OK | 56 | i-7d4a29720e0a | 7d4a29720e0ab70a62bd72452e9d55fbf2da7032d61667250a2589217c25d931 |
| 2027-01-02T06:21:47Z | 1 | qc_papier_roh (`qc --papier-roh`) | OK | 75 | i-eab430837358 | eab4308373581e725c48fe733d657f9127011b25242b49be315b12b1b7055fa1 |
| 2027-01-02T06:21:47Z | 1 | multi_cli_deploy (`qc`) | OK | 56 | i-34e5781c25a0 | 34e5781c25a0adbb6379e9f4210adf784d486d8c56ecbba3a8a92f64bf049796 |
| 2027-01-02T06:21:47Z | 1 | jk_takt (`qc --puls 4`) | OK | 55 | i-4f4622f60194 | 4f4622f60194afe9e1b21ab7d19c60744c2f454ea5add02afb7132fc4432c2b9 |
| 2027-01-02T06:21:47Z | 1 | manifest (`manifest`) | OK | 55 | i-f6e39b957bc5 | f6e39b957bc5e3ff34da54f0b8a761935fb02b34ba5621fc6cc5bb4b75b569b6 |
