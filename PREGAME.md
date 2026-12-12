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
| After 08:30 | Testing only, on the frozen build: the long soak (unit 2.5), then more click paths. No mod changes. Add the findings to the report as known issues, then close down by 11:00 (queue row 10), half an hour before the game. |

If the opening message gives a different game start, shift every time by the same amount. If the run starts late, shorten the budgets in the queue, never the final regression.

## Queue

The phases below describe the units. This table sets their order and how long each may take. The order puts first what tomorrow's game depends on: a build that loads, a proven way to ship without the story, and a rehearsal of the first years.

| Order | Units | Budget | Why here |
| --- | --- | --- | --- |
| 1 | 1.1, 1.2, and the self-test edict taken out (Parameters, "Debug") | 45 min | Nothing else counts until the files that will ship load without an error. |
| 2 | 1.5 | 15 min | Proves the fallback early: the mod with the story switched off. |
| 3 | 2.1 (the other seat), 2.2 | 100 min | The rehearsal shows what the players meet first, in the core and in the story, while a core fix is still allowed. Play it with the story on. |
| 4 | 1.8 | 30 min, unattended | A hook with a wrong scope writes error lines for every empire in the galaxy; a soak shows that at once. Do desk work while it runs. (On 2026-12-05 a 55-year soak took about 30 minutes.) |
| 5 | 1.4, 1.6, 1.7 | 90 min | The story's own logic. |
| 6 | 2.3, 2.4 | 90 min | Clicked paths, then the open items. |
| 7 | 1.3, the first list only | 30 min | Looks only; the texts were already checked without the game. |
| 8 | 2.6, 2.7 | 30 min | The only check tonight that a hosted game starts and that the spacing mod works with tomorrow's galaxy settings. |
| 9 | 2.5 | What is left before the freeze, then after 08:30 | No time before the freeze is acceptable: the final regression has its own soak. |
| 10 | Close down | 10:45 to 11:00 | Stop the soak, add its findings to the report, commit and push, then unit 3.5. |

When a budget runs out, write down what is left and move on. Come back to it only when the later rows are done. If time is short, shorten row 6 and list in the report what was not clicked; do not drop rows 7 and 8. A unit that has not passed counts as failed for the story gate. Units 1.9 and 2.8 apply only if the opening message calls for them; they come after row 6.

## Parameters

| Parameter | Value |
| --- | --- |
| Tomorrow's game | From the opening message ("Answers"). Default if blank: two regular empires, both players' language English, no other mods, the host is this computer. |
| Story popups | Ship switched on only if the story gate below passes. Otherwise ship with `@duo_switch_story = 0`, and only if the switched-off check passes; if that fails too, take the three story files out of the build. |
| Decisions | Nobody answers during the run. Take the option that changes tested behaviour least, and list it under "Decisions taken without the user". Never change a design decision in `DESIGN.md`. Bug fixes only: no balance changes, no new features. |
| Fallback build | The last build that passed the long soaks is the mod files at commit `6db5a27` (2026-12-05). Since then the repository gained only the three story files and four lines in `duo_tunables.txt` (the story switch); the generators did not change. Use the fallback in two cases. At 07:00, if the candidate has an open fault in the core: freeze the `6db5a27` mod files instead and run the final regression on them. At 08:15, if the final regression still fails: ship the `6db5a27` mod files after a short check (the game loads them with an empty `error.log`, a new game starts, the checksum is recorded). To get them: `git restore --source=6db5a27 --staged --worktree -- stellaris_duo even_spacing` (this also removes the story files), run the generators, commit. That build still shows the self-test edict, so the report must tell both players not to click it. Say at the top of the report that the fallback shipped. |
| Pair end | From the opening message. Default: leave as built (the survivor keeps its role and its research lock) and list it in the report. |
| Debug | The shipped build keeps `@duo_switch_debug = 1` (the tested configuration, and its log lines are needed to diagnose the first real game). The self-test edict must not be clickable in a real campaign, because the self-test changes the game. Take it out of the build: comment out the `duo_debug_selftest` block in `common/edicts/duo_edicts.txt` (nothing else refers to it, and the console command `event duo_debug.20` still runs the self-test in single player). Do this in row 1 of the queue, so that everything after it is tested as it ships, and check in game that the edict is gone and the print-state edict is still there. List it under "Decisions taken without the user". For the first real game only, this departs from `DESIGN.md`, which switches debug logging and debug actions off in a campaign build. |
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

