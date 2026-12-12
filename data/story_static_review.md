# Story popups: static review (no game files, nothing run)

**Read this first (added 2026-12-12 when the review was filed).** The review was made from the repository alone. Its author could not look anything up in the base game, while the session that wrote the story code could. So:

- "Definite" below means definite from the repository, not confirmed in the game.
- **D1 is unproven.** `carrier_event` and `on_colony_transfer` could not be confirmed or ruled out from public sources either. Look them up in `_vanilla_ref` before changing the event type.
- **Do not apply the patch in D2.** The flags it removes are how the core tells the story that a level was reached.
- `PREGAME.md`, phase 1, says what to do with each item.

Files: `stellaris_duo/events/duo_story_events.txt` (E), `stellaris_duo/common/on_actions/duo_story_on_actions.txt` (O), `stellaris_duo/localisation/english/duo_story_l_english.yml` (L). Core = everything else under `stellaris_duo/`.

Mechanical facts: E holds 236 events (168 popups, 68 hidden), not 232. Every event has `is_triggered_only = yes` and exactly one id. No id is defined twice. Braces balance per event, with no orphan `else`/`else_if` and no bare tokens (checked with a tokenizer, tested against a planted fault). L has a BOM, no duplicate keys and no malformed lines. The only missing keys are 1410 to 1493, which were ignored as asked. Every `log` with brackets is in an event file, so no escape is needed. No variable is set in global scope: `duo_story.1` sets inside `random_playable_country`, and `duo_story.2` sets inside `event_target:duo_scholar`. No option has an effect, and no desc trigger reads anything but global flags.

---

## 1. Definite defects

**D1. `carrier_event` used for four planet-scope events: E:291 (602), E:983 (1800), E:1122 (2400), E:1157 (2401).**
- `carrier_event` appears nowhere in the core.
- The tested planet-scope event in the core is `planet_event` (events/duo_events.txt:350, fired as `planet_event = { id = duo.61 }` in common/decisions/duo_decisions.txt:34).
- The file's own comments give This = the planet for all four hooks.
- In game, if the type is unknown: the four events fail to load (load-time error.log lines), and the handover-by-colony, ecumenopolis and both loss detectors are dead. The three on_actions `on_colony_transfer`, `on_planet_class_changed` and `on_colony_destroyed` then reference missing events every time they fire, for every empire.
- Patch: on each of the four lines, replace `carrier_event = {` with `planet_event = {`. No other change is needed: the bodies only use planet-scope links (`owner`, `solar_system`, `has_planet_flag`, `is_planet_class`).

**D2. Self-test flags fire the Head of Industry popups: E:754, E:789, E:823.**
- `duo_story.1500` counts the country flags `duo_hoi_reached_4/8/10` as reached levels.
- These flags are set by `duo_hoi_tier_update` (common/scripted_effects/duo_extras_effects.txt:376, 382, 388). That effect is also run by the self-test, which raises the seat holder to 4, 8 and then 10 with `set_skill` (events/duo_debug_events.txt:1688, 1715, 1742).
- Nothing removes these flags anywhere in the mod (grep for `remove_country_flag = duo_hoi_reached` finds nothing).
- The debug pairings `duo_debug.4` and `.5` run the self-test automatically (duo_debug_events.txt:16, 33), and so does the self-test edict.
- In game: the first monthly pulse after any self-test shows the "Head of Industry level 10" popups (1530/1531) with the real level-1 leader, and milestone 15 is used up.
- The same self-test also uses up two other milestones: the handover (`duo_debug.49` calls `duo_handover_system`, duo_debug_events.txt:871, which fires 600/601/602 and then popups 61x) and shared debt (the debt test puts `duo_pool_debt` on both empires, which the daily `duo_story.801` picks up and turns into popups 81x).
- Patch: delete the three lines `has_country_flag = duo_hoi_reached_10`, `has_country_flag = duo_hoi_reached_8` and `has_country_flag = duo_hoi_reached_4` (E:754, 789, 823). The councilor-level variable and the `has_base_skill` reading stay, and they read the same seat.
- Residual risk: during the self-test's four-day window the seat holder really is at level 4 to 10. If a 1st of the month falls inside that window, 1500 still fires.
- For tonight: run phase 1.4 (one milestone at a time) in a game where the self-test has not run, or expect handover, debt and Head of Industry to be already used up.

