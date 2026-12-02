# Stellaris Duo — design spec

- **Status:** pre-build interview in progress. No mod code yet; waiting on access to the game files.
- **Last updated:** 2026-12-02, after interview round 1.
- **Target game version:** Stellaris 4.6.x (4.6.1 is live as of 2026-12-02). Version pin still to be decided.

## Concept

Two human players run two separate empires that are permanently linked. They share one treasury and one technology pool, and each takes a complementary role so that neither empire works alone.

| Role | Makes |
| --- | --- |
| **Producer** | Basic resources (energy, minerals, food), rare resources (motes, gas, crystals), alloys |
| **Scholar** | Research, unity, consumer goods |

Everything either one makes goes to both.

## Decisions (round 1)

| # | Topic | Decision |
| --- | --- | --- |
| 1 | Audience | Private mod: two humans vs AI. Multiple duos or a public release are not goals, but should not be designed out. |
| 2 | Power target | A duo is meant to be clearly stronger than two normal allied empires. AI difficulty is raised to compensate. |
| 3 | Resource sharing | Common pool. Each empire's top bar shows the **full** pool and either can spend all of it, so a big purchase needs the pool to reach its cost once, not twice. Overbuying is an accepted risk; the rule for it is open (round 2, Q1). |
| 4 | Physical link | Sharing itself is abstract: instant, galaxy-wide, cannot be cut. In addition, a wormhole connects the two home systems. |
| 5 | Enforcement | Soft: a heavy output penalty on out-of-role production (working number −75%). |
| 6 | Role set | Exactly two fixed roles: Producer and Scholar. |
| 7 | Technology | Instant mirror. The Producer cannot research technologies at all and only receives what the Scholar finishes. |
| 8 | Unity | The currency is pooled. Each empire buys its own traditions and ascension perks. |
| 9 | Alloys and consumer goods | Producer makes alloys, Scholar makes consumer goods. Both are pooled. |
| 10 | Military | Both empires field full fleets from the pooled alloys. |
| 11 | Lifecycle | Roles are fixed at game start, the pair is bound on day 1, and the link is permanent. No divorce. |

## Assumed defaults (veto any of these)

- The pool syncs daily, not monthly.
- The pool's storage cap is the combined storage of both empires.
- Out-of-role penalties apply to pop job output only. Orbital mining and research stations are unaffected.
- The tech mirror is two-way: a tech either empire gains by any means (events, debris, gifts) is given to the other.
- Both homeworlds are re-tooled on day 1 to fit their role (for example, the Producer's starting lab is swapped out).
- Deposit-only resources (zro, dark matter, living metal, nanites) belong to neither role and are pooled.
- English localisation only.

## Technical approach (unverified until the 4.6 game files are available)

### Mirrored pool

For each pooled resource the mod keeps a hidden true total `P` and the value it last wrote to each empire, `wA` and `wB`.

On each sync:

1. Read both stockpiles, `a` and `b`.
2. `P = P + (a − wA) + (b − wB)`. This picks up both incomes and both empires' spending since the last sync, with nothing counted twice.
3. Write `P` (limited by the storage cap) to both stockpiles.
4. Read both stockpiles back and store them as `wA` and `wB`, so any clamping by the engine is not mistaken for spending.

If both empires spend the same pool between two syncs, `P` goes negative. That is the overdraft case.

Known limits:

- The monthly net figure beside each resource stays each empire's own income. Only the stockpile number shows the pool.
- The engine clamps stockpiles at zero and at the storage cap, so changes that hit either limit are lost to the ledger.
- An AI that takes over one empire sees and spends the whole pool.

### Technology

- When either empire gains a tech, grant it to the other (`give_technology`, or `copy_techs_from`).
- Block the Producer from researching technologies, for example by reducing its research alternatives to zero.
- The Producer probably still needs some hidden research capacity, because special projects are tied to a research department.
- `add_research_option` is reported to fail when the empire is not allowed to research the tech. The Scholar can therefore only research what its own empire type permits, which matters if the two empire types differ.

### Wormhole

- Spawn two natural wormholes at game start and link them.
- One modder reports that script-spawned wormholes could not be explored. A custom bypass type may be needed, especially if only the pair may use it.

### Script hooks to confirm in the game files

- `export_resource_stockpile_to_variable` and an income equivalent
- `add_resource` with a variable multiplier, including negative values
- Whether `add_resource` clamps at the storage cap
- A daily tick (on_action or a self-rescheduling event)
- `copy_techs_from`, `give_technology`, and how repeatable tech levels are copied
- A modifier for the number of research alternatives
- How special projects consume research in 4.6
- `spawn_natural_wormhole`, wormhole linking, and `common/bypass` definitions
- Storage cap modifiers
- Showing script variables in localisation, for a pool panel

## Known risks

- **Research efficiency.** The pair pays for each tech once, and with the Producer unable to research, its size never raises tech cost. The size of this advantage is set by round 2, Q2.
- **Producer agency.** The Producer has no research gameplay at all. Its plate is economy, expansion, alloys and fleets.
- **Tech gates by empire type.** See the technology notes above.
- **Multiplayer stability.** 4.5.4 (2026-11-11) was mostly desync fixes and the 4.6 dev diaries are still about multiplayer stability. Engine desyncs will be hard to tell apart from mod desyncs.
- **Knowledge gap.** Scripting details here are from knowledge of the game up to about 4.2. Patches 4.3 to 4.6 changed the economy, pops, factions and ideologies.

## Open questions (round 2)

1. Overdraft rule when both spend the same pool before a sync.
2. Tech cost basis: the Scholar's size only, the combined size of both, or a game-start setting.
3. Which empire types the two players will actually play (regular, gestalt, nomad and other exotic types).
4. How roles are picked: day-1 popup, origin, or civic.
5. In-role bonus: none, moderate, or large.
6. Out-of-role penalty strength: −50%, −75% or −90%.
7. The Producer's incidental research (stations, anomalies, debris): forwarded, wasted, or converted.
8. Whether influence is in the pool.
9. Trade and planetary-deficit logistics: leave vanilla, assign trade to a role, or exempt linked empires.
10. Who can use the home-system wormhole.
11. Start positions: random, adjacent, or far apart.

## Backlog for later rounds

- Pool panel UI: joint monthly net, overdraft status, spend log
- Failure cases: a player drops, AI takeover, one empire conquered or destroyed
- Diplomacy binding: forced alliance, war participation, federations, subjects
- Shared vision, survey data and first contact
- Host DLC list and other mods in the playset
- Version pinning and update policy
- Role names, flavour text, mod name
- Exact numbers for penalties and any bonuses, once the 4.6 economy files are readable

## Needed from the user before the build

- The Stellaris install folder (`common/`, `events/`, `interface/`, `localisation/`)
- The output of the `script_documentation` console command
- The host's DLC list
- The other mods in the playset