1. In `<userdata>/mod/_duo_repo`, run `git status` first. If tracked files are modified (the local `run_state.json` may be), stash them with `git stash`, never discard them, and say what was stashed. Then `git pull --rebase`; this file is present; the merge of the story branch is in the history.
2. Regenerate what is not in git, from the repository root: `python -I tools/gen_vanilla_overrides.py <userdata>/_vanilla_ref <install> .` and `python -I tools/gen_even_spacing.py <userdata>/_vanilla_ref .` (default options). Back up `dlc_load.json` and `settings.txt` to `_duo_backup/`.
3. Ask for game control. Start the game with both mods. Record the version and the main-menu checksum. If the version is not 4.6.1, log it, re-copy `_vanilla_ref` from the install folder, regenerate, and test on the new version: the players will be on it too. On a new version, also rerun every generator in `tools/` whose output is in git, read the diff, and treat any change as a change to the core.
4. Load-time `error.log`: compare with the last recorded baseline (empty on 2026-12-05). Every new line is a defect to fix first.
5. Start a new single-player game through the menus, pair with the debug command, run the self-test (`duo_debug.20`). Record the PASS, FAIL and SKIPPED counts. The reference for a regular pair is 53 to 55 PASS, 0 FAIL and up to 3 SKIPPED (2026-12-05); only a FAIL counts as a difference. On a FAIL, repeat once with `@duo_switch_story = 0`: that tells a story fault from a core fault. Relaunch the game before every self-test: within one game session the game does not write a log line that repeats an earlier one, so a second self-test looks incomplete. The self-test plants one line in `error.log` (a scientist refused by the Head of Industry seat) and one audit mismatch; both are expected, and so are story popups during the self-test (see phase 1).
6. Commit and push a one-line log entry. If the push fails, say so now, while the user can fix it.
7. Create a heartbeat for this session with its cron tool (the 24-hour run used one, hourly at :13), every 30 minutes if it allows that, else hourly: "Pre-game run heartbeat. If the game is running, take one screenshot of its window (keeps game control alive). Read State in PREGAME.md and continue the queue. After the close-down at 11:00 PST, only answer." Delete it when the user returns.
8. **Ask for everything now.** Before telling the user to leave, do once each kind of action the night needs, so that every approval is asked for while someone can give it: run a generator script, read one file in the install folder (once directly and once from a small subagent), write a file in the mod folder and one in `stellaris_duo_transfer`, type a command into the game console, force-close the game and start it again, then take a screenshot and click in the game. If one of these asks for approval, tell the user that the night needs it again, so they can allow it for the whole session.

## Phase 1: story popups

The story branch was merged on 2026-12-12 without a game run. The 36 ascension popups (1410 to 1493) received text the same day.

`data/story_static_review.md` is a review of the story code made from the repository alone. Its author could not look anything up in the base game; the session that wrote the story code could. Treat it as a list of things to check, and apply a patch from it only where unit 1.1 says so.

In games used for units 1.3 to 1.7 and for the rehearsal (2.2), pair with `duo_debug.1` or `duo_debug.2`, never with a command that runs the self-test. The self-test raises the Head of Industry to level 10, hands a system over and creates debt, so it uses up three story milestones and shows their popups.

Units:

- **1.1 Static, no game (a subagent can do the look-ups while a first load of the unpatched files runs; unit 1.2 counts only for a load made after every edit of 1.1 is in).** Work through the review against `_vanilla_ref` (for a folder that was not copied, the install folder, read only) and the game's script documentation:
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
- **1.3 Popups render.** Each popup goes to one seat only (even ids to the Scholar, odd ids to the Industrialist), so open it in that seat, from the console (`event duo_story.<id>`, typed one at a time). `data/story_popups.md` lists every popup with its seat, its picture, the saved targets its text names, its text variants and the hidden event that sends it (regenerate it with `tools/gen_story_table.py` after a change). The check without the game already proved that no text key is missing, so the game is needed for the picture, the names and the layout. First open the 29 popups listed under "Open these first" in that file: together they show every picture, every saved target (set the targets first) and every set of text variants (open such a popup once with each variant: a world taken and a world destroyed; each crisis). The rest, in id order, belongs to the testing time after 08:30. For each: a title, a picture, a body that fits and an option, no raw key, no empty name, and no new `error.log` line. Fix texts that contradict the game state they appear in.
- **1.4 Every detector fires once.** For each milestone that can be reached in single player, cause it (console and debug effects are fine) and check: one popup for the human partner, none for the AI, the milestone's flag set, a second trigger does nothing. Cover at least: the Pact, first contact, first war, handover, shared debt, the three knowledge steps and the first repeatable, Head of Industry levels, megastructure, city world, a world taken and a world destroyed, federation, an ascension path for each role, the fallen empire, the crisis arriving and defeated. If the opening message names tomorrow's origins, start one game with each and read the first three months of `game.log`: an ascension line there means the origin starts on a path, and its popup needs a guard. Settle each `PROBE` note in the file and replace it with what was found.
- **1.5 Switched off.** With `@duo_switch_story = 0`: a new game runs five years with no story flag, popup or log line, and no story variable other than the switch reading `duo_sw_story`.
- **1.6 Pair end.** After the pair-end test (`duo_debug.90`), two more game years add no `error.log` line and no story popup. That test ends the pair with both partners alive, so also run the case it cannot show: in a fresh paired game, destroy the AI partner from the console and run two months. No story event may write to `error.log`, neither in the days before the monthly check ends the pair nor after.
- **1.7 Save and load.** Save after several milestones, quit, load: no popup fires again and the stretch routers still pick the right text.
- **1.8 Soak.** At least fifty years in observer mode at the fastest speed with the story on (let it run on while desk work remains): no `error.log` line from the mod, clean yearly audits, each milestone line at most once in `game.log` (the ascension line: once per path and nation). Both partners are AI in observer mode, so no popup is sent and only the log lines count.
- **1.9 Wording for gestalt empires.** Only if the opening message says a hive or machine empire will be played: give that nation's own popups a variant (a `desc` with a trigger), drafts by small subagents, one read, two hours at most. Otherwise skip and list it as not done.

**Story gate:** each of units 1.2 to 1.8 has passed at least once (for 1.3, the first list is enough); every story change made after a unit passed has had that unit's case tested again; and the final regression (3.2), run with the story on, passes on the frozen build. Its soak stands in for 1.8 and its load check for 1.2. Multiplayer sync cannot be tested tonight: as a static rule, no story effect that changes game state may depend on anything only one client knows.

## Phase 2: the whole mod

Order by what tomorrow's players will touch first. Fix what fails, smallest change first; regenerate generated files with their tools, never by hand; retest the case and rerun the self-test before each commit. A fix that cannot be verified in game before the freeze is reverted.

- **2.1 Regression baseline.** Self-test for a regular pair in both seats (the human as the Scholar, then as the Industrialist), with a relaunch before each. The reference, and what counts as a difference, are in preflight step 5.
- **2.2 Rehearsal of tomorrow's game.** A new game with the settings and empire types from the opening message, paired with `duo_debug.1` or `duo_debug.2`. In each seat, play the first two years by hand at normal speed the way a new player would: read every popup, open every screen the mod touches, build, colonise, survive day 1. Then run to year 10 at the fastest speed, stopping for every popup and alert. Read `error.log` and `game.log` at the end of each seat. Note everything confusing, missing or wrong, even if it is not a bug.
- **2.3 Every clicked path, both seats.** Hover every tooltip and click every option, with `error.log` read after each: the handover decision (colonised, uncolonised, a system with no planet), the relic gift edict in both directions, the megastructure menu for both roles, the Head of Industry seat (dismiss, assign, death), the Industrialist's research screen (the block, bound options), the quarterly report (answered and left open), overdraft and the debt marker, the storage-full alert, a trade policy change, the wormhole, partner borders, the debug edicts. The fault found on 2026-12-05 (an option or decision that builds its partner reference inside its own effect, which the tooltip pass cannot see) can exist elsewhere: search for the pattern, then confirm in game.
- **2.4 Open items from the 24-hour run.** The hive Industrialist pairing on the current build. The one-month lag in the research line when a multiplier changes. The base game's research slowdowns copied to the partner. The parked text and tooltip fixes. Fix what is clear-cut and small; document the rest.
- **2.5 Long soak.** The candidate build (after 07:00, the frozen build), with the story as it will ship, crisis on, observer mode, fastest speed, to 2400 or as far as the time allows. It needs almost no attention: check `error.log` size, the yearly audit lines and the date every 30 minutes, and do desk work meanwhile. Edits made while the game runs do not reach it: record the commit each run started on.
- **2.6 Multiplayer smoke test, alone.** Host a private game from the multiplayer menu with the build, start it as the only human, run a few days, quit. It cannot pair (the pairing needs exactly two humans), but it shows that a hosted game starts and what checksum the lobby shows.
- **2.7 Spacing mod.** Three new games with tomorrow's galaxy settings: spacing statistics from `tools/spacing_stats.py`, no errors.
- **2.8 Other languages.** Only if the opening message names a language other than English for either player: check how the game shows the mod's text in that language and, if it shows raw keys, generate copies of the English text files for that language.