**D3. Detectors address the partners with no existence guard (bounded error lines after a partner dies).**
- How pair end works: a partner's death ends the pair only at the next monthly pulse, through `duo.12` → `duo_pair_end` (events/duo_events.txt:506-515; duo_extras_effects.txt:474). Until then `duo_active` and `duo_story_on` stay set.
- The story detectors check only flags, then address `event_target:duo_scholar` and `event_target:duo_industrialist`:
  - in their effects: E:157, 168, 206-208, 327-333, 360-361, 439, 450-488, 531-708, 781-849, 965-971, 1016-1022, 1055-1056, 1107-1108, 1195-1201, 1232-1234, 1266-1272, 1306-1307, 1372-1373, 1407, 1440-1441, 1467;
  - in triggers: E:1080-1084 (2200), 1223-1226 (2600), 1256-1257 (2700).
- `duo_story.2` is the only one guarded (E:111-114). The core guards with `duo_pair_alive` (common/scripted_triggers/duo_scripted_triggers.txt:53), written after the 3.4 GB incident.
- In game: up to about 30 days of "event target" error lines, one per triggering event (a tech gained, a federation join or resolution anywhere in the galaxy, a war, the yearly pulse). This is bounded, with no daily loop (see section 3), but it breaks the "no error.log line" gate in PREGAME 1.6 when the pair ends by a death.
- Patch: in each detector trigger, directly after the `has_global_flag = duo_story_on` line, add the line `duo_pair_alive = yes`. The lines are E:152, 199, 248, 272, 298, 352, 401, 430, 513, 733, 871, 990, 1041, 1077, 1129, 1164, 1221, 1253, 1290, 1330, 1388, 1426, 1453 (23 lines). Two exists checks after the cheap flags cost nothing.

**D4. The switch at 0 still writes a story variable: E:90 and E:115 (fails PREGAME 1.5, "no story flag, variable, popup or log line").**
- `duo_story.1` (at game start) and `duo_story.2` (every month while paired) set `duo_sw_story` whatever the switch says.
- Patch, using the `local_` variable form the tested core uses (duo_extras_effects.txt:283), with each read kept in the same scope block:
  - In E:90-92, rename to `local_duo_sw_story` (both lines).
  - Replace E:115-121 with:
    ```
    event_target:duo_scholar = {
        set_variable = { which = local_duo_sw_story value = @duo_switch_story }
        if = { limit = { check_variable = { which = local_duo_sw_story value = 1 } } set_global_flag = duo_story_on }
        else = { remove_global_flag = duo_story_on }
    }
    ```
  - Also delete `duo_sw_story` from the header comment at E:46.
- Check in game: after 1.5, the save holds no `duo_sw_story`.

---

## 2. Probable defects (each needs the game to confirm)

Ranked by damage. The general fix for any hook whose scope the game does not confirm: drop it from O. The monthly `duo_story.2` already polls 1400 (ascension), 1500 (Head of Industry), 2200 (war), 2600 (federation), 2700 (Custodian), 3200 and 3300 (crisis), so those hooks only speed things up.

**P1. Wrong-scope hooks would write error lines for every empire in the galaxy.**
- `on_leader_level_up` (O:75): E:1500 assumes This = country. If This is the leader, a `country_event` runs on every leader level-up of every empire.
- Same risk for `on_join_federation` (O:124, 2600), `on_resolution_passed` (O:131, 2700), `on_megastructure_built` and `on_megastructure_upgraded` (O:82, 88, 1600), and `on_war_beginning` (O:110, 2200; the comment says Root = country, From = war).
- Check: the vanilla `common/on_actions/00_on_actions.txt` comment for each name. Otherwise force one occurrence (`set_skill` on a leader of an AI empire) and read error.log.
- Fix: delete the O block for any hook whose scope does not match. The monthly poll covers all of them except 1600.

