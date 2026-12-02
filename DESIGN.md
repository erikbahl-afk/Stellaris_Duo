# Stellaris Duo — design spec

- **Status:** pre-build interview in progress. No mod code yet; waiting on access to the game files.
- **Last updated:** 2026-12-02, after interview round 4.
- **Target game version:** Stellaris 4.6.x (4.6.1 is live as of 2026-12-02). The game version is pinned per campaign and the mod is updated between campaigns.
- **DLC:** the host owns everything except Willpower.
- **Other mods in the playset:** none.
- **Usual game settings:** medium galaxy, varying shapes, default numbers of AI empires, fallen empires and marauders, no advanced starts.

This repo will hold two mods: **Stellaris Duo** (the linked-empires mod) and a separate **even spacing** mod.

## Concept

Two human players run two separate empires that are permanently linked. They share one treasury and one technology pool, and each takes a complementary role so that neither empire works alone.

| Role | Makes |
| --- | --- |
| **Producer** (name under review) | Basic resources (energy, minerals, food), rare resources (motes, gas, crystals), alloys |
| **Scholar** | Research, unity, consumer goods, trade |

Everything either one makes goes to both.

## Decisions

### Round 1

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Audience | Private mod: two humans vs AI. Multiple duos or a public release are not goals, but should not be designed out. |
| 2 | Power target | A duo is meant to be clearly stronger than two normal allied empires. AI difficulty is raised to compensate. |
| 3 | Resource sharing | Common pool. Each empire's top bar shows the **full** pool and either can spend all of it, so a big purchase needs the pool to reach its cost once, not twice. |
| 4 | Physical link | Sharing itself is abstract: instant, galaxy-wide, cannot be cut. In addition, a wormhole connects the two home systems. |
| 5 | Enforcement | Soft: a heavy output penalty on out-of-role production. |
| 6 | Role set | Exactly two fixed roles: Producer and Scholar. |
| 7 | Technology | Instant mirror. The Producer cannot research technologies at all and only receives what the Scholar finishes. |
| 8 | Unity | The currency is pooled. Each empire buys its own traditions and ascension perks. |
| 9 | Alloys and consumer goods | Producer makes alloys, Scholar makes consumer goods. Both are pooled. |
| 10 | Military | Both empires field full fleets from the pooled alloys. |
| 11 | Lifecycle | Roles are fixed at game start, the pair is bound on day 1, and the link is permanent. No divorce. |

### Round 2

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Overdraft | Allowed. If both spend the same pool before a sync, the shared debt is repaid from joint income before the pool refills. No added penalty. |
| 1b | Income display | The monthly figure beside each resource should show the pair's true joint net. Preferred: income and spending are genuinely shared. Minimum: the displayed plus or minus is correct. |
| 2 | Tech cost basis | The Scholar's own empire size only, as in vanilla. The Producer's size never raises tech cost. Needs no code. |
| 3 | Empire types | Anything except nomads. Both players pick the same broad type: regular with regular, hive with hive, machine with machine. |
| 4 | Role selection | A day-1 popup. Origins and civics stay free. |
| 5 | In-role bonus | None. Penalties only. |
| 6 | Out-of-role penalty | −90%, a near-lock. |
| 7 | Producer's incidental research | Forwarded to the Scholar as research points (stations, anomalies, debris, event rewards). |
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
| 7 | Planet handover | A planet decision that transfers the planet to the partner, if feasible. If it proves a real roadblock, drop it. |
| 8 | Tunables | Hard-coded in one clearly marked file. |
| 9 | Joint-books correction | Halve each empire's economy-based power and economy-based diplomatic weight, to offset both sets of books showing the joint income. |
| 10 | Megastructures | Each empire is locked out of megastructures that do not match its role. |
| 11 | Reverse engineering | A research option the Producer gains is passed to the Scholar so the knowledge is not lost. The research points themselves may be lost. |
| 12 | Player drops | Settled in round 4: no handling. |
| 13 | Trade policy | Settled in round 4. |
| 14 | Relics | Not shared, but a player can give a relic to the partner. |
| 15 | Other round 2 assumptions | Confirmed. |

### Round 4

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Trade policy | One policy for the pair, set by the Scholar. All vanilla policy options are allowed. The Producer's own conversion is switched off. |
| 2 | Player drops | No handling. The players pause. |
| 3 | Ruined megastructures | A ruined megastructure of the other role can be repaired. Only new construction is locked. |
| 4 | Megastructure mapping | Accepted as proposed (see the table below). |
| 5 | Even spacing | Its own mod, in this repo. |
| 6 | Fallen empires and marauders | If their spacing cannot be forced, ship regular-empire spacing only. |
| 7 | Usual settings | Medium galaxy, varying shapes, default counts, no advanced starts. |
| 8 | Names | Keep "Stellaris Duo" and "Scholar". The Producer's name is open (round 5, Q1). |
| 9 | Round 3 assumptions | Confirmed. |

## Confirmed defaults