## Phase 3: freeze, final regression, pack, report

- **3.1 Freeze at 07:00.** Set the switches for the campaign (story per the gate, debug as in Parameters). Commit. Record the commit, the mod fingerprint and the main-menu checksum.
- **3.2 Final regression on exactly that build.** Load-time `error.log` empty; self-test in both seats, from the console; the self-test edict absent and the print-state edict present; the story in the state it ships in (one new paired game: the Pact popup shows if the story is on, nothing shows if it is off); a 30-year soak with the story as it ships. If something fails, revert the change that caused it and repeat. The build that passes is the build that ships.
- **3.3 Pack.** As on 2026-12-04 (`DESIGN.md`, "Second computer"): both built mods with their generated files, the two descriptors, and a sha256 manifest naming the commit, in `<userdata>/mod/stellaris_duo_transfer/stellaris_duo_pack.zip`. The descriptors in the pack must use a path relative to the user-data folder (`path="mod/stellaris_duo"`), so the partner edits nothing: prove on this computer that the game loads the mods from descriptors written that way. Add a plain install sheet for a person, not a session: where to unzip, how to add both mods to the playset, the game version, and the checksum the main menu must show. After the proof, this computer plays from the same unpacked copy as the partner: back up the old descriptors to `_duo_backup/`, leave one descriptor per mod (pointing at the unpacked folder with the relative path), start the game once and check that the main-menu checksum is the one recorded at the freeze. A different checksum means the pack is wrong: fix the pack, not the checksum. Say in the report how to switch back to the development copy.
- **3.4 Report.** `PREGAME_REPORT.md` in the repository (public: no names, no local paths) and the same in chat:
  - the build (commit, fingerprint, checksum, switches) and how the host and the partner install it;
  - what passed, what failed and was fixed, what could not be tested and why;
  - a first-hour guide for each seat, from the rehearsal in 2.2: what to build in the first months, and what the mod changes that a player used to the base game would not expect;
  - known issues with the workaround for each (for example: after a hot join, press Resync; rejoining needs a different player name);
  - what both players do if the game updates before 11:30 (both must run the version the build was tested on: say how to select it in Steam, after checking that the game offers it there);
  - how both players switch the story off if it misbehaves (the same one-line edit on both computers, before loading);
  - decisions taken without the user;
  - what to send back after the game for a post-mortem (`game.log`, `error.log`, the save).
- **3.5 Leave the computer ready, at 11:00 at the latest (queue row 10).** Game closed. `settings.txt` restored. Say in the report whether `dlc_load.json` was restored or left with both mods on, and what the user has to click in the launcher to play.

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

**2026-12-12 09:44 PST: Frozen, packed, reported. Computer free by 11:30 (user, 09:32). Testing: other origins and species in both roles (self-test, then two years); no mod changes; game closed by 11:20 (3.5)** The game is 4.6.2. How to work: start `stellaris.exe` directly, game control needs the app `stellaris.exe` (not the Steam entry), the console takes one typed character at a time, but `run mod/stellaris_duo_x/a.txt` runs a file of commands. Read `error.log` by its header lines only (the rest is scope dumps).

## Decisions taken without the user

