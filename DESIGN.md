# Stellaris Duo — design spec

- **Status:** build steps 1 (core link), 2 (treasury), 3 (day-1 setup) and 4 (extras) are built and tested solo on the game computer (2026-12-03): `stellaris_duo/`, see "Build notes (step 1)" to "Build notes (step 4)" below. Step 0, the hook check, is in `HOOKS.md`; sections revised from it are marked "Hook check:". Points that come back to the user are collected in `OVERNIGHT.md` under "Parked for the user".
- **Last updated:** 2026-12-03, after the hook check.
- **Target game version:** Stellaris 4.6.x (4.6.1 is live as of 2026-12-02). The game version is pinned per campaign and the mod is updated between campaigns.
- **DLC:** the host owns everything except Willpower.
- **Other mods in the playset:** none.
- **Usual game settings:** medium galaxy, varying shapes, default numbers of AI empires, fallen empires and marauders, no advanced starts.

This repo will hold two mods: **Stellaris Duo** (the linked-empires mod) and a separate **even spacing** mod.

## Concept

Two human players run two separate empires that are permanently linked. They share one treasury and one technology pool, and each takes a complementary role so that neither empire works alone.

| Role | Makes |
| --- | --- |
| **Industrialist** | Basic resources (energy, minerals, food), refined rare resources (motes, gas, crystals), alloys |
| **Scholar** | Research, unity, consumer goods |
| Neither | Trade. No penalty in either empire; each runs its own trade policy, so trade is the lever that evens out the two workloads (decided by the user 2026-12-04). |

Everything either one makes goes to both. Rare resources extracted from a deposit pay full in either empire (round 7). A technology bound to a path only one empire has chosen stays with that empire (round 8). The Industrialist was called the Producer in rounds 1 to 4.

## Decisions

### Round 1

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Audience | Private mod: two humans vs AI. Multiple duos or a public release are not goals, but should not be designed out. |
| 2 | Power target | A duo is meant to be clearly stronger than two normal allied empires. AI difficulty is raised to compensate. |
| 3 | Resource sharing | Common pool. Each empire's top bar shows the **full** pool and either can spend all of it, so a big purchase needs the pool to reach its cost once, not twice. |
| 4 | Physical link | Sharing itself is abstract: instant, galaxy-wide, cannot be cut. In addition, a wormhole connects the two home systems. |
| 5 | Enforcement | Soft: a heavy output penalty on out-of-role production. |
| 6 | Role set | Exactly two fixed roles. |
| 7 | Technology | Instant mirror. The Industrialist cannot research technologies at all and only receives what the Scholar finishes. Amended in round 8: it researches the technologies bound to its own path, and nothing else. |
| 8 | Unity | The currency is pooled. Each empire buys its own traditions and ascension perks. |
| 9 | Alloys and consumer goods | The Industrialist makes alloys, the Scholar makes consumer goods. Both are pooled. |
| 10 | Military | Both empires field full fleets from the pooled alloys. |
| 11 | Lifecycle | Roles are fixed at game start, the pair is bound on day 1, and the link is permanent. No divorce. |

### Round 2

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Overdraft | Allowed. If both spend the same pool before a sync, the shared debt is repaid from joint income before the pool refills. No added penalty. |
| 1b | Income display | The monthly figure beside each resource should show the pair's true joint net. Preferred: income and spending are genuinely shared. Minimum: the displayed plus or minus is correct. |
| 2 | Tech cost basis | The Scholar's own empire size only, as in vanilla. The Industrialist's size never raises tech cost. Needs no code. |
| 3 | Empire types | Anything except nomads. Revised 2026-12-04: the types may differ, so a regular Scholar can pair with a hive or machine Industrialist and so on. Only different ship types (bio-ships against the rest) still get a warning at pairing. |
| 4 | Role selection | A day-1 popup. Origins and civics stay free. |
| 5 | In-role bonus | None. Penalties only. |
| 6 | Out-of-role penalty | −90%, a near-lock. |
| 7 | Industrialist's incidental research | Forwarded to the Scholar as research points (stations, anomalies, debris, event rewards). |
| 8 | Influence | In the pool. |
| 9 | Trade | Assigned to one role (settled in round 3: the Scholar). |
| 10 | Wormhole access | The pair can use it from day 1. Everyone else follows vanilla rules, so an enemy holding one home system has a door into the other. |
| 11 | Start positions | Random. |
| 12 | Defaults | All round 1 defaults confirmed. Every new assumption must be put to the user. |

### Round 3

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Trade | Belongs to the Scholar. |
| 2 | Partner destroyed or conquered | No handling. The players treat it as game over. |
| 3 | Alliance | The pair starts in a defensive pact that costs no influence. |
| 4 | DLC | Everything except Willpower. |
| 5 | Other mods | None. New feature requested: spread all empires, fallen empires and marauders evenly at galaxy creation. |
| 6 | Version policy | Pin the game version per campaign; update the mod between campaigns. |
| 7 | Handover | A planet decision that transfers the planet to the partner, if feasible. If it proves a real roadblock, drop it. |
| 8 | Tunables | Hard-coded in one clearly marked file. |
| 9 | Joint-books correction | Halve each empire's economy-based power and economy-based diplomatic weight, to offset both sets of books showing the joint income. |
| 10 | Megastructures | Each empire is locked out of megastructures that do not match its role. |
| 11 | Reverse engineering | A research option the Industrialist gains is passed to the Scholar so the knowledge is not lost. The research points themselves may be lost. |
| 12 | Player drops | Settled in round 4: no handling. |
| 13 | Trade policy | Settled in round 4. |
| 14 | Relics | Not shared, but a player can give a relic to the partner. |
| 15 | Other round 2 assumptions | Confirmed. |

### Round 4

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Trade policy | One policy for the pair, set by the Scholar. All vanilla policy options are allowed. The Industrialist's own conversion is switched off. (Superseded 2026-12-04: each empire runs its own policy; see "Trade policy".) |
| 2 | Player drops | No handling. The players pause. |
| 3 | Ruined megastructures | A ruined megastructure of the other role can be repaired. Only new construction is locked. |
| 4 | Megastructure mapping | Accepted as proposed (see the table below). |
| 5 | Even spacing | Its own mod, in this repo. |
| 6 | Fallen empires and marauders | If their spacing cannot be forced, ship regular-empire spacing only. |
| 7 | Usual settings | Medium galaxy, varying shapes, default counts, no advanced starts. |
| 8 | Names | Keep "Stellaris Duo" and "Scholar". |
| 9 | Round 3 assumptions | Confirmed. |

### Round 5

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Role name | The Producer is renamed the Industrialist. |
| 2 | Homeworld re-tool | Minimal swap: out-of-role buildings and districts are replaced by in-role ones. Pops, planet size and everything else stay vanilla. |
| 3 | Handover terms | Free and instant. Settled in round 6: the whole system is handed over if a planet-only transfer does not stick. |
| 4 | Notifications | The day-1 confirmation and overdraft only. |
| 5 | Distribution | An unlisted Steam Workshop item. |
| 6 | Testing | The user links a folder on their computer and also grants desktop control, so the mod can be tested directly. |
| 7 | Build order | Accepted as proposed. |
| 8 | Head of Research | The Industrialist should not keep a seat that does nothing for it. Settled in round 6: a Head of Industry seat. |
| 9 | Dead content | Audit other things that give one role no benefit and may need retooling. |
| 10 | Event rewards | Audit events, archaeology, astral rifts and similar content that helps or hurts one role more than the other. |

### Round 6

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Handover without system ownership | If a planet-only transfer does not stick, the whole system is handed over. |
| 2 | Head of Research seat | In the Industrialist it is replaced by a Head of Industry seat. |
| 3 | Ruler-job unity | Unity from ruler jobs in the Industrialist is exempt from the out-of-role penalty. |
| 4 | Event modifiers | Empire-wide modifiers on a role resource are copied to the partner. Everything else stays where it lands. |
| 5 | Cheat sheet | A list of dead picks per role is generated from the game files. |

After round 6 the user asked whether two computers could be driven for testing, and what debugging would cost in plan usage. Both are answered in the test plan below.

### Round 7

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Rare resources | Split by production method: extraction from a deposit pays full in either empire, refining from minerals is Industrialist only. |
| 2 | Special projects | The Industrialist gets hidden project capacity equal to the Scholar's research output in each field. Technologies stay locked. |
| 3 | Technologies neither can research | Not settled. The user wants the gated technologies looked at in detail, since some should stay with one empire (round 8). |
| 4 | Influence | Stays pooled, with a factor in the tunables file. Decided 2026-12-03: no factor; influence is pooled like every other resource. |
| 5 | Naval capacity | Stays per empire. |
| 6 | Tradition and edict costs | Stay vanilla, scaling with each empire's own size. |
| 7 | Assumptions | Every assumption from the round 7 list and from the testing message is confirmed, except crisis perks: Cosmogenesis is to be looked at specifically (round 8). |

### Round 8

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Path-bound technologies | A tech that requires a path only one empire has chosen stays with that empire (the binding rule below). The Industrialist researches the techs bound to it in its own research screen, with the round 7 project capacity. |
| 2 | Ship type | Both players pick the same ship type. On a mismatch the mod warns and runs anyway. |
| 3 | Starting techs from origins and civics | Mirrored on day 1. |
| 4 to 6 | Cosmogenesis | Left out of the first version. The three questions about it are dropped. |
| 7 | Assumptions | Every assumption listed in round 8 is confirmed. |

After round 8 the user asked for one more check once the files are available: that trade from branch offices still arrives as trade and is not converted by the trade policy. See the trade policy section.

The user then asked who falls behind if both players hold the same number of planets and pops, and how Arc Furnaces and megastructures change that. See the role balance section.

A further question was how Galactic Wonders works for the Industrialist. See the worked example in the path-bound section.

On 2026-12-03 the user decided the even-split question: the uneven shape is intended, the Industrialist is the larger empire, and the mod only has to make day 1 survivable. The user also confirmed the four assumptions that followed round 8.

## Confirmed defaults

- The pool syncs daily, not monthly.
- The pool's storage cap is the combined storage of both empires.
- Out-of-role penalties apply to pop job output only. Orbital mining and research stations are unaffected.
- The tech mirror is two-way: a tech either empire gains by any means is given to the other. The exception, from round 8: a technology bound to one empire stays there.
- Both homeworlds are re-tooled on day 1 to fit their role.
- Deposit-only resources (zro, dark matter, living metal, nanites) belong to neither role and are pooled.
- English localisation only.
- Gestalt pairs get no compensation for having no consumer goods. A gestalt Scholar is research and unity (trade is free in both roles). Checked 2026-12-04 for mixed pairs: a gestalt Scholar gets no consumer goods zone even when paired with a regular Industrialist (vanilla opens it only while the empire itself has consumer goods upkeep), so a regular Industrialist's consumer goods must come from trade or its own out-of-role jobs.
- Exotic origins and civics get no special handling in v1.
- The mod only activates with exactly two human players at game start. A console-only debug pairing with an AI empire exists for solo testing.
- Role popup: the first player to pick gets that role and the other gets the remaining one.
- The pair gets its own wormhole on day 1, not wormhole travel in general.
- A real shortage (pool at zero, joint net negative) hits both empires.
- Debt shows as a modifier on both empires with the amounts in its tooltip. No separate panel in v1.
- Research jobs in the Industrialist take the −90% like any out-of-role job, and what remains is forwarded.
- Megastructure output is not penalized.
- Vision, survey data and first contact are shared only as far as vanilla pacts share them.
- Naval capacity, starbase capacity, leader caps and edicts stay per-empire.
- The pair's pact costs no influence while it exists (decided 2026-12-03: a generated override of `common/diplomacy_economy`, no refund line). Only that pact is free. No effect can create the pact, so the players click it once on day 1.
- If the pair later forms a federation, vanilla replaces the pact and the free pact ends.
- The megastructure lock is done by overriding the affected vanilla definitions, regenerated from the game files after each patch.
- The lock covers building and upgrading. A working megastructure gained by conquest keeps working in either empire.
- Any research option the Industrialist holds, from debris or events, is copied to the Scholar as a permanent option. This is checked monthly.
- Relic gifting uses an edict that opens a list of the player's relics. The activation cooldown carries over to the receiver.
- Mirrored techs arrive without a popup.
- The galactic market stays unrestricted for both players.
- If the two empire types or the two ship types do not match on day 1, the mod warns and runs anyway.
- Halving economy-based weight is a rough correction, not an exact one.
- Ideology features from Willpower are not handled.
- The spacing mod only works with Empire Placement set to Clusters, and only in single player: a hosted game on 4.6.2 never uses the clusters (found 2026-12-12, `data/spacing_results.md`).
- Every stockpiled resource is pooled, except research (forwarded one way) and crisis currencies such as menace. The final list is generated from the game files and shown for veto.
- The in-role and out-of-role job lists for each empire type are generated from the game files and shown for veto before the build.
- Trade is free in both roles: no penalty, and each empire runs its own trade policy (decided by the user 2026-12-04, replacing the "handled by partner" lock).
- A capital cannot be handed over.
- Vanilla icons are reused. No custom art.
- Console-only debug commands exist to pair with an AI, resync the pool, and print the ledger.
- The tunables file holds the penalty size, the sync interval, the diplomatic weight factor, and on/off switches for the free pact, the wormhole, the homeworld re-tool, research forwarding and the megastructure lock. (The influence factor was dropped on 2026-12-03.)
- Both mods change the checksum. Achievements are off, and both players need identical files.
- The spacing mod changes every galaxy size by the same rule, but only medium is tested.

