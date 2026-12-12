# Pre-game run: runbook and log

An unattended session on the game computer follows this file from the evening of 2026-12-11 (PST) to the morning of 2026-12-12. Read it top to bottom, then `OVERNIGHT.md` (rules 3 to 7, "Local mode", "Parked for the user"), `TESTPLAN.md` and the build notes in `DESIGN.md`. Where `OVERNIGHT.md` and this file disagree, this file wins; in particular, there is no usage flag tonight, so skip the usage check of "Local mode". After a context reset or a usage pause, read **State** and **Log** below and carry on. Update State and Log after every unit.

## Goal

Two people start a real multiplayer campaign with this mod at about **11:30 PST on 2026-12-12**. There is no second computer and nobody to ask during the night. By the morning there must be one frozen, tested, pushed and packed build of both mods (`stellaris_duo`, `even_spacing`) and a short report that tells the players what to install, what was tested, and what to watch for.

The user's request, in their words: integrate the story popups into the mod, adding and fixing where needed, then test and patch the entire mod as much as possible, with no input after the initial permissions.

## Setup by the user, before leaving

The session may not change system or Steam settings, so these are the user's:

1. **No sleep, no lock.** Windows Settings, System, Power: screen and sleep timeouts to Never. Accounts, Sign-in options: require sign-in after being away, Never. Screen saver off. Leave the monitor on (dim it if needed): switching it off can rearrange the desktop.
2. **No restart.** Windows Update: pause updates. A restart ends game control for the night.
3. **Nothing that steals the foreground.** Game Bar off (Settings, Gaming). Do not disturb on. Close other games and the Paradox launcher.
4. **Steam** running and signed in, Stellaris up to date, no download queued.
5. **The session.** A new local session in the Claude desktop app, opened in the same folder as the earlier runs (the Stellaris user-data folder), automatic permission mode, the model and effort used for the earlier runs. Paste the opening message below, with the answers filled in.
6. **Stay for the preflight** (20 to 30 minutes): approve the access card for Stellaris and anything else the session asks for, and wait until it reports the preflight as passed.

## Opening message

```
Pre-game run. You are on the game computer. In mod\_duo_repo under the Stellaris user-data folder, run git pull, then read PREGAME.md and follow it exactly.

For this run I allow: everything in rule 5 of OVERNIGHT.md; git commit and git push to the branch claude/funny-johnson-5b40s8; creating and deleting a heartbeat schedule for this session; starting, closing and force-closing Stellaris; subagents on smaller models.

Answers:
1. Game start: 11:30 PST on 2026-12-12.
2. Tomorrow's empires: Scholar = regular, Industrialist = regular. Other details I know (origins, civics, galaxy size, number of AI empires, difficulty): none yet.
3. Languages: both players English. Other mods: none. Host: this computer.
4. Story popups: ship switched on only if the story gate passes.
5. Pair end: leave as built.

Do phase 0 now, while I am here. Report each preflight line as pass or fail and tell me when I can leave. After that, ask me nothing: decide by the runbook and keep going until the report is delivered.
```

## Deadlines (PST, the game computer's clock)

| Time | What |
| --- | --- |
| Start + 30 min | Preflight passed and reported, while the user is still at the desk. |
| 03:00 | Last moment for a change to the core (ledger, mirror, pairing, generated overrides). Later core faults are documented, not fixed. The one exception is a fault that would stop tomorrow's game (a crash, a log that grows without end, a pairing that fails): fix it, and extend the soak of the final regression to 60 years. |
| 07:00 | **Freeze.** No mod file changes after this, except reverting a change the final regression proves bad. |
| 07:00 to 08:15 | Final regression on the frozen build. |
| 08:30 | Pack, report and push are done. |
| After 08:30 | Testing only, on the frozen build: the long soak (unit 2.5), then more click paths. No mod changes. Add the findings to the report as known issues by 11:00, half an hour before the game. |

If the opening message gives a different game start, shift every time by the same amount. If the run starts late, shorten the budgets in the queue, never the final regression.

## Queue

The phases below describe the units. This table sets their order and how long each may take. The order puts first what tomorrow's game depends on: a build that loads, a proven way to ship without the story, and a rehearsal of the first years.