**P2. `on_colony_transfer` direction (O:40, E:2400 and E:602).**
- The file assumes From = new owner and FromFrom = previous owner.
- If the game has them reversed, 2400 fires "we lost a world" when the pair conquers a planet from outsiders, and 602 fires the handover popups with the giver and receiver swapped.
- Check: invade one AI colony as a partner, then read `game.log` for "duo story loss". It must not appear.

**P3. `on_starbase_transfer` as `ship_event` (O:32, E:265).**
- The starbase may be its own scope type, not a ship, or This may be the system or country.
- Check: the vanilla comment, or one handover with error.log read.
- Fix if wrong: remove the hook. 600 (`on_system_lost`) and 602 cover a handover, provided their FromFrom/From exist.

**P4. First-contact popup naming the partner at the pairing (E:2100).**
- `duo_bind_pair` sets `duo_active` and `duo_paired` on the Industrialist, then calls `establish_communications_no_message = event_target:duo_scholar` (common/scripted_effects/duo_scripted_effects.txt:34-45) before the Scholar gets `duo_paired` (:65). `duo_story_on` is already set from game start.
- If that effect fires `on_post_communications_established_always_fire` synchronously, 2100 passes: This = the Industrialist, From = a default country without `duo_paired`. The "first contact" popup then names the partner, and milestone 21 is used up.
- Check: after a pairing, grep `game.log` for "duo story first_contact".
- Patch: inside `from = { ... }` at E:1045-1048, add `NOT = { is_same_value = event_target:duo_scholar } NOT = { is_same_value = event_target:duo_industrialist }`.

**P5. Crisis milestone used up early (E:3201).**
- Any country of type `swarm`, `extradimensional` or `ai_empire` created after the pairing sets the crisis flag and shows "the crisis arrives".
- If vanilla creates such a country before the real crisis (Prethoryn scouts, any precursor or test country), the real arrival is never shown.
- Check: in `_vanilla_ref`, grep `create_country` with `type = swarm`, `ai_empire` or `extradimensional`, and see when each is created. If any comes early, remove O:137-142 and rely on 3200's vanilla flags.

**P6. Head of Industry popup text with an unset or stale leader (E:770-780, 804-814, 837-847; L keys 15101 to 15314).**
- `duo_story_hoi_leader` is saved only if a councilor is in the seat. The level test can pass without one: by the flag (D2), or with the seat emptied after the flag.
- The text then shows "Undefined event target", or the name of a dead leader from an earlier level.
- Check: kill the Head of Industry, then fire `event duo_story.1510`.
- Patch: add `any_owned_leader = { is_councilor = yes OR = { is_councilor_type = councilor_research is_councilor_type = councilor_research_nomadic is_councilor_type = councilor_gestalt_cognitive } }` to each of the three level limits.

**P7. Origins that start on an ascension path.**
- The monthly 1400 (E:128, 136) fires the path popup in the first month for an origin that starts with the tree or the genetic flag (the comment at E:500-502 intends a popup at adoption).
- Check: start once with each player's origin and grep "duo story ascension" in the first months.

**P8. Graphics and vanilla names.** Every picture in List B is unused by the core. A missing one probably shows as a blank image or an error line when the popup opens. One spelling is suspicious: `GFX_evt_genetic_ascention_cloning` (E:2159) against `GFX_evt_genetic_ascension_purity` (E:2115). Check: grep `interface/*.gfx` in `_vanilla_ref`.

**P9. Loading an old save gives a burst of popups.** On a save paired long ago (the 2250 save), the first monthly pulse sends the Pact, Head of Industry, Custodian, federation and war popups at once, and the first tech gained sends the step 3 and repeatable popups. This is expected behaviour, but it must not be read as a fault in tonight's tests.

**P10. Observer-mode soak (PREGAME 1.8).** Both empires are AI, so no popup is sent; only the "duo story ..." log lines show which milestones fired. 1400 logs once per path per nation, so up to two lines per path is correct.

**P11. A milestone hit while a player is dropped.** The milestone flag is set even if neither partner is human at that moment, so the popup is lost for good. This is not a sync risk: `is_ai` is synced.

---

## 3. Pair end and switch-off analysis