## Assumptions confirmed in round 7

The first group was listed after round 5. The second group was listed after round 6 and in round 7. The user confirmed all of them in the round 7 reply, apart from the crisis perks line, which round 8 settled.

- **Workshop flow.** Two copies live on the uploader's machine: a dev folder for work in progress and a campaign folder that matches the Workshop item. The user uploads through the launcher, or says so each time. Visibility is set to unlisted on the Workshop page. The uploader does not subscribe to their own item; the partner does.
- **No mid-campaign uploads.** Nothing is uploaded during a campaign unless both players agree. This is how Workshop distribution coexists with pinning.
- **Solo testing.** Testing through desktop control on one computer is solo, using the debug pairing with an AI. Partly superseded by the two-client assumption below.
- **Tech draws.** If the Industrialist qualifies for a tech that depends on what an empire owns or has met, and the Scholar does not, the Scholar is offered it. The list comes from the game files.
- **Handover scope.** Superseded 2026-12-04: any system the giver owns can be handed over, colonised or not (see Handover).
- **Handover and megastructures.** A handed-over system brings its stations and megastructures with it. The megastructure lock does not block receiving one.
- **Displaced scientist.** When the Industrialist's Head of Research seat becomes the Head of Industry, its starting research head leaves the council and stays a leader of the empire.
- **Leader traits.** Leader traits are not changed.

Second group:

- **Test depth.** The standard tier in the test plan is the target.
- **Two-client testing.** If the second computer exists when the build reaches step 6, sync tests run there. If not, they wait for a session with the partner.
- **Test harness in the mod.** The mod carries the ledger auditor, log output and debug actions. In a campaign build the auditor stays on and writes to the log only when it finds a mismatch. Verbose logging and debug actions are switched off in the tunables file.
- **Debug actions in multiplayer.** The console does not open in a multiplayer game started normally (seen 2026-12-04: the console key did nothing on the host, while other keys worked), so the self-test (`duo_debug.20`) cannot run there. Each debug command therefore also needs an edict that appears only when the debug switch is on. Built 2026-12-04 for the self-test and the state print (see Build notes after the first two-client session).
- **Same operating system.** Both players and both test computers are assumed to run the same operating system. Mixed pairs are a reported desync risk and would need a matching test machine.
- **Usage ceiling.** If a plan limit is reached, work pauses until it resets. Paid overflow is not assumed.
- **Model routing.** The most capable model handles design, ledger logic and root-causing. Cheaper models handle file sweeps, log triage and test driving.
- **Starbase output.** Starbase modules and buildings that make a role resource (hydroponics, trade hubs, refineries) stay unpenalized in both empires. They are not pop jobs, the volumes are small, and penalizing them would mean more vanilla overrides.
- **Pops.** There is no way to move pops between the two empires beyond what vanilla offers. A migration treaty costs what it costs in vanilla.
- **Research queue.** The Scholar alone chooses what is researched for both. There is no request feature.
- **Planet automation.** Automation is not taught about roles and may build out-of-role districts. The players use designations or turn it off.
- **Crisis perks.** Settled in round 8: Cosmogenesis is left out of the first version. See the crisis perks section.
- **Score and AI estimates.** Victory score and the AI's view of each empire's economy count the joint income twice. Only diplomatic weight is corrected.
- **Offensive wars.** The partner joins an offensive war through the vanilla invitation. Nothing is automatic.
- **First contact.** The two empires have communications with each other from day 1.

## Rare resources (decided in round 7)

What the sources say about 4.3 and later, at medium confidence. They are search summaries of the 4.3 open beta notes from early 2026 and of fan guides for 4.5 and 4.6; the pages themselves could not be opened from the session.

- 4.3 moved most production of motes, gas and crystals into district specializations, and sharply cut what a deposit yields when no specialization is built.
- On planets the extraction specializations sit on the basic-resource districts: crystals on mining, motes on generator, gas on agriculture. On habitats they sit on the mining and reactor districts. Each needs a matching deposit and its technology.
- Orbital deposits are worked by mining stations, which the mod never penalizes.
- Refinery buildings that turn minerals into rare resources existed up to 4.2. Whether they survive in 4.6 is unverified.

Consequences for the pair:

- Extraction lives on districts only the Industrialist builds, and the Industrialist holds most of the territory, so it makes most rare resources under any rule.
- Under the current rule a deposit on a Scholar planet is close to dead: the unworked yield was cut in 4.3 and the jobs take the −90%. The only remedy is handing over the whole system.

Decided: split by production method, not by resource.

| Source | Rule |
| --- | --- |
| Orbital deposits | Full output in either empire, as now. |
| Extraction from a planet or habitat deposit | Full output in either empire. It is bound to where the map put the deposit, like zro and dark matter. |
| Refining from minerals, if 4.6 still has it | Industrialist only. It can be built anywhere and scaled, so it is the part worth specializing. |
| Market, enclaves, events | Unchanged, into the pool. |

If the game files cannot tell extraction jobs from refining jobs, every rare-resource job becomes neutral.

Hook check: the files can tell them apart, so the rule stands. Extraction in 4.6.1 rides on the ordinary miner, technician and farmer jobs (deposit buildings and rare-resource district zones add, for example, `planet_miners_rare_crystals_produces_add`); the old extraction jobs are stubs. Refining has its own jobs with a minerals upkeep: chemist (motes), translucer (crystals) and gas refiner (gases), in their own economic categories. Refinery buildings (chemical plant, refinery, crystal plant) still exist and add rare-resource output to metallurgist and artisan jobs. The Scholar's refining is penalised through the three refining categories; a Scholar miner on a crystal deposit keeps its crystals and loses 90% of its minerals.

## Path-bound technologies (decided in round 8)

Most of an ascension path sits in its tradition tree, and traditions were never shared (round 1). So a path is already mostly bound to the empire that took it. What is left is the technologies that only one of the two empires should hold. The table of those is generated from the 4.6 files and shown for veto. Nothing below names a 4.6 tech with certainty.

### Conditions a technology carries

Each definition in `common/technology/` can carry three kinds of condition. The field names come from forum posts about older game versions and from knowledge of the game up to about 4.2, at medium confidence.

| Field | What it does | Kind |
| --- | --- | --- |
| `potential` | A yes-or-no test on the empire. An empire that fails it is never offered the tech. | Hard gate |
| `prerequisites` | Earlier techs the empire must hold before this one is offered. | Chain |
| `weight` and its modifiers | How likely the tech is to be offered. A factor of zero means never. | Soft gate |

The first round 8 proposal said a tech passes to the partner "only if the partner meets that tech's own conditions". That meant: the partner passes the tech's `potential`, so the game would let that empire have the tech if it were playing alone. When round 8 was decided the two empires matched on broad type and ship type, so the answer could differ only in ascension path, origin, civics, ethics and species. Since 2026-12-04 the broad type may differ too; the rule below already covers that, since type-only techs are bound like path techs (tested for every mixed pair the galaxy offered).

That test is too narrow on its own. Older versions gate some techs only by a zero draw weight or by an earlier tech. A path tech written that way in 4.6 would pass the test and be mirrored. The rule below replaces the test.

### Binding rule

- **A chosen path binds.** A tech is bound when it requires a path the empire has chosen: ship type, ascension perk or tradition tree, origin, civic or species trait. It makes no difference whether the file writes the requirement in `potential` or as a zero draw weight.
- **Ethics.** A requirement on ethics binds only when it sits in `potential`. As a draw weight it is treated like a situation requirement.
- **Situation does not bind.** A requirement about what an empire owns, has met or has found never binds a tech. The tech-draw rule from round 7 still covers those: the Scholar is offered them and both empires get them.
- **Chains follow.** A tech that builds on a bound tech is bound in the same way.
- **Who holds a bound tech.** Only an empire that satisfies the requirement. If both do, the tech is mirrored like any other. The check repeats monthly, so a partner that takes the same path later receives its techs then.
- **Entry techs** such as Psionic Theory get no special treatment. The same rule decides them.
- **Overrides.** The generated table shows every bound tech and what binds it. The user can unbind a row or bind another tech, and the choices are stored in the tunables file. A tech bound by `potential` stays bound if the engine refuses to grant it.

Engine behaviour, unverified: `give_technology` and `add_research_option` are reported to refuse a tech when the target empire fails its `potential`, and to log the attempt. The reports are old forum and Workshop posts, at low to medium confidence. If they hold, the hard gate enforces itself, and pushing a hard-gated tech across to the partner would need an override of that tech's vanilla definition. A trigger named `can_research_technology` appears in player posts and may answer the `potential` test directly. What else it checks is unknown.

### Groups known so far

| Group | What gates it | Known examples | Status |
| --- | --- | --- | --- |
| Ship type | Biological or mechanical ships, fixed at empire creation | Bioship growth techs and biological weapons | Settled in round 8: both players pick the same ship type, so these are shared. |
| Ascension path | The path's perk or tradition tree | Psionics past Psionic Theory; path techs of the genetic, cybernetic, synthetic and machine paths | Bound under the rule. Which techs these are is known only at low to medium confidence. |
| Origin, civic, species | The matching pick | A handful, plus starting techs | Bound under the rule. Ordinary starting techs are mirrored on day 1 (round 8). |
| Crisis path | The crisis perk and level | Cosmogenesis level techs and unlocks | Not handled in the first version. |
| Territory and encounters | What an empire owns or has met | Mega-engineering, leviathan and enclave techs | Never bound. The tech-draw rule covers them. |

### The Industrialist's own bound techs

The Scholar researches its own bound techs as normal and keeps them. The Industrialist's bound techs cannot be researched by the Scholar, and under the round 1 rule the Industrialist researched nothing. Decided in round 8, as an exception to that rule:

- Each one is added to the Industrialist's research screen as a permanent option once the Industrialist satisfies the requirement and holds the prerequisites. There is no random draw, and nothing else ever appears on that screen.
- It is researched with the project capacity from round 7, which equals the Scholar's output. It runs beside the Scholar's own queue and does not slow it.
- Its cost is what vanilla charges at the Industrialist's own empire size.

### Worked example: Galactic Wonders

How the perk plays out for the Industrialist. The perk's details come from a 2019 developer diary and player reports, and are unverified for 4.6.

1. The Scholar researches Mega-Engineering, and it is mirrored as an ordinary tech.
2. The Industrialist meets the perk's own requirement itself. In older versions that is having built or repaired a megastructure. Under the megastructure lock it can build an open one or repair any ruin. Whether an Arc Furnace or a Dyson Swarm counts is unknown.
3. It spends one of its own perk slots. The slots come from its own tradition trees, paid from pooled unity, and its trees cost more because it is the larger empire.
4. The perk grants Ring World, Dyson Sphere and Matter Decompressor as partly researched options. They require the perk, so they are bound to the Industrialist. They stay in its research screen and are not copied to the Scholar (confirmed by the user on 2026-12-03). It researches them with the project capacity in engineering, beside the Scholar's queue, at a cost scaled by its own size.
5. It builds them. Since 3.12 a Dyson Sphere is an upgrade of a Dyson Swarm. Alloys and influence come from the pool, and the output goes into the pool unpenalized.