- The pool syncs daily, not monthly.
- The pool's storage cap is the combined storage of both empires.
- Out-of-role penalties apply to pop job output only. Orbital mining and research stations are unaffected.
- The tech mirror is two-way: a tech either empire gains by any means is given to the other.
- Both homeworlds are re-tooled on day 1 to fit their role.
- Deposit-only resources (zro, dark matter, living metal, nanites) belong to neither role and are pooled.
- English localisation only.
- Gestalt pairs get no compensation for having no consumer goods. A gestalt Scholar is research, unity and trade.
- Exotic origins and civics get no special handling in v1.
- The mod only activates with exactly two human players at game start. A console-only debug pairing with an AI empire exists for solo testing.
- Role popup: the first player to pick gets that role and the other gets the remaining one.
- The pair gets its own wormhole on day 1, not wormhole travel in general.
- A real shortage (pool at zero, joint net negative) hits both empires.
- Debt shows as a modifier on both empires with the amounts in its tooltip. No separate panel in v1.
- Research jobs in the Producer take the −90% like any out-of-role job, and what remains is forwarded.
- Megastructure output is not penalized.
- Vision, survey data and first contact are shared only as far as vanilla pacts share them.
- Naval capacity, starbase capacity, leader caps and edicts stay per-empire.
- The pact's influence cost is refunded to the pair as an income line while the pact between the two exists. Only that pact is free. If script cannot create the pact, the players click it once on day 1.
- If the pair later forms a federation, vanilla replaces the pact and the refund ends.
- The megastructure lock is done by overriding the affected vanilla definitions, regenerated from the game files after each patch.
- The lock covers building and upgrading. A working megastructure gained by conquest keeps working in either empire.
- Any research option the Producer holds, from debris or events, is copied to the Scholar as a permanent option. This is checked monthly.
- Relic gifting uses an edict that opens a list of the player's relics. The activation cooldown carries over to the receiver.
- Mirrored techs arrive without a popup.
- The galactic market stays unrestricted for both players.
- If the two empire types do not match on day 1, the mod warns and runs anyway.
- Halving economy-based weight is a rough correction, not an exact one.
- Ideology features from Willpower are not handled.
- The spacing mod only works with Empire Placement set to Clusters.

## New assumptions (awaiting confirmation)

- **Pool membership.** Every stockpiled resource in the game's resource list is pooled, except research (forwarded one way) and crisis currencies such as menace. The final list is generated from the game files and shown for veto.
- **Role job lists.** The lists of in-role and out-of-role jobs for each empire type are generated from the game files and shown for veto before the build.
- **Producer's trade policy.** The Producer's trade policy is locked to a "handled by partner" setting.
- **Handover limits.** A capital cannot be handed over. Pops, buildings and districts go with the planet. The system and its starbase stay with the giver.
- **Icons.** Vanilla icons are reused. No custom art.
- **Debug commands.** Console-only commands exist to pair with an AI, resync the pool, and print the ledger.
- **Tunables file.** It holds the penalty size, the sync interval, the diplomatic weight factor, and on/off switches for the pact refund, the wormhole, research forwarding and the megastructure lock.
- **Checksum.** Both mods change the checksum. Achievements are off, and both players need identical files.
- **Spacing mod coverage.** It changes every galaxy size by the same rule, but only medium is tested.
- **Head of Research.** The Producer keeps the council seat, though it does little.

## Megastructure lock

The rule: a megastructure is locked to a role when its main output is one of that role's resources. Everything else is open to both. The final list is built from the 4.6 files, and anything not listed here is classified by the same rule and shown to the user. Ruined megastructures can be repaired by either empire.

| Producer only | Scholar only | Open to both |
| --- | --- | --- |
| Dyson Sphere | Science Nexus | Mega Shipyard |
| Dyson Swarm | Mega Art Installation | Strategic Coordination Center |
| Matter Decompressor | Synaptic Lathe | Sentry Array |
| Arc Furnace | | Interstellar Assembly |
| | | Quantum Catapult |
| | | Ring World, habitats, orbital rings |
| | | Gateways, hyper relays |
| | | Grand Archive |

## Trade policy

What the sources say about 4.x, at medium confidence: a trade policy converts half of an empire's net trade into other resources and leaves the other half as trade. Wealth Creation gives energy, Consumer Benefits gives consumer goods, Marketplace of Ideas gives unity, Trade League gives a mix, and Mutual Aid includes minerals and food.

Conversion is worked out per empire from its own net trade, so with joint books both empires would convert the same trade. The pair therefore has one policy, set by the Scholar, and the Producer's conversion is switched off.

## Proposed build order (round 5, Q7)

| Step | Contents |
| --- | --- |
| 0. Hook check | Read the game files and confirm every script hook listed below. Report what is impossible and revise this spec. No gameplay yet. |
| 1. Core link | Pairing, day-1 role popup, −90% penalties, research lock, tech mirror, research forwarding. |
| 2. Treasury | Mirrored pool and overdraft first, then the joint income line, then the trade special case. |
| 3. Day-1 setup | Homeworld re-tool, wormhole, free pact. |
| 4. Extras | Megastructure lock, planet handover, relic gifting, research-option forwarding, diplomatic weight halving. |
| 5. Spacing mod | Regular-empire spacing, then the fallen empire and marauder research spike. |