**Pair end. Verdict: the story code goes inert. One gap: the window of up to a month before the pair formally ends (D3).**
- `duo_pair_end` removes `duo_active` (duo_extras_effects.txt:475). It does not remove `duo_story_on`, roles or `duo_paired`.
- Every detector and every poll requires `duo_active` in its trigger: E:107, 151, 198, 247, 271, 297, 351, 374, 400, 429, 512, 732, 870, 989, 1040, 1076, 1128, 1163, 1220, 1252, 1289, 1329, 1387, 1425, 1452.
- The senders (605, 1801, 2402) and the routers are reached only from those detectors.
- The two self-rescheduling chains stop:
  - `duo_story.801` (daily, on the Scholar) has `duo_active` in its trigger (E:374), so the first run after pair end fails and does not reschedule.
  - `duo_story.101` needs no flag: it ends at the pairing or after 360 days (E:225).
- No daily or monthly story step addresses a missing partner. `duo_story.2` checks `exists` first (E:111-122). 801 addresses only its own scope. 800 runs once.
- The gap: between a partner's death and the next monthly `duo.12`, event-driven detectors can address the dead partner (D3). The error lines are bounded, one per event.
- The debug pair-end test `duo_debug.90` calls `duo_pair_end` with both partners alive (duo_debug_events.txt:1880), so it cannot show the D3 window. PREGAME 1.6 needs a real destruction of a partner to test it.

**Switch at 0. Verdict: inert for game logic. No popup, no story flag, no log, and no scheduled chain. Two variable writes remain (D4).**
- `duo_story.1` sets `duo_sw_story = 0` on one human (E:90). It sets no `duo_story_on` and does not start 101.
- `duo_story.2` (only while `duo_active`) sets `duo_sw_story = 0` on the Scholar every month and removes the flag, which is a no-op (E:115, 120). Everything inside E:123-139 is skipped.
- `duo_story.3` and every detector require `duo_story_on` (the 23 lines listed in D3, plus E:152).
- 802 requires `duo_story_on` (E:401), so the daily 801 is never started.
- The hooks still fire and evaluate triggers that fail at the first or second global flag. This costs nothing and writes nothing.
- Switching off mid-campaign: a save that already has `duo_story_on` keeps it until the next monthly `duo_story.2`, so detectors can fire for up to a month. Only `duo_story.2` clears it, and only while the pair is alive; after a pair end everything is inert anyway.
- A 801 chain that is already running keeps rescheduling daily but sends nothing while the flag is off. It stops at the first debt or at pair end. This is cheap.

**Cost (item 7).** Every frequent hook checks a global flag first: 1100 (E:429), 3201 (E:1387), 602 and 2400 (E:297, 1128), 1500 (E:732), 1800 (E:989), 1400 (E:512), 2 (E:107), 3 (E:151). None does real work before the cheap check. 1500 sets a variable only after the trigger passes, on the Industrialist. Nothing to fix.

**Multiplayer (item 4).** Nothing found that one client knows and the other does not: no `has_dlc`, no local or UI conditions. Random picks (`random_country`, `random_owned_*`) use the game's synced random. All popup options are empty. Nothing to fix.

**Tooltip pass (item 5).** No option, decision or desc creates a target or variable. Each `[duo_story_*]` in L belongs to one popup family, and its target is saved before that family is sent in the same immediate:

| Target | Popups | Saved at |
| --- | --- | --- |
| `duo_story_alien` | 2110/2111 | E:1054 |
| `duo_story_ancients` | 281xx | E:1305 |
| `duo_story_enemy` | 221xx | E:1092-1106; existence guaranteed by the trigger at E:1082 |
| `duo_story_union` | 261xx | E:1232; trigger needs `has_federation` |
| `duo_story_great_work` | 161xx | E:961 |
| `duo_story_city` | 181xx | E:163, 177, 999 |
| `duo_story_handover_system` | 61xx | E:259, 284, 310 |
| `duo_story_lost_world` | 241xx | E:1148, 1178 |
| `duo_story_taker` | `.desc.taken` keys only, shown only when `duo_story_loss_destroyed` is unset | E:1149, which is only on the taken path |
| `duo_story_hoi_leader` | 15xxx | see P6 |