Hook check: in 4.6.1 the perk requires `tech_mega_engineering` and having built or repaired a megastructure (the country flag `has_built_or_repaired_megastructure`). Ring Worlds, Dyson Spheres, Sentry Arrays, Science Nexuses, Matter Decompressors, Strategic Coordination Centers, Mega Art Installations, Interstellar Assemblies, Mega Shipyards, Quantum Catapults and Dyson Guns set that flag, by building or by repair. **Arc Furnaces and Dyson Swarms do not.** Under the megastructure lock the Industrialist can still qualify through an open-to-both megastructure or any ruin. The three techs have `weight_modifier = { factor = 0 }`: they are never drawn and arrive only through the perk, so the generated table marks them bound to it, as step 4 says. `tech_ring_world` is excluded for the Wilderness origin.

The Scholar gets nothing from the Industrialist's perk. It cannot build the Dyson Sphere or the Matter Decompressor in any case. For Ring Worlds it takes the perk itself; then both empires qualify and the techs are mirrored. The rows can be flipped to shared in the bound-tech table so that one perk serves both empires, but the Scholar's queue then does the research.

## Crisis perks (not in the first version)

Decided in round 8: Cosmogenesis is left out of the first version. No crisis perk gets any handling.

The notes below are kept for a later version. They are search summaries of the Paradox wiki, the 2024 developer diary and player reports, at medium confidence. The game version behind each is unclear, and the wiki now files crisis paths under "Ambition", so 4.6 may have changed the framing.

- Cosmogenesis is an ascension perk with five levels. It cannot be taken by a subject, the Custodian or the Emperor, and the last level requires independence.
- Progress needs Advanced Logic, which comes from research and crisis objectives, and a series of very expensive technologies.
- Its unlocks arrive as research options: fallen empire buildings (Sky Dome, Justice Complex and Shrinkspace Depot at level 1), battlecruisers at level 3, later Applied Infinity Thesis and Nascent Universes.
- The Synaptic Lathe is its megastructure. It makes research and burns out the pops working in it.
- At the top level every fallen empire declares total war on the crisis empire, and other empires' opinion of it drops by 200.
- The ending: the Horizon Needle takes on every colony and the capital and dives into a black hole. The empire is gone and the game reports a victory.

What it would mean for a pair:

- Only the Scholar can drive it. It runs on research, which the Industrialist does not have.
- The Synaptic Lathe is already Scholar only in the megastructure lock, and Advanced Logic is a crisis currency and stays out of the pool.
- The level techs occupy the pair's only research queue, so everything else waits.
- Under the binding rule the building and ship unlocks stay with the Scholar. Fallen empire buildings that make basic resources or alloys would be out of role there, and the ships would be built under the Scholar's small naval capacity.
- The fallen empires' total war reaches the Industrialist through the defensive pact.
- The Lathe is fed with pops, and the Industrialist is the one that conquers them. With no pop transfer, a conquered system would be handed over, its pops resettled, and the system handed back.
- The ending removes the Scholar, which ends the pair.

## Assumptions confirmed in round 8

The user confirmed all of these in the round 8 reply.

- **Bound-tech table.** The table of bound technologies is generated from the game files and shown for veto before the build.
- **Binding rule.** A chosen path binds, situation does not, and chains follow, as set out in the path-bound section.
- **Hard-gated techs stay bound.** A tech the engine refuses to grant is not forced across with a vanilla override.
- **Starting techs.** The round 8 decision to mirror starting techs covers ordinary techs. A starting tech that only its origin or civic may ever hold stays with its empire, like any bound tech.
- **The Industrialist's bound techs.** They are offered as soon as the Industrialist qualifies, cost what vanilla charges at its own size, and run beside the Scholar's queue.
- **Crisis perks.** No crisis perk is handled in the first version: Cosmogenesis, Galactic Nemesis or any other. The players do not take one in a Duo campaign, and the mod does not block them. A campaign where one is taken anyway is untested.
- **Everything else is vanilla.** Anything this spec does not mention behaves as vanilla does for two separate empires in a defensive pact. Examples: Galactic Community votes, the Custodian and the Imperium, subjects, espionage, war goals and claims.

## Assumptions confirmed after round 8

The user confirmed all four on 2026-12-03. The first two come from the branch office check the user asked for after round 8. The third comes from the role balance analysis, and the fourth from the Galactic Wonders question.

- **Conversion follows vanilla.** Trade that vanilla leaves unconverted, such as branch office trade if the check confirms it, stays unconverted in the pair, whichever empire holds the branch offices. Only trade that vanilla would convert goes through the Scholar's policy.
- **Branch office income and roles.** Income from branch offices and their corporate buildings is not pop job output, so it takes no role penalty in either empire. A megacorp's own trade jobs are pop jobs and take the penalty in the Industrialist.
- **Balance levers wait for numbers.** The hook check produces the role balance sheet. No balancing lever is added to the mod before that, and the day-1 gap comes back to the user with its size and the options.
- **Option forwarding skips bound techs.** A research option for a tech bound to the Industrialist stays in its own research screen and is not copied to the Scholar. Without this, the round 3 forwarding rule and the round 8 binding rule would both claim the options that a perk such as Galactic Wonders grants.

## Megastructure lock

The rule: a megastructure is locked to a role when its main output is one of that role's resources. Everything else is open to both. The final list is built from the 4.6 files, and anything not listed here is classified by the same rule and shown to the user. Ruined megastructures can be repaired by either empire.

| Industrialist only | Scholar only | Open to both |
| --- | --- | --- |
| Dyson Sphere | Science Nexus | Mega Shipyard |
| Dyson Swarm | Mega Art Installation | Strategic Coordination Center |
| Matter Decompressor | Synaptic Lathe | Sentry Array |
| Arc Furnace | | Interstellar Assembly |
| | | Quantum Catapult |
| | | Ring World, habitats, orbital rings |
| | | Gateways, hyper relays |
| | | Grand Archive |

The Synaptic Lathe is classified by the same rule, but Cosmogenesis itself is not handled in the first version.

## Role balance (analysis after round 8)

The question: if both players hold the same number of planets and pops, who falls behind, and how do Arc Furnaces and megastructures change it?

The answer: the Industrialist is the bottleneck at an even split, from day 1 until about mid-game, and megastructures reverse that. The direction is at medium confidence. The numbers are a rough model built on job values from before 4.0 and are at low confidence, because 4.3 rebased the economy. The balance sheet below replaces them once the files are available.

### Why the Industrialist falls behind

- **Its output is upkeep for both empires.** Food for every pop, energy for every building and both fleets, minerals for the Scholar's consumer goods and for alloys. A shortfall is a deficit for both. Research and unity have no floor: a shortfall there only means slower progress. The Scholar's floors are consumer goods for both empires and enough trade for logistics.
- **Half the resource districts are dead.** Mining, generator and farming districts are capped by planet features. At an even planet split, the ones on the Scholar's planets run at −90%, so the pair lives on half its natural capacity. The Scholar's jobs are city jobs with no such cap.
- **Day 1 is an even split.** Both players have one planet, and the re-tool removes the Scholar's basic districts, so the pair starts below break-even on basic resources. 4.x softens this: a 4.0 developer update gave each homeworld 2,000 extra pops, mostly idle Civilians, so the Industrialist can staff new districts quickly. District slots, build cost and the pooled starting stockpiles decide how long the squeeze lasts.

### Rough break-even

Industrialist working pops needed per Scholar pop, with the Scholar running about 45% researchers:

| Phase | Ratio | Notes |
| --- | --- | --- |
| Early, base job output | About 2 or more | At base output, basic upkeep for two empires takes about all of one empire's pops, before any alloys. |
| Mid, about +50% basic output plus orbital stations | About 1 | 4.3 cut output bonuses, so this point probably comes later than it used to. |
| Late, with a Dyson Sphere and a Matter Decompressor | Well under 1 | The Industrialist's spare pops go to alloys. |

The Scholar is never the one that cannot keep up. In the worst case it has more pops than the pair can afford to put into research.

### Arc Furnaces and megastructures

From the 3.12 developer diary and older sources. The 4.6 numbers, costs and build limits are unknown.

- **Arc Furnace.** Each stage adds deposits to every planet and asteroid in its system. Stations work them, not pops. It covers minerals and alloys, the Industrialist's two largest pop sinks. In 3.12 an empire could build five in total, or six with the Arc Welders origin.
- **Dyson Swarm.** It multiplies its star's own deposit, up to 30 times, and can later become a Dyson Sphere.
- **Dyson Sphere and Matter Decompressor.** Older versions paid thousands of energy and minerals a month (4,000 energy at the last Dyson Sphere stage in a 2019 developer diary).
- **Science Nexus and Mega Art Installation.** They add research and unity. They do nothing for the Scholar's floors.
- **Net effect.** Megastructures only ever relieve the Industrialist's floors. They move the pair from "the Industrialist is the bottleneck" to "the Industrialist has slack". They cost alloys and influence up front, both from the pool.

### Consequences

- An even split is the wrong target. A working shape is roughly two Industrialist planets for each Scholar planet early, drifting toward even by mid-game (low confidence).
- Kilostructure sites belong inside the Industrialist's borders. The megastructure lock stops the Scholar from building on them; a system with such a site can be handed over, colonised or not (see Handover).
- Megastructure perks are per empire. The Industrialist needs Galactic Wonders itself, and techs that hang off that perk are bound to it under the round 8 rule.
- Relief already in the design: policy conversion of the Scholar's trade into basic resources, unpenalized stations and starbases in both empires, handover, and a vanilla migration treaty.

### Balance sheet (hook check deliverable)

Computed from the 4.6 job, district and megastructure files:

- the break-even pop ratio on day 1 after the re-tool, and at +25%, +50% and +100% basic output
- the same with each Arc Furnace, Dyson Swarm, Dyson Sphere and Matter Decompressor stage
- a day-1 dry run: whether the starting stockpiles and Civilians bridge the gap, and for how long

No balancing lever is added before these numbers exist (confirmed by the user on 2026-12-03).

Hook check: the sheet is in `data/balance_sheet.md` (low to medium confidence; the in-game probe will replace the modelled day 1 with real figures). Break-even is about 0.9 Industrialist pops per Scholar pop at base output, 0.66 at +25%, 0.5 at +50% and 0.36 at +100%, before alloys and fleets. That is lower than the "about 2 or more" above, because 4.6 worker jobs make 4 to 6 units against 1 food and 0.25 consumer goods of pop upkeep. The direction holds. Day 1 after the re-tool runs short of consumer goods first (about 10 months of pooled stock), then food and energy. Decided by the user (2026-12-03): option (a), no lever. The mod adds nothing for day 1; the players close the gap themselves by building farming districts and artisan jobs in the first months.

## Trade policy

**Decision, 2026-12-04 (the user; supersedes the rest of this section where they differ).** Trade belongs to neither role. Neither empire takes a penalty on trade, and each empire sets its own trade policy. The resources a policy produces (energy, consumer goods, unity, and so on) go into the shared pool, so it matters little which empire converts. Trade becomes the lever that evens out the workload over a game: early on, whichever empire has room (expected: the Scholar) builds trade zones; later, as research costs grow and take the Scholar's planets while the Industrialist's megastructures produce without pops, trade can move to the Industrialist. No scripted nudge for now; one can be added (for example a small trade bonus tied to the shared tech count) if trade stays stuck with one empire.

Known leak, accepted: through its trade policy the Industrialist can make consumer goods and unity, and with Knowledge Exchange (vanilla, behind `open_sourcing_policy_unlock`) a little research. Trade converts at a worse rate than the role jobs, so it is a fallback rather than a way round the roles. The "handled by partner" policy option and the hidden trade zones were built on 2026-12-04 and dropped the same day, never committed; the trade forwarding described below (built 2026-12-03) was removed with them.

What the sources say about 4.x, at medium confidence: a trade policy converts half of an empire's net trade into other resources and leaves the other half as trade. Wealth Creation gives energy, Consumer Benefits gives consumer goods, Marketplace of Ideas gives unity, Trade League gives a mix, and Mutual Aid includes minerals and food.

