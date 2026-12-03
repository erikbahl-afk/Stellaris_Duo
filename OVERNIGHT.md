# Overnight run: runbook and log

This file lets an unattended session carry on after a context reset, a model switch or a usage-window rollover. Read it top to bottom before doing anything, then read `DESIGN.md`. The rules are fixed for the run. The work queue and the log are updated after every work unit.

**State:** steps 1, 2 and 3 done 2026-12-03 (second run, daytime, user away with remote access). The user gave the go for step 2 at about 18:30 UTC and for step 3 at about 19:40 UTC. Step 4 (extras) needs the user's go. Local mode on the game computer; git installed by the user, the local folder is a clone of this branch; the computer has no GitHub credentials, so commits stay local until the user pushes.

## Parameters

Set by the user on 2026-12-03.

| Parameter | Value |
| --- | --- |
| Scope | The build order in `DESIGN.md`: step 0 in full, then step 1, as far as usage allows. A step starts only when every unit of the step before it is logged as done or parked. |
| Five-hour usage window | Never above 95%. No new work unit starts at 90% or above. |
| Weekly usage | No weekly ceiling (the user's choice). Only the five-hour rule applies. |
| Decisions | Where the table "What the hook check can still change" in `DESIGN.md` lists a fallback, take it. Where it says "comes back to the user", park the feature and build around it. Generated veto lists are used as they are and stay editable. |
| Open design items | None. On 2026-12-03 the user chose option (a) for the even split and confirmed the four assumptions that followed round 8. `DESIGN.md` records both. |
| Models | The main loop runs on the model the user selected for the session. File sweeps, table extraction and log triage go to subagents on the smallest model that can do the job, at medium or low effort (approved by the user). The most capable model is used only as a one-shot subagent, and only when a finding would overturn a decision in `DESIGN.md`, two cheaper reads disagree, or a bug has survived two fixes. At most three subagents run at once. |
| Tests tonight | One client only. The partner empire is an AI stand-in reached through the debug pairing. Nothing about multiplayer sync is claimed from these runs. |

## Rules

1. **Usage check.** Before each work unit and after each subagent returns, read the meters. Call the session event list for this session with `kinds: ["rate_limit_event"]` and `limit: 100`, and take `rate_limit_info.unifiedWindows` from the newest entry. `five_hour.utilization` is the five-hour window. `seven_day` and `seven_day_overage_included` are the two weekly meters; the second is read as the pool for the most capable model, at medium confidence. `resetsAt` is in epoch seconds. If the page holds no such event, page back with `before_id`. Keep the readings in the session. Do not write them into this file.
2. **At 90% of the five-hour window:** finish the unit in hand, checkpoint, schedule a message to this session for three minutes after `resetsAt` ("Overnight run: the window rolled over. Read OVERNIGHT.md and continue."), and end the turn. At the start of every window, schedule the same message for that window's reset as a dead-man's switch. An hourly check-in is scheduled as well. When a scheduled message arrives and the run is stopped or finished, do nothing.
3. **Checkpoint after every unit.** Update the work queue and the log in this file, commit, and push to the working branch. Unpushed work is lost if the container is replaced.
4. **Evidence.** A hook verdict needs a file path and line in the game files, a line from the script documentation, or a log line from a probe run. Nothing is confirmed from memory. "Not found" and "needs an in-game probe" are valid verdicts. Every verdict carries a confidence mark (high, medium or low).
5. **The game computer.** The user approved this list in full. These limits hold whatever else seems convenient:
   - Read anywhere under the game's install folder and its user-data folder. The install folder is never written.
   - Write only under the user-data folder, and only here: `mod/stellaris_duo*`, `mod/even_spacing*`, `mod/_duo_repo/`, `_vanilla_ref/`, `_duo_backup/`, and new saves in their own new folder under `save games/`.
   - `dlc_load.json` and `settings.txt` may be edited after a timestamped copy has gone into `_duo_backup/`.
   - The game may be started, closed and force-closed as often as needed.
   - Never open, change or delete an existing save or another mod. Never install software, change system or Steam settings, open links or spend money.
6. **Public repository.** This repository is public. Never commit game files or long verbatim excerpts from them (a quoted line as evidence is fine). Never commit the user's name, account names, e-mail address or a local path that contains a user name: write `<userdata>` and `<install>`. Never commit model names.
7. **Game runs.** Logs and save files first. Screenshots only for what the interface alone can show. Close the game after each run.
8. **If the link to the game computer drops,** it cannot be re-attached without the user. Log the time, carry on with what the container holds (extracted tables, mod code, static checks), and never stand in for a game result with a made-up one.
9. **Stop** when the user says so, when a ceiling is reached, or when nothing is left that can be done without the user. On stop: restore the backed-up `dlc_load.json` and `settings.txt` if the link is up, close the game, write the summary at the top of the log, and checkpoint.

## Local mode

This section applies when the run is executed by a session on the game computer itself instead of a cloud session attached to it. Everything else in this file still holds.

- **Refresh first.** Before each work unit, bring the project copy up to date (`git pull --rebase`, or download it again if git is missing). The runbook, the spec and the flag can all change during the run. Never edit `run_state.json`.
- **Usage check.** A local session cannot read the meters. A cloud session publishes a flag in `run_state.json` on the working branch every few minutes. Before each work unit, after each subagent returns, and at least every ten minutes inside a long unit, read the current flag with `git fetch` and `git show origin/<branch>:run_state.json`, or through the GitHub contents API if git is missing.
  - `go`: carry on.
  - `hold`: checkpoint, wait until the time in `hold_until_utc` (chain background sleeps of 30 minutes or less), read the flag again, and carry on when it says `go`.
  - If `checked_utc` is more than 30 minutes old, note it in the log and carry on.
- **Checkpoint.** Commit in the local clone after every unit. Push if the computer has credentials for the repository, after a `git pull --rebase`. If it has none, say so once in the log and keep committing locally.
- **Rule 2** is replaced by the flag. Rule 8 does not apply.
- **Game control.** If desktop access asks for approval and nobody answers, mark the unit blocked and move to the next one that does not need the game.

## Deliverables

| Path | Contents |
| --- | --- |
| `HOOKS.md` | The hook check report. One row per hook from "Script hooks to confirm in the game files" in `DESIGN.md`: verdict, evidence, confidence, and what it changes in the spec. |
| `data/` | Generated tables: bound technologies, megastructures, jobs and outputs, the role balance sheet. Derived facts only, no copied game files. |
| `tools/` | The scripts that generate the tables, so they can be re-run after a patch. |
| `stellaris_duo/` | The mod. `even_spacing/` holds the companion mod when its turn comes. |
| `DESIGN.md` | Revised from the findings. Every row of "What the hook check can still change" ends up resolved or parked. |

## Work queue

Status is one of: open, running, done, parked (with the reason), blocked (with what is missing). Units that need the game computer come first, so their results are in the repository if the link drops.

### Step 0: hook check

| Unit | Contents | Status |
| --- | --- | --- |
| 0.1 | Environment facts: operating system, game version and checksum, installed DLC, active playset, screen resolution, whether git and Python are present. Verify that `_vanilla_ref/` is complete. | done |
| 0.2 | Script documentation: run `script_documentation` in the game console and locate the output under `logs/`. Without game control, mark the unit blocked and judge hooks from usage in the vanilla files alone. | done (the game wrote it at start-up) |
| 0.3 | Treasury hooks: reading income and stockpiles, flat income modifiers and a named tooltip line, `add_resource` and `add_modifier` with a variable multiplier, storage caps, a daily tick and its order against the monthly payment, a flat influence modifier. | done (open points go to 0.12) |
| 0.4 | Research hooks: stopping technology draws, the number of research alternatives, permanent research options, `give_technology`, `copy_techs_from`, repeatables, special projects and research cost, the candidate trigger `can_research_technology`. | done (open points go to 0.12) |
| 0.5 | Bound technology table: a generator reads every technology's `potential`, prerequisites and draw weights and classifies it under the binding rule. Includes the ship-type trigger and the Galactic Wonders perk. Output goes to `data/` with a short summary for veto. | done (open points go to 0.12) |
| 0.6 | Roles and jobs: per-resource job output modifiers and how they stack, which jobs produce which resource, extraction against refining of rare resources, trade jobs, naval capacity sources, empire size scaling, council seats. Confirms or corrects the role audit. | done (open points go to 0.12) |
| 0.7 | Trade: `common/trade_conversions`, whether branch office trade bypasses policy conversion and how script can tell it apart, what happens to trade above the storage cap. | done (open points go to 0.12) |
| 0.8 | Role balance sheet: job outputs and upkeeps, the starting homeworld's jobs and Civilians, district caps, and the outputs, costs and build limits of Arc Furnaces, Dyson Swarms, Dyson Spheres and Matter Decompressors. States the size of the day-1 gap. | done (modelled; the probe replaces the day-1 figures) |
| 0.9 | World hooks: wormholes and bypasses, planet and system transfer, an effect that forms a defensive pact and the pact's upkeep, relics, megastructure definitions and overrides, diplomatic weight and relative power. | done (open points go to 0.12) |
| 0.10 | Spacing hooks: cluster settings in `map/setup_scenarios`, and any setting for fallen empire and marauder placement. | done (open points go to 0.12) |
| 0.11 | Interface hooks: the top bar files, and whether a custom economic category gives a named tooltip line. | done (open points go to 0.12) |
| 0.12 | In-game probes, for whatever the files cannot settle: a throwaway probe mod runs each uncertain effect at game start and logs the outcome. Candidates: granting a technology to an empire that fails its `potential`, the clamp in `add_resource`, a permanent option with zero research alternatives, the order of the daily tick, the pact effect, a script-spawned wormhole. Needs game control. | done 2026-12-03 (second attempt, user at the screen; results in `HOOKS.md`) |
| 0.13 | Report: `HOOKS.md` complete, `DESIGN.md` revised, parked items and veto lists collected in the section below. | done |

### Step 1: core link

| Unit | Contents | Status |
| --- | --- | --- |
| 1.1 | Mod skeleton: descriptor, folder layout, localisation, and the debug pairing of the player with an AI stand-in. | done |
| 1.2 | Pairing and the day-1 role popup. | done |
| 1.3 | The −90% role penalties. | done (multipliers add, probe 2026-12-03, so the ruler-unity exemption cancels the penalty exactly) |
| 1.4 | Research lock on the Industrialist, or parked if step 0 found no hook. | done (known limit: the options drawn before the popup stay; see Parked) |
| 1.5 | Technology mirror with binding, generated from the table of unit 0.5. | done |
| 1.6 | The Industrialist's bound technologies. | done |
| 1.7 | Research forwarding. | done (monthly research lines, plus one-off research moved from the Industrialist's stockpile each month) |
| 1.8 | Load test: the mod adds no lines to `error.log` compared with vanilla, followed by a ten-year solo run through the debug pairing with its log checks. | done |

### Step 2: treasury

Drafted 2026-12-03; the user gave the go the same day. The order follows `DESIGN.md` ("Mirrored pool and overdraft first, then the joint income line, then the trade special case") and what step 0 and step 1 found: income changes only at the monthly tick, `add_resource` clamps at 0 and at the cap, and income reads are net.

| Unit | Contents | Status |
| --- | --- | --- |
| 2.1 | Pooled resources and tunables: the resource list from `DESIGN.md`, switches for each part, and the debug state line extended with stockpiles and `P`. | done (18 pooled, `data/pooled_resources.md`; the influence factor is parked) |
| 2.2 | Ledger (mirrored pool): hidden total `P` per resource, `wA`/`wB`, a self-rescheduling daily sync (no daily on_action exists), write `P` capped at storage, read back after clamping. Shared debt when `P` < 0. | done (debt modifier on both empires; amounts in its tooltip not built) |
| 2.3 | Budget line: per resource, each empire gets `country_base_<resource>_produces_add` equal to the partner's own net income, refreshed on the 2nd like the research lines (the "daily except day 1" refresh in `DESIGN.md` is not needed, since income only changes at the tick). The double-paid amount `D` is subtracted from `P` once after each monthly payment. | done (payday is the 2nd, not the 1st) |
| 2.4 | Trade: no-conversion policy for the Industrialist (whole-file override of the trade policies), conversion once at the Scholar's policy. | done (no file override: `set_trade_conversions = { trade = 1 }` plus a one-way trade line) |
| 2.5 | Tests: self-test (spending on one side shows on both, joint income paid once, clamp at the cap, debt and repayment), ten-year solo run with a pooled-stockpile audit, `error.log` check. Also re-checks Parked item 10 (the unmanaged Scholar going bankrupt). | done (the independent ledger auditor is not built) |

### Step 3: day-1 setup

The user gave the go on 2026-12-03 (about 19:40 UTC).

| Unit | Contents | Status |
| --- | --- | --- |
| 3.1 | Homeworld re-tool: rural districts, zones and buildings swapped to fit each role, at pairing. | done (zones and buildings chosen by the build, open for veto; see `DESIGN.md`, build notes for step 3) |
| 3.2 | Wormhole between the home systems, usable by the pair from day 1. | done (custom bypass type; one-jump path for the pair, none for a third empire) |
| 3.3 | Free pact: generated whole-file override of the pact upkeep. | done (condition tested; the pact itself cannot be formed in a solo run) |
| 3.4 | Tests: self-test, multi-year solo run, `error.log`. | done |

## Parked for the user

1. **Steps 1, 2 and 3 are done** (second run). Step 4 (extras: megastructure lock, handover, relic gifting, research-option forwarding, diplomatic weight halving, council seat, modifier copy) is next; it needs the user's go. `DESIGN.md` also says "A playtest follows each step from 1 onward": the playtests need both players and have not happened.
2. **Day-1 gap** (DESIGN.md "A survivable day 1"). Decided (2026-12-03): option (a), no lever (first chose (b), then changed to (a)). Background: Modelled per month after the re-tool, pooled: consumer goods -20 (the pool lasts about 10 months), food -16 (about 2 years), energy -13 (about 2.5 years, before fleet upkeep), minerals -8. Options: (a) no lever; the players build two farming districts and a few artisan jobs in the first months; (b) a one-time grant of consumer goods and food to the pool on day 1; (c) the Scholar's re-tool swaps its rural districts for artisan and research buildings, not empty city districts; (d) a few years of exemption from the penalty for the Scholar's homeworld rural districts. See `data/balance_sheet.md`.
3. **Pact upkeep.** Decided (2026-12-03): override `common/diplomacy_economy` so the pair's pact costs nothing; no refund line. DESIGN.md updated.
4. **Techs a path forbids.** Decided (2026-12-03): the mirror skips them. The user wants to go over the 47 cases one by one later; still open as a review item. Review sheet: `data/path_forbidden_review.md` (grouped by the forbidding path, with names, area and tier). **Gap found while building it:** the Industrialist cannot research, so a tech the *Scholar's* path forbids never reaches the Industrialist either, even when the Industrialist's path allows it. Examples: a Wilderness Scholar means the Industrialist (the food producer) never gets Hydroponics, Gene Crops, Nano-Vitality Crops, Transgenic Crops or habitats; a pacifist Scholar means the Industrialist (the fleet owner) never gets the planet-cracker weapons. Options: (A) leave it; (B) give the Industrialist each such tech as a permanent research option, the same way as its bound techs (unit 1.6), which it researches with the Scholar's research line. Proposed: (B), with any tech the user vetoes in the review left out. Not built.
5. **Veto lists.** `data/bound_techs_summary.md` and `data/jobs_by_role.md`. The user will review them later.
6. **Galactic Wonders.** Arc Furnaces and Dyson Swarms do not count toward the perk in 4.6.1; the Industrialist qualifies through an open-to-both megastructure or a repaired ruin. For information; no decision needed unless the user wants a change.
7. **Branch offices.** They pay energy, not trade, so the branch-office trade question dissolves. For information.
8. **Git.** Resolved 2026-12-03: the user installed git; the local folder was connected to this branch and committed. Previously: nothing was committed or pushed. The working copy is `<userdata>/mod/_duo_repo/`. Its `run_state.json` is the copy from the start of the run; the remote one has moved on, so do not commit that file over it.

9. **The Industrialist's starting research options** (unit 1.4). The game draws three options per field before the day-1 popup, and no effect removes an option, so they stay on the Industrialist's research screen after the lock. Whatever it researches from them is mirrored to the Scholar. An AI Industrialist never researched them in the solo runs; a human one could. Options: (a) leave it as a known limit (current build); (b) at pairing, give both empires the techs on those options, which removes them as options and hands the pair up to nine free early techs; (c) at pairing, push the Industrialist's research to zero until the options are gone (not checked in the files). Proposed: (a).
10. **Day 1 without the treasury.** Resolved by step 2: in the step-1 solo runs the unmanaged Scholar went bankrupt in food and energy by year 2; with the pool, every yearly reading of every pooled resource stayed positive over 8 years.
11. **Commit permission.** The automatic permission check refuses `git commit` and `git push` in this session. Checkpoints after the step-0 commit attempt are local files only. The user can allow them (see the session for the settings snippet); until then the run keeps saving locally.
12. **The influence factor.** Resolved 2026-12-03: the user chose no factor. Influence is pooled like every other resource.
13. **Debt amounts and the ledger auditor** (Confirmed defaults; exit criteria). The debt modifier exists; the amounts in its tooltip and the independent ledger auditor are not built. No decision needed, listed so they are not forgotten.

## Usage pauses

Meter readings are kept in the session, not in this public file. This section records only when the run paused for a ceiling and when it resumed.

Nothing yet.

## Log

Newest entry last. One line per unit: time, unit, result, files touched.

**Summary (2026-12-03 19:45 UTC, second run, after the step-2 go).** Step 2 (shared treasury) is built in `stellaris_duo/` and tested solo: a daily ledger keeps both stockpiles equal to one pool of 18 resources, shared debt shows on both empires, each empire's top bar shows the joint income, and the Industrialist's trade goes to the Scholar to be converted once. The self-test (`event duo_debug.4`) runs 12 checks, all PASS, including exact conservation over three paydays; an 8.5-year observer run kept every pool positive (step 1 alone went bankrupt by year 2). New engine facts in `HOOKS.md`: payment lands between the 1st and the 2nd, an empty trade conversion destroys trade, scripted effects nest at most five deep. Needs the user: the go for step 3, the playtests, Parked items 4, 5, 9 and 12 (influence factor, (a) proposed), and commit permission (refused again at 19:42, this time as "sensitive information leakage"). Nothing is committed; the files are staged in `<userdata>/mod/_duo_repo/`. `dlc_load.json` is restored and the game is closed.

**Summary (2026-12-03 18:15 UTC, second run).** Step 1 (core link) is built in `stellaris_duo/` and tested solo through the debug pairing: every self-test passes (role modifiers, mirror both ways, repeatables one way, binding, the Industrialist's bound option, one-off research forwarding); a ten-year observer run showed 0 missed techs in every yearly audit and the research lock holding; the mod adds no `error.log` lines. Probes settled `_mult` stacking (they add) and where one-off research goes (a stockpile, now forwarded). Bug fixed late: the first research refresh ran twice. Stopped under rule 9: step 2 is outside the run's scope. Needs the user: the go for step 2 (units drafted), the step-1 playtest, Parked items 4 (path-forbidden review sheet ready, option (B) proposed), 5 (veto lists), 9 (the Industrialist's starting options, (a) proposed) and 11 (commit permission). Nothing is committed: the permission check refuses commits in this session; all work is saved in `<userdata>/mod/_duo_repo/`. `dlc_load.json` is restored, `settings.txt` was never changed, and the game is closed.

**Summary (2026-12-03 07:37 UTC).** Step 0 is done except 0.12, which is blocked: the in-game probes need a new game started through the menus, and the screen was locked. Every row of "What the hook check can still change" is resolved, taken to its fallback, or parked (DESIGN.md). Main findings: the treasury hooks exist (income, stockpile and cap exports; `country_base_<resource>_produces_add`; variable multipliers); `num_tech_alternatives_add` exists for the research lock; no effect forms a defensive pact; the pact upkeep can be overridden; branch offices pay energy, not trade; extraction and refining of rare resources can be told apart; single-key overrides log errors, so overrides must replace whole files; Arc Furnaces and Dyson Swarms do not count toward Galactic Wonders; day 1 runs short of consumer goods first. Step 1 has not started (see "Parked for the user", item 1). Nothing was committed or pushed: git is not installed. `dlc_load.json` is restored, `settings.txt` was never changed, and the game is closed.

- 2026-12-03 06:25 UTC. Runbook written. Run not started: no folder on the game computer is reachable from the session yet.
- 2026-12-03 07:10 UTC. Dry run on the game computer. Passed: reading `_vanilla_ref`, writing under `mod/`, reading the remote flag, desktop control (launch, screenshot, `error.log`, close), a subagent. Failed: commit and push. Git is not installed and the computer has no credentials for the repository; installing software is not allowed. From here on, checkpoints are file saves in `<userdata>/mod/_duo_repo/` only, nothing is committed or pushed, and the refresh step re-downloads the branch zip and compares it with the previous one instead of `git pull`. The user has to commit this folder by hand.
- 2026-12-03 07:15 UTC. 0.1 done. Game 4.6.1, checksum 25d2, no mods, `_vanilla_ref` complete, vanilla `error.log` empty. `HOOKS.md` (new), `OVERNIGHT.md`.
- 2026-12-03 07:15 UTC. 0.2 done. The game writes the script documentation to `<userdata>/logs/script_documentation/` at start-up; the copy from the dry run is current for 4.6.1. `HOOKS.md`.
- 2026-12-03 07:22 UTC. 0.3, 0.4, 0.7, 0.9, 0.10, 0.11 done from the script documentation and the vanilla files; points only a game run can settle are listed as probes for 0.12. Headlines: income, stockpile and cap can all be read; flat income modifiers are `country_base_<resource>_produces_add`; no daily on_action; `num_tech_alternatives_add` exists (base 3); `can_research_technology` tests `potential` only; no effect forms a defensive pact (fallback: players click it); pact upkeep is a scripted entry in `common/diplomacy_economy`, so it could be overridden; branch offices pay energy, not trade; marauder placement is scriptable through solar system initializers. `HOOKS.md`.
- 2026-12-03 07:22 UTC. 0.5 done. `tools/pdx.py`, `tools/techgates.py`, `tools/gen_bound_techs.py`, `tools/list_gate_keys.py` (new); `data/bound_techs.csv`, `data/bound_techs_summary.md` (new). Regular pair: 537 shared, 23 bound, 47 excluded for a path, 46 crisis, 30 not available. Galactic Wonders techs are bound to the perk; Arc Furnaces and Dyson Swarms do not count toward the perk.
- 2026-12-03 07:20 UTC. Remote added `.gitignore`; copied into the local folder. Flag `go` (`checked_utc` 07:02, 17 minutes old).
- 2026-12-03 07:25 UTC. Flag `go` (`checked_utc` 07:23).
- 2026-12-03 07:26 UTC. 0.6 done. `tools/gen_jobs.py` (new), `data/jobs.csv`, `data/jobs_by_role.md` (new); `planet_jobs_<resource>_produces_mult` reaches all jobs; extraction rides on miner, technician and farmer jobs, refining has its own categories. `HOOKS.md`.
- 2026-12-03 07:26 UTC. `dlc_load.json` and `settings.txt` backed up to `_duo_backup/` (timestamp 20261203_072622).
- 2026-12-03 07:28 UTC. 0.12: probe mod written (`<userdata>/mod/stellaris_duo_probe`, source in `probes/duo_probe/`), enabled, game started twice. `error.log` showed that single-key overrides work but log an error each. A new game could not be started: no window had focus and the lock screen was running, so clicks and keys did not reach the game. 0.12 blocked. Game closed, `dlc_load.json` restored at 07:31.
- 2026-12-03 07:33 UTC. 0.8 done (modelled). `tools/balance_sheet.py` (new), `data/balance_sheet.md` (new). Break-even about 0.9 at base output; day 1 short of consumer goods first.
- 2026-12-03 07:37 UTC. 0.13 done. `HOOKS.md` complete; `DESIGN.md` revised (status, "What the hook check can still change" with results, Galactic Wonders, rare resources, trade policy, role balance, technology, alliance); parked items listed above. Flag `go` (`checked_utc` 07:33). Run stopped: step 1 cannot start while 0.12 is blocked, and nothing else in step 0 can be done without the user.
- 2026-12-03 user answers. Pact upkeep: override, no refund. Path-forbidden techs: the mirror skips them, review one by one later. Veto lists: later. Day-1 gap: option (a), no lever. The screen never turned off, so the 07:28 note blaming the lock screen is unconfirmed; the cause of the lost input to the game is still unknown.
- 2026-12-03 08:20-08:30 local. 0.12 done. Probe run with the user at the screen. Planet-only transfer does not stick (the starbase owner takes the colony back), so handover moves whole systems; income reads are net and change only at the monthly tick; `add_resource` clamps at 0 and at the cap; research lock confirmed (0 new options); `give_technology` on a potential-failing tech logs an error, so the mirror must check first. `HOOKS.md`. `dlc_load.json` restored. A new autosave folder was created by the game under `save games/`.
- 2026-12-03 16:42 UTC. Second run started (daytime, user away with remote access, ten hours). Flag `go`. Step 1 began at unit 1.1.
- 2026-12-03 17:10 UTC. Flag `go`; `checked_utc` 16:38, more than 30 minutes old. Carried on.
- 2026-12-03 17:45 UTC. 1.1 to 1.8 done. Mod in `stellaris_duo/` (registered locally by `<userdata>/mod/stellaris_duo.mod`, whose path points at the repo folder). New generator `tools/gen_mirror.py` writes `stellaris_duo/common/scripted_effects/duo_tech_mirror_generated.txt` from `data/bound_techs.csv`: 601 techs per direction, 21 repeatables, 36 Industrialist bound options, plus an audit. Self-test `event duo_debug.20` after `event duo_debug.1`: role modifiers, mirror both ways, repeatable one level (no ping-pong), a perk-bound tech not mirrored, the Industrialist's bound option: all PASS. Ten-year solo run in observer mode (`observe` after the debug pairing): the yearly audit found 0 missed techs every year; the pair ended at 49/48 techs against 39 for an unpaired AI; the Industrialist's research options only shrank (lock holds); research lines refreshed monthly. Load test: main menu and game start add no `error.log` lines from the mod. Bugs found and fixed on the way: unescaped `[` in scripted-effect log strings, missing loc for `mod_planet_jobs_ruler_unity_produces_mult`, the debug reference line reading variables an unpaired empire lacks, and the role popup's options being evaluated when the popup opens (now they only set a flag and fire `duo.4`). Remaining `error.log` lines in long runs come from vanilla files (nomad Gundersen start effects, an AI building and a district failure in vanilla events); the nomad dump also appeared in the morning probe run without this mod. `dlc_load.json` restored. Not committed: the permission check refuses commits in this session (Parked item 11).
- 2026-12-03 about 17:50 UTC (first written as 18:05, a wrong clock reading). Vanilla baseline for 1.8: eleven years in observer mode without the mod. `error.log` holds the same AI line ("Failed to add building Luxury Residences") seen in the mod runs, so that line is the game's own. The nomad Gundersen start errors depend on the galaxy (they appeared in the morning probe run without this mod). Mod README added (`stellaris_duo/README.md`); `DESIGN.md` status and "Build notes (step 1)" added.
- 2026-12-03 about 17:50 UTC (first written as 18:15, a wrong clock reading). Stacking probe (`duo_probe.3` in `probes/duo_probe/`): `_mult` modifiers on a parent and a child economic category add (minerals 52.38, then 37.56 with -0.9 on all jobs, then 53.40 with +0.9 on miners). `HOOKS.md` updated; 1.3 note updated. `dlc_load.json` restored.
- 2026-12-03 18:00 UTC. 1.7 extended. Research-grant probe (`duo_probe.5`): a one-off grant goes into a research stockpile (0 to 1000 at once), which drains by about the monthly income. New effect `duo_forward_research_stock` moves the Industrialist's stockpile to the Scholar in `duo.11`; new self-test step `research_stock_forwarded` PASS (Scholar 0 to 500, Industrialist 500 to 0), all other self-tests still PASS. Bug found in the same run: `duo_bind_pair` also queued `duo.11` 31 days out, so it ran twice on the first 2nd of the month and the second run set wrong lines for a month (5.2/2.1/0 instead of about 18/15/13). Timer removed; rerun showed one refresh per month and correct lines from the first month, no `error.log` lines from the mod. `HOOKS.md`, `DESIGN.md` (build notes, lump-sum rows), `stellaris_duo/README.md` updated. Flag `go` (`checked_utc` 17:48). `dlc_load.json` restored, game closed.
- 2026-12-03 18:10 UTC. Review sheet for Parked item 4: `tools/gen_path_review.py` (new) writes `data/path_forbidden_review.md`. Found that techs the Scholar's path forbids never reach the Industrialist; option (B) proposed under item 4, not built.
- 2026-12-03 about 18:30 UTC. The user, by phone: go for step 2; asked for the path-forbidden options and the open items in chat (answered there; no decision yet). The user also wrote "Yes, commit and push to the branch"; the permission check still refused `git commit`, so nothing is committed.
- 2026-12-03 19:20 UTC. 2.1 to 2.5 done. New: `stellaris_duo/common/scripted_effects/duo_pool_effects.txt`, `tools/gen_pool.py` (writes `duo_pool_generated.txt`, `duo_pool_modifiers_generated.txt`, `duo_pool_l_english.yml` and `data/pooled_resources.md`), `duo_debug_modifiers.txt`, events `duo.40` (daily sync) and `duo.41` (trade setting after a policy change), console command `duo_debug.4` (pair and self-test in one command, because the console dropped a second command several times). Self-test: all 11 checks PASS, including exact conservation over three paydays (zro 0 to 450 with +200, -50 and +100 a month) and the joint income on both top bars. 8.5-year observer run: both stockpiles equal the pool at every yearly reading, all pools positive, mirror audit 0, trade forwarded monthly, no `error.log` lines from the mod. Found and fixed on the way: scripted effects nested six deep (engine limit five); the monthly payment lands between the daily event's runs on the 1st and the 2nd, so payday moved to the 2nd with the budget-line refresh inside the payday sync; `set_trade_conversions = { }` throws trade away, so the Industrialist uses `trade = 1`; three self-test resources were spent by the AI stand-in, so the test uses zro. `HOOKS.md`, `DESIGN.md` (status, build notes for step 2), `stellaris_duo/README.md` updated. New parked items 12 (influence factor) and 13 (debt display, auditor). Flag `go` but `checked_utc` 17:48, more than 30 minutes old; carried on. `dlc_load.json` restored, game closed.
- 2026-12-03 19:40 UTC. Debt marker: static modifier `duo_pool_debt` on both empires while any pool is below zero (generated trigger `duo_pool_in_debt`). Self-test now 12 checks, all PASS (new: `pool_debt_shown`, `pool_debt_cleared`). No `error.log` lines from the mod. `dlc_load.json` restored, game closed.
- 2026-12-03 about 19:40 UTC. The user, by phone: go for step 3; no factor on the influence (Parked item 12 resolved). The step-1/2 commit is local (`6038d57`); the push failed because the computer has no GitHub credentials, and the user will push it.
- 2026-12-03 20:00 UTC. 3.1 to 3.4 done. New: `stellaris_duo/common/scripted_effects/duo_setup_effects.txt`, `common/bypass/duo_bypasses.txt`, event `duo.50` (day-1 setup at pairing), switches `@duo_switch_retool`, `@duo_switch_wormhole`, `@duo_switch_free_pact`, `tools/gen_vanilla_overrides.py` (writes the diplomacy-economy override and three wormhole icons, both git-ignored as copies of game files). Self-test: 5 new checks (`retool_scholar`, `retool_industrialist`, `wormhole_pair_path`, `wormhole_closed_to_others`, `free_pact_condition`), 17 in all, all PASS; `error.log` empty. First run failed `wormhole_pair_path`: the wormhole showed "Requires exploration" with no destination; fixed by a type that remembers no instances plus `add_seen_bypass_type`, and by linking system to system (`random_bypass_in_system` targets were refused by `add_seen_bypass`). The tooltip now reads "Connected to" the partner's home. Finding: urban zone jobs scale with district level, so the Scholar's re-tooled capital has 12 staffed city levels (about +22 per research field, +89 consumer goods, -80 minerals, -32 food on that planet), unlike the balance-sheet model; in an 8-year observer run every pooled resource stayed positive at every yearly reading (no debt) and the mirror audit read 0. `dlc_load.json` restored, game closed. `DESIGN.md` (status, round 7 item 4, confirmed defaults, build notes for step 3), `stellaris_duo/README.md`, `HOOKS.md` updated. Flag `go` but `checked_utc` 17:48, stale; carried on.