- `[Root.Capital.GetName]` is used in 13 keys of L (for example lines 5, 49, 492). It is unused by the core; see List B.
- The Pact router's PROBE (E:1485) is settled by the core: `duo_read_switches` sets `duo_sw_wormhole` on the Scholar (duo_scripted_effects.txt:64, 225).

---

## 4. Send graph anomalies

- **Sent but not defined:** none. **Defined but never sent:** none. Checked by script across E, O and the rest of the mod.
- **Multiple senders, all guarded by a "fired" flag set before the send (one popup per milestone):**
  - 605 from 600/601/602 (flag `duo_story_handover`)
  - 2402 from 2400/2401 (`duo_story_loss`)
  - 1801 from 3 (E:165, 179; the second is gated by E:171) and from 1800 (`duo_story_ecumenopolis`)
  - 100 from 2 and 101 (`duo_story_pact`)
  - 802 from 2 and 100 (`duo_story_debt_poll`)
  - 3200 from 2 and 3201, and 3300 from 2 and 3301 (`duo_story_crisis`, `duo_story_crisis_defeated`)
- **Intended duplicate targets inside routers (nearest text):** 1510/1511 send stretches 2 to 4 to 15102/15112; 1520/1521 send stretches 3 and 4 to 15203/15213.
- **Routers:** each of the 38 has a final `else`, and every stretch it can reach is defined.
- **Role check:** every send from a detector is `is_ai = no`-guarded, and even ids go to `duo_scholar` and odd ids to `duo_industrialist` (checked by script, no mismatch).
- **Send graph, popup family ← router ← detector ← hook:**

| Popups | Router | Detector and sender | Fired by |
| --- | --- | --- | --- |
| 112/114, 113/115 | 110, 111 | 100 | 101 (daily from `on_game_start` via 1) and 2 (monthly) |
| 6101-6134 | 610-613 | 605 | 600 (`on_system_lost`), 601 (`on_starbase_transfer`), 602 (`on_colony_transfer`) |
| 8101-8114 | 810, 811 | 800 | 801 (daily) ← 802 ← 100 and 2 |
| 1110-1131 (no router), 11403-11414 | 1140, 1141 | 1100 | `on_tech_increased` |
| 1410-1493 (no router) | none | 1400 | `on_ascension_perk_picked`, `on_tradition_picked`, 2 |
| 15101-15314 | 1510-1531 | 1500 | `on_leader_level_up`, 2 |
| 16102-16134 | 1610-1613 | 1600 | `on_megastructure_built`, `on_megastructure_upgraded` |
| 18102-18134 | 1810-1813 | 1801 | 1800 (`on_planet_class_changed`), 3 (yearly) |
| 2110/2111 | none | 2100 | `on_post_communications_established_always_fire` |
| 22101-22114 | 2210, 2211 | 2200 | `on_war_beginning`, `on_war_entered`, 2 |
| 24101-24134 | 2410-2413 | 2402 | 2400 (`on_colony_transfer`), 2401 (`on_colony_destroyed`) |
| 26101-26114 | 2610, 2611 | 2600 | `on_join_federation`, 2 |
| 27102-27134 | 2710-2713 | 2700 | `on_resolution_passed`, 2 |
| 28101-28114 | 2810, 2811 | 2800 | `on_post_communications_established_always_fire` |
| 3210/3211 | none | 3200 | 3201 (`on_country_created`), 2 |
| 3310/3311 | none | 3300 | 3301 (`on_country_destroyed`, 1 day later), 2 |

---

## 5A. On_actions used by the story hooks, with the scopes E assumes

Hooks already used by the tested core: `on_game_start`, `on_monthly_pulse`, `on_yearly_pulse` (global `event`), and `on_tech_increased`, `on_tradition_picked`, `on_country_created` (`country_event`, This = country).