| Order | Units | Budget | Why here |
| --- | --- | --- | --- |
| 1 | 1.1, 1.2 | 45 min | Nothing else counts until the story files load without an error. |
| 2 | 1.5 | 15 min | Proves the fallback early: the mod with the story switched off. |
| 3 | 2.1 (the other seat), 2.2 | 90 min | The rehearsal shows what the players meet first, in the core and in the story, while a core fix is still allowed. Play it with the story on. |
| 4 | 1.8 | 30 to 45 min, unattended | A hook with a wrong scope writes error lines for every empire in the galaxy; a soak shows that at once. Do desk work while it runs. |
| 5 | 1.4, 1.6, 1.7 | 90 min | The story's own logic. |
| 6 | 2.3, 2.4 | 120 min | Clicked paths and the open items. |
| 7 | 1.3 | 45 min | Looks only; the texts were already checked without the game. |
| 8 | 2.6, 2.7, then 2.5 | Until the freeze | 2.5 carries on after 08:30 on the frozen build. |

When a budget runs out, write down what is left and move on. Come back to it only when the later rows are done. A unit that has not passed counts as failed for the story gate. Units 1.9 and 2.8 apply only if the opening message calls for them; they come after row 6.

## Parameters

| Parameter | Value |
| --- | --- |
| Tomorrow's game | From the opening message ("Answers"). Default if blank: two regular empires, both players' language English, no other mods, the host is this computer. |
| Story popups | Ship switched on only if the story gate below passes. Otherwise ship with `@duo_switch_story = 0`, and only if the switched-off check passes; if that fails too, take the three story files out of the build. |
| Decisions | Nobody answers during the run. Take the option that changes tested behaviour least, and list it under "Decisions taken without the user". Never change a design decision in `DESIGN.md`. Bug fixes only: no balance changes, no new features. |
| Fallback build | The last build that passed the long soaks is the mod files at commit `6db5a27` (2026-12-05); the merge of the story branch touched one tested file, `duo_tunables.txt` (the story switch, four lines). If the final regression cannot be made to pass by 08:15, ship the `6db5a27` mod files unchanged and say so at the top of the report. |
| Pair end | From the opening message. Default: leave as built (the survivor keeps its role and its research lock) and list it in the report. |
| Debug | The shipped build keeps `@duo_switch_debug = 1` (the tested configuration, and its log lines are needed to diagnose the first real game). The self-test edict must not be clickable in a real campaign: put it behind its own switch, default off, and check both states in game. The print-state edict stays. For the first real game only, this departs from `DESIGN.md`, which switches debug logging and debug actions off in a campaign build. |
| Usage | A local session cannot read the meters, and no flag is published tonight (`run_state.json` is stale: ignore it). Keep usage low by design: logs before screenshots, waits instead of polling, small subagents for sweeps. If the session is stopped by a limit, the heartbeat restarts it: read State and carry on. The deadlines do not move. |
| Models | The main loop runs on the model the user selected. Sweeps, log triage and text drafts go to subagents on the smallest model that can do the job; at most three at once. The most capable model only as a one-shot subagent when a bug has survived two fixes or two reads disagree. Never write a model name into the repository. |
| Git | Commit after every unit and push to `claude/funny-johnson-5b40s8` (the user allows both in the opening message). `git pull --rebase` first. No force push, no history rewrite, no pull request. One fix per commit. Rule 6 of `OVERNIGHT.md` (public repository) holds. |
| Game computer | Rule 5 of `OVERNIGHT.md` holds unchanged: what may be read, written, backed up, started and closed. No system or Steam settings, no installs, no links, no existing saves, no other mods. |

## What went wrong before (design around it)

- **Game control is lost when the computer or the app restarts** (2026-12-06: after a restart the session held no app grants, and nobody was there to approve a new card). Control held for more than ten hours before that. Never restart anything but the game. If control is lost, do not wait: do every unit that needs no game (static checks, desk checks of click paths, texts, the pack), ask once per hour, and say so in the report.
- **Input did not reach the game once** (2026-12-03, cause unknown) and **an overlay took the foreground once** (2026-12-05, it went away by itself). If clicks do not land: bring the game to the front, try again, then close and start the game once. Log it and move on after ten minutes.
- **A destroyed partner made the daily scripts write a 3.4 GB `error.log`** (fixed 2026-12-04). Check the size of `error.log` during every long run; stop the game if it passes 5 MB.
- **Clicked paths are the weak spot** (the relic popup, the seat fill, stacked reports were all found by clicking, not by soaks). Hover and click everything.
- **Times in log entries ran ahead of the clock.** Read the clock (`Get-Date`) for every entry.

## Phase 0: preflight (the user is present)

Report each line as pass or fail in chat, then tell the user they can leave.