A playtest follows each step from 1 onward.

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

**Trade is a special case.** Policy conversion acts on net trade, so the budget line for trade has to account for it. The Producer is given a no-conversion policy. The exact handling depends on whether the engine reports net trade before or after conversion.

Known limits:

- The tooltip shows the partner's net as one line, not the partner's itemized jobs and upkeep.
- The engine clamps stockpiles at zero and at the storage cap, so changes that hit either limit are lost to the ledger.
- The budget line must not be scaled by any other modifier, or the double-count correction is wrong.

### Technology and research

- When either empire gains a tech, grant it to the other (`give_technology`, or `copy_techs_from`).
- Block the Producer from researching technologies, for example by reducing its research alternatives to zero.
- The Producer probably still needs some hidden research capacity, because special projects are tied to a research department.
- The Producer's research income is forwarded to the Scholar as a budget line.
- Research options are forwarded by polling a tech list generated from the game files: for each tech the Producer has as an option and the Scholar lacks, add it to the Scholar with `add_research_option`.
- `add_research_option` is reported to fail when the empire is not allowed to research the tech. The same-type pairing rule removes most of this problem; the tech files should still be scanned for gates that can differ inside one empire type.

### Wormhole

- Spawn two natural wormholes at game start and link them.
- The pair needs access on day 1 without receiving wormhole travel in general, which points to a custom bypass type with its own access rule.
- One modder reports that script-spawned wormholes could not be explored.

### Alliance

- No script effect that creates a defensive pact has been confirmed.
- The pact's cost appears to be a define (`DEFENSIVE_PACT_INFLUENCE_COST`). Changing it would affect every empire, so the pair is refunded through an influence line instead.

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
- Planet transfer between countries by script
- An effect that forms a defensive pact, and the pact's upkeep value
- `diplo_weight_economy_mult`, and how economic relative power is computed
- `add_relic`, `remove_relic`, and the relic activation cooldown
- Megastructure definitions and whether single entries can be overridden
- Cluster settings in `map/setup_scenarios`, and any defines for fallen empire and marauder placement

## Companion mod: even empire spacing

The request: spread every empire, fallen empire and marauder evenly at galaxy creation, so each has about the same claimable space.

- **Regular empires.** Placement in clusters mode is driven by `cluster_count`, `cluster_radius` and `cluster_distance_from_core` in the map setup files. Setting one cluster the size of the galaxy spreads empires evenly inside it. An existing Workshop mod, No Clustered Starts, does this; its changelog shows updates for 4.0.2 and 4.1 and nothing later. The technique is rebuilt for 4.6 here.
- **Fallen empires and marauders.** The engine places these separately, and modders report they could not control where they spawn. A research spike will look for knobs in the files. If none work, the mod ships with regular-empire spacing only.
- **Limit.** Equal claimable space cannot be guaranteed in a generated galaxy. Hyperlane choke points and fallen empire positions still vary.

## Known risks

- **Research efficiency.** The pair pays for each tech once and only the Scholar's size counts. The dominant strategy is a compact Scholar and a Producer that takes all the territory. This is accepted.
- **Producer agency.** The Producer has no research gameplay at all. Its plate is economy, expansion, alloys and fleets.
- **Mis-roled planets.** At −90%, a conquered or badly placed planet in the wrong empire is close to worthless. Planet handover is the remedy.
- **Vanilla overrides.** The megastructure lock changes vanilla objects, so it can break on any patch that touches megastructures.
- **Breadth of empire types.** Hive, machine and regular pairs each need their own job and resource lists, and exotic origins are untested.
- **AI on a dropped empire.** The engine hands a dropped player's empire to the AI, which can spend the pool. The players pause instead.
- **Multiplayer stability.** 4.5.4 (2026-11-11) was mostly desync fixes and the 4.6 dev diaries are still about multiplayer stability. Engine desyncs will be hard to tell apart from mod desyncs.
- **Knowledge gap.** Scripting details here are from knowledge of the game up to about 4.2. Patches 4.3 to 4.6 changed the economy, pops, factions and ideologies.

## Open questions (round 5)

1. The Producer's name.
2. Homeworld re-tool: a minimal swap, or purpose-built layouts.
3. Planet handover terms: free and instant, an influence cost, or a cooldown.
4. Notifications: which events tell the players something.
5. How the second player gets the mod: a local install from a release zip, or an unlisted Workshop item.
6. The testing loop: a linked folder, pasted logs, or GitHub only.
7. Build order: the phased plan above, a different priority, or everything at once.

## Needed from the user before the build

- One folder on the user's computer that the session can reach, holding the Stellaris user data (mods and logs) and a copy of the vanilla `common/`, `events/`, `map/`, `interface/` and `localisation/english/` folders
- The output of the `script_documentation` console command