| On_action (O line) | Event and type | This | From | FromFrom |
| --- | --- | --- | --- | --- |
| on_game_start (5) | 1, event | none | | |
| on_monthly_pulse (11) | 2, event | none | | |
| on_yearly_pulse (17) | 3, event | none | | |
| on_system_lost (25) | 600, country_event | previous owner | system | new owner |
| on_starbase_transfer (32) | 601, ship_event | starbase's ship (also uses `owner`, `solar_system`) | former owner | |
| on_colony_transfer (40) | 602 and 2400, carrier_event (D1) | planet | new owner | previous owner |
| on_colony_destroyed (48) | 2401, carrier_event (D1) | planet, owner still set | | |
| on_tech_increased (55) | 1100, country_event | the country (also reads `is_last_increased_tech_repeatable`) | | |
| on_ascension_perk_picked (62) | 1400, country_event | country; perk already held | | |
| on_tradition_picked (68) | 1400, country_event | country; tradition already held | | |
| on_leader_level_up (75) | 1500, country_event | country | leader | |
| on_megastructure_built (82) | 1600, country_event | builder | megastructure | system |
| on_megastructure_upgraded (88) | 1600, country_event | builder | megastructure, already of its new type | system |
| on_planet_class_changed (95) | 1800, carrier_event (D1) | planet, new class already set | | |
| on_post_communications_established_always_fire (102) | 2100 and 2800, country_event | country that made contact | other country | |
| on_war_beginning (110) | 2200, country_event | country in the war | war | |
| on_war_entered (117) | 2200, country_event | country that joined | opposing war leader | |
| on_join_federation (124) | 2600, country_event | federation leader | new member; also assumed for founders | |
| on_resolution_passed (131) | 2700, country_event | proposer; Custodian already named | | |
| on_country_created (138) | 3201, country_event | new country; crisis countries included | | |
| on_country_destroyed (145) | 3301, country_event | destroyed country; type still readable | | |

## 5B. Tokens used by the story files and absent from the tested core

Method: tokenizer over E and O. Core comments and quoted strings are removed, so a word that appears only in a core `log` text or a comment counts as absent. Example: `swarm` appears only in a core log line. Tokens are listed by first use in E unless an O line is given.

- **On_actions (absent from the core):** `on_system_lost` O:25, `on_starbase_transfer` O:32, `on_colony_transfer` O:40, `on_colony_destroyed` O:48, `on_ascension_perk_picked` O:62, `on_leader_level_up` O:75, `on_megastructure_built` O:82, `on_megastructure_upgraded` O:88, `on_planet_class_changed` O:95, `on_post_communications_established_always_fire` O:102, `on_war_beginning` O:110, `on_war_entered` O:117, `on_join_federation` O:124, `on_resolution_passed` O:131, `on_country_destroyed` O:145.
- **Event types:** `ship_event` 265, `carrier_event` 291 (D1).
- **Scopes and links:** `fromfrom` 250, `any_owned_colony` 159, `random_owned_colony` 161, `overlord` 1139, `federation` 1232.
- **Triggers:** `is_planet_class` 159, `has_tradition` 524, `has_base_skill` 762, `is_megastructure_type` 877, `is_at_war` 1080, `is_at_war_with` 1083, `is_war_leader` 1103, `is_subject` 1138, `has_orbital_bombardment` 1171, `has_federation` 1224, `is_in_federation_with` 1225, `is_galactic_custodian` 1256.
  - Lower-risk alternative for E:159-163 and E:172-177 using only tokens the core already uses: `any_owned_planet = { is_colony = yes is_planet_class = pc_city }`. `is_planet_class` is still new.