Conversion is worked out per empire from its own net trade, so with joint books both empires would convert the same trade. The pair therefore has one policy, set by the Scholar, and the Industrialist's conversion is switched off.

**Branch offices.** The user reports that trade from branch offices is not converted by the policy and arrives as trade. Public sources neither confirm nor contradict this (searched 2026-12-03). The 4.0 developer diary, written before release, says only that half of net trade after logistical upkeep is converted, and that trade which would overflow storage is converted as well. The hook check tests both points on 4.6. If the files do not settle them, they become in-game tests with a megacorp save during the treasury step.

The pair follows vanilla here (confirmed by the user on 2026-12-03). Trade that vanilla leaves unconverted stays unconverted in the pair, whichever empire holds the branch offices. If 4.6 turns out to convert branch office trade, it is converted like any other trade and the user is told.

Hook check: branch offices do not produce trade in 4.6.1. They pay their owner a share of the host planet's trade value as energy (`concept_branch_office_desc`; `BRANCH_OFFICE_INCOME_SCALE = 0.5`), and their buildings produce other resources. So the question dissolves: there is no branch-office trade to convert, and that energy is not pop job output, so it takes no role penalty. Policy shares in 4.6.1: most options keep half the trade (`trade = 0.5`) and convert the rest at their own rates; Mutual Aid keeps a quarter. A "handled by partner" option for the Industrialist is a new policy option with an empty `set_trade_conversions = { }`, which vanilla uses for "no conversion".

## Handover

In Stellaris a system has one owner, set by who holds its starbase, and planets follow the system. Players report that a planet given to another empire snaps back to the starbase owner within days. Those reports are old and anecdotal, so the hook check tests it first.

Decided in round 6: if a planet-only transfer does not stick, handover moves the whole system. A decision on any colony in the system transfers the starbase, every colony, the stations and any megastructures to the partner. The capital system is excluded.

Hook check (probe, 2026-12-03): a planet-only transfer does not stick. A colony given to another empire inside a system whose starbase it does not own was taken back by the starbase owner within months ("Colony Gained! ... because we control the Starbase"). The whole-system handover above is therefore the rule, not a fallback.

Revised by the user (2026-12-04):

- **Any system.** Either partner may give the other any system it owns, colonised or not. The decision is on every body of the system, the star included, so a system with no planets is handed over from its star. Every vanilla system has at least one body. The capital system stays excluded.
- **Pops go home.** On each colony handed over, the giver's pops move to the giver's other colonies, filling free housing first. The colony keeps one pop (100 pop units) of the receiver's main species, copied from the receiver's capital. The seed is always new: when the two empires share a species (two Human presets, or pops that moved), the giver's pops of that species leave too, and the colony ends with exactly 100 (found and fixed 2026-12-04; before, 800 Human pops stayed with the colony).
- **Nothing is settled for free.** Uncolonised bodies pass as control only and stay uncolonised. A system with a colonisation still under way cannot be handed over until the colony is founded; otherwise the half-made colony would pass to the receiver (vanilla blocks nomad embarking the same way). Tested in game 2026-12-04 (`handover_blocked_colonising`, `handover_allowed_after_colonisation`). Not covered: a Wilderness empire, which does not found colonies by `start_colony`, so the test skips it; whether its own way of spreading can be under way during a handover is not known.
- **Mixed systems.** A system with one colony and uncolonised bodies follows both rules: the colony is resettled and seeded, the other bodies only change controller.
- **Systems with no planets.** Handed over from the star (or black hole, pulsar, neutron star: each is a body). Confirmed by the user 2026-12-04 as wanted.

Sectors (asked by the user 2026-12-04: a partner's systems should not split a player's sectors). Probe `duo_debug.70` (2026-12-04): two colonies two jumps apart share a sector only when the system between them is their own empire's. A partner's system splits them, and so does an unowned one; the same a month later. The engine computes membership by `max_jumps` through the owner's own systems. Script can create a sector (`create_sector`) and move its capital (`set_sector_capital`), but has no effect that adds a system or colony to a sector, and the binary shows no sector-type key besides `max_jumps`, `min_colonies` and `max_colonies` that could change the path rule. So it cannot be done as asked. Open: what to do instead (comes back to the user).

## Role audit: things that are dead for one role

Most dead content is a choice: civics, traits, traditions, ascension perks, edicts, agendas and federation types. The players simply do not pick those, and the mod does not change them. A cheat sheet of dead picks per role is generated from the game files (decided in round 6).

The cases below are not choices, so they need a rule.

| Case | Dead for | Handling |
| --- | --- | --- |
| Head of Research council seat | Industrialist | Becomes a Head of Industry seat of the same size (round 6; built as the same seat, converted, 2026-12-04). |
| Unity from ruler jobs in every capital building | Industrialist | Exempt from the −90%, since those jobs cannot be declined (round 6). |
| Research and economy modifiers picked up from events, relic passives and enclaves | Either | Copied to the partner so they land where the stat lives (round 6). |
| Tech options drawn from the Scholar's situation only | The pair | Offer the Scholar techs the Industrialist qualifies for. |
| Empire size raising tech cost | Industrialist | Accepted: the Industrialist sprawls for free. |
| Research screen | Industrialist | Shows only the technologies bound to the Industrialist's own path (round 8). Otherwise it is empty. |
| Trade policy | Both | Each empire runs its own (2026-12-04). |

Council facts, from 2023 developer material and unverified for 4.6: the Head of Research gives 2% research speed per level, an empty seat costs 25% research speed, and with Galactic Paragons the default seats can be swapped out.

**Head of Industry.** The seat is held by an official. Per level it raises the Industrialist's role output by the same percentage that the Head of Research adds to research speed. It is the one in-role bonus in the mod, an approved exception to the round 2 rule of penalties only. Gestalt councils are handled the same way if their seats can be swapped, which the hook check confirms. The numbers are taken from the 4.6 files.

Build note (2026-12-04). The game creates council seats at game start and no effect removes one, so the first build left an empty Head of Research seat beside an added Head of Industry. Now the research seat itself is converted. The generated override of `00_councilors.txt` lets the seat take a scientist everywhere except in the Industrialist, where it takes an official. A triggered modifier, active only in the Industrialist, adds the role output per level and cancels the seat's research speed. At pairing, the scientist leaves the council and `set_council_position_title_male/female` renames the seat. The title is plain text, because a localisation key shows up raw. The seat keeps the research icon and description. Seen in game: an official at level 3 added 6% to job output, and the council showed four seats with no empty one.

Alternatives for the seat's bonus, not built, for the user to choose (each per councilor level):
- **Output (current).** +2% to energy, minerals, food, alloys and refining jobs. This mirrors the Head of Research's +2% research speed.
- **Build speed.** About +5% building and district build speed and +3% megastructure build speed, for faster planet growth and megastructures.
- **Upkeep.** About -2% job upkeep on the role jobs, or -1% building and district upkeep. This frees resources rather than adding output.
- **Fleet.** About +2% alloys from jobs and +2% ship build speed. This fits the Industrialist as the fleet owner.

## Event, archaeology and rift rewards

Under the expected strategy the Industrialist holds most of the territory, so its science ships meet most of this content.

| What the content gives | What happens in a pair |
| --- | --- |
| Pooled resources as a lump sum | Lands in the pool. |
| Research points as a lump sum | Normal for the Scholar. Forwarded from the Industrialist: the grant lands in its research stockpile, which moves to the Scholar each month (probe 2026-12-03). |
| A technology | Mirrored to both. |
| A research option, or progress on one | The option is copied to the Scholar. The progress points are lost. |
| An empire-wide modifier on a role resource, buff or penalty | Copied to the partner, so it lands where the stat lives and a penalty cannot be dodged. |
| An empire-wide modifier on anything else | Stays with the empire that got it. |
| A planet-bound reward (deposit, planet modifier, special building, pops) | Stays on the planet. Hand the system over if it is in the wrong empire. |
| A relic | Stays. It can be gifted. |
| A leader, ship or fleet | Stays. |

The modifier copy works by presence, not duration: each month, if one empire has a listed modifier and the other does not, the other gets a copy, and the copy is removed when the original ends. The list is generated from the game files.

Copy rules (user, 2026-12-04, from `data/modifier_copy_review.md`): penalties are copied like bonuses; side effects outside the role are copied unless they are big military or empire-size effects; all-job-output keys are copied; alternative outcomes of one event are not copied while the receiver holds a sibling. Dropped by rule: flat monthly amounts (the pool already shares them), keys vanilla adds with a multiplier (a copy has none), deals with third parties, jobs the partner lacks, bankruptcy, script-managed values. The applied list is `data/modifier_copy_rules.md`.

## Build order

| Step | Contents |
| --- | --- |
| 0. Hook check | Read the game files and confirm every script hook listed below. Report what is impossible and revise this spec. Compute the role balance sheet. No gameplay yet. |
| 1. Core link | Pairing, day-1 role popup, −90% penalties, research lock, tech mirror with binding, the Industrialist's bound techs, research forwarding. |
| 2. Treasury | Mirrored pool and overdraft first, then the joint income line, then the trade special case. |
| 3. Day-1 setup | Homeworld re-tool, wormhole, free pact. |
| 4. Extras | Megastructure lock, handover, relic gifting, research-option forwarding, diplomatic weight halving, council seat, modifier copy. |
| 5. Spacing mod | Regular-empire spacing, then the fallen empire and marauder research spike. |
| 6. Two-client tests | Sync, save and rehost, rejoin, and unattended soak runs on two computers. |
| 7. Final regression | Every automated check re-run on the final build, plus a fresh start per empire type. |

A playtest follows each step from 1 onward.

## Build notes (step 1)

What building and testing step 1 settled (2026-12-03, Stellaris 4.6.1, solo runs through the debug pairing):

- **Popup options are evaluated when the popup opens.** The game runs an option's effects (even inside `hidden_effect`) when it builds the window, before any pick. Options therefore only set a flag and fire a hidden event (`duo.4`) that does the work.
- **The mirror** is driven by `on_tech_increased` (instant) plus a monthly full sync, and guarded by `can_research_technology` so the engine never refuses a grant (a refusal logs an `error.log` line). `give_technology` does not check prerequisites, so the binding rule's chain test comes from the generated table. Repeatables are mirrored one level per level, one way (Scholar to Industrialist); `give_technology` on a repeatable adds one level.
- **Research lock.** `num_tech_alternatives_add` at −20 stops new draws; the AI Industrialist never researched its leftover starting options in the solo runs. The leftover options are parked for the user.
- **Research forwarding** reads `export_resource_income_to_variable` per research field on the 2nd of the month, after the monthly recalculation, and injects the partner's own output through `country_base_<field>_research_produces_add` with a variable multiplier. It must run once a month only: a second run on the same day reads the income from before the line changed and sets wrong lines for a month (seen once, fixed). One-off research lands in a research stockpile; the same event moves the Industrialist's stockpile to the Scholar with `add_resource` and a variable multiplier. The receiver's `country_<field>_research_produces_mult` scales that base output (2026-12-05: a nomadic Industrialist in the nomad economy's critical stage, -75%, got a quarter of the line, and its own output read as 0 for years), so the modifier carries the line divided by (1 + that multiplier, read with `export_modifier_to_variable`, floored at 0.05). The receiver then gets exactly the partner's own output, and income minus the line is again its own output. Checked with vanilla's -75% research modifier put on the Industrialist: income 16.02 = own 2.896 + line 13.126.
- **Solo runs** use the console command `observe` after the debug pairing: both empires play as AI and no popup stops the game. Console events do not fire in observer mode, so the mod logs its own state yearly when the debug switch is on.
- **Early research is slow in 4.6.1.** No empire, paired or not, finished a tech in the first two to three years of the solo runs. Tests that need finished techs grant them by script (`duo_debug.20`).

## Build notes (step 2)

What building and testing the shared treasury settled (2026-12-03, solo runs through the debug pairing):

