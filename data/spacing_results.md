# Even spacing: measured galaxies (step 5, 2026-12-04)

Measured with `tools/spacing_stats.py` on the first autosave (2200.07.01) of each test game, Stellaris 4.6.1, medium galaxy (600 stars), default empire counts, single player with Empire Placement on clusters. Regular empires are the home systems flagged `empire_home_system`, without fallen empires and the two nomadic empires (4.x). Confidence: high for the numbers, medium for the classification of home systems (by flag and initializer name).

Columns:

- **NN CV**: spread of the straight-line distance from each regular home to the nearest other one (standard deviation over mean; 0 is perfectly even).
- **NN min**: the closest pair of homes, in galaxy units (the galaxy radius is 400).
- **Space ratio** and **space CV**: every system is given to the nearest regular home by hyperlane jumps; the largest share over the smallest, and the spread of the shares.
- **Straight-line CV**: the same with straight-line distance instead of jumps.

## Summary

| Setting | Galaxies | NN CV | NN min (mean) | Space ratio (mean) | Space CV | Straight-line CV |
| --- | --- | --- | --- | --- | --- | --- |
| Vanilla, cartwheel | 30 | 0.59 | 53 | 22.3 | 0.57 | 0.51 |
| Vanilla, elliptical and 2-arm spiral | 2 | 0.66 | 45 | 61.7 | 0.60 | 0.57 |
| **One cluster per empire** (shipped) | 4 | **0.21** | **98** | **5.0** | **0.37** | **0.27** |
| One cluster the size of the galaxy | 1 | 0.77 | 72 | 42.8 | 1.20 | 1.21 |

The 30 vanilla cartwheel galaxies are the test games of steps 1 to 4 (the duo mod does not touch galaxy generation).

## Per galaxy, one cluster per empire

| Shape | Regular homes | NN min / mean / max | Systems per home (jumps) min-max | Fallen empire homes, jumps to the nearest regular home | Marauder homes, jumps |
| --- | --- | --- | --- | --- | --- |
| Cartwheel | 9 | 114 / 138 / 174 | 12-107 | 12, 18 | 10, 8 |
| Elliptical | 10 | 45 / 113 / 180 | 34-110 | 8, 9 | 6, 9 |
| Spiral, 2 arms | 10 | 114 / 146 / 166 | 37-91 | 8, 8 | 6, 4 |
| Ring | 11 | 116 / 141 / 198 | 19-100 | 8, 9 | 11, 8 |

In the elliptical galaxy one pair sat 45 apart: the player's Sol and an empire with the Shattered Ring origin (initializer `shattered_ring_start`). Why that pair shared a spot is not known.

## Per galaxy, vanilla shapes other than cartwheel

| Shape | Regular homes | NN min / mean / max | Systems per home (jumps) min-max | Fallen empire homes, jumps | Marauder homes, jumps |
| --- | --- | --- | --- | --- | --- |
| Elliptical | 14 | 14 / 79 / 246 | 1-116 | 10, 5 | 4, 6 |
| Spiral, 2 arms | 9 | 75 / 111 / 281 | 16-117 | 13, 10 | 8, 14 |

The 14 homes in the vanilla elliptical galaxy are more than the default 9 plus the player; some origins seem to flag a second system. Counted as they are.

## Fallen empires and marauders

Fallen empire and marauder homes ended up 4 to 18 jumps from the nearest regular home with the new setting, about as in vanilla (4 to 14 in the two vanilla galaxies above, 2 to 22 in the cartwheel set). The files offer no knob for their distance to other empires: fallen empires have two defines for distance from the rim and the core only, and marauder homes already avoid systems in or next to an empire cluster (`HOOKS.md`, spacing). The mod leaves both as vanilla, the fallback in `DESIGN.md` ("If their spacing cannot be forced, ship regular-empire spacing only").

## Hosted multiplayer games (2026-12-12, Stellaris 4.6.2)

Medium galaxy, 9 AI empires, one human, private lobby, spacing mod on. The save records the lobby's Empire Placement as `player_locations`, and `clustered=no` every time.

| Lobby option | `player_locations` | Shape | NN CV | NN min | Space ratio | Home radius min-max |
| --- | --- | --- | --- | --- | --- | --- |
| Clusters (remembered) | normal | Ring | 0.74 | 45 | 12.3 | 276-421 |
| Clusters (remembered) | normal | Ring | 0.30 | 85 | 13.6 | 254-388 |
| Clusters (remembered) | normal | Spoked | 0.57 | 34 | 29.7 | 91-388 |
| Clusters (set by hand) | normal | Spoked | 0.21 | 85 | 13.4 | 119-380 |
| Distributed Players | clustered | Spoked | 0.88 | 10 | 192 | 166-359 |
| Random | random | Spoked | 0.95 | 12 | 224 | 103-394 |
| Clustered Players | close | Spoked | 0.33 | 100 | 4.6 | 97-365 |

For comparison, single player the same night (Clusters, spoked, `clustered=yes`), games with 10 or 11 regular homes: NN CV 0.24, 0.11, 0.18; NN min 86, 125, 94. With 18 regular homes on a medium galaxy the clusters overlap: NN CV 0.84 and 0.67.

So the mod does its work in single player only. One game per option is too little to rank the options against each other.