1. `git pull --rebase` in `<userdata>/mod/_duo_repo`; this file is present; the merge of the story branch is in the history. If the working tree holds uncommitted changes, do not discard them: stash them or commit them on a side branch, and say so.
2. Regenerate what is not in git (`tools/gen_vanilla_overrides.py`, `tools/gen_even_spacing.py`), back up `dlc_load.json` and `settings.txt` to `_duo_backup/`.
3. Ask for game control. Start the game with both mods. Record the version and the main-menu checksum. If the version is not 4.6.1, log it, re-copy `_vanilla_ref` from the install folder, regenerate, and test on the new version: the players will be on it too.
4. Load-time `error.log`: compare with the last recorded baseline (empty on 2026-12-05). Every new line is a defect to fix first.
5. Start a new single-player game through the menus, pair with the debug command, run the self-test (`duo_debug.20`). Record the PASS and FAIL counts. Story popups during the self-test are expected (see phase 1). If a count differs from 2026-12-05, repeat once with `@duo_switch_story = 0`: that tells a story fault from a core fault.
6. Commit and push a one-line log entry. If the push fails, say so now, while the user can fix it.
7. Create a heartbeat for this session with its cron tool (the 24-hour run used one, hourly at :13), every 30 minutes if it allows that, else hourly: "Pre-game run heartbeat. Take one screenshot of the Stellaris window (keeps game control alive). Read State in PREGAME.md and continue the queue. After the report is delivered, only answer." Delete it when the user returns.
8. **Ask for everything now.** Before telling the user to leave, do once each kind of action the night needs, so that every approval is asked for while someone can give it: run a generator script, write a file in the mod folder and one in `stellaris_duo_transfer`, start one small subagent, force-close the game and start it again, then take a screenshot and click in the game. If one of these asks for approval, tell the user that the night needs it again, so they can allow it for the whole session.

## Phase 1: story popups

The story branch was merged on 2026-12-12 without a game run. The 36 ascension popups (1410 to 1493) received text the same day.

`data/story_static_review.md` is a review of the story code made from the repository alone. Its author could not look anything up in the base game; the session that wrote the story code could. Treat it as a list of things to check, and apply a patch from it only where unit 1.1 says so.

In games used for units 1.3 to 1.7 and for the rehearsal (2.2), pair with `duo_debug.1` or `duo_debug.2`, never with a command that runs the self-test. The self-test raises the Head of Industry to level 10, hands a system over and creates debt, so it uses up three story milestones and shows their popups.

Units:

- **1.1 Static, no game (a subagent can do it while 1.2 runs).** Work through the review against `_vanilla_ref` (for a folder that was not copied, the install folder, read only) and the game's script documentation:
  - **D1, event type `carrier_event`: unproven.** Search the base game for `carrier_event` and for the on_actions that fire the four events (`on_colony_transfer`, `on_colony_destroyed`, `on_planet_class_changed`). If the base game uses that type with those on_actions, keep it. If the base game never uses `carrier_event`, change the four events to `planet_event`, which the tested core uses. Unit 1.2 confirms it: an unknown event type writes a line to `error.log` at load.
  - **D2, the self-test sets the Head of Industry level flags: do not apply the review's patch.** Those flags are how the core tells the story that a level was reached. The pairing rule above is the answer.
  - **D3, detectors do not check that both partners exist: apply.** Add `duo_pair_alive = yes` to the 23 triggers the review lists. Unit 1.6 confirms it.
  - **D4, the switch reading is stored with the story off: leave the code.** Unit 1.5 allows that one variable.
  - **P1, P2, P3, P5, hook scopes.** Look up every hook of list 5A in the base game's on_action files. Where a hook's name or scopes differ from what the story file assumes: delete the hook if the monthly or yearly check also covers its milestone (ascension, Head of Industry, war, federation, Custodian, crisis, city world); repair it to match the base game if nothing else covers it (handover, megastructure, first contact, fallen empire, a lost world).
  - **P4, first-contact popup naming the partner: apply the review's patch** (it only narrows the trigger), then read `game.log` after a pairing.
  - **List 5B.** Every token must be found in the base game or in the script documentation. A token found nowhere is a defect: replace it or remove what uses it.
  - **P6, P7, P8** are in-game checks inside units 1.3 and 1.4. Fix only what a check shows.
  - **P9, P10, P11** are expected behaviour, not faults. List P11 (a milestone reached while a player is disconnected shows no popup later) in the report's known issues.