- The self-test edict is out of the build (the runbook asked for it); the print-state edict stays.
- Partner access now also ends a rivalry between the partners, every month: an AI-run partner had declared one, which closed its borders.
- The pair starts with 30 trust in each other, so that the defensive pact the players are meant to sign can be signed (it needs an embassy and 20 trust).
- The debug pairing prefers a settled empire as the stand-in partner. No effect on a real game.
- Story texts name the partner through a scripted name; the first-contact detectors read either side.
- The spacing mod has no effect in hosted games. Not changed (a new placement rule would be a new, untested feature); it stays in the build because every test ran with it.

## Log

Newest entry last. One line per unit: clock time, unit, result, commit.

- 2026-12-12 (cloud session, no game). Story branch merged into the working branch; 36 ascension texts added; static review written to `data/story_static_review.md`; this runbook written.
- 2026-12-12 (cloud session, no game). The review found 4 items it calls definite and 11 probable, none checked against the base game. Phase 1 now says what to do with each. No story code was changed: every fix waits for the look-up in `_vanilla_ref`.
- 2026-12-12 (cloud session, no game). Queue added: the order and a time budget for every unit, with the rehearsal moved ahead of the story's detail work. Preflight step 8 added (every approval asked for while the user is present).
- 2026-12-12 (cloud session, no game). A second reader went through this file cold and found 12 gaps; fixed here: the heartbeat no longer stops the run at 08:30, the story gate can be met, the generator commands carry their arguments, the self-test edict is taken out instead of switched, the fallback gets a check before it ships, and the run ends with a close-down at 11:00.
- 2026-12-11 23:30 PST, preflight 1 to 4. Pull clean (nothing to stash), story merge in the history. The game is **4.6.2**, not 4.6.1: reference folder copied again (old one kept in the backup folder), all generators rerun. No mod file changed; only line references in `data/bound_techs.csv`. Loads with both mods and the story: `error.log` empty, menu checksum 7711. Commit before this one: a0524b2.
- 2026-12-11 23:41 PST, preflight 5 to 8. Self-test with a settled regular partner: 55 PASS, 0 FAIL, 3 SKIPPED, no mod line in `error.log`. A first run had 2 FAIL (both handover checks) because the stand-in was a nomadic empire, which cannot take over a planet colony: the debug pairing now prefers a settled one. The self-test edict is taken out. Heartbeat every 30 minutes. Every kind of action of step 8 was done once. Looked up: the base game uses `carrier_event` with the three colony and planet hooks (D1: keep), and all 18 hooks have the scopes the story assumes (P1 to P3: no change). Seen: the first-contact popup fires for the partner at the pairing (P4: to patch).
- 2026-12-11 23:48 PST, units 1.1, 1.2 and 1.5 done. 1.1: D1 keep (`carrier_event` is what the base game uses); D3 applied (23 guards); P4 applied and confirmed needed; P1 to P3 no change (all hooks match); P5 no change (the crisis countries are only made at the real arrival); every token and picture of list 5B exists in 4.6.2. 1.2: load-time `error.log` empty. 1.5: with the switch at 0, five years (one as the player, the rest in observer mode) wrote no story line, and the save holds only `duo_sw_story`; `error.log` empty the whole run.
- 2026-12-11 23:53 PST, unit 2.1 done. Self-test as the Industrialist (`duo_debug.5`): 55 PASS, 0 FAIL, 3 SKIPPED; as the Scholar the preflight run stands (same core). `error.log`: only the planted scientist line. No first-contact popup at the pairing any more.
- 2026-12-12 00:18 PST, unit 2.2, mostly done. Both seats played from the role popup, the first two years by hand, then the Scholar to 2210 and the Industrialist to 2205 (the rest of that seat follows in unit 2.3): no error line from the mod, every yearly audit 0 mismatches. Fixed: story popups said "Unidentified Empire" to the partner who had not met that empire yet; they now say "the <species> empire" (new scripted text, both cases checked in game; commit 09e3142). The popup table named the wrong seat for popups with a text per stretch: fixed. For the report: the pair's minerals run short in the first year (both treasuries show the same 400, so both can spend it), and the Scholar's spare consumer goods sell well on the market.
- 2026-12-12 01:04 PST, unit 1.8 passes. Observer mode with the story on, 2200 to 2250 on commit 09e3142: every yearly audit 0 mismatches (972,024 checks), no missed mirrored tech, each milestone line once (Pact, fallen empire, first contact, Head of Industry level 4, 75 techs); error.log 17 kB, vanilla lines only (nomad start and missions, pirates, a lost fleet). The Head of Industry level read in country scope was 4 when the level-4 line came, as the tiers read it. Pack script and install sheet drafted.
- 2026-12-12 01:31 PST, units 1.4, 1.6, 1.7 done. 1.4: in both seats every milestone of the list fired once, with one popup for the human partner and none for the AI; repeats I forced (contact, crisis, megastructure, city world, lost world) sent nothing. Fixed: a first contact or a fallen empire completed by the other side showed no popup, because the game fires that hook once with the other side as its scope (both detectors now read either side; seen working in both directions; commit ce6a77a). Open notes in the story file settled; not tried: a world killed by a colossus, a world released to a new subject, a Custodian voted in (set from the console here). 1.7: saved after 18 milestones, restarted, loaded: forced repeats sent nothing, and the debt popup picked the text for the stretch (167 techs: one text; 300 techs: another). 1.6: pair end with both alive, then almost three years with milestones forced: no popup, error.log empty; partner destroyed in a fresh game: the pair ended on the next month's check, no story line in error.log before or after.
- 2026-12-12 02:01 PST, unit 2.3, Industrialist seat done. Clicked: handover (colonised, uncolonised, no planets; the capital refuses), relic gift, print edict, megastructure menu (Arc Furnace, Dyson Swarm, Dyson Sphere, Matter Decompressor, Sentry Array offered; Science Nexus and Art Installation absent; an Arc Furnace built, its popup right), Head of Industry seat (filled, dead, refilled), research screen, reports (answered, left open across a load), storage alert, trade policy change, overdraft with marker, popup and repayment, wormhole trip to the partner's home. Run to the end of 2209: 9 audits, 0 mismatches. Two faults found and fixed: an AI partner declared rivalry, which closes the borders whatever the script says (now ended every month, b8631d6; seen working), and later war, because no defensive pact was signed. The pact could not be signed on day 1 as the design asks: the game wants an embassy and 20 trust first. The pair now starts with 30 trust (c692d04); the embassy stays a click. The pact, signed for the first time in a test, costs no influence. Must go in the report: sign the pact in the first months.
- 2026-12-12 02:13 PST, units 2.3 and 2.4 done. Scholar seat clicked on the new build: embassy, then the pact (no missing condition with the 30 trust); handover of a colonised system with its popup; relic gift to the Industrialist; print edict; megastructure menu (Science Nexus, Art Installation, Sentry Array offered, no industrial ones); trade policy change; one year on, audit clean, no mod error line. A Lithoid Industrialist grew no food and the pair starved: goes in the report, not a fault. 2.4: hive Industrialist (duo_debug.61) 56 PASS, 0 FAIL, 2 SKIPPED, three audits clean, seat renamed Industrial Node, popups right. Documented, not changed: the research line follows a multiplier one month late; the base game's research slowdowns are copied to the partner; the '-100 options' text; the Head of Industry's base-game description; the debt marker names no amount. Not clicked: the Scholar's storage alert (same text and code as the other seat) and dismissing the Head of Industry by button (replaced and dead were tried).
- 2026-12-12 02:17 PST, unit 1.3 done: the 29 first-list popups opened on the Scholar's seat, plus 3210 for each of the four crises and 24101 for a world taken and a world destroyed: each has a title, a picture, a fitting body and an option, and the names are filled in. 15202 (megastructure) and 27102 (federation) showed an empty name only because no such object existed in the test game (the error lines are those two names); both showed the real name in unit 1.4. No text changed. The rest of the popups follow after 08:30.
- 2026-12-12 02:43 PST, units 2.6 and 2.7 done. 2.6: a private hosted game starts, runs (2200.01.01 to 02.26) and shows checksum 70df in the lobby, as on the main menu; no error line from the mods. 2.7: single player on 4.6.2 still places empires on the clusters, but none of seven hosted games did, with any of the four placement options (every save says clustered=no). Harmless, not changed, documented in the readme, DESIGN.md, data/spacing_results.md and the report. The lobby is back on Ring and Clusters as found.
- 2026-12-12 03:21 PST, unit 2.5 under way: 2200 to 2256, 1,088,001 checks, 0 mismatches, no missed mirrored tech, no error line from the mod; story lines once each (Pact, debt, fallen empire, first contact, Head of Industry level 4, 75 techs, federation, war). Static multiplayer rule for the story checked: no DLC or local checks, every popup option only closes the window. Pack dry run: 60 files, relative paths, no local names.
- 2026-12-12 04:36 PST, unit 2.5, first part: 2200 to 2303, 2,001,077 checks, 0 mismatches, no missed mirrored tech. One error line from the mod, at 2303.1.1: duo_fill_hoi_seat met an Industrialist without council seats. Cause: the AI had just reformed its government for a third civic, which empties the council; by 2303.07 it was full again, Head of Industry included. Checked from the Industrialist's seat as a human: after a reform only the ruler is left, the posts can be chosen again by hand, and the seat keeps the name Head of Industry. The same happens unpaired and with no mod at all (checksum 9281): base game. No change to the mod; advice added to the report. The line can only come when the AI runs the Industrialist.
- 2026-12-12 06:52 PST, 3.1 done, ahead of 07:00 because nothing was left to change. Long soak 2.5 stopped at 2367: 3,244,596 checks, 0 mismatches, no missed mirrored tech; mod error lines: the one explained above; the end-game crisis had not arrived. 3.2 so far: load-time error.log empty at three starts; self-test Scholar 56 PASS, 0 FAIL, 2 SKIPPED, Industrialist 55 PASS, 0 FAIL, 3 SKIPPED; Pact notice and first story popup shown; edict list has the relic gift and print-state, no self-test.
- 2026-12-12 07:10 PST, 3.2 pass: 30-year soak to 2230, 583,131 checks, 0 mismatches, base-game error lines only. Story gate passed, the story ships on. 3.3 done: stellaris_duo_pack.zip built from c8ce454 (fingerprint a79921fc2cc6336f), unpacked beside the repository, hashes match the manifest; the game loads both mods from the relative-path descriptors with checksum 70df and an empty error.log, and a paired game starts. The old descriptors are in _duo_backup/*.dev_copy.bak, the old pack is renamed. 3.4: PREGAME_REPORT.md written.
- 2026-12-12 07:19 PST, 1.3 rest: the other 139 popups read in the game (55 Scholar, 84 Industrialist, in groups of twelve with their targets set). Titles, pictures, texts, options and names in place. The great work's and the federation's names were empty in the Scholar's test game only because it had neither; both are saved by the one event that sends those popups, and showed with the targets set. All 168 popups have now been read in the game.
- 2026-12-12 07:25 PST, 2.3 rest, done. Industrialist: Head of Industry dismissed from the leader list; the seat stays empty under its name, offers officials only, and holds a new one a year later. Scholar: storage alert with the mod's text (energy 25000/25000, goods and alloys 15000/15000), click opens the market. No mod error line.
- 2026-12-12 08:45 PST, 2.5, third part, 2367 to 2399: first ledger mismatch, one in 3,866,291 checks: 2398.9.26, exotic_gases, ledger 32500, auditor 32625.09839, not on a payday. The ledger capped a full pool at the combined storage; the auditor reads the storage after the write and did not cap, so the storage read differently within the same event, probably because it rose that day (not proven). Loss at most 125 units of a full stock, reset the next day, clean since. Not changed (freeze).
- 2026-12-12 09:32 PST, User's answer at 09:32: no empires chosen yet, keep going to 11:30. 2.5 at 2415: 4,177,139 checks, still the one mismatch, no mod error line, no end-game crisis.
- 2026-12-12 09:44 PST, 2.5 ended at 2415 (4,177,139 checks, 1 mismatch). Thermophile megacorporation, Evolutionary Predators: Scholar 55 PASS, 0 FAIL, 3 SKIPPED, 3 yearly audits clean; Industrialist 55 PASS, 0 FAIL, 3 SKIPPED, but it grows no food and the pool ran dry in 2200.07. The user asked about a repeatable level in a report: planted by the self-test on day 1; 1,974 reports of the unattended games show none early. Found while checking: tools/gen_mirror.py calls only levels = -1 repeatable, so the five techs with levels = 5 go the ordinary route and levels 2 to 5 never reach the Industrialist (shown live with tech_repeatable_naval_cap: Scholar 3 levels, Industrialist 1). Late game only; not changed (freeze); to fix after the game, with a catch-up for missed levels.
