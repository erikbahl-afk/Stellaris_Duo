# Story popups: one row per popup

Generated from `stellaris_duo/events/duo_story_events.txt` and `stellaris_duo/localisation/english/duo_story_l_english.yml` for unit 1.3 of `PREGAME.md`. Regenerate after changing either file.

- **Picture**: the picture key of the popup. A key the game does not have shows as an empty frame.
- **Seat**: the nation the popup is written for (an even id is the Scholar's, an odd id the Industrialist's; where a popup has a text per stretch, the last digit is the stretch and the digit before it decides).
- **Saved targets**: global event targets the text names besides the two partners. Each must exist before the popup opens, or the name shows empty and the game logs an error.
- **Variants**: the popup picks one of these body texts by a global flag (a world taken or destroyed, which crisis).
- **Sent by**: the hidden event that sends this popup, as found by a text scan (a router or a detector).

168 popups, 68 hidden events.

## Open these first

The smallest set, in id order, that shows every picture (28), every saved target (10) and every set of text variants (2): 29 popups.

| Popup | Seat | First to show |
| --- | --- | --- |
| 112 | Scholar | picture GFX_evt_wormhole |
| 1110 | Scholar | picture GFX_evt_physics_research |
| 1120 | Scholar | picture GFX_evt_society_research |
| 1130 | Scholar | picture GFX_evt_engineering_research |
| 1410 | Scholar | picture GFX_evt_genetic_ascension_purity |
| 1420 | Scholar | picture GFX_evt_genetic_ascention_cloning |
| 1430 | Scholar | picture GFX_evt_genetic_ascension_mutation |
| 1440 | Scholar | picture GFX_evt_cybernetics |
| 1450 | Scholar | picture GFX_evt_synth_life |
| 1460 | Scholar | picture GFX_evt_psionics |
| 1470 | Scholar | picture GFX_evt_robot_assembly_plant |
| 1480 | Scholar | picture GFX_evt_gray_goo |
| 1490 | Scholar | picture GFX_evt_virtual_world |
| 2110 | Scholar | picture GFX_evt_communication_event; target duo_story_alien |
| 3210 | Scholar | picture GFX_evt_crisis_declared; variants cetana, contingency, prethoryn, unbidden (open once with each) |
| 3310 | Scholar | picture GFX_evt_crisis_defeated |
| 6101 | Scholar | picture GFX_evt_colony_settlement; target duo_story_handover_system |
| 8101 | Scholar | picture GFX_evt_financial_instruments |
| 11403 | Scholar | picture GFX_evt_scientific_experiments |
| 15101 | Scholar | picture GFX_evt_mining_station; target duo_story_hoi_leader |
| 15202 | Scholar | picture GFX_evt_mining_operations |
| 15303 | Scholar | picture GFX_evt_megastructure_construction |
| 16102 | Scholar | target duo_story_great_work |
| 18102 | Scholar | picture GFX_evt_city_planet; target duo_story_city |
| 22101 | Scholar | picture GFX_evt_fleet_neutral; target duo_story_enemy |
| 24101 | Scholar | picture GFX_evt_burning_settlement; target duo_story_lost_world; target duo_story_taker; variants destroyed, taken (open once with each) |
| 26101 | Scholar | picture GFX_evt_federation_fleet; target duo_story_union |
| 27102 | Scholar | picture GFX_evt_galactic_senate |
| 28101 | Scholar | picture GFX_evt_fallen_empire; target duo_story_ancients |

## All popups