- **1.2 Load.** The game loads with the story files and adds no line to `error.log`.
- **1.3 Popups render.** Each popup goes to one seat only (even ids to the Scholar, odd ids to the Industrialist), so open it in that seat, from the console (`event duo_story.<id>`; a console batch file can walk a list). `data/story_popups.md` lists every popup with its seat, its picture, the saved targets its text names, its text variants and the hidden event that sends it (regenerate it with `tools/gen_story_table.py` after a change). The check without the game already proved that no text key is missing, so the game is needed for the picture, the names and the layout. First open the 29 popups listed under "Open these first" in that file: together they show every picture, every saved target (set the targets first) and every set of text variants (open such a popup once with each variant: a world taken and a world destroyed; each crisis). Then the rest in id order, as far as the budget allows. For each: a title, a picture, a body that fits and an option, no raw key, no empty name, and no new `error.log` line. Fix texts that contradict the game state they appear in.
- **1.4 Every detector fires once.** For each milestone that can be reached in single player, cause it (console and debug effects are fine) and check: one popup for the human partner, none for the AI, the milestone's flag set, a second trigger does nothing. Cover at least: the Pact, first contact, first war, handover, shared debt, the three knowledge steps and the first repeatable, Head of Industry levels, megastructure, city world, a world taken and a world destroyed, federation, an ascension path for each role, the fallen empire, the crisis arriving and defeated. If the opening message names tomorrow's origins, start one game with each and read the first three months of `game.log`: an ascension line there means the origin starts on a path, and its popup needs a guard. Settle each `PROBE` note in the file and replace it with what was found.
- **1.5 Switched off.** With `@duo_switch_story = 0`: a new game runs five years with no story flag, popup or log line, and no story variable other than the switch reading `duo_sw_story`.
- **1.6 Pair end.** After the pair-end test (`duo_debug.90`), two more game years add no `error.log` line and no story popup. That test ends the pair with both partners alive, so also run the case it cannot show: in a fresh paired game, destroy the AI partner from the console and run two months. No story event may write to `error.log`, neither in the days before the monthly check ends the pair nor after.
- **1.7 Save and load.** Save after several milestones, quit, load: no popup fires again and the stretch routers still pick the right text.
- **1.8 Soak.** At least fifty years in observer mode at the fastest speed with the story on (let it run on while desk work remains): no `error.log` line from the mod, clean yearly audits, each milestone line at most once in `game.log` (the ascension line: once per path and nation). Both partners are AI in observer mode, so no popup is sent and only the log lines count.
- **1.9 Wording for gestalt empires.** Only if the opening message says a hive or machine empire will be played: give that nation's own popups a variant (a `desc` with a trigger), drafts by small subagents, one read, two hours at most. Otherwise skip and list it as not done.

**Story gate:** 1.2 to 1.8 all pass on the build that will ship. Multiplayer sync cannot be tested tonight: as a static rule, no story effect that changes game state may depend on anything only one client knows.

## Phase 2: the whole mod

Order by what tomorrow's players will touch first. Fix what fails, smallest change first; regenerate generated files with their tools, never by hand; retest the case and rerun the self-test before each commit. A fix that cannot be verified in game before the freeze is reverted.

