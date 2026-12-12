# Pre-game report, 2026-12-12

## The build

| | |
| --- | --- |
| Commit | `c8ce454` (mod files unchanged since `c692d04`, 02:02) |
| Fingerprint (`tools/pack.py`) | `a79921fc2cc6336f`, 56 files |
| Game version | 4.6.2 (it was 4.6.1 until the last update; everything was regenerated and tested on 4.6.2) |
| Checksum on the main menu | **70df** |
| Story popups | **on**; they passed every test set for them |
| Debug log | on (`@duo_switch_debug = 1`), needed to diagnose the first real game |

## Installing

**Partner:** send `stellaris_duo_pack.zip` (in `mod/stellaris_duo_transfer/` on the host's computer). It holds a short sheet, `INSTALL_STELLARIS_DUO.txt`; follow it.

**Host:** the files are already unpacked, the same copy the partner gets. Only the launcher is left:

1. Open the launcher, Playsets. Create one that holds **only** "Stellaris Duo" and "Even Spacing", both switched on, and make it active. The playset used before also had another mod; with it on, the checksums differ and nobody can join.
2. Press Play.

**Both:** the bottom left of the main menu must say **v4.6.2 (70df)**. If it does not, stop and compare the steps. The pair forms only if exactly two people are in the game when it starts.

## The first hour

### Both seats

- **Agree on the roles before you start.** A window asks on the first day, and the first click decides for both.
- **The resources at the top belong to both of you.** Each of you sees the whole shared amount. At the start both screens say 400 minerals; if each of you spends 400, the pair is in debt on day 2. Agree on the first purchases aloud.
- **Minerals run short first.** In both rehearsals they ran out within the first year: the Scholar's consumer goods factories use about 80 a month. A short debt is not a disaster (a marker and a popup show it, and it is repaid from income), but a lasting one brings the base game's shortage penalties.
- The numbers at the top are stale on the first day and right from the first of February.
- The two capitals are joined by a wormhole.
- **Sign the defensive pact in the first days; the mod cannot do it for you.** One of you opens Contacts, picks the partner, then Diplomacy, and chooses **Establish Embassy**. The partner accepts. About a month later **Form Defensive Pact** is available; the partner accepts again. It costs no influence. Without it, nothing stops a war between the two of you: if one of you drops out and the computer takes over that empire, it can declare war on the other (this happened in a test).
- **Pick an Industrialist species that eats food.** The Industrialist makes the food for both. A rock species (Lithoid), a Thermophile or a machine empire grows none, so a Scholar whose people eat starves within months (seen in tests with a Lithoid and a Thermophile). Give such a species the Scholar's role. With such an Industrialist, the Scholar needs farms of its own or must buy food. The Knights of the Toxic God (habitat start) also ran out of food as the Industrialist within 18 months; as the Scholar they were fine.
- **Neither of you should pick the Starlit Citadel origin.** Its home system starts with a wormhole of its own, and the game then joins your pair's wormhole to that one instead of to your partner. You could not reach each other through it (seen in a test).
- **Broken Shackles is a hard start for the Industrialist:** energy and minerals for both were at zero after a year.
- Work outside your role yields 90% less. Trade is the exception: both roles make it at full strength.
- A technology one of you gets, the other gets too. Each of you gets a report every three months with what came over.

### The Scholar (research, unity, consumer goods; chooses the research for both)

- The technology screen offers nothing for the first month. Then pick one option per field at once; nobody else can.
- **Sell spare consumer goods.** The stockpile grows by 70 to 90 a month. On the market, 500 goods paid for 500 minerals in 2202. A monthly trade does the same without clicking. Or work fewer artisan jobs, which saves the minerals in the first place.
- Build research labs and city districts. A mine, a generator or a farm yields a tenth of what it yields your partner; leave those to them.
- Mining stations in space are not job output and yield in full, so your construction ship can help the pair from day one.
- You keep a Head of Research on the council.

### The Industrialist (energy, minerals, food, alloys)

- **Mining districts first.** Your capital has two extra districts of each basic kind.
- Your technology screen says "Select Research" with an empty list, and "up to -100 new options". That is the lock, not a fault: the Scholar researches for both. Your own options appear only for technologies tied to your path (your perks, traditions or ships).
- The Head of Research seat is your Head of Industry: every level adds 2% to job output, and levels 4, 8 and 10 allow more Dyson Swarms and Arc Furnaces and build megastructures faster.
- Keep energy and food above zero for two empires, and alloys for both fleets.

### Later

- **After you reform your government, fill the council again.** In 4.6.2 the base game empties every council seat except the ruler's when you change a civic, ethic or authority (checked without any mod). Expect it at the third civic. Open the council, click the open seat, choose the post, appoint a leader, repeat for the next seat. The Industrialist must bring back the Head of Industry this way; the mod does not do it for a human player.
- To give a system to your partner: open a planet in it, Decisions, "Duo: Hand Over System". The whole system goes: starbase, colonies, megastructures.
- To give a relic: Policies and Edicts, "Duo: Gift a Relic".
- Dyson Spheres, Dyson Swarms, Arc Furnaces and Matter Decompressors can only be built by the Industrialist; Science Nexus, Mega Art Installation and Synaptic Lathe only by the Scholar. Repairing a ruin is open to both. What they make goes to both of you, whoever owns them.
- **The Dyson Sphere is the last upgrade of a Dyson Swarm,** in a system without colonies (base game, with the Machine Age DLC). **The Industrialist should take the Galactic Wonders ascension perk:** the Dyson Sphere and the Matter Decompressor need it, and a perk and its technologies are not shared.

## What was tested

All on 4.6.2, in single player with a computer-run partner, unless noted.

| Area | Result |
| --- | --- |
| Self-test, both seats, regular empires | pass (55 checks, 3 not applicable) |
| Self-test, hive Industrialist | pass (56 checks, 2 not applicable) |
| Two rehearsals, one per seat: two years by hand, then to year 10 | pass; two faults found and fixed (below) |
| Handover, relic gift, megastructure menus, Head of Industry, debt marker, trade policy, storage alert, wormhole, quarterly report | pass, clicked in game |
| Story: every detector, save and load, switched off, pair end, 50 years unattended | pass |
| Story popups read in game | all 168: titles, pictures, texts, names and buttons in place |
| Hosted game, private lobby, one player | starts and runs, lobby shows the same checksum as the main menu |
| Final regression on the frozen build | pass: empty error log at load, self-test with 0 failures in both seats (56 and 55 checks passed), 30 years unattended with 583,131 ledger checks and 0 mismatches |
| Long soak | 2200 to 2415, 4,177,139 ledger checks, 1 mismatch (one day in 2398, at most 125 units of a full gas store lost), no technology missed. No end-game crisis arrived |
| Thermophile megacorporation with the Evolutionary Predators origin, both roles | pass: self-test with 0 failures; as the Industrialist it grows no food (see above) |

| Self-test on other origins | Necrophage and Broken Shackles as Industrialist: pass, 0 failures. Knights of the Toxic God: Scholar 0 failures; Industrialist 1, because a hostile fleet destroyed the outpost of the test's own colony system, not a mod fault. Ocean Paradise as Industrialist: 1, because the computer partner had drawn Starlit Citadel (see above) |
| Megastructures | pass. Dyson Swarm built and upgraded to its last stage by hand, the Dyson Sphere offered next. Finished Dyson Sphere, Matter Decompressor, Science Nexus and Mega Art Installation, placed by a test command, raised the shared income for both (energy 22 to about 3,810, minerals -14 to 1,990, unity 15 to 415, physics research 38 to 341). Each role's build menu lists only its own. A Dyson Sphere given away with its system kept paying into the shared store. Three yearly ledger checks with them: 0 mismatches |

### Found and fixed during the night

- A computer-run partner could declare a rivalry, which closed its borders to you. The mod now ends it every month.
- The defensive pact could not be signed at the start, for lack of trust. The pair now starts with 30.
- Several story detectors did not check that both partners exist, and one named the partner as the first alien contact. Fixed.

### Not tested

- **Two real players with the new story popups.** Nobody was there to join. The last two-player test was on an older build without them. If the story causes trouble, switch it off (below).
- Megastructures built at normal speed and cost by two real players. Ring Worlds were only seen in the menu; the Synaptic Lathe was not tried.
- Your actual empires: the origins and civics were not known. Regular empires of both kinds were tested.
- The end of the pair with two real players.
- The end-game crisis arriving by itself in a long game (its popups were tested by causing it).

## Known issues

| Issue | What to do |
| --- | --- |
| **Even Spacing does nothing in a hosted game.** The lobby's Empire Placement setting never reaches the game, with any of its four options. It works in single player only. | Nothing; it is harmless. Keep it on: everything was tested with it, and both checksums must match. Empires may start close together. |
| With the Starlit Citadel origin on either side, the pair's wormhole leads to the wrong place. | Pick another origin. To be fixed after this game. |
| After someone joins a running game, the two computers can drift apart. | Press Resync. |
| A player who lost the connection cannot get back in under the same name. | Change the player name in the multiplayer menu, then join. |
| When a player drops, the host sees "Player Lost". | "Continue" unpauses the game; wait for your partner first. |
| If one partner is destroyed or leaves for good, the survivor keeps the role and the research lock. | As designed for now. |
| A story milestone reached while a player is disconnected shows that player no popup later. | None needed. |
| The handover decision appears a few days after a colony is founded. It does not work towards a nomadic empire. | Wait a few days. |
| The research share follows a change with one month's delay. | None needed. |
| A government reform empties the council (base game, also without the mod). | Choose the posts and appoint the leaders again; see "Later" above. If the computer runs the Industrialist at that moment, `error.log` gets one line about a council position; harmless. |
| Five late technologies stop at level 5: building cost, building time, naval capacity, command limit, starbase capacity. The Industrialist gets level 1 but not levels 2 to 5. Endless technologies are shared at every level. | Matters only very late (about 2395 in the long test). To be fixed after this game. |
| The Industrialist sees "up to -100 new options" on the technology screen. | That is the lock. |

## If something goes wrong

- **Switch the story off:** on both computers, set `@duo_switch_story = 0` in `stellaris_duo/common/scripted_variables/duo_tunables.txt` and restart the game before loading the save. The checksums change, but stay equal to each other.
- **The game updates before you start:** if the main menu no longer says 4.6.2, do not play on the new version: some mod files replace base-game files and no longer match. Both of you: Steam, right-click Stellaris, Properties, Betas, and pick 4.6.2 if the list has it (older versions are usually offered there; not checked for 4.6.2). If it is not there, postpone; the mod has to be rebuilt.
- **Send back:** `logs/game.log` and `logs/error.log` from both computers, copied before the game is started again (a restart overwrites them), and the latest save.

## Decisions taken without you

- The self-test edict is gone from the build, so nobody can click it in a real game. The "Print the Pair's State" edict stays; it only writes to the log.
- A rivalry between the partners is ended every month, and the pair starts with 30 trust. Both came from faults found during the night.
- Story texts and first-contact checks were corrected so that the partner is never treated as a stranger.
- Even Spacing stays in the build although it does nothing in a hosted game.
- The debug log stays on for this first game.

## Going back to the development copy

The game now loads the mods from `mod/stellaris_duo` and `mod/even_spacing`. To load them from the repository again, copy `stellaris_duo.mod.dev_copy.bak` and `even_spacing.mod.dev_copy.bak` from `_duo_backup/` to `mod/`, drop the `.dev_copy.bak` ending, and restart the launcher.