| Popup | Seat | What it is | Picture | Saved targets | Variants | Sent by |
| --- | --- | --- | --- | --- | --- | --- |
| 112 | Scholar | 1 The Pact, Scholar | GFX_evt_wormhole | - | - | 110 |
| 113 | Industrialist | 1 The Pact, Industrialist | GFX_evt_wormhole | - | - | 111 |
| 114 | Scholar | 1 The Pact, Scholar, wormhole switched off | GFX_evt_wormhole | - | - | 110 |
| 115 | Industrialist | 1 The Pact, Industrialist, wormhole switched off | GFX_evt_wormhole | - | - | 111 |
| 1110 | Scholar | 11 Knowledge 75, Scholar | GFX_evt_physics_research | - | - | 1100 |
| 1111 | Industrialist | 11 Knowledge 75, Industrialist | GFX_evt_physics_research | - | - | 1100 |
| 1120 | Scholar | 11 Knowledge 150, Scholar | GFX_evt_society_research | - | - | 1100 |
| 1121 | Industrialist | 11 Knowledge 150, Industrialist | GFX_evt_society_research | - | - | 1100 |
| 1130 | Scholar | 11 Knowledge 300, Scholar | GFX_evt_engineering_research | - | - | 1100 |
| 1131 | Industrialist | 11 Knowledge 300, Industrialist | GFX_evt_engineering_research | - | - | 1100 |
| 1410 | Scholar | 14 Ascension, Purity, Scholar (the Scholar's) | GFX_evt_genetic_ascension_purity | - | - | 1400 |
| 1411 | Industrialist | 14 Ascension, Purity, Industrialist (the Scholar's) | GFX_evt_genetic_ascension_purity | - | - | 1400 |
| 1412 | Scholar | 14 Ascension, Purity, Scholar (the Industrialist's) | GFX_evt_genetic_ascension_purity | - | - | 1400 |
| 1413 | Industrialist | 14 Ascension, Purity, Industrialist (the Industrialist's) | GFX_evt_genetic_ascension_purity | - | - | 1400 |
| 1420 | Scholar | 14 Ascension, Cloning, Scholar (the Scholar's) | GFX_evt_genetic_ascention_cloning | - | - | 1400 |
| 1421 | Industrialist | 14 Ascension, Cloning, Industrialist (the Scholar's) | GFX_evt_genetic_ascention_cloning | - | - | 1400 |
| 1422 | Scholar | 14 Ascension, Cloning, Scholar (the Industrialist's) | GFX_evt_genetic_ascention_cloning | - | - | 1400 |
| 1423 | Industrialist | 14 Ascension, Cloning, Industrialist (the Industrialist's) | GFX_evt_genetic_ascention_cloning | - | - | 1400 |
| 1430 | Scholar | 14 Ascension, Mutation, Scholar (the Scholar's) | GFX_evt_genetic_ascension_mutation | - | - | 1400 |
| 1431 | Industrialist | 14 Ascension, Mutation, Industrialist (the Scholar's) | GFX_evt_genetic_ascension_mutation | - | - | 1400 |
| 1432 | Scholar | 14 Ascension, Mutation, Scholar (the Industrialist's) | GFX_evt_genetic_ascension_mutation | - | - | 1400 |
| 1433 | Industrialist | 14 Ascension, Mutation, Industrialist (the Industrialist's) | GFX_evt_genetic_ascension_mutation | - | - | 1400 |
| 1440 | Scholar | 14 Ascension, Cybernetic, Scholar (the Scholar's) | GFX_evt_cybernetics | - | - | 1400 |
| 1441 | Industrialist | 14 Ascension, Cybernetic, Industrialist (the Scholar's) | GFX_evt_cybernetics | - | - | 1400 |
| 1442 | Scholar | 14 Ascension, Cybernetic, Scholar (the Industrialist's) | GFX_evt_cybernetics | - | - | 1400 |
| 1443 | Industrialist | 14 Ascension, Cybernetic, Industrialist (the Industrialist's) | GFX_evt_cybernetics | - | - | 1400 |
| 1450 | Scholar | 14 Ascension, Synthetic, Scholar (the Scholar's) | GFX_evt_synth_life | - | - | 1400 |
| 1451 | Industrialist | 14 Ascension, Synthetic, Industrialist (the Scholar's) | GFX_evt_synth_life | - | - | 1400 |
| 1452 | Scholar | 14 Ascension, Synthetic, Scholar (the Industrialist's) | GFX_evt_synth_life | - | - | 1400 |
| 1453 | Industrialist | 14 Ascension, Synthetic, Industrialist (the Industrialist's) | GFX_evt_synth_life | - | - | 1400 |
| 1460 | Scholar | 14 Ascension, Psionic, Scholar (the Scholar's) | GFX_evt_psionics | - | - | 1400 |
| 1461 | Industrialist | 14 Ascension, Psionic, Industrialist (the Scholar's) | GFX_evt_psionics | - | - | 1400 |
| 1462 | Scholar | 14 Ascension, Psionic, Scholar (the Industrialist's) | GFX_evt_psionics | - | - | 1400 |
| 1463 | Industrialist | 14 Ascension, Psionic, Industrialist (the Industrialist's) | GFX_evt_psionics | - | - | 1400 |
| 1470 | Scholar | 14 Ascension, Modularity, Scholar (the Scholar's) | GFX_evt_robot_assembly_plant | - | - | 1400 |
| 1471 | Industrialist | 14 Ascension, Modularity, Industrialist (the Scholar's) | GFX_evt_robot_assembly_plant | - | - | 1400 |
| 1472 | Scholar | 14 Ascension, Modularity, Scholar (the Industrialist's) | GFX_evt_robot_assembly_plant | - | - | 1400 |
| 1473 | Industrialist | 14 Ascension, Modularity, Industrialist (the Industrialist's) | GFX_evt_robot_assembly_plant | - | - | 1400 |
| 1480 | Scholar | 14 Ascension, Nanotech, Scholar (the Scholar's) | GFX_evt_gray_goo | - | - | 1400 |
| 1481 | Industrialist | 14 Ascension, Nanotech, Industrialist (the Scholar's) | GFX_evt_gray_goo | - | - | 1400 |
| 1482 | Scholar | 14 Ascension, Nanotech, Scholar (the Industrialist's) | GFX_evt_gray_goo | - | - | 1400 |
| 1483 | Industrialist | 14 Ascension, Nanotech, Industrialist (the Industrialist's) | GFX_evt_gray_goo | - | - | 1400 |
| 1490 | Scholar | 14 Ascension, Virtuality, Scholar (the Scholar's) | GFX_evt_virtual_world | - | - | 1400 |
| 1491 | Industrialist | 14 Ascension, Virtuality, Industrialist (the Scholar's) | GFX_evt_virtual_world | - | - | 1400 |
| 1492 | Scholar | 14 Ascension, Virtuality, Scholar (the Industrialist's) | GFX_evt_virtual_world | - | - | 1400 |
| 1493 | Industrialist | 14 Ascension, Virtuality, Industrialist (the Industrialist's) | GFX_evt_virtual_world | - | - | 1400 |
| 2110 | Scholar | 21 First contact, Scholar | GFX_evt_communication_event | duo_story_alien | - | 2100 |
| 2111 | Industrialist | 21 First contact, Industrialist | GFX_evt_communication_event | duo_story_alien | - | 2100 |
| 3210 | Scholar | 32 The crisis arrives, Scholar | GFX_evt_crisis_declared | - | cetana, contingency, prethoryn, unbidden | 3200 |
| 3211 | Industrialist | 32 The crisis arrives, Industrialist | GFX_evt_crisis_declared | - | cetana, contingency, prethoryn, unbidden | 3200 |
| 3310 | Scholar | 33 The crisis defeated, Scholar | GFX_evt_crisis_defeated | - | cetana, contingency, prethoryn, unbidden | 3300 |
| 3311 | Industrialist | 33 The crisis defeated, Industrialist | GFX_evt_crisis_defeated | - | cetana, contingency, prethoryn, unbidden | 3300 |
| 6101 | Scholar | 6 A system given, Scholar gave, under 75 | GFX_evt_colony_settlement | duo_story_handover_system | - | 610 |
| 6102 | Scholar | 6 A system given, Scholar gave, 75 to 150 | GFX_evt_colony_settlement | duo_story_handover_system | - | 610 |
| 6103 | Scholar | 6 A system given, Scholar gave, 150 to 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 610 |
| 6104 | Scholar | 6 A system given, Scholar gave, over 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 610 |
| 6111 | Industrialist | 6 A system given, Industrialist received, under 75 | GFX_evt_colony_settlement | duo_story_handover_system | - | 611 |
| 6112 | Industrialist | 6 A system given, Industrialist received, 75 to 150 | GFX_evt_colony_settlement | duo_story_handover_system | - | 611 |
| 6113 | Industrialist | 6 A system given, Industrialist received, 150 to 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 611 |
| 6114 | Industrialist | 6 A system given, Industrialist received, over 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 611 |
| 6121 | Scholar | 6 A system given, Scholar received, under 75 | GFX_evt_colony_settlement | duo_story_handover_system | - | 612 |
| 6122 | Scholar | 6 A system given, Scholar received, 75 to 150 | GFX_evt_colony_settlement | duo_story_handover_system | - | 612 |
| 6123 | Scholar | 6 A system given, Scholar received, 150 to 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 612 |
| 6124 | Scholar | 6 A system given, Scholar received, over 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 612 |
| 6131 | Industrialist | 6 A system given, Industrialist gave, under 75 | GFX_evt_colony_settlement | duo_story_handover_system | - | 613 |
| 6132 | Industrialist | 6 A system given, Industrialist gave, 75 to 150 | GFX_evt_colony_settlement | duo_story_handover_system | - | 613 |
| 6133 | Industrialist | 6 A system given, Industrialist gave, 150 to 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 613 |
| 6134 | Industrialist | 6 A system given, Industrialist gave, over 300 | GFX_evt_colony_settlement | duo_story_handover_system | - | 613 |
| 8101 | Scholar | 8 Shared debt, Scholar, under 75 | GFX_evt_financial_instruments | - | - | 810 |
| 8102 | Scholar | 8 Shared debt, Scholar, 75 to 150 | GFX_evt_financial_instruments | - | - | 810 |
| 8103 | Scholar | 8 Shared debt, Scholar, 150 to 300 | GFX_evt_financial_instruments | - | - | 810 |
| 8104 | Scholar | 8 Shared debt, Scholar, over 300 | GFX_evt_financial_instruments | - | - | 810 |
| 8111 | Industrialist | 8 Shared debt, Industrialist, under 75 | GFX_evt_financial_instruments | - | - | 811 |
| 8112 | Industrialist | 8 Shared debt, Industrialist, 75 to 150 | GFX_evt_financial_instruments | - | - | 811 |
| 8113 | Industrialist | 8 Shared debt, Industrialist, 150 to 300 | GFX_evt_financial_instruments | - | - | 811 |
| 8114 | Industrialist | 8 Shared debt, Industrialist, over 300 | GFX_evt_financial_instruments | - | - | 811 |
| 11403 | Scholar | 11 First repeatable, Scholar, 150 to 300 | GFX_evt_scientific_experiments | - | - | 1140 |
| 11404 | Scholar | 11 First repeatable, Scholar, over 300 | GFX_evt_scientific_experiments | - | - | 1140 |
| 11413 | Industrialist | 11 First repeatable, Industrialist, 150 to 300 | GFX_evt_scientific_experiments | - | - | 1141 |
| 11414 | Industrialist | 11 First repeatable, Industrialist, over 300 | GFX_evt_scientific_experiments | - | - | 1141 |
| 15101 | Scholar | 15 Head of Industry level 4, Scholar, under 75 | GFX_evt_mining_station | duo_story_hoi_leader | - | 1510 |
| 15102 | Scholar | 15 Head of Industry level 4, Scholar, 75 to 150 | GFX_evt_mining_station | duo_story_hoi_leader | - | 1510 |
| 15111 | Industrialist | 15 Head of Industry level 4, Industrialist, under 75 | GFX_evt_mining_station | duo_story_hoi_leader | - | 1511 |
| 15112 | Industrialist | 15 Head of Industry level 4, Industrialist, 75 to 150 | GFX_evt_mining_station | duo_story_hoi_leader | - | 1511 |
| 15202 | Scholar | 15 Head of Industry level 8, Scholar, 75 to 150 | GFX_evt_mining_operations | duo_story_hoi_leader | - | 1520 |
| 15203 | Scholar | 15 Head of Industry level 8, Scholar, 150 to 300 | GFX_evt_mining_operations | duo_story_hoi_leader | - | 1520 |
| 15212 | Industrialist | 15 Head of Industry level 8, Industrialist, 75 to 150 | GFX_evt_mining_operations | duo_story_hoi_leader | - | 1521 |
| 15213 | Industrialist | 15 Head of Industry level 8, Industrialist, 150 to 300 | GFX_evt_mining_operations | duo_story_hoi_leader | - | 1521 |
| 15303 | Scholar | 15 Head of Industry level 10, Scholar, 150 to 300 | GFX_evt_megastructure_construction | duo_story_hoi_leader | - | 1530 |
| 15304 | Scholar | 15 Head of Industry level 10, Scholar, over 300 | GFX_evt_megastructure_construction | duo_story_hoi_leader | - | 1530 |
| 15313 | Industrialist | 15 Head of Industry level 10, Industrialist, 150 to 300 | GFX_evt_megastructure_construction | duo_story_hoi_leader | - | 1531 |
| 15314 | Industrialist | 15 Head of Industry level 10, Industrialist, over 300 | GFX_evt_megastructure_construction | duo_story_hoi_leader | - | 1531 |
| 16102 | Scholar | 16 Megastructure, Scholar (the Scholar's), 75 to 150 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1610 |
| 16103 | Scholar | 16 Megastructure, Scholar (the Scholar's), 150 to 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1610 |
| 16104 | Scholar | 16 Megastructure, Scholar (the Scholar's), over 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1610 |
| 16112 | Industrialist | 16 Megastructure, Industrialist (the Scholar's), 75 to 150 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1611 |
| 16113 | Industrialist | 16 Megastructure, Industrialist (the Scholar's), 150 to 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1611 |
| 16114 | Industrialist | 16 Megastructure, Industrialist (the Scholar's), over 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1611 |
| 16122 | Scholar | 16 Megastructure, Scholar (the Industrialist's), 75 to 150 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1612 |
| 16123 | Scholar | 16 Megastructure, Scholar (the Industrialist's), 150 to 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1612 |
| 16124 | Scholar | 16 Megastructure, Scholar (the Industrialist's), over 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1612 |
| 16132 | Industrialist | 16 Megastructure, Industrialist (the Industrialist's), 75 to 150 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1613 |
| 16133 | Industrialist | 16 Megastructure, Industrialist (the Industrialist's), 150 to 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1613 |
| 16134 | Industrialist | 16 Megastructure, Industrialist (the Industrialist's), over 300 | GFX_evt_megastructure_construction | duo_story_great_work | - | 1613 |
| 18102 | Scholar | 18 Ecumenopolis, Scholar (the Scholar's), 75 to 150 | GFX_evt_city_planet | duo_story_city | - | 1810 |
| 18103 | Scholar | 18 Ecumenopolis, Scholar (the Scholar's), 150 to 300 | GFX_evt_city_planet | duo_story_city | - | 1810 |
| 18104 | Scholar | 18 Ecumenopolis, Scholar (the Scholar's), over 300 | GFX_evt_city_planet | duo_story_city | - | 1810 |
| 18112 | Industrialist | 18 Ecumenopolis, Industrialist (the Scholar's), 75 to 150 | GFX_evt_city_planet | duo_story_city | - | 1811 |
| 18113 | Industrialist | 18 Ecumenopolis, Industrialist (the Scholar's), 150 to 300 | GFX_evt_city_planet | duo_story_city | - | 1811 |
| 18114 | Industrialist | 18 Ecumenopolis, Industrialist (the Scholar's), over 300 | GFX_evt_city_planet | duo_story_city | - | 1811 |
| 18122 | Scholar | 18 Ecumenopolis, Scholar (the Industrialist's), 75 to 150 | GFX_evt_city_planet | duo_story_city | - | 1812 |
| 18123 | Scholar | 18 Ecumenopolis, Scholar (the Industrialist's), 150 to 300 | GFX_evt_city_planet | duo_story_city | - | 1812 |
| 18124 | Scholar | 18 Ecumenopolis, Scholar (the Industrialist's), over 300 | GFX_evt_city_planet | duo_story_city | - | 1812 |
| 18132 | Industrialist | 18 Ecumenopolis, Industrialist (the Industrialist's), 75 to 150 | GFX_evt_city_planet | duo_story_city | - | 1813 |
| 18133 | Industrialist | 18 Ecumenopolis, Industrialist (the Industrialist's), 150 to 300 | GFX_evt_city_planet | duo_story_city | - | 1813 |
| 18134 | Industrialist | 18 Ecumenopolis, Industrialist (the Industrialist's), over 300 | GFX_evt_city_planet | duo_story_city | - | 1813 |
| 22101 | Scholar | 22 First war together, Scholar, under 75 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2210 |
| 22102 | Scholar | 22 First war together, Scholar, 75 to 150 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2210 |
| 22103 | Scholar | 22 First war together, Scholar, 150 to 300 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2210 |
| 22104 | Scholar | 22 First war together, Scholar, over 300 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2210 |
| 22111 | Industrialist | 22 First war together, Industrialist, under 75 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2211 |
| 22112 | Industrialist | 22 First war together, Industrialist, 75 to 150 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2211 |
| 22113 | Industrialist | 22 First war together, Industrialist, 150 to 300 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2211 |
| 22114 | Industrialist | 22 First war together, Industrialist, over 300 | GFX_evt_fleet_neutral | duo_story_enemy | - | 2211 |
| 24101 | Scholar | 24 A loss, Scholar (the Scholar's world), under 75 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2410 |
| 24102 | Scholar | 24 A loss, Scholar (the Scholar's world), 75 to 150 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2410 |
| 24103 | Scholar | 24 A loss, Scholar (the Scholar's world), 150 to 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2410 |
| 24104 | Scholar | 24 A loss, Scholar (the Scholar's world), over 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2410 |
| 24111 | Industrialist | 24 A loss, Industrialist (the Scholar's world), under 75 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2411 |
| 24112 | Industrialist | 24 A loss, Industrialist (the Scholar's world), 75 to 150 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2411 |
| 24113 | Industrialist | 24 A loss, Industrialist (the Scholar's world), 150 to 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2411 |
| 24114 | Industrialist | 24 A loss, Industrialist (the Scholar's world), over 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2411 |
| 24121 | Scholar | 24 A loss, Scholar (the Industrialist's world), under 75 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2412 |
| 24122 | Scholar | 24 A loss, Scholar (the Industrialist's world), 75 to 150 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2412 |
| 24123 | Scholar | 24 A loss, Scholar (the Industrialist's world), 150 to 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2412 |
| 24124 | Scholar | 24 A loss, Scholar (the Industrialist's world), over 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2412 |
| 24131 | Industrialist | 24 A loss, Industrialist (the Industrialist's world), under 75 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2413 |
| 24132 | Industrialist | 24 A loss, Industrialist (the Industrialist's world), 75 to 150 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2413 |
| 24133 | Industrialist | 24 A loss, Industrialist (the Industrialist's world), 150 to 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2413 |
| 24134 | Industrialist | 24 A loss, Industrialist (the Industrialist's world), over 300 | GFX_evt_burning_settlement | duo_story_lost_world, duo_story_taker | destroyed, taken | 2413 |
| 26101 | Scholar | 26 Federation, Scholar, under 75 | GFX_evt_federation_fleet | duo_story_union | - | 2610 |
| 26102 | Scholar | 26 Federation, Scholar, 75 to 150 | GFX_evt_federation_fleet | duo_story_union | - | 2610 |
| 26103 | Scholar | 26 Federation, Scholar, 150 to 300 | GFX_evt_federation_fleet | duo_story_union | - | 2610 |
| 26104 | Scholar | 26 Federation, Scholar, over 300 | GFX_evt_federation_fleet | duo_story_union | - | 2610 |
| 26111 | Industrialist | 26 Federation, Industrialist, under 75 | GFX_evt_federation_fleet | duo_story_union | - | 2611 |
| 26112 | Industrialist | 26 Federation, Industrialist, 75 to 150 | GFX_evt_federation_fleet | duo_story_union | - | 2611 |
| 26113 | Industrialist | 26 Federation, Industrialist, 150 to 300 | GFX_evt_federation_fleet | duo_story_union | - | 2611 |
| 26114 | Industrialist | 26 Federation, Industrialist, over 300 | GFX_evt_federation_fleet | duo_story_union | - | 2611 |
| 27102 | Scholar | 27 Custodian, Scholar (the Scholar is Custodian), 75 to 150 | GFX_evt_galactic_senate | - | - | 2710 |
| 27103 | Scholar | 27 Custodian, Scholar (the Scholar is Custodian), 150 to 300 | GFX_evt_galactic_senate | - | - | 2710 |
| 27104 | Scholar | 27 Custodian, Scholar (the Scholar is Custodian), over 300 | GFX_evt_galactic_senate | - | - | 2710 |
| 27112 | Industrialist | 27 Custodian, Industrialist (the Scholar is Custodian), 75 to 150 | GFX_evt_galactic_senate | - | - | 2711 |
| 27113 | Industrialist | 27 Custodian, Industrialist (the Scholar is Custodian), 150 to 300 | GFX_evt_galactic_senate | - | - | 2711 |
| 27114 | Industrialist | 27 Custodian, Industrialist (the Scholar is Custodian), over 300 | GFX_evt_galactic_senate | - | - | 2711 |
| 27122 | Scholar | 27 Custodian, Scholar (the Industrialist is Custodian), 75 to 150 | GFX_evt_galactic_senate | - | - | 2712 |
| 27123 | Scholar | 27 Custodian, Scholar (the Industrialist is Custodian), 150 to 300 | GFX_evt_galactic_senate | - | - | 2712 |
| 27124 | Scholar | 27 Custodian, Scholar (the Industrialist is Custodian), over 300 | GFX_evt_galactic_senate | - | - | 2712 |
| 27132 | Industrialist | 27 Custodian, Industrialist (the Industrialist is Custodian), 75 to 150 | GFX_evt_galactic_senate | - | - | 2713 |
| 27133 | Industrialist | 27 Custodian, Industrialist (the Industrialist is Custodian), 150 to 300 | GFX_evt_galactic_senate | - | - | 2713 |
| 27134 | Industrialist | 27 Custodian, Industrialist (the Industrialist is Custodian), over 300 | GFX_evt_galactic_senate | - | - | 2713 |
| 28101 | Scholar | 28 The ancients, Scholar, under 75 | GFX_evt_fallen_empire | duo_story_ancients | - | 2810 |
| 28102 | Scholar | 28 The ancients, Scholar, 75 to 150 | GFX_evt_fallen_empire | duo_story_ancients | - | 2810 |
| 28103 | Scholar | 28 The ancients, Scholar, 150 to 300 | GFX_evt_fallen_empire | duo_story_ancients | - | 2810 |
| 28104 | Scholar | 28 The ancients, Scholar, over 300 | GFX_evt_fallen_empire | duo_story_ancients | - | 2810 |
| 28111 | Industrialist | 28 The ancients, Industrialist, under 75 | GFX_evt_fallen_empire | duo_story_ancients | - | 2811 |
| 28112 | Industrialist | 28 The ancients, Industrialist, 75 to 150 | GFX_evt_fallen_empire | duo_story_ancients | - | 2811 |
| 28113 | Industrialist | 28 The ancients, Industrialist, 150 to 300 | GFX_evt_fallen_empire | duo_story_ancients | - | 2811 |
| 28114 | Industrialist | 28 The ancients, Industrialist, over 300 | GFX_evt_fallen_empire | duo_story_ancients | - | 2811 |
