# Even Spacing

A small companion mod for Stellaris 4.6: every empire gets its own start cluster, so the empires sit at about the same distance from each other at galaxy creation.

## How it works

Vanilla places empires in at most six start clusters (one for every empire, capped at six), each 120 to 150 units wide, about 60% of the way out from the core. With nine or more empires several share a cluster, so some start close together and others far apart.

This mod changes three keys in each galaxy size file (`map/setup_scenarios/`):

| Key | Vanilla (medium) | Even Spacing |
| --- | --- | --- |
| `cluster_count` | one per empire, at most 6 | one per empire, at most 100 |
| `cluster_radius` | 120 | 10% of the galaxy radius (40 on medium) |
| `cluster_distance_from_core` | 250 | 60% of the galaxy radius (240 on medium) |

Every size gets the same rule. Measured on medium galaxies (`../data/spacing_results.md`): the closest pair of homes went from about 53 to about 98 units apart on average, and the spread of nearest-neighbour distances fell from 0.59 to 0.21.

## Setup

The size files are copies of vanilla files with three lines changed, so they are not in the repository. Generate them on the game computer, and again after each game patch:

```
python -I tools/gen_even_spacing.py <vanilla_root> <repo>
```

`<vanilla_root>` is a folder holding the game's `map/setup_scenarios/` files (the install folder works). Then point a launcher descriptor at `<repo>/even_spacing`.

To measure a galaxy: `python -I tools/spacing_stats.py <save.sav> --detail`.

## Known limits

- Only Empire Placement set to Clusters uses the clusters. Random placement ignores them (its minimum distance is the define `RANDOM_START_DISTANCE`, 75; the generator can write it with `--random-start-distance`, untested).
- Fallen empires and marauders are placed as in vanilla. The files have no setting for their distance to other empires.
- Equal claimable space cannot be guaranteed: hyperlanes and choke points still vary. In the four test galaxies the largest empire's share of systems (by jumps) was 2.5 to 9 times the smallest, against 22 times on average in vanilla.
- Only medium galaxies were tested. On huge galaxies with 30 empires the clusters, 45 units wide at 270 from the core, are about 57 units apart and start to overlap.
- **No effect in a hosted multiplayer game (4.6.2).** Seven hosted games on 2026-12-12 (one player, medium, ring and spoked), covering all four Empire Placement options: every save says `clustered=no`, also with Clusters chosen by hand, and the homes lie 90 to 420 units from the core instead of on the clusters. Single-player games of the same night say `clustered=yes`. Numbers in `../data/spacing_results.md`.
