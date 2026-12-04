# Modifier copy: what is on the fence

The copy list (`modifier_copy_list.txt`, 605 keys) was read key by key against the 4.6.1 files: what each modifier does, which event, situation or relic adds it, and for how long (2026-12-04; the full triage is in `modifier_copy_triage_full.md`). About 200 keys are plain empire-wide bonuses from events and anomalies and are copied as planned. About 55 are clearly wrong to copy and are dropped. That leaves about 350 on the fence, but they come down to a few rules. Each rule below is one decision; the keys named are examples, not the full set.

**Decided 2026-12-04:** the user approved all four suggested rules and all five edge cases. They are built (`tools/gen_modifier_copy.py`; the applied list is `modifier_copy_rules.md`). The two penalty rows in the edge-case table were corrected on the same day: neither is permanent.

How copying works now: each month, a listed modifier that one empire holds and the other lacks is added to the other, whole, and removed when the original ends. A copy cannot keep part of a modifier and drop the rest.

## Decisions

### 1. Penalties (about 180 keys)

Bad outcomes of events: a unity or research cut, lost job output, a tax. Examples:
- `fotd_refusal_to_work`: research speed -15%, from an origin chain (origin_events_3).
- `cyber_subscription_ban`: trade from jobs -15%, permanent, from a machine-age situation choice.
- `supporting_haven`: alloys -10%, food and energy -20%, for 5 years, from a first-contact event.

The case for copying: the modifier only hurts the resources of the role that receives it. A research penalty that lands on the Industrialist does nothing, because it does not research. Without a copy, the pair can steer bad outcomes onto the empire they do not hurt. The case against: one player's choice punishes the other.

**Suggested: copy penalties too.** It is the same rule as for bonuses, and it closes the dodge.

### 2. Bonuses with side effects outside the role (about 90 keys)

The resource part is in the receiver's role, but the modifier also carries stability, happiness, pop growth, ethic attraction, crime, upkeep or combat effects. The partner would get those too. Examples:
- `psionic_suppression_modifier`: unity from jobs +10%, happiness +10%, pop growth -10% (Shroud situation).
- `worm_scales`: research speed +20%, stability -5 (relic activation).
- `crystallized_singularity_mod`: engineering research +5%, energy weapon damage and fire rate +10% (relic).
- `cosmogenesis_superlight`: energy +100%, empire size -50%, weapon damage and shields +50% (crisis chain, 3 years).

**Suggested: copy when the side effects are small (about 10% happiness, 5 stability, ethic attraction); drop the few with big military or empire-size effects** (`cosmogenesis_superlight`, `broken_shackles_war_01`, `super_powered`, `covenant_end_of_the_cycle`).

### 3. Mutually exclusive branches (about 60 keys)

One event choice gives modifier A, another gives B. If both empires go through the same chain (shared origin events, or the same situation in both), each could hold one branch and receive the other as a copy, ending with both outcomes. Examples: the three Tithe modifiers (`cybercreed_tithe_farming`, `_mining`, `_steel`), the Knowledge Transfer trio (`cyber_event_knowledge_*`), `food_abundance` against `food_crisis`.

**Suggested: copy, but skip a copy when the receiver already holds a sibling branch from the same event.** That needs a sibling table, generated from the event files (a small build step).

### 4. All job output (66 keys)

Bonuses to every job, such as `a_sense_of_optimism` (+7% all jobs, 13 years) and `gains_of_freedom` (+10% all jobs plus happiness). This looks like double-dipping, but it is not: a solo empire with +7% on all jobs gets it on research and industry alike. In the pair, the holder gets it on its own role's jobs and the copy covers the partner's. Together that is one solo empire's bonus.

**Suggested: copy**, under rules 1 to 3 like any other key.

## Dropped by rule (shown for veto, no decision needed)

- **Flat amounts per month.** Examples: Blooming Star relic keys (+300 energy and similar), `energy_utopia_57` (+200 energy), `extended_payout_goodest` (+40 minerals and energy), `shroud_forged_trapped_entity` (+150 energy) and `galatron_modifier` (+2 influence and unity). The treasury is pooled, so a flat add on either empire already reaches both. A copy would pay it twice.
- **Script-managed values.** These modifiers are recalculated or re-rolled by the game's script each cycle, so a frozen copy would go stale. Examples: Shroud cycle keys, `thoughtbond_accord_gestalt`, `prospect_of_treasure_modifier`, the four meditation keys and `secret_societies_proxy_war_bonus`.
- **Deals and relations.** Enclave trade deals, Prospectorium and Bulwark tech-sharing costs, overlord and subject keys, and astral-plane income mirrors (`copy_*_income_modifier`). These belong to one empire's agreement with a third party.
- **Bankruptcy** (`country_defaulted`). A penalty for one empire's own default; under rule 1 it would be a penalty like any other, but the pooled treasury means both empires default together anyway.

## Individual edge cases

| Key | What it does | Where it comes from | The question |
| --- | --- | --- | --- |
| `cybernetic_creed_research_robot_points_modifier` | +1 species trait point and pick, +5% research speed | Machine-age origin timeline, permanent | The trait point is a species-design bonus for one empire; a copy gives the partner's species one too. Suggested: drop. |
| `galactic_market_founder` | Market fees -10% | Hosting the Galactic Market, while hosting | The pair trades through both empires. Suggested: copy. |
| `cetanas_heart_hive_modifier` | +10 stability, +20% research speed | Relic activation, limited time | Large, but a solo empire would have it whole. Suggested: copy. |
| `paperclip_failure` | Unity and influence -50% | Only an empire with the Obsessional Directive machine civic, when it misses a consumer-goods quota in its paperclip situation (event `cyber.5006`); removed when a later quota is met (`cyber.5004`) | The heaviest penalty on the list; rule 1 would copy it. Suggested: follow rule 1. |
| `the_queens_virus` | Research speed -75% | The Synthetic Queen (Cetana) machine-age crisis, as retaliation (`crisis.10110`); removed after 900 or 1200 days (`crisis.10115`) | Crisis punishment; rule 1 would copy it. Suggested: follow rule 1. |
