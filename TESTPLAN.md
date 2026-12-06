# Stellaris Duo: test plan after the first two-client session

Written 2026-12-04, after the first two-client session (game years 2200 to 2252, 990,487 audit checks, 0 mismatches, no desync). `OVERNIGHT.md` has the session log and the parked items this plan refers to.

What that session showed about testing:

- The console does not open in multiplayer, so every scripted check there has to come from a debug edict or from the logs and saves.
- An unattended second computer leaves the Industrialist idle. Its council seats empty out (the Head of Industry seat was empty from pairing on), and nothing it would do happens.
- Some things cannot be reached from one side at all: shared debt (the vanilla shortage penalty turns the net positive before the pool goes below zero), anything the Industrialist sees, rehosting and rejoining.
- Vanilla gates hide features until the right tradition or tech is in place (the trade policy needs Adaptive Economic Policies). A test plan has to set those up on purpose.
- At Normal speed the game ran about 1 game month per real minute early and about 2 game years per 10 minutes late. The client stayed 3 to 4 days behind and never stalled.

## Part 1: what to learn on this computer alone

Single-player runs, console available, any speed. Most of it checks work that is built next.

### A. Features to build next, each checked in single player

| # | What | How to check | Parked item |
| --- | --- | --- | --- |
| A1 | Relic edict name: rename the localisation keys to `edict_duo_gift_relic` and `edict_duo_gift_relic_desc`. Also fix the stale "duo.60" comment in `tools/gen_relics.py`. | The edict list shows "Duo: Gift a Relic". Give a relic by console and gift it to the partner from the UI. | 23 |
| A2 | Head of Industry seat filled at pairing (an official, via `set_council_position = councilor_research`). | Self-test: after pairing, the Industrialist's seat has a leader of class official and the seat title reads Head of Industry. Also for a gestalt Industrialist (`councilor_gestalt_cognitive`) and a nomadic one. | 25 |
| A3 | Head of Industry tiers at levels 4, 8 and 10. | Self-test: raise the councilor's level (find the effect; a debug override otherwise) and check that exactly one tier modifier is present. At tier 10, check that a 6th Dyson Swarm site can be started. Remove the councilor and check the modifier goes. Switch off and check there is none. Also check in game that `value:duo_hoi_level` reads the seat's level from country scope. | 24 |
| A4 | Quarterly popups for mirrored techs. | Run one game year with two AI-free test pairings: four popups per player, each listing the right techs. The AI never gets one. | 20 |
| A5 | Nucleotide Isolation unlocks the biological leviathan traits. | Give the tradition by console. Check the three flags and that Drake-Scaled, Voidling and Polymelic appear in species modification. | 21 |
| A6 | Partner borders and intel (waiting on the user's decision). | Start with a xenophobe Scholar. After pairing, `has_closed_borders` is false both ways, it stays false after a border policy change, and intel is high enough to show opinion reasons. | 22 |
| A7 | Debug edicts for multiplayer (DESIGN.md, "Debug actions in multiplayer"). | With the debug switch on, the self-test and the ledger print run from an edict and give the same log lines as from the console. | DESIGN |
| A8 | Story popups (built in another session). | Integration only: they load and fire their log lines, and nothing else changes. | none |

### B. Questions the multiplayer session raised that single player can answer

| # | Question | Run |
| --- | --- | --- |
| B1 | Does the 2250 multiplayer save load in single player with the pair intact? Does the auditor stay clean after loading? Does the AI that takes over the Industrialist fill its empty council seats? | S3 |
| B2 | How fast do officials level, and how often does a councilor reach 8 or 10 before dying? This is the balance check for the tiers. In the session, a level 4 councilor died about 18 years later. | S3, S4 |
| B3 | Research pace: the pair had 48 techs in 2234 against 71 for the reference AI. Is the forwarding slow, or is it Admiral AI bonuses? Compare against a vanilla game at the same difficulty. | S5 |
| B4 | Which vanilla event says the Duo Wormhole "must be stabilized" on arrival? Can it be skipped for `duo_wormhole`? | S2 |
| B5 | Can the vanilla "Resource Storage Full ... will be wasted" alert be replaced or explained while the pool sits between one empire's cap and the combined cap? | S2 |
| B6 | Shared debt by overdraft: spend from both empires on the same day (console `add_resource` on each). Does the debt modifier show on both, get repaid and clear? Also cross-check the clamping and skip rules (influence and energy sitting at cap). | S2 |
| B7 | (Superseded 2026-12-04 by B10: trade is free in both roles.) The Industrialist's own trade policy: the policy screen still offers it options. After it picks one, does the mod put `trade = 1` back (`duo.41`), and does no trade get lost? | S2 |
| B10 | Trade free in both roles (2026-12-04, replaces B7): the Industrialist's traders produce full trade, each empire's own trade policy converts its own trade, the trade stockpiles stay equal with no audit mismatch. On a save paired before the change, the one-time clean-up removes the old trade line from both empires and puts the Industrialist on Wealth Creation with its conversion working. | S2 |
| B8 | Late game: repeatable techs mirrored, megastructure lock with the Industrialist building a Swarm, ascension paths, crisis, Galactic Market trades into the pool, performance near 2400. | S4 |
| B9 | Handing over a colonised system from the UI, with pops resettling on both sides. So far only an uncolonised one was handed over in multiplayer. | S2 |

### C. Single-player runs

| Run | Setup | Covers | Length |
| --- | --- | --- | --- |
| S1 Regression | A fresh game after A1 to A7 are built. Pair with an AI by debug and run `duo_debug.20`. | Every self-test old and new, an empty `error.log` from the mod, the audit for 10 years at speed 5. | 30 to 45 min |
| S2 Play the Industrialist | Pair as the Industrialist with an AI Scholar. | B4 to B7 and B9, and the Industrialist UI: seat title, tier modifiers, megastructure build, research block "Not Our Research", quarterly popups arriving. | 1 h |
| S3 The multiplayer save | Load `save games/mpcommonwealthofman_-2055729683/2250.02.13.sav` in single player. | B1, then fast forward to 2300 for B2 (watch the AI Industrialist's council). | 45 min |
| S4 Late-game soak | A fresh game with the crisis on, run at speed 5 to 2400. Grant megastructure techs by console to reach them sooner. | B2 and B8, the yearly audit and mirror lines, performance. | 2 to 3 h, mostly unattended |
| S5 Balance probe | The same seed twice: once paired, once vanilla, same difficulty. | B3: tech count and income curves every 10 years. | 1 h |

## Part 2: what to learn when two people can play

Each item needs a person at the second computer, or two humans acting at once.

| # | What | Why only multiplayer |
| --- | --- | --- |
| M-a | The Industrialist's experience on a real client: Head of Industry seat and tiers, quarterly tech popups, research block, story popups with each player's own text. | Popups and UI on the client cannot be seen from the host. |
| M-b | Overdraft: both players buy from the same pool on the same day (both on the market while paused). Debt shows on both screens, gets repaid and clears. | Needs two spenders at once. |
| M-c | Rehost and rejoin: save, everyone leaves, the host loads the save and the client rejoins. Pair, ledger and audit carry on. | Needs a person to rejoin. |
| M-d | Hot rejoin: the client drops mid-game and rejoins (sync and catch-up). | Same. |
| M-e | Ledger determinism: both computers' `game.log` show identical duo lines. | Needs the client's log. Collect it for the 2026-12-04 session too. |
| M-f | Handover from the Industrialist to the Scholar, colonised, with pops on both screens. | The direction not yet seen. |
| M-g | Relic gift between two humans, the cooldown carried. | Needs a relic on each side. |
| M-h | Defence together: the partner's fleet crosses the Scholar's space (after the borders fix) and uses the wormhole. The user's defensive pact. A war fought together. Joining a federation together (story milestone 26). | Needs both players giving orders. |
| M-i | Megastructure lock from both sides: the Industrialist builds a Swarm, the Scholar is refused. | Needs the Industrialist's hands. |
| M-j | (Dropped 2026-12-04: each empire now runs its own trade policy, so there is no shared policy to race.) |  |
| M-k | Debug edicts: the self-test runs in multiplayer from the edict and passes. | Console missing in multiplayer. |
| M-l | Speed: a short trial at Fast to find the client's limit (stop at the first "waiting for players"). | Client performance. |
| M-m | Council upkeep on both sides: leaders die and get replaced. Tiers follow the new Head of Industry. | Needs both players looking after their councils. |

### Multiplayer runs

Game settings for the next sessions (the user's item 5, to decide): fewer AI empires (4 or 5), lower difficulty (Ensign or Captain), the crisis late or off, Tiny or Small galaxy. These make the long runs safer for a pair that is meant to be tested, not to win.

| Run | Who | Covers | Length |
| --- | --- | --- | --- |
| M1 The Industrialist's side | The user at the second computer playing the Industrialist, this computer hosting the Scholar. Fresh game with A1 to A7 built. | M-a, M-i, M-k, M-m, and the first 20 years of pairing on a real client. | 1.5 h |
| M2 Stress and recovery | Both computers attended. Start from M1's save. | M-b, M-c, M-d, M-e, M-l. Save before each step, so a failed rejoin costs little. | 1 h |
| M3 Together | Both attended, from M2's save or a new game with the settings above. | M-f, M-g, M-h, plus the story popups that need events (first war, federation). | 1.5 to 2 h |

### Before any multiplayer run

- Copy the client's `game.log` from the 2026-12-04 session off the second computer (M-e).
- Build and pass S1 first. A broken self-test is cheaper to find in single player.
- Fire the self-test in single player, save, and host that save, until the debug edicts exist (A7).
- Write the run's checklist before unpausing, run at Normal speed, and close windows by their X (Escape opens the game menu).

## Results, 2026-12-04 (single player)

| Item | Result | Run |
| --- | --- | --- |
| A1 | Pass. The edict list shows "Duo: Gift a Relic". | S1 |
| A2 | Pass at pairing (self-test). On a save paired before the fix the seat stayed empty, and an AI Industrialist did not fill it: fixed, `duo.71` now fills it (see B1). | S1, S3 |
| A3 | Pass: limits +1, +3 and 999, switch off, follows the seat, none for the Scholar. Back to no tier when the level drops. | S1, S2 |
| A4 | Pass: the popup lists the techs (no "?" bullets, no blank lines), an AI's list is cleared, it fires every third month, and on an older save. | S1 to S3 |
| A5 | Pass: the flags are set and the three traits appear in the template window. | S1 |
| A6 | Pass. Borders reopened with `forced` hold. A script could close borders opened without it. | S1, S2 |
| A7 | Pass: both edicts show, and the print edict gives the console's lines. | S1 |
| A8 | Not applicable: the story branch has no popups yet. | none |
| B1 | Pass after two fixes. The pair loads intact, the audit is clean (990,487 checks, 0 mismatches), the Scholar's closed borders are reopened. The Head of Industry seat was empty and the report counters were missing: both fixed and checked on the same save. The original save was not opened: a copy was loaded from its own folder. | S3 |
| B2, B3 | Skipped (the user, 2026-12-04). | none |
| B4 | Fixed: the pairing sets `encountered_first_wormhole`, so `apoc.5` no longer fires. Cost: no flavour popup for a real natural wormhole. | S2 |
| B5 | The text can be changed, not the condition: the alert now explains the combined storage. | S2 |
| B6 | Pass: pool −200, both stockpiles 0, repaid at the next payday, modifier gone. Found and fixed a clamping bug on the way (DESIGN.md, step 2 notes): a lump that filled the store the day before the payday sync was dropped. Re-tested on the S3 save: kept. | S2, S3 |
| B7 | Pass: conversion set back to none, the Industrialist's own trade income about 0 from the next month, its trade reaches the Scholar. | S2 |
| B9 | Pass: handover from the planet's decision, resettled the next day. | S2 |

## Results, 2026-12-05 (24-hour run: two computers, then single player)

| Item | Result | Run |
| --- | --- | --- |
| M1 | Pass: two humans paired through the role popups, the second pick changed nothing, the day-1 setup ran on both screens. | M1 |
| M-a | Partly seen: the Head of Industry seat renamed and filled on the client, 0 research options for the Industrialist (expected for two regular empires), quarterly reports shown. Found and fixed: unanswered reports stacked (`duo_q_report_open`). Story popups not built yet. | M1 |
| B10 | Pass on a real client: full trade income, each empire its own policy, trade stock equal, pool trade line 0. | M1 |
| M-b | Pass: both players sold energy on the same paused day; debt shown on both, repaid, modifier gone. | M2 |
| M-c | Pass: saved, both left, the client updated from GitHub, the host loaded the save, the client rejoined; no out-of-sync. | M2 |
| M-d | Pass with one out-of-sync (economy) right after the hot join, cleared by Resync. Rejoining needs a different player name. | M2 |
| M-e | Pass: the dated `duo` lines of both `game.log` files hashed the same at every comparison, 2200 to 2207. | M1, M2 |
| M-k | Pass: the self-test edict run from the client gave 53 PASS, 0 FAIL, 3 SKIPPED. | M1 |
| M-l | Skipped: tests stay at Normal speed or slower. | none |
| M-f, M-g, M-i, M-m | Not yet: the client's laptop lost power at 2207.11.18. | none |
| A2 (again) | The 2285 seat error ("Can't assign to Council position that doesn't exist in government"): fixed by seating only the Industrialist's own leader. New check `head_of_industry_refill`: PASS for a regular and a machine Industrialist; the old 2250 save's empty seat filled through the new code. | single player |
| Pair end | Fixed: the research block stayed on a surviving Industrialist. New console test `duo_debug.90`: three checks PASS, popup shown to the human survivor, no Duo script after the end. Open for the user: the survivor keeps its role and its research-option lock. | single player |
| Trade clean-up | Pass on the pre-redesign 2250 save: cleared once on the first research pulse, audit clean through 2289. | single player |
| Long soak | Pass: 2251 to 2289 in observer mode, 1,728,750 audit checks with 0 mismatches, no mod line in `error.log`. | single player |
| M-f direction (single player) | Pass: the Industrialist handed a colonised system to the Scholar through the decision menu (`duo_debug.91`/`.92`); owner, pops (1,100 to 100 of the Scholar's species) and control all PASS. The two-human version stays open. | single player |
| M-i logic (single player) | Pass: with the Dyson Swarm tech, the Industrialist's construction ship lists the Swarm; the Scholar's megastructure button stays grey. Building one and the two-human version stay open. | single player |
| M-g path (single player) | Fixed and passing: the gift edict's popup wrote "Undefined event target: duo_gift_to" when it opened (the tooltip pass); the effect now names the partner through the pair's global target. Both directions then moved the relic with its cooldown, `error.log` clean. The two-human version stays open. | single player |
| M-m logic (single player) | Pass: a human Industrialist's dead Head of Industry leaves the seat empty for the player, the seat offers officials only, and the tier follows the new holder (level 8, tier 8 at the next monthly update); an AI Industrialist's seat is refilled at the next monthly update and the tier drops to none. The two-human version stays open. | single player |
| Soak after the research-line fix | Pass: nomadic Industrialist 2200 to 2255, 1,068,878 audit checks with 0 mismatches, no mod line in `error.log`; own research lost in 2 of 667 months (one-month lag when a penalty starts) against 286 of 675 before the fix. | single player |
| Machine Industrialist soak | Pass: self-test 55 PASS, 0 FAIL; 2200 to 2250 with 971,943 audit checks and 0 mismatches, no mod line in `error.log`; the research line held under a +10% bonus as well. | single player |