- **The ledger runs as specified**, once a day from a self-rescheduling event. A self-test checks that a gain in one empire and spending in the other reach both stockpiles, and that a fixed income of 100 a month in one empire grows the pool by exactly 100 a month through three paydays with the budget line on (`duo_debug.4`).
- **Payday is the 2nd.** The engine makes the monthly payment between the daily event's run on the 1st and its run on the 2nd (`HOOKS.md`). The sync on the 2nd removes the income paid twice (`D`, the two budget lines in force at the payment) and then refreshes the budget lines, in that order. The spec's "refreshed daily except on day 1" is not needed, since income only changes at the monthly tick.
- **Clamping.** When a stockpile sits at its cap, or at zero with a negative income, on payday, the ledger counts the income read on payday instead of the clamped change, but only when the income is the larger (for a negative income, the smaller) of the two. This keeps the pool's income when one empire's storage is full, and keeps a lump gain that filled the store, or a lump spend that emptied it, on the day before the payday sync (fixed 2026-12-04, run S2: 24K energy added on the 1st was dropped; the mirror case would have handed a spend back to the pool).
- **Pooled list.** Generated from the resource file by `tools/gen_pool.py` (`data/pooled_resources.md`, for veto): 18 resources. Not pooled: the three research types, menace, advanced logic, crystallized entropy, valor (`integrity`), feral insight and willpower.
- **Trade** (decided by the user 2026-12-04). No penalty in either empire, and each empire converts its own trade at its own policy; the resources that come out are pooled with their budget lines like any other income. Trade itself is pooled through the ledger alone, with no budget line, because a line paid in trade would be converted a second time by the receiving policy, so each top bar shows only its own trade income. The old forwarding (the Industrialist kept `trade = 1` by script, its trade moved to the Scholar by `duo_trade_line`, the policy re-set by `duo.41`) is gone. A save paired before the change is cleaned up once by `duo_trade_legacy_clear` from `duo.11`: the trade line comes off both empires (the two lines cancel in the pool, so the ledger needs no correction), and the Industrialist returns to the vanilla default policy with its conversion (Mutual Aid for a worker cooperative; gestalts keep vanilla's logistics policy). New pairs get the flag `duo_trade_free` at pairing and skip it. The modifier `duo_trade_line` stays defined so older saves load.
- **Debt** shows as the static modifier "Duo: Shared Debt" on both empires while any pooled resource is below zero (self-test `pool_debt_shown`, `pool_debt_cleared`). It has no effect of its own: the engine's deficit penalties already apply while both stockpiles sit at zero.
- **Not built yet:** the amounts in the debt tooltip. The influence factor was dropped (decided 2026-12-03).
- **Ledger auditor** (built 2026-12-04, exit criteria). Its own code and variables in `duo_pool_effects.txt` (`duo_audit_*`), run by the daily sync before and after the ledger, switch `@duo_switch_audit`. It keeps its own pool per resource, moved only by the real changes in both stockpiles since its last read (and, on payday, by the two budget lines in force), and checks daily that (1) its pool equals the ledger's and (2) each stockpile equals the pool, limited to 0 and to its cap. A mismatch goes to `game.log` as "duo audit <resource>: MISMATCH ..." and the auditor's pool is reset to the ledger's; a yearly debug line gives the counts. On payday a resource whose payment the engine clamped (full store, or empty store with a negative income) is skipped for the day. It shares two inputs with the ledger: the budget lines and the combined-storage cap rule. Self-tests `ledger_audit_clean` (35 days, 1,998 checks, no mismatch) and `ledger_audit_catches_mismatch` (a planted +50 in the auditor's own pool is caught: "ledger=250 auditor=300"). The debt self-test writes the ledger directly, so it now sets the auditor's pool too; before that the auditor flagged it, as it should.
- **Found on the way.** A `$PARAM$` inside a quoted `log` string in a scripted effect is not substituted cleanly ("duo audit $RES$:" printed as "duo auditsr_dark_matter$:", with `error.log` lines), so log text that names a resource is generated per resource. In scripted effect files a variable in log text needs `\\[This.var]`; plain `[This.var]` cuts the line there (event files take the plain form). The zro conservation self-test failed in three of five runs on 2026-12-04: a daily trace showed both stockpiles and the pool drop by 50 on 2200.04.03, a real spend by the game that the auditor accepted as one, so the ledger was right and the test was not. The test now uses living metal, which nothing spent in the test window (PASS, 450).
- **Effect:** in the 8-year solo runs every yearly reading of the pool was positive for every resource; every step-1 run had gone bankrupt in food and energy by year 2.

## Build notes (step 3)

What building and testing the day-1 setup settled (2026-12-03, solo runs through the debug pairing). The setup runs once, at pairing (`duo.50`), with a switch for each part.

- **Homeworld re-tool.** The spec predates 4.x zones, so "out-of-role buildings and districts are replaced by in-role ones" is applied to districts, zones and buildings. The Scholar's capital swaps every rural district (generator, mining, farming, and the volcanic-world equivalents) for one level of its urban district (city, hive or nexus), and its mixed industry zone for a consumer goods zone (Civilian Industries moves into it; a gestalt Scholar gets a research zone). The Industrialist's capital (revised by the user, 2026-12-03) swaps Archives for a housing zone (units 3.6 and 3.7), its mixed industry zone and Civilian Industries for a foundry zone and foundry, and every urban district level but one for a rural district (mining, then farming if the empire uses food, then generator, in turn; zone slots do not depend on the level, so the zones stay). Each capital also gets a planet modifier for rural district slots: `duo_capital_industrialist` (+2 generator, mining and farming slots) and `duo_capital_scholar` (−2 of each), tunables `@duo_capital_rural_slots_*`. On a UNE start the Industrialist's capital goes from 3 city levels to 1 and gains 2 rural districts (generator 3/10, mining 3/9, agriculture 5/10 with the new slots); with Archives as a second foundry (unit 3.6) it had −400 housing and −3 stability from overcrowding, and with the housing zone of unit 3.7 it has −6 housing and −0.04 stability (solo run 2026-12-03). Capitals with none of the three urban districts (habitats, ring worlds, arks, Wilderness) are left as they are. Self-test: `retool_scholar`, `retool_industrialist`. **Settled by the user (2026-12-03):** the consumer goods zone on the Scholar stays, and so do the city-to-rural swap and the slot modifiers above. Archives became a second foundry in unit 3.6, then a housing zone again, as first pitched (the user, 2026-12-03, unit 3.7).
- **Day 1 after the re-tool is different from the model.** Urban zone jobs scale with the district level, so the Scholar's 9 swapped districts raise its capital to 12 city levels, all staffed: about +22 of each research, +89 consumer goods, and −80 minerals and −32 food on the Scholar's capital alone (UNE start). `data/balance_sheet.md` assumed city districts with no zone jobs. In the solo run the AI Industrialist covered it and every pooled resource stayed positive (see the log in `OVERNIGHT.md`); human players have to build mining and farming districts early, as decision (a) for the day-1 gap expects.
- **Wormhole.** A custom bypass type `duo_wormhole` (`common/bypass/duo_bypasses.txt`), spawned in both home systems and linked system to system as vanilla does. The pair can use it from day 1; anyone else needs Wormhole Stabilization. Two engine details: a type that remembers instances showed "Requires exploration" with an unknown destination even with `requires_exploration = no`, so the type remembers no instances and the pair gets `add_seen_bypass_type`; and `add_seen_bypass` refused the bypass targets. The `distance` trigger with `bypass_empire` counts the wormhole as one jump for the pair and not for a third empire without the technology (self-tests `wormhole_pair_path`, `wormhole_closed_to_others`). The tooltip reads "Duo Wormhole, Connected to" the partner's home.
- **Free pact.** `tools/gen_vanilla_overrides.py` writes the whole-file override of `common/diplomacy_economy/00_diplomacy_economy.txt` with one added condition on the `defensive_pact` upkeep: no upkeep while the global flag `duo_free_pact` is set and both sides are the paired empires. The players form the pact themselves. The game allows it only with an embassy (or the Diplomatic Networking tradition) and 20 trust or positive relations, so the setup gives the pair 30 trust each way and the players first establish an embassy (2026-12-12). Tested in game on 2026-12-12 with the console's `debug_yesmen`: the pact was signed in the third month and costs no influence. Without the pact an AI partner can declare rivalry and war on its own partner (seen the same night); `duo_partner_access` ends a rivalry every month, but only the pact rules out a war.
- **Capitals the re-tool skips are common.** In two of three solo runs the random AI stand-in was a nomadic empire whose capital has no city, hive or nexus district; the re-tool skipped it and logged it, and the self-test reports SKIPPED for that partner.
- **Techs the Scholar's path forbids (Parked item 4, option B, decided 2026-12-03).** `duo_industrialist_bound_options` now covers every tech the Industrialist may hold and the Scholar may not: the techs bound to the Industrialist's path, and the techs the Scholar's path forbids directly or through a prerequisite. Each becomes a permanent research option for the Industrialist once it holds the prerequisites. The mirror's exclusions are inherited through prerequisites (`class Exclusions` in `tools/gen_mirror.py`): a tech whose prerequisite a path forbids is out of reach for that path unless the empire already holds the prerequisite. Self-test `path_forbidden_option` (the Scholar is made a Wilderness empire for the check; the Industrialist gets Gene Crops as an option). Any tech the user vetoes in `data/path_forbidden_review.md` will be left out.
- **The Industrialist's starting research options (Parked item 9, option (c), decided 2026-12-03).** The game draws options before the role popup, and no effect removes one. Instead, the Industrialist's research speed in a field drops to −1000% (static modifier `duo_research_block_<field>`, tunable `@duo_research_block`) on any day it researches a tech that is not one of its own options: a shared tech, a repeatable, or a conditional tech the Scholar may also hold. Generated per-field triggers `duo_industrialist_researching_unbound_<field>` (`common/scripted_triggers/duo_research_triggers_generated.txt`) decide it; `duo.40` checks daily. Seen in game as the Industrialist: "No progress!", "+0.00 progress/month", modifier "Duo: Not Our Research −1000%". Blocked points are not banked: the Industrialist's research stockpile read 0 every month while an AI Industrialist researched blocked options for 1.5 years, so nothing is forwarded twice. Self-test `research_block_applied`. An AI Industrialist keeps researching blocked options (it never had other options early); human players see the modifier and pick a bound option or leave the field idle.
- **Generated copies of vanilla files** (the diplomacy override and three modifier icons the custom bypass type needs) are not in the repository, which holds no game files. They are listed in `.gitignore` and generated on the game computer: `python -I tools/gen_vanilla_overrides.py <vanilla_root> <install> <repo>`.

## Build notes (step 4)

What building and testing the extras settled (2026-12-03, solo runs through the debug pairings `duo_debug.4` and `duo_debug.5`). Self-test `duo_debug.40` runs the day after the pairing.

