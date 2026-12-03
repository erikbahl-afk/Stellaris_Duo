# Megastructure lock (unit 4.1)

Stellaris 4.6.1. Paths are relative to `<ref>/common/megastructures/`. The lock is written by `tools/gen_vanilla_overrides.py` (`MEGA_LOCK`) as whole-file overrides. It adds one condition to the top-level `potential` block of each locked key, or a new `potential` block where the key has none. `potential` is country scope, for new sites and for upgrades alike (`99_README_MEGASTRUCTURES.txt`). The condition only applies while the global flag `duo_megastructure_lock` is set, which `@duo_switch_megastructure_lock` controls.

## Locked families (the spec's table)

| Family | Role | Locked keys | Left open |
| --- | --- | --- | --- |
| Dyson Sphere (`01_dyson_sphere.txt`) | Industrialist | `dyson_sphere_0` to `_5` | `dyson_sphere_restored` (ruin repair), the Wonder Sphere keys (see open decision 2) |
| Dyson Swarm (`18_dyson_swarm.txt`) | Industrialist | `dyson_swarm_1` to `_3` | (no repair key) |
| Arc Furnace (`17_orbital_arc_furnace.txt`) | Industrialist | `orbital_arc_furnace_1` to `_4` | `orbital_arc_furnace_restored` |
| Matter Decompressor (`06_matter_decompressor.txt`) | Industrialist | `matter_decompressor_0` to `_4` | `matter_decompressor_restored` |
| Science Nexus (`03_think_tank.txt`) | Scholar | `think_tank_0` to `_3` | `think_tank_restored`; `think_tank_4` is spawned from script only |
| Mega Art Installation (`08_mega_art_installation.txt`) | Scholar | `mega_art_installation_0` to `_4`, `mega_art_installation_restored_2` (improves a repaired one, so it counts as an upgrade) | `mega_art_installation_restored` |
| Synaptic Lathe (`16_cosmogenesis_world.txt`) | Scholar | `cosmogenesis_world_0` (the only key that can be built) | |

Ruined, permanently ruined and destroyed keys all have `potential = { always = no }`, so they can't be built anyway.

Open in the spec: Ring World, Sentry Array, Gateway, Strategic Coordination Center, Interstellar Assembly, Mega Shipyard, Quantum Catapult, Hyper Relay, Orbital Ring, Grand Archive, Habitats.

## Families outside the spec's table: left open, for the user to confirm

| Family | File | Output | Proposed |
| --- | --- | --- | --- |
| Aetherophasic Engine (crisis sphere) | `12_crisis_sphere.txt` | Minerals and energy (250/100 rising to 2000/800), plus naval capacity. Needs the Nemesis crisis at level 5. | Open for now. A strict reading of the rule makes it Industrialist only (open decision 1). |
| Galactic Crucible | `22_galactic_crucible.txt` | Naval capacity. Only the peaceful stage `galactic_crucible_5` produces alloys (350), and the crisis event spawns it rather than a player building it. | Open (open decision 3). |
| Horizon Needle | `16_cosmogenesis_needle.txt` | Creates a ship | Open |
| Deep Space Citadel | `19_deep_space_citadel.txt` | A starbase | Open |
| Behemoth Egg | `21_behemoth_egg.txt` | Spawns a Behemoth | Open |
| Shroud Seal | `22_shroud_seal.txt` | Unity 25, only with one relic | Open |
| Galactic Hall | `23_galactic_halls.txt` | Mixed planet bonuses by ethic | Open |
| Arkships, Waystation, Stellar Cannon | `29_`, `30_`, `31_` | Nomad fleets, a starbase, and weapons plus an energy storage cap | Open |
| L-Gate | `lgate.txt` | Cannot be built | Open |

## Open decisions

1. **Aetherophasic Engine.** Lock it to the Industrialist (by its output) or keep it open (crisis only, so it rarely matters)? It is open at the moment.
2. **Wonder Sphere** (`dyson_sphere_disco`, `dyson_sphere_disco_restored`). These are upgrades of the Industrialist's Dyson Sphere, but they produce unity (750 and 500). Both need the Nemesis crisis. The options: open (current), Scholar (by output), or Industrialist (by family).
3. **Galactic Crucible stage 5.** Lock it to the Industrialist for its alloys? It is open at the moment.

## Known gaps

- `spawn_megastructure` skips `potential`, so script spawns ignore the lock. One of these spawns a live structure for an empire: an event effect hands out a free Arc Furnace (`common/scripted_effects/02_machine_age_effects.txt:3980`). If the Scholar gets it, the furnace is the Scholar's, and the system can be handed over (unit 4.2).
