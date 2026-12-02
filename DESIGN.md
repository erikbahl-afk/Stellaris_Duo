# Stellaris Duo — design spec

- **Status:** pre-build interview in progress. No mod code yet; waiting on access to the game files.
- **Last updated:** 2026-12-02, after interview round 2.
- **Target game version:** Stellaris 4.6.x (4.6.1 is live as of 2026-12-02). Version policy is open (round 3, Q6).

## Concept

Two human players run two separate empires that are permanently linked. They share one treasury and one technology pool, and each takes a complementary role so that neither empire works alone.

| Role | Makes |
| --- | --- |
| **Producer** | Basic resources (energy, minerals, food), rare resources (motes, gas, crystals), alloys |
| **Scholar** | Research, unity, consumer goods |

Trade will belong to one of the two roles; which one is open (round 3, Q1). Everything either one makes goes to both.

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
| 9 | Trade | Assigned to one role. Which one is open; the recommendation is the Scholar. |
| 10 | Wormhole access | The pair can use it from day 1. Everyone else follows vanilla rules, so an enemy holding one home system has a door into the other. |
| 11 | Start positions | Random. |
| 12 | Defaults | All round 1 defaults confirmed. Every new assumption must be put to the user. |

## Confirmed defaults

- The pool syncs daily, not monthly.
- The pool's storage cap is the combined storage of both empires.
- Out-of-role penalties apply to pop job output only. Orbital mining and research stations are unaffected.
- The tech mirror is two-way: a tech either empire gains by any means is given to the other.
- Both homeworlds are re-tooled on day 1 to fit their role.
- Deposit-only resources (zro, dark matter, living metal, nanites) belong to neither role and are pooled.
- English localisation only.

## New assumptions (awaiting confirmation)

- **Gestalt pairs.** Consumer goods do not exist for gestalts, so a gestalt Scholar is research and unity, plus trade if trade goes to the Scholar. No compensation.
- **Exotic origins and civics.** No special handling in v1. They work until they don't, and what breaks is fixed after playtests.
- **Exactly two humans.** The mod only activates with exactly two human players at game start. A console-only debug pairing with an AI empire is added for solo testing.
- **Role popup.** The first player to pick gets that role and the other gets the remaining one.
- **Wormhole scope.** The pair gets its own wormhole on day 1, not wormhole travel in general. Other wormholes still need the tech.
- **Joint books.** Each empire's budget shows the joint income, so anything in vanilla that reads income sees it too. Economy-based relative power and diplomatic weight will read high for both.
- **Shared shortages.** A real shortage (pool at zero, joint net negative) hits both empires.
- **Debt display.** Debt shows as a modifier on both empires with the amounts in its tooltip. No separate panel in v1.
- **Producer labs.** Research jobs in the Producer are penalized −90% like any out-of-role job, and what remains is forwarded.
- **Megastructures.** Not penalized, under the jobs-only rule. A Producer-built Science Nexus forwards its research to the Scholar.
- **Debris.** Reverse-engineering progress earned by the Producer is not transferred in v1.
- **AI takeover.** If a player drops and the AI takes the empire, it can spend the pool. No handling; the players pause instead.
- **No extra intel sharing.** Vision, survey data and first contact are shared only as far as vanilla pacts share them.
- **Trade policy.** Conversions of trade into other resources stay available to both empires.
- **Not shared.** Naval capacity, starbase capacity, leader caps, edicts and relics stay per-empire.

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

Known limits:

- The tooltip shows the partner's net as one line, not the partner's itemized jobs and upkeep.
- The engine clamps stockpiles at zero and at the storage cap, so changes that hit either limit are lost to the ledger.
- The budget line must not be scaled by any other modifier, or the double-count correction is wrong.

### Technology and research

- When either empire gains a tech, grant it to the other (`give_technology`, or `copy_techs_from`).
- Block the Producer from researching technologies, for example by reducing its research alternatives to zero.
- The Producer probably still needs some hidden research capacity, because special projects are tied to a research department.
- The Producer's research income is forwarded to the Scholar as a budget line. One-off research gains are moved across if research stockpiles can be read.
- `add_research_option` is reported to fail when the empire is not allowed to research the tech. The same-type pairing rule removes most of this problem; the tech files should still be scanned for gates that can differ inside one empire type (ethics, civics, origins).

### Wormhole

- Spawn two natural wormholes at game start and link them.
- The pair needs access on day 1 without receiving wormhole travel in general, which points to a custom bypass type with its own access rule.
- One modder reports that script-spawned wormholes could not be explored.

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
- How special projects consume research in 4.6
- `spawn_natural_wormhole`, wormhole linking, and `common/bypass` definitions
- Which jobs and pop categories produce trade in 4.6
- Planet transfer between countries by script

## Known risks

- **Research efficiency.** The pair pays for each tech once and only the Scholar's size counts. The dominant strategy is a compact Scholar and a Producer that takes all the territory. This is accepted.
- **Producer agency.** The Producer has no research gameplay at all. Its plate is economy, expansion, alloys and fleets.
- **Mis-roled planets.** At −90%, a conquered or badly placed planet in the wrong empire is close to worthless (round 3, Q7).
- **Breadth of empire types.** Hive, machine and regular pairs each need their own job and resource lists, and exotic origins are untested.
- **Multiplayer stability.** 4.5.4 (2026-11-11) was mostly desync fixes and the 4.6 dev diaries are still about multiplayer stability. Engine desyncs will be hard to tell apart from mod desyncs.
- **Knowledge gap.** Scripting details here are from knowledge of the game up to about 4.2. Patches 4.3 to 4.6 changed the economy, pops, factions and ideologies.

## Open questions (round 3)

1. Trade goes to the Scholar or the Producer.
2. What happens to the survivor when one empire is destroyed or fully conquered.
3. War participation: vanilla pacts and federations, or hard-wired.
4. The host's DLC list.
5. Other mods in the playset.
6. Version policy: pin per campaign, or track the latest patch.
7. Handing planets (and possibly systems) to the partner.
8. Tunables: one editable file, or an in-game settings menu.

## Backlog for later rounds

- Homeworld re-tool specifics for each role and empire type
- Mod name, role names, flavour text
- Testing workflow: who runs the game, how logs get back
- Exact job and modifier lists for the −90% penalty, once the 4.6 economy files are readable
- Update policy when a patch breaks the mod mid-campaign

## Needed from the user before the build

- The Stellaris install folder (`common/`, `events/`, `interface/`, `localisation/`)
- The output of the `script_documentation` console command
- The host's DLC list
- The other mods in the playset