- **2.1 Regression baseline.** Self-test for a regular pair in both seats (the human as the Scholar, then as the Industrialist). Compare the counts with 2026-12-05 (55 PASS, 0 FAIL for the machine pairing; record the regular pairing's count). On a difference, repeat with the story switched off, as in preflight step 5.
- **2.2 Rehearsal of tomorrow's game.** A new game with the settings and empire types from the opening message, paired by debug. Play each seat by hand for the first ten years the way a new player would: read every popup, open every screen the mod touches, build, colonise, survive day 1. Note everything confusing, missing or wrong, even if it is not a bug.
- **2.3 Every clicked path, both seats.** Hover every tooltip and click every option, with `error.log` read after each: the handover decision (colonised, uncolonised, a system with no planet), the relic gift edict in both directions, the megastructure menu for both roles, the Head of Industry seat (dismiss, assign, death), the Industrialist's research screen (the block, bound options), the quarterly report (answered and left open), overdraft and the debt marker, the storage-full alert, a trade policy change, the wormhole, partner borders, the debug edicts. The fault found on 2026-12-05 (an option or decision that builds its partner reference inside its own effect, which the tooltip pass cannot see) can exist elsewhere: search for the pattern, then confirm in game.
- **2.4 Open items from the 24-hour run.** The hive Industrialist pairing on the current build. The one-month lag in the research line when a multiplier changes. The base game's research slowdowns copied to the partner. The parked text and tooltip fixes. Fix what is clear-cut and small; document the rest.
- **2.5 Long soak.** The candidate build (after 07:00, the frozen build), with the story as it will ship, crisis on, observer mode, fastest speed, to 2400 or as far as the time allows. It needs almost no attention: check `error.log` size, the yearly audit lines and the date every 30 minutes, and do desk work meanwhile. Edits made while the game runs do not reach it: record the commit each run started on.
- **2.6 Multiplayer smoke test, alone.** Host a private game from the multiplayer menu with the build, start it as the only human, run a few days, quit. It cannot pair (the pairing needs exactly two humans), but it shows that a hosted game starts and what checksum the lobby shows.
- **2.7 Spacing mod.** Three new games with tomorrow's galaxy settings: spacing statistics from `tools/spacing_stats.py`, no errors.
- **2.8 Other languages.** Only if the opening message names a language other than English for either player: check how the game shows the mod's text in that language and, if it shows raw keys, generate copies of the English text files for that language.

## Phase 3: freeze, final regression, pack, report

- **3.1 Freeze at 07:00.** Set the switches for the campaign (story per the gate, debug as in Parameters). Commit. Record the commit, the mod fingerprint and the main-menu checksum.
- **3.2 Final regression on exactly that build.** Load-time `error.log` empty; self-test in both seats; the switched state of the story checked once more; a 30-year soak. If something fails, revert the change that caused it and repeat. The build that passes is the build that ships.
- **3.3 Pack.** As on 2026-12-04 (`DESIGN.md`, "Second computer"): both built mods with their generated files, the two descriptors, and a sha256 manifest naming the commit, in `<userdata>/mod/stellaris_duo_transfer/stellaris_duo_pack.zip`. The descriptors in the pack must use a path relative to the user-data folder (`path="mod/stellaris_duo"`), so the partner edits nothing: prove on this computer that the game loads the mods from descriptors written that way. Add a plain install sheet for a person, not a session: where to unzip, how to add both mods to the playset, the game version, and the checksum the main menu must show.
- **3.4 Report.** `PREGAME_REPORT.md` in the repository (public: no names, no local paths) and the same in chat:
  - the build (commit, fingerprint, checksum, switches) and how the host and the partner install it;
  - what passed, what failed and was fixed, what could not be tested and why;
  - a first-hour guide for each seat, from the rehearsal in 2.2: what to build in the first months, and what the mod changes that a player used to the base game would not expect;
  - known issues with the workaround for each (for example: after a hot join, press Resync; rejoining needs a different player name);
  - what both players do if the game updates before 11:30 (both must run the version the build was tested on: say how to select it in Steam, after checking that the game offers it there);
  - how both players switch the story off if it misbehaves (the same one-line edit on both computers, before loading);
  - decisions taken without the user;
  - what to send back after the game for a post-mortem (`game.log`, `error.log`, the save).
- **3.5 Leave the computer ready.** Game closed. `settings.txt` restored. Say in the report whether `dlc_load.json` was restored or left with both mods on, and what the user has to click in the launcher to play.

## Morning fallback (the night did not finish)

For a session started after 08:00 PST with no report delivered. It has about 45 minutes and tests nothing new.

1. Read State and Log. Say in one line where the night stopped.
2. Pick the build:
   - a frozen build whose final regression passed: ship it;
   - no such build, but the Log shows for one commit a clean load, a self-test without a FAIL and a soak of at least 30 years, and no mod file has changed since: ship that commit. Set `@duo_switch_story = 0` on it unless the story gate passed, and only if unit 1.5 passed;
   - otherwise ship the mod files at `6db5a27`. Check that commit out into a separate folder (a git worktree), run the generators there, and pack from there. Do not move the working branch.
3. Start the game once on exactly those files: the main menu loads, load-time `error.log` is empty, a new game starts. Record the version and the checksum.
4. Pack (unit 3.3) and write a short report (unit 3.4): which build, why, what was and was not tested, how to install, known issues.
5. Leave the computer ready (unit 3.5).

## State

Not started. The merge of the story branch and the ascension texts were prepared in a cloud session on 2026-12-12 and have not been run in the game.

## Decisions taken without the user

None yet.

## Log

Newest entry last. One line per unit: clock time, unit, result, commit.

- 2026-12-12 (cloud session, no game). Story branch merged into the working branch; 36 ascension texts added; static review written to `data/story_static_review.md`; this runbook written.
- 2026-12-12 (cloud session, no game). The review found 4 items it calls definite and 11 probable, none checked against the base game. Phase 1 now says what to do with each. No story code was changed: every fix waits for the look-up in `_vanilla_ref`.
- 2026-12-12 (cloud session, no game). Queue added: the order and a time budget for every unit, with the rehearsal moved ahead of the story's detail work. Preflight step 8 added (every approval asked for while the user is present).