- **Megastructure lock.** `tools/gen_vanilla_overrides.py` writes whole-file overrides of 7 megastructure files (git-ignored). Each locked key gets a condition in its top-level `potential` (country scope for new sites and upgrades), read while the global flag `duo_megastructure_lock` is set (switch `@duo_switch_megastructure_lock`). Ruin repairs stay open. The full classification, the families outside the table above and three decisions are in `data/megastructure_lock.md` (Aetherophasic Engine, Wonder Sphere, Galactic Crucible stage 5: all open to both, decided 2026-12-04). Known gap: script spawns skip `potential`, among them a free Arc Furnace from an event effect. Self-test `megastructure_lock_flag`.
- **Handover.** Decision `decision_duo_handover` on any body (`owned_planets_only = no`, shown where `space_owner` is the deciding empire, as vanilla's life seeding does) of a non-capital system whose starbase one partner owns. It fires `duo.61`, which runs `duo_handover_system`: the starbase, the giver's colonies and megastructures pass by `set_owner`, and bodies the giver controls (uncolonised ones have a controller and no owner) by `set_controller`. A day later `duo.60` runs `duo_handover_resettle` on the receiver. Engine facts found on the way (2026-12-04): a colony that reaches zero pops loses its owner even if a pop is added in the same effect, and so does one emptied in the same instant as `set_owner`; so ownership moves first, and a day later the seed pop is added before the giver's pops leave. A decision's effect is also evaluated for its tooltip, where event targets saved inside it are undefined (script errors), hence the event. Pops move with `create_pop_group = { pop_group = <source> size = 0 effect = { transfer_pop_amount = ... } }`, the vanilla assimilation pattern. Tests (`duo_debug.48`, run by every pairing self-test, checked by `.49`, `.50` and `.42`): system, pops, uncolonised bodies untouched, colony still there 30 days on; all PASS for regular+regular, regular+hive, regular+machine, machine+regular, machine+hive and hive+regular. The decision was also taken from the UI, on an uncolonised planet and seen on a star. A test colony placed on a fallen empire's holy world was lost within 30 days, so the test avoids holy worlds. Not tested in game: the block during a colonisation.
- **Relic gifting.** Edict `duo_gift_relic` (unity 1, 30 days, the AI never takes it) opens `duo_relic.1`, a generated list of the 68 relics (`tools/gen_relics.py`). The chosen relic moves with `remove_relic`/`add_relic`; the giver's `relic_activation_cooldown` goes with it for its remaining days (`export_modifier_duration_to_variable`, then `time_multiplier`), unless the partner already has one. Self-test `relic_gift_with_cooldown` (100 days carried).
- **Research-option forwarding.** Generated in `tools/gen_mirror.py`. At pairing the Industrialist's current options are marked (`duo_preopt_<tech>`); each month an option the Industrialist holds that is not marked, that the Scholar lacks and may research, becomes a permanent option for the Scholar. Self-test `research_option_forwarded`.
- **Diplomatic weight.** `diplo_weight_economy_mult = @duo_diplo_weight_economy` (−0.5) on both role modifiers.
- **Council seat.** Superseded 2026-12-04 by the converted seat (see the build note under the role table): the Industrialist's own `councilor_research` seat (and `councilor_research_nomadic`, `councilor_gestalt_cognitive` for gestalts) becomes the Head of Industry in the generated override of `common/governments/councilors/00_councilors.txt`, at +2% per level (`@duo_head_of_industry`) on energy, minerals, food and alloys from jobs and on chemists, translucers and gas refiners. The pairing takes the scientist off that seat and renames it (`duo_extras_effects.txt`). The first build, two added seats `councilor_duo_industry` and `councilor_duo_industry_gestalt` beside an empty Head of Research seat, is gone. The Scholar keeps its Head of Research (seen in the two-client session).
- **Modifier copy.** `data/modifier_copy_list.txt` lists 605 vanilla static modifiers: country scope, a role resource in their effects, added by events, situations, anomalies, archaeology, astral rifts, enclaves, trade deals or relic activations (drawn up by script from the 4.6.1 files; scope inferred, not traced per event). `tools/gen_modifier_copy.py` checks every key against the vanilla files and writes `duo_modifier_copy_generated.txt`. Monthly in `duo.10`: a listed modifier one empire holds and the other lacks is copied (permanent, marked by the flag `duo_copy_<key>`) and removed when the original ends; a copy is never copied back. Switch `@duo_switch_modifier_copy`. Limits: relic passives are inline country modifiers, not named ones, so they are not copied (gifting the relic is the answer); if an empire holding a copy later gets the original from its own event, the copy's removal takes the original with it. Self-tests `modifier_copy_added`, `modifier_copy_removed`.
- **Starting research options (the user, 2026-12-03: "start with -10 or something such that no options appear and then give back research options to the person who chooses scholar").** Built with a define, not a modifier: `common/defines/duo_defines.txt` sets `NGameplay` `NUM_TECH_ALTERNATIVES` to 0 (a partial defines file; every other define keeps its vanilla value). A modifier cannot do it, because the first draw comes before any script runs (a lock modifier at game start left all three fields with options). With the define at 0 the game starts with no random options in any field (seen: "up to 0 new options"); options that something else adds, such as the fixed society option at game start, still show. The static modifier `duo_tech_alternatives_base` (+3, `@duo_tech_alternatives_base`) gives them back: in `duo.1` to every country that is not a duo candidate, in `duo.6` (`on_country_created`) to any country made later, and in `duo.10` to the Scholar at the first monthly pulse after the pairing (the "second month" the user asked for earlier). The Industrialist never gets it, and the pairing removes it from a debug stand-in. An empty field refills by itself within about ten days of the modifier arriving (probe: 0/1/0 on day 2, 3/3/3 on day 11; the Scholar had three physics options on 2200.02.12 after the 02.01 pulse), so every AI empire also starts its research a few days late. The research block (step 3) stays for options added by events. Self-tests `industrialist_no_options_back` and `scholar_options_given_back` (35 days on). Tested solo with the lone human treated as a candidate for one run (a local change, not kept).
- **Self-test and the council.** The step-1 check `path_forbidden_option` makes the Scholar a Wilderness empire for a moment; a few days later the Scholar's council is empty (only the ruler left, the other seats locked). Bisected 2026-12-03: an unpaired game and a pairing without the self-test keep a full council; the self-test without this check keeps it; the check alone empties it. The check now runs only from the console (`duo_debug.44`, in a throwaway game); the default self-test logs it as SKIPPED.
- **Testing note.** Monthly log lines with the same text do repeat in `game.log`; an earlier note here said repeated lines were dropped, which was wrong. Why one second pairing in a session logged fewer lines is not known; a fresh session logged everything.

## Build notes (step 5)

What building and measuring the spacing mod settled (2026-12-04, single player, medium galaxies). Numbers in `data/spacing_results.md`; the mod's own notes in `even_spacing/README.md`.

- **Regular empires: one cluster per empire.** `tools/gen_even_spacing.py` writes the five galaxy size files with `cluster_count` at one per empire (max 100 instead of 6), `cluster_radius` at 10% of the galaxy radius and `cluster_distance_from_core` at 60%. The copies are vanilla files, git-ignored and generated on the game computer. In four test galaxies (cartwheel, elliptical, 2-arm spiral, ring) the spread of nearest-neighbour distances between homes was 0.21 (standard deviation over mean) against 0.59 in 30 vanilla cartwheel galaxies and 0.66 in two vanilla elliptical and spiral ones; the closest pair averaged 98 units against 53. Claimable space (systems nearest to each home by jumps) still varies: largest over smallest 2.5 to 9, against 22 on average in vanilla.
- **One cluster the size of the galaxy** (the approach of the old Workshop mod) was worse than vanilla in a test galaxy: the homes went to the rim in bunches, with one near the core (spread 0.77, share spread 1.2). Not used.
- **Fallen empires and marauders.** No setting controls their distance to other empires (`HOOKS.md`, spacing). With the new clusters their homes sat 4 to 18 jumps from the nearest regular home, about as in vanilla. Shipped as the spec's fallback: regular-empire spacing only.
- **Loads clean:** a full start-up and exit with the mod on left `error.log` empty.
- **Not tested:** galaxy sizes other than medium, multiplayer placement options, and Random placement (the generator can write `RANDOM_START_DISTANCE` with `--random-start-distance`). In one elliptical galaxy the player's home and a Shattered Ring empire sat 45 units apart; why is not known.

## Build notes (after the first two-client session)

Built 2026-12-04 from `TESTPLAN.md` part 1, section A, and checked in a single-player game through `duo_debug.4` (run S1).

- **Relic edict name (A1).** The keys are `edict_duo_gift_relic` and `edict_duo_gift_relic_desc`, as vanilla names edicts. The edict list shows "Duo: Gift a Relic".
- **Head of Industry seat filled at pairing (A2).** `duo_fill_hoi_seat` (in `duo_swap_research_seat`) seats an idle official, or a new level-1 official, in the converted seat chosen by government. Self-test `head_of_industry_seated_at_pairing`.
- **Head of Industry tiers (A3).** Static modifiers `duo_hoi_tier_4`, `_8`, `_10` on the Industrialist, one at a time, set each month by `duo.71` (`duo_hoi_tier_update`) from `value:councilor_level|TYPE|<seat>|`, which reads the seat's level from country scope (an empty seat reads 0). Limits are totals (1, 3, 999 for unlimited) on `dyson_swarm_limit_add` and `arc_furnace_limit_add`, which vanilla compares with the number built; build speed +10/25/50%; upkeep −10/−25%. Tunables `@duo_hoi_t*`, switch `@duo_switch_hoi_tiers`. Flags `duo_hoi_reached_4/8/10` for the story popups. Self-tests `hoi_tier_*` set the councilor's level with `set_skill` and read the limits a day later: +1, +3 and +999.
- **Quarterly research report (A4).** Every tech the mirror gives sets `duo_q_<tech>` on the receiver and counts it; a repeatable level counts in `duo_q_rep`. Every third monthly pulse (`@duo_report_months`), a human partner with something to report gets `duo_report.1`; an AI's flags are cleared. The popup's description is a list of `success_text` entries, one per tech, each the tech's own name key by reference (`duo_q_<tech>:0 "- $<tech>$"`), so no game text is copied (`tools/gen_mirror.py` writes the event, the clear effect and the localisation). The game starts each `success_text` on its own line, and the font has no "•" (shown as "?").
- **Nucleotide Isolation (A5).** `duo.70`, from `on_tradition_picked` and the yearly country pulse, sets the three harvested-DNA flags once the vanilla trigger `has_mutation_nucleotide_isolation_tradition` holds. Drake-Scaled, Voidling and Polymelic then show in the template window with no requirement left but trait points. The trait list is not alphabetical: these three sit near the end. Switch `@duo_switch_nucleotide_leviathans`; console test `duo_debug.85`.
- **Partner borders and intel (A6).** `duo_partner_access`, at pairing and every month: borders open both ways with `forced = 10`, and intel on the partner topped up to `@duo_partner_intel` (70). A script can still close them despite `forced` (self-test), so the monthly check reopens them.
- **Debug edicts (A7).** "Duo Debug: Run the Self-Test" and "Duo Debug: Print the Pair's State" fire `duo_debug.20` and `duo_debug.10`, shown only to a human while the global flag `duo_debug` is set. The print edict gave the same lines as the console.
- **Natural Wormhole event (B4).** The Duo wormhole counts as a natural wormhole, so vanilla's `apoc.5` ("If it could somehow be stabilized...") fired for the first ship through it. The pairing now sets `encountered_first_wormhole` and the seen type `wormhole` on both partners, as vanilla does for origins that start beside a wormhole. The cost: no flavour popup when the pair finds a real natural wormhole.
- **Storage-full alert (B5).** The alert's condition is in the engine; `common/alerts.txt` only holds its look. `localisation/replace/duo_replace_l_english.yml` adds a line to its text: the pool holds both empires' storage combined, and the top bar shows at most the empire's own storage.
- **Scripted effects and log brackets.** A `[This....]` in a `log` inside a scripted effect must be written `\\[This....]`, or the game reports an invalid macro (seen again 2026-12-04). Events need no escape.
- **Global events have no country scope.** A variable set in `duo.10` (an `event`, not a `country_event`) is lost silently; the report's month counter lives on the Scholar.

Checked the same day in runs S2 (the player as the Industrialist, from `duo_debug.5`) and S3 (the 2250 multiplayer save, copied to its own folder and loaded in single player):

- **Shared debt (B6).** Spending 1,800 energy from each empire on the same day put the pool at −200: both stockpiles held at 0, the pool was repaid by the next payday, and the modifier went. The debt self-test passes on its own; run beside a manual overdraft its "cleared" check fails, as it should, because the pool is still in debt.
- **Trade policy (B7).** After the Industrialist picks a policy, `duo.41` sets conversion back to none, and from the next month its own trade income is about 0 while its trade (about 28 a month) reaches the Scholar through the trade line. (Superseded 2026-12-04: trade is free in both roles; TESTPLAN B10.)
- **Handover from the UI (B9).** The decision on a colony hands the system over at once; the next day "resettled".
- **Older saves (B1).** The 2250 save loads with the pair intact (64 techs each), a clean audit (990,487 checks, 0 mismatches), and the Scholar's borders, closed to the partner, reopened on the first monthly pulse. Two gaps, both fixed: the Head of Industry seat was empty (filled at pairing only), and the report counters did not exist. `duo.71` now fills an empty seat for an AI Industrialist, and once for a human one with no `duo_hoi_seated_at_pairing` flag, with a 180-day cooldown so a failed fill cannot make a leader every month; `duo_q_report` creates missing counters. The AI Scholar kept its own four seats filled.

## Distribution and testing

- The mod is distributed as an unlisted Steam Workshop item. Uploads go through the launcher's mod tools under the user's Steam account.
- Reported pitfalls: subscribing to your own mod confuses the launcher, a stale local copy can override the subscribed one, and the launcher should be restarted before an upload.
- The build and its tests run in a session on the user's own computer, with desktop control granted there. A cloud session could not be given a folder on that computer (Windows, checked 2026-12-03). Solo tests run through the debug pairing. Two-client tests run on a second computer if the user sets one up; otherwise they wait for the players.

## Test plan and usage budget

### Keeping tests cheap

Model usage is spent on turns, not on game time. The game therefore does the checking and the session reads the result.

- **Ledger auditor.** A second, independent calculation of the pool runs inside the mod and logs any mismatch. The invariant: sharing creates and destroys nothing, and both top bars equal the pool whenever it is not in debt.
- **Logs and save files.** Checks read `error.log`, `game.log` and the text inside save files. Screenshots are kept for what only the interface can show: the top bar, tooltips, the role popup and greyed-out megastructures.
- **Unattended soak runs.** A long run is started, left alone, and read at the end. It costs almost nothing while it runs.
- **Launching.** Starting the game and loading a save without clicking through the launcher is unverified. If it cannot be done, each run costs a few desktop-control actions.

### Exit criteria

"Free of bugs" cannot be certified for a script mod, least of all on a game version that is still getting desync patches. The build is called done when all of these hold:

1. Every feature in this spec has an automated check, and it passes.
2. Loading the mod adds no lines to `error.log` compared with vanilla.
3. The auditor reports no mismatch over three soak runs of at least 150 in-game years each.
4. The same runs finish on two clients with no desync, and the two clients' ledger logs are identical.
5. Saving, rehosting and rejoining leave the roles, the pool and any debt unchanged.
6. A fresh start as each broad empire type (regular, hive, machine) runs 50 years clean.

Not covered: every combination of origin, civic and crisis, performance past the soak length, mixed operating systems, and later game patches. Each new patch needs the regression step again.

### Tiers

Usage is given as a fraction of one week's limit on the user's plan.

| Tier | Contents | Estimated total |
| --- | --- | --- |
| Lean | Solo tests through the debug pairing, the auditor and soak runs. Criteria 4 and 5 are first met in a real session with the partner. | About 0.9 |
| **Standard (assumed)** | Lean plus two-client tests on a second computer, covering all six criteria. | About 1.2 |
| Thorough | Standard plus a matrix of origins and trade policies, soak runs through the end-game crisis, and several galaxy shapes for the spacing mod. | 2 or more |

### Estimate by step, standard tier

| Step | Share of one week's limit |
| --- | --- |
| 0. Hook check | 0.10 |
| 1. Core link | 0.10 |
| 2. Treasury | 0.25 |
| 3. Day-1 setup | 0.08 |
| 4. Extras | 0.20 |
| 5. Spacing mod | 0.08 |
| 6. Two-client tests and fixes | 0.25 |
| 7. Final regression | 0.08 |
| Rework allowance | 0.10 |
| **Total** | **About 1.2** |

- **Confidence: low.** The plausible range is 0.5 to 2.5. The plan's limits are not published as token counts, and the test loop has not been measured against a live game.
- **Calibration.** The user notes the weekly usage figure before and after the hook check. The table is rescaled from that.
- **Scheduling.** The plan lets at most half of a week's limit go to the most capable model (plan help pages, checked 2026-12-03). Spread over three to four calendar weeks, the work takes roughly a third of each week's limit.
- **What raises it.** Testing by screenshot instead of logs, a treasury hook that does not exist in 4.6 and forces a redesign, or an engine desync that looks like a mod desync.
- **Not in the table.** Path-bound technology handling (round 8) adds a generator and a review pass, mostly in steps 0 and 1. It is small next to the range above.

### Second computer

- A session attaches to one computer and stays tied to it. Two computers need two sessions, and both draw on the same plan limit. This is documented for file access and assumed for desktop control.
- Layout: the main session runs on the host computer. A helper session on the second computer launches the game, joins, readies up and reports its logs. If the sessions cannot coordinate, the user clicks Join on the second computer for each run.
- Steam Family Sharing does not let two accounts play one copy at the same time, so the second account needs its own copy of the base game (Steam Support, checked 2026-12-03).
- In multiplayer the host's DLC applies to every player, according to Paradox forum staff and player reports, with one conflicting report. The account that owns the DLC hosts.
- The second account can subscribe to the unlisted Workshop item, which also tests the partner's install path.
- Both computers need the same game version and identical mod files, or the second cannot join.
- Getting the mod there (2026-12-04): the generated vanilla copies are not in git, so the second computer does not clone. The game computer packs both built mods into `<userdata>/mod/stellaris_duo_transfer/stellaris_duo_pack.zip`, with descriptors, a sha256 manifest naming the commit, and `SECOND_COMPUTER.md` (setup steps). The user copies the zip across; the helper session unpacks it and checks the manifest. Only the game computer commits. Repack and copy again after every mod change.
- The folder link and desktop control should be proven on the first computer before a second copy of the game is bought.

## Technical approach (unverified until the 4.6 game files are available)

### Shared treasury

Two parts work together.

**Budget line, for income.** For every pooled resource, each empire carries a modifier equal to its partner's own net monthly income.

- The engine then pays both empires the joint net, the top bar shows the joint figure, and the tooltip lists the partner's share as one line.
- Own net is the net income read from the engine minus the partner amount currently injected.
- The injected amounts are refreshed daily except on day 1 of the month, so the value in force when the engine pays monthly income is always known.

**Ledger, for spending.** For each pooled resource the mod keeps a hidden true total `P` and the value it last wrote to each empire, `wA` and `wB`. On each sync:

1. Read both stockpiles, `a` and `b`.
2. `P = P + (a − wA) + (b − wB) − D`. `D` is the income that was paid twice: the two injected amounts, subtracted once after each monthly payment.
3. Write `P` (limited by the storage cap) to both stockpiles.
4. Read both stockpiles back and store them as `wA` and `wB`, so clamping by the engine is not mistaken for spending.

A negative `P` is shared debt. Both stockpiles sit at zero until joint income repays it.

**Fallback.** If the budget line cannot be built, the ledger runs alone (`D` is zero) and a separate panel shows the joint net.

**Trade is a special case.** Policy conversion acts on net trade, so the budget line for trade has to account for it. The Industrialist is given a no-conversion policy. The exact handling depends on whether the engine reports net trade before or after conversion. If the engine exempts some trade from conversion, as the user reports for branch offices, the mod has to read the two kinds apart: the Industrialist's exempt trade reaches the pool unconverted, and its convertible trade is converted once, at the Scholar's policy. (Superseded 2026-12-04: no special case. Trade carries no penalty, each empire converts its own, and trade is pooled by the ledger without a budget line; see the treasury notes.)

Known limits:

- The tooltip shows the partner's net as one line, not the partner's itemized jobs and upkeep.
- The engine clamps stockpiles at zero and at the storage cap, so changes that hit either limit are lost to the ledger.
- The budget line must not be scaled by any other modifier, or the double-count correction is wrong.

### Technology and research

- When either empire gains a tech, grant it to the other (`give_technology`, or `copy_techs_from`). Hook check: `copy_techs_from` honours draw weights, so it would skip the never-drawn techs (Galactic Wonders and others) even for a partner that qualifies; the mirror uses `give_technology` per tech with `message = no`, driven by the generated table.
- Hook check: the generated table has a case the rules above do not name: a tech that a path **forbids** (for example `tech_psionic_theory` for the Endbringers and Mindwardens origins). Decided by the user (2026-12-03): the mirror does not push such a tech to a partner on that path. The 47 cases are to be reviewed one by one later; until then the rule covers all of them.
- Hook check: there is no daily on_action. The daily sync is a self-rescheduling event (`days = 1`). Its order against the monthly payment is a probe.
- Hook check: every vanilla object the mod changes (megastructures, council seats, the pact upkeep, the trade policy) is overridden by replacing the whole vanilla file under its own name. Redefining a single key works but logs one `error.log` line per key, which the exit criteria do not allow.
- Block the Industrialist from researching technologies, for example by reducing its research alternatives to zero.
- The Industrialist probably still needs some hidden research capacity, because special projects are tied to a research department.
- The Industrialist's research income is forwarded to the Scholar as a budget line.
- Project capacity (round 7): the Industrialist carries a research line equal to the Scholar's own output in each field. With technologies locked it can only be spent on special projects. Each side's own output is read net of the line injected from the other, so the two lines cannot feed each other.
- Research options are forwarded by polling a tech list generated from the game files: for each tech the Industrialist has as an option and the Scholar lacks, add it to the Scholar with `add_research_option`.
- `add_research_option` is reported to fail when the empire is not allowed to research the tech. The same-type pairing rule removes most of this problem; the tech files should still be scanned for gates that can differ inside one empire type, and for gates that depend on territory.
- Binding (round 8): the mirror skips a tech when the receiver does not satisfy the requirement that binds it. The check is a built-in trigger where one exists, otherwise one generated trigger per bound tech, copied from the tech's own conditions. Requirements written as draw weights are extracted by the generator and reviewed by hand. The check repeats monthly, so a partner that qualifies later receives the tech then.
- The Industrialist's own bound techs (round 8): each is added with `add_research_option` once the Industrialist qualifies and holds the prerequisites. This depends on permanent options showing when research alternatives are zero.

### Penalties

- The −90% is applied per resource to job output, so a job with mixed output loses only its out-of-role part.
- An exemption for a specific job is a matching positive modifier on that job's own category.

### Wormhole

- Spawn two natural wormholes at game start and link them.
- The pair needs access on day 1 without receiving wormhole travel in general, which points to a custom bypass type with its own access rule.
- One modder reports that script-spawned wormholes could not be explored.

### Alliance

- No script effect that creates a defensive pact has been confirmed.
- The pact's cost appears to be a define (`DEFENSIVE_PACT_INFLUENCE_COST`). Changing it would affect every empire, so the pair is refunded through an influence line instead.
- Hook check: no effect forms a pact (the players click it). The upkeep is not a define: it is the `defensive_pact` entry in `common/diplomacy_economy/00_diplomacy_economy.txt`, 1 influence per pact, with a trigger. Overriding that file with a "not the partner" condition would make the pair's pact free with no refund line. Decided by the user (2026-12-03): the override. The pair's pact is free through a whole-file override of that file; the refund line is dropped.

### Joint-books correction

- Economy-based diplomatic weight can probably be halved with a modifier (`diplo_weight_economy_mult`).
- No knob is known for the economy part of relative power as the AI sees it. It may stay inflated.

### Script hooks to confirm in the game files

- Reading net income per resource (`resource_income_compare` through `export_trigger_value_to_variable`, or a dedicated export effect)
- `export_resource_stockpile_to_variable`
- Flat income and upkeep modifiers per resource at country level, and whether a custom economic category can give them a named tooltip line
- `add_modifier` and `add_resource` with a variable multiplier, including negative values
- Whether `add_resource` clamps at the storage cap, and how the engine treats a stockpile above its cap
- Storage cap modifiers (`country_resource_max_add` and per-resource variants) and reading their totals
- A daily tick (on_action or a self-rescheduling event) and its order relative to the monthly income payment
- `copy_techs_from`, `give_technology`, and how repeatable tech levels are copied
- A modifier for the number of research alternatives
- `has_tech_option` or an equivalent trigger
- How special projects consume research in 4.6
- `spawn_natural_wormhole`, wormhole linking, and `common/bypass` definitions
- Which jobs and pop categories produce trade in 4.6, and how `common/trade_conversions` works
- Whether trade from branch offices bypasses policy conversion and arrives as trade, and how the engine tells that trade apart from convertible trade (requested by the user after round 8)
- Whether trade income above the storage cap is converted through the policy, and what happens to it under a no-conversion policy
- For the role balance sheet: job outputs and upkeeps, the starting homeworld's jobs and Civilians, district caps, and the outputs, costs and build limits of Arc Furnaces, Dyson Swarms, Dyson Spheres and Matter Decompressors
- Whether a planet transferred by script stays with its new owner when the starbase belongs to someone else, and how to transfer a whole system
- An effect that forms a defensive pact, and the pact's upkeep value
- `diplo_weight_economy_mult`, and how economic relative power is computed
- `add_relic`, `remove_relic`, and the relic activation cooldown
- Megastructure definitions and whether single entries can be overridden
- Council position definitions, whether default seats can be swapped in 4.6, and the gestalt equivalents
- Per-resource job output modifiers and how they stack with job-specific ones
- Cluster settings in `map/setup_scenarios`, and any defines for fallen empire and marauder placement
- How a special project with a research cost progresses, and whether it pauses technology research in that field
- A trigger that tells whether an empire is allowed to research a given technology (`can_research_technology` is the candidate), and whether it tests `potential` alone or prerequisites as well
- Reading and adding naval capacity, and whether its sources in 4.6 are flat values or multipliers
- Whether extraction jobs and refining jobs for rare resources have separate job categories, and whether refinery buildings still exist in 4.6
- How empire size scales tradition and edict costs in 4.6
- A flat influence income modifier at country level
- Whether a permanent research option still appears when the number of research alternatives is zero
- Which technologies require a chosen path (ship type, ascension perk or tradition tree, origin, civic, species trait) or an ethic, whether the requirement sits in `potential` or in a zero draw weight, and which technologies build on them
- Whether `give_technology` and `add_research_option` refuse a tech when the target empire fails its `potential`
- A trigger for an empire's ship type
- The Galactic Wonders perk in 4.6: which structures count as built or repaired, whether Arc Furnaces and Dyson Swarms count, which research options it grants, and whether megastructure construction checks the technology or the perk

## Companion mod: even empire spacing

The request: spread every empire, fallen empire and marauder evenly at galaxy creation, so each has about the same claimable space.

- **Regular empires.** Placement in clusters mode is driven by `cluster_count`, `cluster_radius` and `cluster_distance_from_core` in the map setup files. Setting one cluster the size of the galaxy spreads empires evenly inside it. An existing Workshop mod, No Clustered Starts, does this; its changelog shows updates for 4.0.2 and 4.1 and nothing later. The technique is rebuilt for 4.6 here.
- **Fallen empires and marauders.** The engine places these separately, and modders report they could not control where they spawn. A research spike will look for knobs in the files. If none work, the mod ships with regular-empire spacing only.
- **Limit.** Equal claimable space cannot be guaranteed in a generated galaxy. Hyperlane choke points and fallen empire positions still vary.

## Known risks

- **Research efficiency.** The pair pays for each tech once and only the Scholar's size counts. The dominant strategy is a compact Scholar and an Industrialist that takes all the territory. This is accepted.
- **Industrialist agency.** The Industrialist has almost no research gameplay: only the technologies bound to its own path (round 8). Its plate is economy, expansion, alloys and fleets.
- **Mis-roled planets.** At −90%, a conquered or badly placed planet in the wrong empire is close to worthless. Handover is the remedy.
- **Vanilla overrides.** The megastructure lock changes vanilla objects, so it can break on any patch that touches megastructures.
- **Breadth of empire types.** Hive, machine and regular pairs each need their own job and resource lists, and exotic origins are untested.
- **AI on a dropped empire.** The engine hands a dropped player's empire to the AI, which can spend the pool. The players pause instead.
- **Workshop updates.** A Workshop item updates on both machines as soon as it is uploaded, so an upload during a campaign can break it.
- **Multiplayer stability.** 4.5.4 (2026-11-11) was mostly desync fixes and the 4.6 dev diaries are still about multiplayer stability. Engine desyncs will be hard to tell apart from mod desyncs.
- **Knowledge gap.** Scripting details here are from knowledge of the game up to about 4.2. Patches 4.3 to 4.6 changed the economy, pops, factions and ideologies. 4.3 also moved rare-resource production into district specializations and overhauled naval capacity (ship sizes about five times larger, base capacity 50, anchorages with trade upkeep); these points come from search summaries at medium confidence.
- **Test automation.** Desktop control of the game, launching it without the launcher, and coordination between two sessions are all unverified.
- **Early-game load.** At an even split of planets and pops the Industrialist cannot carry basic upkeep for both empires, and day 1 is an even split. See the role balance section.
- **Tech binding.** The table of bound technologies is built by reading conditions out of the tech files. Requirements written as draw weights are easy to misread, so the table needs a manual pass after every patch.

## What the hook check can still change

Every decision in this spec was made without the 4.6 files. The points below depend on a script hook that has not been confirmed. Where the user already chose a fallback, it is listed. The rest come back to the user with the hook check report.

| Design point | Depends on | If it fails | Hook check (2026-12-03) |
| --- | --- | --- | --- |
| Joint net income on both top bars | The budget line: a flat income modifier per resource that can be set from a variable | The ledger runs alone and a separate panel shows the joint net. | **Hook found.** `country_base_<resource>_produces_add` exists for every pooled resource, `add_modifier` takes a variable `multiplier`, and income, stockpile and cap can each be exported to a variable. Open for the probe: negative multipliers, and whether exported income is net of upkeep. A named tooltip line through a custom economic category is uncertain; without it the line shows as "Base". |
| Research lock on the Industrialist | A way to stop technology draws, such as zero research alternatives | Comes back to the user. | **Hook found, probe open.** `num_tech_alternatives_add` exists (base `NUM_TECH_ALTERNATIVES = 3`); vanilla never goes below -1, so whether -3 gives zero cards is a probe. |
| Bound techs on the Industrialist's research screen | Permanent options that still show when research alternatives are zero | Comes back to the user. A hidden timer is the nearest substitute. | **Hook found, probe open.** `add_research_option` is "permanent until researched"; whether it shows with zero alternatives is a probe. |
| Unbinding a hard-gated tech | The engine granting a tech to an empire that fails its `potential` | The tech stays bound (round 8). | **Probe open**; the fallback stands either way. `can_research_technology` tests `potential` (of the tech and its prerequisites), not held prerequisites or weights, so it is the binding check where the gate sits in `potential`. |
| Planet handover | A transferred planet staying with its new owner | The whole system is handed over (round 6). If that fails too, handover is dropped (round 3). | **Hook found, probe open.** `set_owner` works on planets, starbases and megastructures; no single system-transfer effect, so a system moves by setting the owner of the starbase, each colony and each megastructure. |
| Free defensive pact on day 1 | An effect that forms a pact | The players click it once on day 1. The refund still makes it free. | **No effect exists: fallback taken.** The players click the pact once on day 1. New: the pact's upkeep (1 influence per pact) is a scripted entry in `common/diplomacy_economy`, not a define, so overriding that file could make the pair's pact free directly instead of a refund line. Decided by the user: override, no refund line. |
| Wormhole between the home systems | Script-spawned wormholes that can be used, and a bypass open to the pair only | Comes back to the user. | **Hooks found, probe open.** `spawn_natural_wormhole` and `link_wormholes` exist and vanilla uses them; a custom bypass type can carry `country_can_use` (pair only) and `requires_exploration = no` (which answers the report that spawned wormholes could not be explored). The custom type loads cleanly given three loc keys; whether the spawn effect accepts it is a probe. |
| Different rules for extracting and refining rare resources | Separate job categories for the two | Every rare-resource job becomes neutral (round 7). | **Resolved, rule kept.** Extraction is extra output on the ordinary miner, technician and farmer jobs; refining has its own jobs and categories (chemist, translucer, gas refiner). Refining is penalised through `planet_chemists_volatile_motes_produces_mult` and its two siblings, so extraction stays unpenalised. Open: how refinery-building output on industrial jobs is booked. |
| Head of Industry seat | Council seats that can be swapped, including gestalt ones | Comes back to the user. | **Feasible.** Seats are plain definitions with `possible` and `optional` triggers; a new seat plus a changed `possible` on `councilor_research` and `councilor_gestalt_cognitive` does it. The override must replace the whole councilor file (single-key overrides log errors). Seat count and the empty-seat penalty are probes. |
| Forwarding lump-sum research from the Industrialist | Reading research stockpiles | Those points are lost. | **Feasible, built.** A one-off grant lands in a research stockpile that the stockpile export reads (probe 2026-12-03, `HOOKS.md`); the Industrialist's stockpile is moved to the Scholar each month. |
| Even spacing of fallen empires and marauders | Placement settings in the map files | The spacing mod covers regular empires only (round 4). | **Partly.** Marauder homes are chosen by `usage_odds` in overridable solar system initializers, so they can be steered. Fallen empires only have two defines for distance from the rim and the core. Regular spacing works as planned (`cluster_count`, `cluster_radius`, `cluster_distance_from_core` exist). |
| Halving economy-based power as the AI sees it | A modifier for it | It stays inflated. Diplomatic weight is still corrected. | **No modifier: fallback taken.** It stays inflated. `diplo_weight_economy_mult` exists for the diplomatic weight correction. |
| A survivable day 1 | Starting stockpiles and Civilians bridging the gap in basic resources after the re-tool | Comes back to the user with the size of the gap and the options. | **Decided: no lever.** The players build farming districts and artisan jobs early. Modelled gap per month: consumer goods -20 (pool lasts about 10 months), food -16 (about 2 years), energy -13 (about 2.5 years, before fleet upkeep), minerals -8. See `data/balance_sheet.md`. |
| Branch office trade arriving unconverted | 4.6 exempting it from policy conversion, in a way script can tell apart | If 4.6 converts it, it is converted like any other trade and the user is told. If script cannot tell it apart, it comes back to the user. | **Dissolved.** Branch offices pay their owner a share of the host planet's trade value **as energy**, not as trade, so there is no branch-office trade to convert. The user is told. |

## Open questions

None. Rounds 1 to 8 settled everything that can be decided without the game files, and the one question from the role balance analysis is decided:

- **Even split** (decided 2026-12-03). Two empires with the same number of planets and pops are not expected to hold up both ends. The uneven shape is intended: the Industrialist is the larger empire. The mod only has to make day 1 survivable. The rejected option was to rebalance the roles until equal-size empires hold, which would have reopened the −90% penalty and the penalties-only decision from round 2.

## Needed from the user before the build

- Done 2026-12-03: a copy of the vanilla `common/`, `events/`, `map/`, `interface/` and `localisation/english/` folders in `_vanilla_ref/` under the Stellaris user-data folder
- Done 2026-12-03: the script documentation (the game writes it to `logs/script_documentation/` at start-up)
- A session with the screen unlocked, to run the in-game probes (unit 0.12)
- Desktop control, for test runs
- The weekly usage figure from the plan's usage page, noted before and after the hook check, to calibrate the estimate
- Decided 2026-12-03: no folder on that computer can be reached from a cloud session, so the build runs in a session on the computer itself and starts from this spec and `OVERNIGHT.md`
- Optional, for two-client tests: a second computer with its own Steam account that owns the base game, the same game version, the Claude desktop app signed in to the same account with computer use turned on, and Stellaris set to windowed or borderless

## Build notes: story popups

- Text lives in `localisation/english/duo_story_l_english.yml`, keys `duo_story.<popup id>.name / .desc / .a`. Each nation has its own event, title, text and option at every milestone.
- The three knowledge steps (75, 150, 300 shared techs) cut the game into four stretches. A popup with a text per stretch keeps its id as a hidden router that reads the global flags `duo_story_techs_step1/2/3` and fires the popup whose id is the router's id with the stretch appended. A milestone with fewer texts shows the nearest one.
- The Pact popups route on the wormhole switch, so a game without the wormhole gets wording without it. Later texts still use the two nations' names for the wormhole; a game with the wormhole off needs those reworded or hidden.
- The crisis popups choose their text by the `duo_story_crisis_<name>` flag with one desc block per crisis.
- The loss popups (24101 to 24134) choose between two texts the same way, by the flag `duo_story_loss_destroyed`: one desc block for a world destroyed, one for a world taken. The megastructure, city world and Custodian have texts for stretches 2 to 4; each Head of Industry level has two (level 4 stretches 1 and 2, level 8 stretches 2 and 3, level 10 stretches 3 and 4).
- The ascension paths (milestone 14, popups 1410 to 1493) received text on 2026-12-12: four popups per path, by who took it and whose popup it is. In the three machine paths the nation that took the path speaks as a machine intelligence.
- Not yet built: hive and machine wording for the other milestones. Merged into the working branch on 2026-12-12; nothing in the story series has been run in the game yet (`PREGAME.md`, phase 1).
