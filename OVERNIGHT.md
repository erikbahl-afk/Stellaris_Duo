# Overnight run: runbook and log

This file lets an unattended session carry on after a context reset, a model switch or a usage-window rollover. Read it top to bottom before doing anything, then read `DESIGN.md`. The rules are fixed for the run. The work queue and the log are updated after every work unit.

**State:** not started. The run executes in a session on the game computer (see "Local mode"), because no folder on it could be shared with a cloud session.

## Parameters

Set by the user on 2026-12-03.

| Parameter | Value |
| --- | --- |
| Scope | The build order in `DESIGN.md`: step 0 in full, then step 1, as far as usage allows. A step starts only when every unit of the step before it is logged as done or parked. |
| Five-hour usage window | Never above 95%. No new work unit starts at 90% or above. |
| Weekly usage | No weekly ceiling (the user's choice). Only the five-hour rule applies. |
| Decisions | Where the table "What the hook check can still change" in `DESIGN.md` lists a fallback, take it. Where it says "comes back to the user", park the feature and build around it. Generated veto lists are used as they are and stay editable. |
| Open design items | The user is answering the even-split question and the four assumptions awaiting confirmation. Until `DESIGN.md` records the answers, work on option (a) and the assumptions as written, and flag both in the report. |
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
| 0.1 | Environment facts: operating system, game version and checksum, installed DLC, active playset, screen resolution, whether git and Python are present. Verify that `_vanilla_ref/` is complete. | open |
| 0.2 | Script documentation: run `script_documentation` in the game console and locate the output under `logs/`. Without game control, mark the unit blocked and judge hooks from usage in the vanilla files alone. | open |
| 0.3 | Treasury hooks: reading income and stockpiles, flat income modifiers and a named tooltip line, `add_resource` and `add_modifier` with a variable multiplier, storage caps, a daily tick and its order against the monthly payment, a flat influence modifier. | open |
| 0.4 | Research hooks: stopping technology draws, the number of research alternatives, permanent research options, `give_technology`, `copy_techs_from`, repeatables, special projects and research cost, the candidate trigger `can_research_technology`. | open |
| 0.5 | Bound technology table: a generator reads every technology's `potential`, prerequisites and draw weights and classifies it under the binding rule. Includes the ship-type trigger and the Galactic Wonders perk. Output goes to `data/` with a short summary for veto. | open |
| 0.6 | Roles and jobs: per-resource job output modifiers and how they stack, which jobs produce which resource, extraction against refining of rare resources, trade jobs, naval capacity sources, empire size scaling, council seats. Confirms or corrects the role audit. | open |
| 0.7 | Trade: `common/trade_conversions`, whether branch office trade bypasses policy conversion and how script can tell it apart, what happens to trade above the storage cap. | open |
| 0.8 | Role balance sheet: job outputs and upkeeps, the starting homeworld's jobs and Civilians, district caps, and the outputs, costs and build limits of Arc Furnaces, Dyson Swarms, Dyson Spheres and Matter Decompressors. States the size of the day-1 gap. | open |
| 0.9 | World hooks: wormholes and bypasses, planet and system transfer, an effect that forms a defensive pact and the pact's upkeep, relics, megastructure definitions and overrides, diplomatic weight and relative power. | open |
| 0.10 | Spacing hooks: cluster settings in `map/setup_scenarios`, and any setting for fallen empire and marauder placement. | open |
| 0.11 | Interface hooks: the top bar files, and whether a custom economic category gives a named tooltip line. | open |
| 0.12 | In-game probes, for whatever the files cannot settle: a throwaway probe mod runs each uncertain effect at game start and logs the outcome. Candidates: granting a technology to an empire that fails its `potential`, the clamp in `add_resource`, a permanent option with zero research alternatives, the order of the daily tick, the pact effect, a script-spawned wormhole. Needs game control. | open |
| 0.13 | Report: `HOOKS.md` complete, `DESIGN.md` revised, parked items and veto lists collected in the section below. | open |

### Step 1: core link

| Unit | Contents | Status |
| --- | --- | --- |
| 1.1 | Mod skeleton: descriptor, folder layout, localisation, and the debug pairing of the player with an AI stand-in. | open |
| 1.2 | Pairing and the day-1 role popup. | open |
| 1.3 | The −90% role penalties. | open |
| 1.4 | Research lock on the Industrialist, or parked if step 0 found no hook. | open |
| 1.5 | Technology mirror with binding, generated from the table of unit 0.5. | open |
| 1.6 | The Industrialist's bound technologies. | open |
| 1.7 | Research forwarding. | open |
| 1.8 | Load test: the mod adds no lines to `error.log` compared with vanilla, followed by a ten-year solo run through the debug pairing with its log checks. | open |

## Parked for the user

Nothing yet.

## Usage pauses

Meter readings are kept in the session, not in this public file. This section records only when the run paused for a ceiling and when it resumed.

Nothing yet.

## Log

Newest entry last. One line per unit: time, unit, result, files touched.

- 2026-12-03 06:25 UTC. Runbook written. Run not started: no folder on the game computer is reachable from the session yet.