- **Planet class:** `pc_city` 159.
- **Country types:** `fallen_empire` 1296, `awakened_fallen_empire` 1297, `swarm` 1391, `extradimensional` 1392, `ai_empire` 1393, `extradimensional_2` 1459, `extradimensional_3` 1460, `synth_queen` 1462. `default` is in the core.
- **Vanilla global flags:** `prethoryn_arrival` 1345, `prethoryn_invasion_defeated` 1345, `extradimensional_invasion_happened` 1349, `extradimensional_invasion_defeated` 1349, `ai_invasion_ongoing` 1353, `ai_invasion_defeated` 1353, `synth_queen_ongoing` 1357, `synth_queen_defeated` 1357.
- **Vanilla country flags:** `purity_tradition_unlocked` 523, `cloning_tradition_unlocked` 545, `mutation_tradition_unlocked` 567.
- **Traditions:** `tr_purity_adopt` 524, `tr_cloning_adopt` 546, `tr_mutation_adopt` 568, `tr_cybernetics_adopt` 592, `tr_cybernetics_assimilator_adopt` 593, `tr_synthetics_adopt` 615, `tr_psionics_adopt` 637, `tr_psionics_shroud_adopt` 638, `tr_modularity_adopt` 658, `tr_nanotech_adopt` 677, `tr_virtuality_adopt` 696.
- **Ascension perks:** `ap_synthetic_evolution` 614. The core already uses `ap_the_flesh_is_weak`, `ap_organo_machine_interfacing`, `ap_organo_machine_interfacing_assimilator` and `ap_mind_over_matter`.
- **Megastructure types (E:877-954, one per line, all absent from the core):**
  - `ring_world_2_intermediate`, `ring_world_3_intermediate`, `ring_world_restored`
  - `dyson_sphere_1` to `_5`, `dyson_sphere_restored`
  - `spy_orb_1` to `_4`, `spy_orb_restored`
  - `think_tank_1` to `_4`, `think_tank_restored`
  - `matter_decompressor_1` to `_4`, `matter_decompressor_restored`
  - `strategic_coordination_center_1` to `_3`, `strategic_coordination_center_restored`
  - `mega_art_installation_1` to `_4`, `mega_art_installation_restored`, `mega_art_installation_restored_2`
  - `interstellar_assembly_1` to `_4`, `interstellar_assembly_restored`
  - `mega_shipyard_1` to `_3`, `mega_shipyard_restored`
  - `quantum_catapult_1` to `_3`, `quantum_catapult_restored`, `quantum_catapult_restored_slingshot`, `quantum_catapult_improved_slingshot`
  - `crisis_sphere_1` to `_4`
  - `orbital_arc_furnace_1` to `_4`, `orbital_arc_furnace_restored`
  - `dyson_swarm_1` to `_3`
  - `galactic_crucible_1` to `_5`
  - `deep_space_citadel_0`, `grand_archive_0`, `cosmogenesis_world_0`
  - `galactic_halls_0_empty`, `_militarist`, `_pacifist`, `_xenophile`, `_xenophobe`, `_materialist`, `_spiritualist`, `_authoritarian`, `_egalitarian`
  - The core's megastructure overrides are generated and git-ignored, so these keys cannot be compared here. Check them against `_vanilla_ref/common/megastructures`.
- **Pictures:** `GFX_evt_wormhole` 1505, `GFX_evt_colony_settlement` 1590, `GFX_evt_financial_instruments` 1860, `GFX_evt_society_research` 1995, `GFX_evt_engineering_research` 2017, `GFX_evt_scientific_experiments` 2054, `GFX_evt_genetic_ascension_purity` 2115, `GFX_evt_genetic_ascention_cloning` 2159 (spelling, P8), `GFX_evt_genetic_ascension_mutation` 2203, `GFX_evt_cybernetics` 2247, `GFX_evt_synth_life` 2291, `GFX_evt_psionics` 2335, `GFX_evt_robot_assembly_plant` 2379, `GFX_evt_gray_goo` 2423, `GFX_evt_virtual_world` 2467, `GFX_evt_mining_station` 2536, `GFX_evt_mining_operations` 2622, `GFX_evt_megastructure_construction` 2700, `GFX_evt_city_planet` 2990, `GFX_evt_communication_event` 3181, `GFX_evt_fleet_neutral` 3228, `GFX_evt_federation_fleet` 3746, `GFX_evt_galactic_senate` 3878, `GFX_evt_fallen_empire` 4092, `GFX_evt_crisis_declared` 4220, `GFX_evt_crisis_defeated` 4274. The core uses `GFX_evt_physics_research` and `GFX_evt_burning_settlement`.
- **Localisation scope links:**
  - `[Root.Capital.GetName]` (L:5 and 12 more lines) is absent from the core.
  - `.GetName` is used on a federation (`duo_story_union`), a megastructure (`duo_story_great_work`) and a leader (`duo_story_hoi_leader`), none of which the core does.
  - The core already uses `.GetName` on a country, a system and a planet (in logs).
