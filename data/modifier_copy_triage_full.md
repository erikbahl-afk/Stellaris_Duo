# Modifier copy list: full triage

The key-by-key triage behind `modifier_copy_review.md` (2026-12-04), in three slices of `modifier_copy_list.txt`. Each slice was triaged separately, so where the slices overlap their verdicts can differ: the review's rules decide. Each 'Default' is a suggestion only. Where a row says 'source not found', no add call was found in the vanilla files.

## Modifier review A (Scholar-role slice, keys 6monthsocietycost .. manifesti_sweet_dreams_mod, 204 keys)

Counts: clear yes 102, on the fence 88, clear no 14 (204 total).

Notes on reading the tables:
- Several rows group keys that share a source event and a verdict; the "Key" cell lists every key in the group, and the Suggested default applies to each key in that row.
- Durations: "perm" = no end (days = -1 or none given), 1800 d is about 5 y, 3600 d about 10 y, 7200 d about 20 y.
- "Choice" means the modifier is one branch of an event option set. Where the other branches are plain bonuses of similar size I counted the key as clear yes; I only listed a key when the branch carries a penalty or a large side effect.
- Side effects of about 10% happiness, 5 stability, 5% leader XP or small ethic-attraction shifts were not treated as "big".
- Source file names are under the game's events folder unless noted.

### On the fence

| Key | Name | Effects | Source | Why on the fence | Suggested default |
|---|---|---|---|---|---|
| 6monthsocietycost | Vengralian Trium Invoice | -100% society research output | caravaneer scripted effects (event cara.3100), debt that decays over time | Pure penalty, huge; tied to the Scholar paying a deal. Sibling keys consecrated_modifier_* are the matching reward | drop |
| consecrated_modifier_1, consecrated_modifier_2, consecrated_modifier_3 | Consecrated (tiers) | +10/20/40% unity, +5/10/20% amenities, +10/20/40% spiritualist attraction | caravaneer scripted effects (cara.3100), tier by outcome | Tiered, mutually exclusive; the bonus comes with the cost key above, copy would give the reward without the cost; amenities/ethic side effects | drop |
| art_is_dead | Art is Dead | -10% unity, +20% authoritarian attraction | first_contact_dlc_events (fircon.1330), choice, 3600 d | Penalty plus ethic shift; other branches differ | drop |
| bad_publicity | Bad Publicity | -10% unity | machine_age_situation_events_1 (cyber.160, 360 d), machine_age_situation_events_2 (synth.160, 5 y) | Pure penalty from a situation | drop |
| borrowed_research | Borrowed Research | -10% unity | machine age situation (cyber.210), 1 y | Pure penalty | drop |
| command_reassigned | Command Reassigned | -5% unity | nomads_events_1 (nomads.6060), 360 d | Penalty; alternative branch is jurisdictional_mediation | drop |
| cyber_stop_protests | Dispersing Protesters | -10% unity | machine_age_situation_events_1 (cyber.430), 1 y | Pure penalty | drop |
| forced_amputation_gestalt, gestalt_black_hole_bad | Forced Amputation / Disjointed Consciousness | -5% unity | shroud_situation_events (shroud.2410, 10 y); situation_events (situation.592, perm) | Penalty branches of situation choices (good black-hole branch is -/+ mirror, counted clear yes) | drop |
| fotd_rationed_living | Rationed Living | -5% unity | origin_events_3 (origin.6020), 10 y | Penalty branch; sibling fotd_extorted_seperatists is a trade bonus | drop |
| fotd_refusal_to_work | Refusal to Work | -15% all research speed | origin_events_3 (origin.6055) | Penalty to research | drop |
| fotd_terrified_outraged | Terrified & Outraged | -10% research speed, -10% unity, -1 decryption | origin_events_3 (origin.6096), 10 y | Penalty | drop |
| maneuvers_canceled, maneuvers_no_protest | Canceled Fleet Maneuvers / Did Not Protest | -5% unity and -5% fire rate; -15% unity | diplomatic_events_2 (diplomatic.1000 / 1021), 5 y | Penalties from a diplomacy choice; fleet effect | drop |
| malcontent_knights | Malcontent Knights | -50% unity, -15% happiness, -50% knight output | toxoids_events (toxoids.8005), 10 y | Heavy penalty, species/origin specific | drop |
| debated_origin, dishonorable_leadership, golden_generation_wasted_talent | Debated Origin / Dishonorable Leadership / Wasted Talent | -20% unity jobs & -5% happiness; -10% unity jobs & -10% happiness; -5% unity, -5% happiness, -5% leader XP | clone_army_events (clones.10 perm; clones.14 1400 d); origin_events_forceofwill (10 y) | Penalties from random outcome / leader failure | drop |
| humiliated_cosmogenesis | Humiliated | -10% influence, -10% diplomatic weight, -10% happiness, -50% all research speed | fallen_empire_events (fallen_empires.7) and fallen empire scripted effects, 10 y | Big penalty with diplomacy/influence effects | drop |
| encumbrance_tax, cost_of_progress | Encumbrance Tax / Cost of Progress | -10% trade jobs (cost_of_progress also +5% consumer goods) | federations_events_1 (fedev.620 / 615), perm | Penalty branches of a federation trial; sibling fully_streamlined_logistics is the reward | drop |
| broken_shackles_arc_site | Research Allocation | -15% engineering research jobs | origin_events_broken_shackles (origin.5025), perm until replaced | Penalty for a repair project | drop |
| broken_shackles_homeworld_found_03 | Restricted Emigration | -10% happiness, -5% unity, -20% gov ethic attraction | origin_events_broken_shackles (origin.5002), perm | Penalty; alternate branch (key _04) is a bonus | drop |
| broken_shackles_homeworld_found_08 | Disturbing Discovery | +10% unity, -10% happiness | origin_events_broken_shackles (origin.5002), 1000 d | Mixed | drop |
| broken_shackles_reconciliation | Reconciliation | -10% happiness, -5% unity, -33% gov ethic attraction | origin_events_broken_shackles (origin.5275) | Penalty with ethic/attraction effect | drop |
| broken_shackles_war_01 | War of Freedom | +10% unity, -10% ship upkeep, -50% army upkeep and cost, +100% army build speed | origin_events_broken_shackles (origin.5135), perm | Mostly military effects | drop |
| cost_of_freedom_03, _05, _07 | State Sanctioned Media / Information Net Restricted / New Stellar Order | +10-15% unity jobs, +10-15% amenity use, authoritarian attraction (07: -20% crime, -10% amenity use, 3 y) | origin_events_broken_shackles (origin.5210 / 5220), perm (07: 1080 d) | Choice chain; bonus comes with amenity-upkeep and ethic side effects | copy |
| cost_of_freedom_04, _08, _09, _10 | Better Late Than Never / Cost of Equity / of Culture / of Politics | -15% society research (04, 09, 10), plus +10-15% unity jobs or +25% job/pop upkeep or -10% unity jobs, egalitarian attraction | origin_events_broken_shackles (origin.5205 / 5210 / 5240 / 5245), perm | Choice chain, research penalty, upkeep increases | drop |
| cost_of_freedom_06 | Violent Crackdown | -20% happiness, +25 crime, +10% unity jobs, authoritarian attraction | origin_events_broken_shackles (origin.5215), perm | Large happiness/crime effects | drop |
| cost_of_freedom_11, cost_of_freedom_12_a, _12_b, _12_c | Interconnected Costs / Fractured Mosaic / Youthful Rebellion / Decadent Slide | -20% unity; -10% society & -10% unity; -10% society & -20% ethic attraction; -10% society, +20% consumer goods cost | origin_events_broken_shackles (origin.5250 / 5225 / 5230 / 5235), perm / 1080 d | Penalty outcomes of the chain, 12_c raises consumer goods cost | drop |
| cost_of_freedom_13, _14, _15 | The Just Society / Cultural Renaissance / Impassioned Pluralism | +15% society jobs, +10% unity, plus -30% crime (13) or +15% consumer goods, -10% amenity use (14) or +25% ethic attraction (15) | origin_events_broken_shackles (origin.5240 / 5245 / 5250), 7200 d | Chain endings, mutually exclusive, long | copy |
| artifact_vultaum_research_completed_public | Deeper Secrets of the Vultaum | +10% research speed, +7.5% computing research, +10% amenities, -20% happiness | ancient_relics_arcsite_events_2 (ancrel.10113), perm | Variant of a four-way archaeology outcome; large happiness penalty | drop |
| artificial_pain_relief | Artificial Pain-Relief | +25% trade jobs, -10% cyborg happiness | machine_age_situation_events_1 (cyber.360), perm | Choice with a species-specific penalty | copy |
| auspicious_planet_alignment | Auspicious Planet Alignment | +13% unity jobs | shroud_events (shroud.555), duration = a Shroud cycle length | Shroud cycle situation effect; paired with a hidden script-managed penalty key | copy |
| black_needle_base_sold_stolen_items | Sold Stolen Items | +10% market trade fee | origin_events_grand_archive (grand_archive.8130), 360 d | Market fee is shared by both roles | drop |
| galactic_market_founder | Market Nexus | -10% market trade fee | galactic_community_events, resolutions, on_action_events_2; perm while hosting | Tied to owning the market station; fee affects both roles | drop |
| cellular_degradation, cellular_degradation_wilderness | Cellular Degradation | +20% society jobs, with -20% logistic growth (or -20% building build speed) | biogenesis_events (bio.310), 5 y | Choice branch with growth or build-speed penalty | drop |
| cetanas_heart_hive_modifier | Echoes of the Enlightened | +10 stability, +20% all research speed | relics (activation, event crisis.250), triumph duration | Relic activation; large stability and research | copy |
| chained_experiments | Chained Experiments | +25% physics research speed, -5 stability | machine_age_situation_events_1 (cyber.360), 2 y | Stability penalty; alternative branch to artificial_pain_relief | drop |
| citadel_siege_lifted, citadel_siege_lifted_machine | Siege Lifted | +10% unity, +10% founder species growth, +20% happiness (non-machine) | biogenesis_origin_events (bio.2027), 10 y | Species growth and large happiness | copy |
| covenant_whisperers_in_the_void, covenant_whisperers_in_the_void_0 | Covenant: Whisperers in the Void | +10% (or 5%) research speed, +15% (7.5%) influence, -7 (-3) stability, -15% (-7%) unity, +2 decryption | utopia_on_action_events, utopia_shroud_events, on_action_events_2; perm | Shroud covenant with a stated price; influence and stability | drop |
| crystallized_singularity_mod | Crystallized Singularity | +10% energy weapon damage and fire rate, +5% engineering research speed | relics (activation, shroud.6780), 10 y | Mostly combat | copy |
| cyber_anti_faith | Cold Hard Steel | +5% research jobs, -50% spiritualist attraction, -10% happiness | machine_age_situation_events_1 (cyber.305), 10 y | Happiness and ethic penalty; choice | drop |
| cyber_breach_ban | Spy Games: Total Ban | -5% unity, -10% amenities, +2 encryption | machine_age_situation_events_1 (cyber.1055), 5 y | Penalty branch; forgive branch (+5% unity) counted clear yes | drop |
| cyber_creed_history_repeating, cyber_creed_history_rewritten | History Repeating / Rewrote History | spiritualist attraction -25%, army morale -25%, +5% society (repeating); army morale +25%, +5% unity, -5% society (rewritten) | origin_events_machine_age (machine_age.2205), 10 y | Opposite branches with army morale and research penalty | drop |
| cyber_creed_no_choirmaster_funding, cyber_creed_relics_hidden | Choirmaster Ignored / Truth Buried | +10% / +15% unity, -10% / -15% gov ethic attraction | origin_events_machine_age (machine_age.2230 / 2215), 10 y | Choice branch with an attraction penalty | copy |
| cyber_event_knowledge_engineering, _physics, _society | Knowledge Transfer (one per field) | +15% output in one research field, -5% in the other two | machine_age_situation_events_1 (cyber.810), 5 y | Mutually exclusive choice with built-in penalties | copy |
| cyber_event_parental_control | Full Parental Motor Control | +10% cyborg happiness, +15% authoritarian attraction, -5% unity | machine_age_situation_events_1 (cyber.805), 10 y | Penalty plus species-specific | drop |
| cyber_event_worklife_isolate, _leave, _own | Worker Memory (3 options) | +10% / +5% / -5% trade jobs; cyborg happiness -20% / -10% / +20%; encryption +2 / +1 / -1 | machine_age_situation_events_1 (cyber.615), 5 y | Mutually exclusive choice; own option is a trade penalty; cyborg-only happiness | copy (isolate, leave); drop (own) |
| cyber_hive_individual_leader_drones | Restricted Self-Expression | +10% leader XP, -5% unity | machine_age_situation_events_1 (cyber.2360), 5 y | Leader effect plus penalty | drop |
| cyber_implant_weapons | Weaponized Implants | +10% consumer goods jobs, +10 crime | machine_age_situation_events_1 (cyber.420), 5 y | Crime penalty; sibling cyber_implants_dismantled is a clear yes | drop |
| cyber_subliminhack_banned | Subliminal Hacking: Banned | -10% trade jobs, +5% cyborg happiness | machine_age_situation_events_1 (cyber.1210), 5 y | Trade penalty; other branches are bonuses | drop |
| cyber_subscription_ban | Banned Cyberware Subscriptions | -15% trade jobs, +15% faction output | machine_age_situation_events_1 (cyber.625), perm | Trade penalty | drop |
| cybernetic_creed_research_robot_points_modifier | Elevated Choir | +1 species trait points and picks, +5% research speed, +5% researcher upkeep | origin_events_machine_age (timeline.79), perm | Trait points would duplicate a species-design bonus | drop |
| decisive_meditation, interference_perseverance | Decisive Meditation / Interference Perseverance | +10% / +15% unity, +10% all job upkeep, plus councillor XP | biogenesis_events (bio.380 / bio.130), 5 y | Job upkeep rises for every resource job, hits the Industrialist | drop |
| destroyers_of_the_lost_modifier | Destroyers of the Lost | +25% happiness, +25% unity jobs, +1 influence | origin_events_shadows_shroud (shroud.6800); also referenced by citizenship/living standard files | Big happiness and flat influence | copy |
| egalitarian_excellence | Egalitarian Excellence | +15% all research jobs, +10% happiness, +20% egalitarian attraction | machine_age_situation_events_1 (cyber.860), 20 y | Large, long, ethic effect | copy |
| eldritch_horror_mod | Eldritch Knowledge | +6.17% research speed, -10% biological growth | ancient_relics_arcsite_events_2 (ancrel.11027), perm | Permanent growth penalty | drop |
| cosmogenesis_altered_nutrition, cosmogenesis_altered_nutrition_bad | Altered Nutritional Values | -65% organic pop food upkeep, +5% biology research (good); +65% food upkeep, +30% biology research (bad) | machine_age_crisis_events (crisis.7245 / 7250), 3 y | Crisis chain; food effect hits the Industrialist; two opposite branches | drop |
| cosmogenesis_blackout, cosmogenesis_blackout_first_contact | Blackout | +30% physics research, -15 sensor range, -5 stability (first contact variant also +3 cloaking) | machine_age_crisis_events (crisis.7205), 3 y | Crisis; stability and sensors | drop |
| cosmogenesis_constant, cosmogenesis_research_slowdown | Physical Constant Rounding / Research Network Disruptions | -80% research jobs (+33% megastructure/shipyard build speed); -75% research output | machine_age_crisis_events (crisis.7210 / 7270), 3 y | Crisis penalties | drop |
| galatron_modifier | The Galatron | +2 influence, +2 unity (flat) | caravaneer_events (cara.310); also referenced in war goals and opinion files | Flat influence; would double a single-item flat bonus | drop |
| manifesti_sweet_dreams_mod | Dreams Become Manifesti | +10% society research, +100% ethics shift speed | faction_events (manifesti.30), 2880 d | Ethics shift side effect | copy |

### Clear no

| Key | Name | Reason |
|---|---|---|
| bulwark_technology_engineering_modifier | Bulwark Technology Sharing | Cost side of a specific trade deal (-10% engineering output), tied to that agreement |
| bulwark_technology_physics_modifier | Bulwark Technology Sharing | Same, physics side |
| country_defaulted | Empire Defaulted | Bankruptcy punishment (-50% unity and influence, -25% damage); copying would punish the partner |
| country_defaulted_wilderness | Empire Defaulted | Same, variant |
| copy_consumer_goods_income_modifier | (no name) | Bookkeeping key from the astral-plane income-sharing effect, set by script each cycle |
| eliminate_dreamer | Eliminated Dreamer | Definition has no effects |
| cycle_of_knowledge_additional_negative_gestalt | Cycle of Knowledge | Hidden, script-recalculated Shroud cycle value |
| civic_chosen_unity_bonus_modifier | Unity of the Chosen | Script-recalculated per-attunement value (tiny scaling), re-applied by script |
| first_light_guidance | First Light Guidance | Nomad sacred-path job-specific (elite unity add, consumer goods upkeep), partner has no such jobs |
| glorious_pilgrims | Glorious Pilgrims | Same, Arkship sacred-path elite jobs |
| glorious_pilgrims_2 | Glorious Pilgrims: Opulence | Same |
| incomplete_texts | Incomplete Texts | Same, sacred-path specialist jobs |
| incomplete_texts_2 | Incomplete Texts: Supplement | Same |
| incomplete_texts_3 | Incomplete Texts: Addendum | Same |

### Clear yes (what they generally are)

One-off rewards and plain empire-wide bonuses to research speed, research output, unity output, trade or consumer goods from anomalies, archaeology, astral rift and Leviathan events, biogenesis and machine-age choice outcomes with no penalty, relic activations (propulsion/biology research), nomad and federation chains, and enclave patrons, with at most small happiness, stability or ethic-attraction side effects.

## Modifier review B (slice: lines 213-417 of the copy list, 205 keys)

Counts: clear yes 73, on the fence 122, clear no 10.

Notes: rows group families of keys (same event or situation). "Pop happiness" and ethic-attraction side effects of 0.1 or less were not treated as fence reasons. Durations are in days; "perm" means no duration found in the add call; "?" means the add call has no duration shown on the line. Unity mult and research mult are country-wide percentages.

### On the fence

| Key | Name | Effects | Source | Why on the fence | Default |
|---|---|---|---|---|---|
| meditation_unity, meditation_dimensional_worship, meditation_exalted_priesthood, meditation_gospel_masses | Spirit Cultivation | unity mult by roll; bureaucrat physics / unity adds; bureaucrat trade +100% | forceofwill_scripted_effects; re-rolled and replaced by the meditation event | Re-rolled values, one of four exclusive outcomes, tied to one ethic path | drop |
| metaphysical_hive | Metaphysical Hive | +15% society and physics jobs, +15 crime-free happiness, +100 deviant drone jobs | biogenesis_events (bio.365), 1800 | Big non-resource effects (crime, drone jobs), branch with metaphysics_rejected | drop |
| metaphysics_rejected | Metaphysics Rejected | +10% unity, gestalt councilor XP | same event, other branch, 1800 | Other branch of the choice above | copy |
| missing_scientist | Loss of Personnel | -10% society research jobs | observation_events (observation.101/102), 360 | Penalty | drop |
| mutant_studies | Mutant Studies | +10% society jobs, -0.2 happiness | biogenesis_events (bio.260), 1800 | Large happiness penalty | drop |
| necrocognition_research, psi_fighting_research | Necrocognition / Psi-fighting Research | +10% society research, +10% researcher upkeep | shroud_situation_events (shroud.2405/2425), ? | Situation choice; upkeep penalty | copy |
| psionic_caution | Psionic Caution | -5% society research, -5% Shroud situation speed | shroud_situation_events (shroud.2400) | Penalty, situation speed effect | drop |
| teleportation_research | Teleportation Research | +10% engineering research, +10% researcher upkeep | shroud_situation_events (shroud.2400) | Other branch of caution; upkeep | copy |
| psionic_inhibitors (+_machine), psionic_meditation (+_machine), psionic_training | Psionic Inhibitors / Meditation / Training | -10% engineering or society research, +10% researcher upkeep | shroud_situation_events (shroud.2510) and shroud_shadows_scripted_effects (shroud.4267) | Penalties from a situation choice | drop |
| psionic_migraines_gestalt, psionic_migraines_machine_gestalt | Psionic Migraines | -10% unity | shroud_shadows_scripted_effects (shroud.4267) | Penalty; other branch is painkillers | drop |
| psionic_painkillers_gestalt, psionic_painkillers_machine_gestalt | Psionic Painkillers | +10% unity | same event | Branch of choice; plain bonus | copy |
| night_terrors_gestalt, sleep_disturbance_research | Night Terrors / Sleep Disturbance | -20% psionic workforce, -10% unity; or -25% society research | shroud_situation_events (shroud.2515) | Penalties | drop |
| psionic_cluster_modifier (+_gestalt) | Psionic Communes / Clusters | +10% to all three research jobs, -5% stability mult | shroud_situation_events (shroud.2620/2621) | Stability cost | drop |
| psionic_experimentation_modifier | Psionic Experimentation | +10% society jobs, +5% pop upkeep, -5% stability | shroud_situation_events, origin_events_shadows_shroud | Stability and upkeep cost | drop |
| psionic_suppression_modifier (+_gestalt) | Psionic Suppression | +10% unity jobs, +10% happiness or stability, -10% pop growth | shroud_situation_events (shroud.2640) | Pop growth penalty | drop |
| restricted_movements_modifier (+_gestalt) | Restricted Movements | +10% telepath output and upkeep, +10% unity jobs | shroud_situation_events (shroud.2620/2621) | Telepath-specific side effects | copy |
| psionic_crime_crackdown_modifier | Psionic Crime Crackdown | +15% bureaucrat unity | shroud_situation_events (shroud.2610) | Branch of a situation choice, bureaucrat-specific | copy |
| population_protections_modifier | Population Protections | +25% unity jobs, +5% stability mult | shroud_situation_events (shroud.2630) | Stability, branch | copy |
| telekinetic_assembly_gestalt | Telekinetic Assembly | -10% unity, +10% starbase shipyard speed | shroud_situation_events (shroud.2415) | Penalty plus fleet-side bonus | drop |
| unregulated_transformation_gestalt | Unregulated Transformation | +10% unity, +10% pop upkeep | shroud_situation_events (shroud.2410) | Upkeep penalty | drop |
| nwo_situation_01, nwo_situation_02 | Autarch Triumphant / Unfettered Flags | +10% unity, +0.1/0.15 happiness, +50% ethic attraction (authoritarian or egalitarian) | first_contact_dlc_situation_events (preftl.2200/2205), 3600 | Situation outcomes, mutually exclusive | copy |
| paperclip_failure | Production Target Failure | -50% unity, -50% influence | machine_age_events_2 (cyber.5006), perm | Large penalty, permanent | drop |
| paragon_death_* (9 keys: foundation_peace, harmonious_passing, military_funeral, name_wall, pragmatic_approach, private_funeral, public_funeral, reignited_traditions, to_the_stars) | Leader funeral choices | unity or research bonuses; some add +5 stability, -15% CG cost, +15% military build speed, +20% survey speed, or -0.025 happiness | paragon_events (paragon.551-561), ? | Exclusive choice, some with stability or fleet effects | copy |
| paragon_individualistic_tendency_approved, paragon_unified_council | Individualistic Tendency / Unified Council | -25% or +15% council agenda speed, +5% society or +20 base unity | paragon_events (paragon.1045/1015), 3600 | Council agenda side effect | copy |
| paragon_origin_fresh_start, paragon_origin_rebel_spiritualist | Unified Empire / Ascetic Approach | +2.5/+5 stability, unity jobs +10/20%, -10% CG upkeep, happiness | origin_events_paragon (paragon.5900/5213), perm | Origin chain, permanent, stability | drop |
| payback_no_revenge, payback_no_revenge_small, payback_healing_scars | Free From Strife / Healing Old Wounds | +30 / +10 / +5% unity | origin_events_4 (origin.4060-4071, 4304), ? | Origin chain with a revenge alternative | copy |
| pheromoned_grief | Pheromone Tragedy | -10% unity, -0.1 happiness | colony_events_2 (colony.1532), 3600 | Penalty | drop |
| plague_01_militarist, plague_01_spiritualist, plague_02, plague_04 | Plague situation outcomes | +10% unity, ethic attraction +30%, +0.15 happiness; plague_02 perm | first_contact_dlc_situation_events (preftl.2006-2085), 1080 or perm | Situation branches, ethic attraction | copy |
| planet_in_retrograde | Planet in Retrograde | -13% unity jobs | shroud_events (shroud.750) | Penalty | drop |
| primal_calling_assimilate_modifier, _exhibit_modifier, _exploit_modifier | Wild Consciousness / Voidborne / Galactic Livestock | assimilate: naval cap, amenities; exhibit: +trade, specimens; exploit: +research, wrangler jobs | grand_archive_effects (Primal Calling origin), perm | Origin choice of three, fleet cap and job effects | copy exploit and exhibit, drop assimilate |
| process_sharing | Process Sharing | -5% trade jobs, +5% CG | federations_events_1 (fedev.615/625), perm | Mixed, permanent, federation event | drop |
| radical_nonconformity, radicalism_suppressed | Radical Nonconformity / Radicalism Suppressed | unity or researcher mult plus stability or happiness (script values) | forceofwill_events (forceofwill.1640), ? | Exclusive choice, stability | copy |
| relic_vacuum_flower_A, relic_vacuum_flower_crisis_empire_star | Blooming Star | +150 flat CG; or +75 entropy crystals, +10 living metal, +75 unity | relics (relic activation), triumph duration | Flat per-month amounts would be doubled across the pair | drop |
| research_stolen_sabotaged | Research Sabotaged | -10% all research speed | nemesis_operations_events_1 (operation.1030), 360 | Hostile-action penalty | drop |
| unity_increase_utopia_30, unity_reduction_utopia_30 | People Pleaser / A Blind Eye | +10% or -10% unity | megastructure_events_1 (utopia.30), 1800 | Two sides of one choice | copy bonus, drop penalty |
| unity_reduction_akx_9541, unity_reduction_crisis_2204, unity_reduction_observation_47 | The Waiting World Purged / Synth Bombing / Hostages Executed | -20 / -10 / -10% unity | horizonsignal, crisis_events_3, observation_events, 1800 | Penalties | drop |
| researcher_media_relations | Research Funds Diverted | -25% engineering research | machine_age_situation_events_1/2 (cyber.160, synth.160), 180 | Penalty | drop |
| rigorous_examination (+_wilderness) | Rigorous Examination | +20% society jobs, +10% pop or district upkeep | biogenesis_events (bio.335), 1800 | Upkeep cost | copy |
| rummy_nebula | Exotic Inebriants | +33% influence, +0.1 happiness, -5% all research jobs | distant_stars_events_1 (distar.90/92), 3600 | Mixed, influence | drop |
| sabotage_vigilante_justice_modifier | Vigilante Justice | -10 crime, +5% unity jobs | origin_events_grand_archive (grand_archive.8536), ? | Crime effect, origin chain | drop |
| sacrifice_death_priest_mod, sacrifice_togetherness_mod, sacrifice_togetherness_mod_overlord | Sacrifice rewards | +1.5 bureaucrat unity; +30% unity (+10% overlord version) | necroids_events_2 (necroids.200-202), 1800 | Ritual choice, large unity bonus | copy |
| secret_societies_proxy_war_bonus | Proxy Wars | bureaucrat unity per proxy war (script value) | shroud_events (shroud.5040), perm | Scales with one empire's wars | drop |
| shroud_neg_research, shroud_neg_unity | Shroud penalties | -20% all research; -20% unity | utopia_shroud_events, shroud_events, 1800 | Penalties | drop |
| software_damage | Software Damage | -5% research speed, -5% unity, researcher upkeep lower | situation_events (situation.294), 1800 | Mixed penalty | drop |
| space_lights_insights | Interstellar Flow Prediction | +2 hyperlane range, +5% physics research | first_contact_events (first_contact.437) | Ship range effect | copy |
| specialist_bulwark_helpful_overlord_modifier | Helpful Overlord | -5% engineering research, +0.5 influence | overlord_subject_events (subject.60), 1800 | Overlord/subject only, mixed | drop |
| subterranean_tech_transaction | Subterranean Tech Provision | -30% engineering jobs | colony_events_1 (colony.74), 3600 | Penalty | drop |
| super_powered, super_troopers | Super Powered / Super Troopers | +30% army damage, +1 soldier unity; or +5 stability, +10% unity | biogenesis_events (bio.66/68), 1800 | Combat and stability effects | drop super_powered, copy super_troopers |
| survival_study, survival_study_wilderness | Survival Study | +15% society jobs, -10% pop growth or -10% building speed | biogenesis_events (bio.405), 1800 | Growth or build penalty | drop |
| sweet_tooth_medecine | Medical Assistance | -10% society research | first_contact_dlc_events (fircon.8030), 3600 | Penalty | drop |
| swift_recovery | Swift Recovery | +15% pop growth, -15 stability, -15% unity | biogenesis_events (bio.235), 1800 | Large penalties | drop |
| syndaw_patched_systems, syndaw_wiped_systems, syndaw_research_bonus | AIs Patched / Wiped / Overclocking | -10% / -25% research speed; +5% | synthetic_dawn_events (syndaw.500-555), 7200 / 2520 | Exclusive choice | drop penalties, copy bonus |
| synth_digital_homes | Digital Real-Estate | -25% housing usage, +10% trade jobs | machine_age_situation_events_2 (synth.630), 9000 | Housing effect, long | copy |
| synth_opposition_deception, synth_opposition_truth | Synthesization campaigns | -5% / -10% unity | machine_age_situation_events_2 (synth.200), 180 | Penalties, choice | drop |
| synth_resistance_diplomacy, synth_resistance_fight | Resistance Leader choices | +10% / -10% unity | machine_age_situation_events_2, 08_machine_age_situations | Two sides of a choice | copy bonus, drop penalty |
| synth_queen_shared_research, synth_queen_much_shared_research, synth_queen_nanite_apprentice | Queen's Research / Overwhelmed Database / Cetana's Apprentice | -25% / -50% research speed; +10 nanites, +10% physics (perm) | machine_age_crisis_events (crisis.8060-8315), 360 / perm | Crisis chain, large penalties, nanites | drop penalties, copy apprentice |
| the_queens_virus | The Queen's Censure | -75% all research speed | machine_age_crisis_events (crisis.10110), perm | Crisis, huge, permanent | drop |
| thoughtbond_accord_gestalt, transcendent_machine_research_modifier | Thoughtbond Accord / Transcendent Machine | unity from jobs, research mult scaling with attunement (script values) | shroud_events (shroud.4820/7020) | Scales with empire state | drop |
| trickster_curse | Curse of the Trickster | -0.3 happiness, -20% research speed, researcher upkeep lower | toxoids_events (toxoids.7300), 900 | Penalty | drop |
| uncorrected_blunders | Uncorrected Blunders | -10% society jobs | biogenesis_events (bio.410), 720 | Penalty | drop |
| unexplained_insights | Unexplained Insights | +5% research speed, +5% researcher upkeep, -5% unity | anomaly_events_4 (anomaly.6865) | Mixed | copy |
| unplugged_rerouted_medical_resources | Time-Consuming Surgery | -10% society research | unplugged_events (unplugged.5001) | Penalty | drop |
| wayward_pilgrim_00, _02, _05, _06 | Happy / Satisfied / Rejected / Blessed Pilgrims | +5 to +10% unity, +0.1 to +0.2 happiness | overlord_enclaves_events (enclave.5570-5575), perm (06: 1801) | Choice outcomes, large happiness | copy |
| wayward_pilgrim_01, _03, _04 | Unhappy / Dissatisfied / Rejected Pilgrims | -5 to -10% unity, -0.1 to -0.2 happiness | same | Penalties | drop |
| welfare_state | Welfare State | +3 stability, unemployment unity, +25% egalitarian attraction | biogenesis_events (bio.60), 1800 | Stability | drop |
| well_adjusted | Well Adjusted | +10% unity, +0.1 happiness, +10% pop upkeep | biogenesis_events (bio.240), 1800 | Upkeep cost | copy |
| worm_scales | Worm Scale Influence | +20% all research speed, -5 stability | relics (relic activation), triumph duration | Relic effect doubled, stability | drop |
| return_of_the_knight | Living Legend | +20% unity, +0.2 happiness | toxoids_events (toxoids.7255), 3000 | Large happiness | copy |

### Clear no

| Key | Name | Reason |
|---|---|---|
| prospectorium_technology_engineering_modifier, _physics_modifier, _society_modifier | Prospectorium tech sharing | Cost paid by the buyer in a trade action (-10% research, 360 days); copying would punish the partner |
| sabotage_education_camps_modifier, _hive_modifier, _machine_modifier | Re-Education Camps and variants | Planet-level sabotage (-1000 amenities, +100% pop upkeep); would cripple the partner |
| secular_murmurs, the_sacred_eye, staunch_traditionalists | Secular Murmurs, Sacred Eye, Staunch Traditionalists | Add outputs for Sacred Path job types of the nomad origin that the partner lacks |
| voidworm_slayers_modifier | Voidworm Slayers | Only combat damage vs voidworms, no role resource |

### Clear yes

The 73 clear-yes entries are plain one-off event, anomaly, situation-reward or relic bonuses to unity, research speed, society/physics/engineering jobs, trade or consumer goods (with at most small side effects such as minor happiness, ethic attraction or upkeep), which a solo empire would simply have.

## Modifier triage, slice C (Industrialist role resources, keys of both roles, all job output)

Counts (clear yes / on the fence / clear no), 197 keys in total:
- Industrialist role resources (113): 12 / 71 / 30
- Keys of both roles (18): 4 / 14 / 0
- All job output (66): 10 / 56 / 0
- Slice total: 26 / 141 / 30

Many fence keys are listed in grouped rows, so the tables have far fewer rows than keys. Most fence entries are penalties or side-effect trade-offs with a default of "drop".

Notes: "Source" lists the vanilla file, how it is gained and the duration if one is given ("permanent" = no duration, i.e. days = -1 or none). Rows may group several related keys. "Default" is a suggestion only.

### On the fence

#### Industrialist role resources

| Key | Name | Effects | Source | Why on the fence | Default |
|---|---|---|---|---|---|
| cosmogenesis_alloy_ductility, cosmogenesis_alloy_ductility_bad | Alloy Ductility Edit | +15% alloys, -15% ship alloy upkeep; the _bad twin is the reverse | machine_age_crisis_events (Cosmogenesis crisis chain), 3 years | Crisis chain choice with a penalty twin | copy good, drop _bad |
| cosmogenesis_superlight | Superlight | +100% energy, -50% empire size, +50% energy weapon damage, +50% shields | machine_age_crisis_events (same chain), 3 years | Huge, plus combat and empire size | drop |
| cost_of_freedom_02 | People's Committee | -10% energy from jobs, +20% ethic attraction, +20% amenity use | origin_events_broken_shackles, permanent until a later event removes it | Penalty with side effects, origin chain | drop |
| cyber_implant_taxes, cyber_reformed_implant_taxes | Implant Taxes, Reformed Implant Taxes | +5% energy (permanent), +10% energy (1 year) | machine_age_situation_events_1 (cyber situation choices) | Outcomes of a situation choice, other branches are penalties | copy |
| cyber_market_standards, cyber_victim_compensation, cyber_counter_hacking, cyber_education | Implant Market Standards, Victim Compensation, Implant Counter Hacking, Augmented Education | -10%, -5%, -10% energy (1 year or less); education -10% energy and +15% researcher upkeep (permanent until removed) | machine_age_situation_events_1 | Penalty outcomes of the same situation | drop |
| cyber_hive_imperfect_drones | Imperfect Drones | +10% pop growth, -5% alloys | machine_age_situation_events_1, no duration | Penalty plus pop growth | drop |
| cyber_hive_recycling_implants, cyber_hive_recycling_everything | Recycling Implants, Grim Efficiency | +4% alloys -1% energy; +2% food +2% alloys -2% energy | machine_age_situation_events_1, 3600 days | Mixed trade-off, hive situation choice | copy |
| cyber_creed_pilgrimage_allowed | Fellowship Pilgrimage Allowed | +10% alloys, -10% ethic attraction, +10% amenity use | origin_events_machine_age, 1800 days | Non-resource side effects | drop |
| cybercreed_tithe_farming, cybercreed_tithe_mining, cybercreed_tithe_steel | The Tithe of Agriculture, Mining, Steel | +10% food, minerals or alloys from jobs | origin_events_machine_age, permanent | Permanent, one of three alternative choices | copy |
| cycle_of_growth_additional_positive_energy, cycle_of_growth_additional_positive_food | Cycle of Growth | +13% energy or food per application (scaled by a multiplier) | shroud_shadows_scripted_effects (Shroud cycle mechanic), hidden | Stacking scaled effect of a Shroud mechanic | drop |
| dessanu_gift | Dessanu Gift | +1 each of four strategic resources (Dessanu-specific keys) | gray_goo_events, permanent until later options remove it | Permanent, chain-dependent, odd resource keys | drop |
| enclave_artist_festival_outrage | Organized Panic | -10% energy from jobs, -20% happiness | leviathans_events_1 (enclave), 720 days | Penalty with happiness | drop |
| endorsed_entertainment | Engram Endorsement | +0.25 energy per entertainer, -5% amenity use, +10 crime | machine_age_situation_events_1, permanent | Crime and amenity side effects | drop |
| energy_utopia_57 | Fountain of Gold | +200 flat energy | megastructure_events_1, 1800 days | Large flat add, would be doubled | drop |
| extended_payout_goodest | Great Extended Payout | +40 flat minerals, +40 flat energy | caravaneer_events (best outcome of a choice), 18000 days | Flat, very long, choice outcome | drop |
| shroud_forged_trapped_entity | Entity Trapped | +150 flat energy, +30 Zro | shroud_forged_events / special decision, lasts while the entity is held | Flat add, chain state | drop |
| prospect_of_treasure_modifier | Prospect of Treasure | small flat energy, treasure gatherer and trove bonus, scaled by ruler level | origin_events_grand_archive, refreshed on level change | Scaled by the ruler's level, origin specific | drop |
| relic_vacuum_flower_B/F/G/K/M/T_dwarf/crisis_star/lightbringer | Blooming Star (classes) | Flat adds: +75 alloys, +300 food, +300 energy, +300 minerals, +30 crystals, +30 motes, +10 living metal and +150 energy, +30 gases | relics.txt (relic activation, one per star type) | Large flat adds that copying would double | drop |
| extra_dimensional_spores_modifier | Extra-Dimensional Spores | +25% exotic gases | astral_rifts_2_events, permanent, rift completion | Permanent chain completion | copy |
| factotum_reserves | Factotum Reserves | +25% energy, -10% pop growth | biogenesis_events, 1800 days | Large, pop growth side effect | drop |
| food_abundance, rock_abundance, food_crisis, rock_crisis | Food Abundance, Rock Abundance, Food Crisis, Rock Crisis | +30% food or minerals; -30% food or minerals | first_contact_dlc_events, 360 days | Paired good/bad outcomes | copy abundance, drop crises |
| forever_faithful (+_2, _infernal, _infernal_2, _lithoid, _lithoid_2) | Forever Faithful | Flat energy, minerals, food (alloys for infernal) per sacred-path civilian job, small unity upkeep | nomads_origin_events, permanent, upgraded in place | Job and species specific, origin specific | drop |
| immigrants_protection | Protecting Minorities | +25% influence, -5% energy from jobs | colony_events_2, 720 days | Influence side effect, choice | drop |
| preventive_war_economy | Preventive War Economy | +10% alloys, +25% xenophobe attraction | first_contact_random_events, 5400 days | Ethic attraction side effect | copy |
| sacrifice_bounty_mod | Additional Sacrifice: Bounty | +30% minerals, +30% energy | necroids_events_2 (sacrifice result), 1800 days | Large bonus | copy |
| sold_sky_1, sold_sky_1_mega | Digital Billboards | +20 or +40 energy (monthly trade add), -5% happiness | machine_age_situation_events_1, lasts until the situation ends | Happiness penalty, situation state | drop |
| specialist_overlord_war_exhaustion_modifier, _lithoid_modifier, _robot_modifier, specialist_overlord_war_fever_modifier | War Exhaustion, War Focused | -10% to -25% energy, plus food, minerals, alloys, or +15% fire rate and -15% ship upkeep | overlord_subject_events, 7200 days | Penalties, overlord-subject war | drop |
| spirit_of_ancestors_preservationist_food_modifier_01/02/03 x lithoids/machines/organics | Spirit of Our Ancestors | +5% pop growth, +5% environment tolerance, +0.5 minerals per miner, energy per technician or food per farmer, plus ship speed or shipyard speed in tiers 01 and 02 | astral_rifts_0_events, permanent, variant chosen by species type | Species and job specific, many side effects | drop |
| supporting_haven | Fair Exchange | -10% alloys, -20% food, -20% energy | first_contact_dlc_effects, 5 years | Large penalty | drop |
| synth_character_customize_corpo | Monetized Synth Body Modification | +5% energy | machine_age_situation_events_2, 9000 days | Situation choice | copy |
| synth_fund_heritage_sites, synth_queen_alloy_shipments, synth_queen_large_alloy_shipments, synth_respawn_push | Fund Heritage Sites, Taxed by the Queen, Gifts of Goodwill, Relaxed Synth Safety Standards | -10% energy (1 year); -25% / -50% alloys (360 days); +10% minerals and motes, +25% army damage, -20% pop assembly (1800 days) | machine_age_situation_events_2, machine_age_crisis_events | Penalties and non-resource effects | drop |
| watch_the_watchers | Watch the Watchers | +5% enforcer output, +0.1 energy per soldier | biogenesis_events, 1800 days | Job specific | drop |

#### Keys of both roles

| Key | Name | Effects | Source | Why on the fence | Default |
|---|---|---|---|---|---|
| boosted_neurology | Boosted Neurology | +2 physics per evaluator job, extra evaluator slots, -10% energy | biogenesis_events, 1800 days | Penalty, job-slot effect | drop |
| broken_shackles_slavery_continues | Galactic Slavery Continues | -20% happiness, -10% minerals, energy and all research from jobs | origin_events_broken_shackles, 1800 or 3600 days | Penalty, happiness | drop |
| cosmogenesis_superconductor | Stable Superconductivity | +10% all research, +2 energy per technician | machine_age_crisis_events, 3 years | Crisis chain choice | copy |
| cyber_birth_implants | Cyber Infancy | +10% energy, -5% unity | machine_age_situation_events_1, permanent | Permanent, mixed | drop |
| cyber_creed_high_choirmaster_funding, cyber_creed_low_choirmaster_funding | Choirmaster Embraced / Heard | +10% / +5% research speed, -10% / -5% energy | origin_events_machine_age, 3600 / 1800 days | Alternative choices, research speed | drop |
| cyber_creed_state_funeral | Allowed High Blacksmith's Funeral | +10% alloys, +10% consumer goods, -10 stability | origin_events_machine_age, 3600 days | Stability penalty | drop |
| erratic_dematerialization | Erratic Dematerialization | -5% minerals, +10% society research | shroud_situation_events, 10 years | Mixed, Shroud choice | copy |
| golden_age_of_ideology_economy | Golden Age of Ideology | +15% trade from jobs, +15% energy | forceofwill_events, 10 years | Large | copy |
| pre_ftl_diplomatic_01, pre_ftl_diplomatic_02 | Bailout Funds, Opportunity Cost | -10% / -5% energy, -15% unity, higher job upkeep, -5% consumer goods | first_contact_dlc_events, permanent until the event ends | Penalties | drop |
| spectral_residue_studies | Spectral Residue Studies | +5% physics research speed, +5% energy weapon damage, +10% energy from jobs | leviathans_events_2, permanent | Combat side effect | copy |
| synth_preserve_the_past, synth_revere_the_past | Preserve / Revere the Past | -5% / -10% energy, +5% / +10% unity | machine_age_situation_events_2, 1 year | Alternative choices, trade-off | copy |

#### All job output

| Key | Name | Effects | Source | Why on the fence | Default |
|---|---|---|---|---|---|
| covenant_end_of_the_cycle | End of the Cycle | +100% output of all jobs, +100% naval capacity, +10 starbase capacity, influence | Shroud covenant (utopia_shroud_events and others), permanent | Huge, end-game | drop |
| covenant_instrument_of_desire, covenant_instrument_of_desire_0 | Instrument of Desire | +10% / +5% all jobs, +25% / +12.5% pop upkeep | utopia_on_action_events, utopia_shroud_events, permanent | Permanent, generic, upkeep cost | drop |
| gains_of_freedom | The Gains of Freedom | +10% all jobs, +10% society research, +10% happiness, -10% crime, +5% unity, ethic attraction | origin_events_broken_shackles, permanent | Big generic plus side effects | drop |
| broken_shackles_war_03, diverse_design | Truly Unshackled, Diverse Design | +5% all resources, +10% consumer goods, +10% specialist output, +10% happiness (war_03 also +15% unity) | origin_events_broken_shackles, 3600 days | Generic, happiness | copy |
| a_sense_of_optimism, unilateral_cohesion | A Sense of Optimism, Unilateral Cohesion | +7% all jobs | shroud_events (cycle choice), 13 years | Generic, but temporary | copy |
| aturion_population_reform | Population Reform | +7% all jobs, -15% happiness | paragon_events_4, 10 years | Happiness penalty | drop |
| paragon_origin_rebel_materialist, sabotage_good_ending_modifier | Progress Oriented, Resilient Infrastructure | +5% all jobs, +5 stability (or +5% stability) | origin_events_paragon (permanent), origin_events_grand_archive (no duration) | Permanent generic plus stability | drop |
| catatonic_drones_hive, catatonic_drones_machine, extended_rest_modifier, network_outages_modifier | Catatonic Drones, Malfunctioning Units, Extended Rest Periods, Network Outages | -10% all jobs | forceofwill_events, 10 years | Generic penalties, random alternatives | drop |
| economic_stagnation, discordance, endbringers_voice_plague, the_end_is_nigh | Economic Stagnation, Discordance, Plagued by Voices, The End is Nigh | -5% to -10% all jobs, economic_stagnation also -15% trade | forceofwill_events, shroud_events, origin_events_shadows_shroud, 5 to 13 years | Generic penalties | drop |
| golden_generation_public_outrage, low_motivation, test_subject_gestalt_modifier | Public Outrage, Low Motivation, test subject | -5% to -10% all jobs plus happiness, pop growth, agenda speed | origin_events_forceofwill (10 years), toxoids_events (3600 days), grand_archive_events (until situation ends) | Penalties with side effects | drop |
| behemoth_transference | Behemoth Transference | -15% all jobs, -15% pop growth, +15% organic food upkeep, +25% empire size penalty, +10% happiness; stacked up to x8 | biogenesis_crisis_events and biogenesis situation, permanent | Crisis, stacked, big | drop |
| cosmogenesis_sorry | Controlled Experiments | -85% research speed, -85% advanced logic jobs | machine_age_crisis_events, 1800 and 10800 days | Crisis, research-wrecking | drop |
| sabotage_bad_ending_modifier, shroud_influence | Collapsed Infrastructure, Listening to Voices | -10% all resource output, -10% stability or unity | origin_events_grand_archive, shroud_situation_events, 10 years | Penalties | drop |
| AI_control, moderate_AI_control, AI_forced_control | AI Supervisors | +10% / +5% / +5% specialist output, -20% / -10% / -20% specialist unity, +5 stability (forced) | machine_age_situation_events_1, permanent | Unity penalty hits the Scholar | drop |
| cyber_creed_relics_truth | Truth Revealed | +10% worker output, +25% spiritualist attraction, -15% unity | origin_events_machine_age, 3600 days | Unity penalty | drop |
| handy_workers, luxury_limbs | Handy Workers, Limbs of Luxury | +10% worker or ruler output, plus happiness | machine_age_situation_events_1, 720 days | Happiness side effect, small | copy |
| body_builders, citadel_siege_cancelled_machine | Body Builders, citadel siege cancelled | +20% / +10% drone output, +20% army damage / +10% growth | biogenesis_events (1800 days), biogenesis_origin_events (1800 days) | Combat or growth side effects | drop |
| hyper_charged, hyper_charged_wilderness | Hyper Charged | +5% worker output, -20 leader lifespan | biogenesis_events, 1800 days | Leader effect | drop |
| missing_progenitor_modifier | Missing Progenitor | -10% simple drone output, -10 stability, -30% ship speed | origin_events_3, permanent | Penalty | drop |
| nucleus_sample_boils | Allergenic Nucleus Pollen | -10% productive, worker and researcher output, -10% happiness and growth | paragon_events, 360 days | Penalty | drop |
| paragon_death_towering_memorial, positively_glowing | Towering Memorial, Positively Glowing | +5% worker output, +5% / +20% unity | paragon_events (10 years), biogenesis_events (1440 days) | Large unity bonus | copy |
| paragon_origin_nepotism | Rampant Nepotism | -20% specialist output | origin_events_paragon, permanent | Penalty | drop |
| pheromone_cocktail_best / _mid / _worst | Pheromone Cocktail | +20% / +10% / +5% productive, worker and researcher output, happiness, pop growth | paragon_events, 999 days (best also from a second event) | Graded outcomes, side effects | copy |
| regulated_transformation | Regulated Transformation | +10% worker output, +10% pop upkeep | shroud_situation_events, 10 years | Upkeep cost | drop |
| synth_cravings_simulation, synth_virtual_world_outlaw, synth_virtual_world_promote | Life In A Simulation, Outlawed / Promoted Virtual Worlds | -10% / +3% / -5% productive output, +10% happiness / +15% amenity use / +15% trade from jobs | machine_age_situation_events_2, 9000 or 3600 days | Alternative choices, side effects | drop |
| telekinetic_displacement, telekinetic_resentment, telekinetic_skepticism, telekinetic_skepticism_gestalt | Telekinetic ... | +10% or -10% worker output paired with +10% crime, -10% or +10% happiness, +10% unity | shroud_situation_events, 10 years | Alternative choices, side effects | drop |
| leak_investigation | Leak Investigation | -5% research speed, -10% cyborg worker output, -15% cyborg happiness | machine_age_situation_events_1, permanent until resolved | Penalty | drop |
| uncomfortable_drones | Uncomfortable Drones | -5% simple drone output | biogenesis_events, 1800 days | Penalty | drop |
| offloaded_optimization | Offloaded Optimization | +20% simple drone output | colony_events_3 (situation state), removed with the situation | Large, tied to a situation | drop |
| exploitation_accord_gestalt | Exploitation Accord | +25% complex drone output | shroud_events (patron accord), 10 years | Large, patron-specific | drop |

### Clear no

| Key | Name | Reason |
|---|---|---|
| copy_alloys_income_modifier, copy_energy_income_modifier, copy_exotic_gases_income_modifier, copy_food_income_modifier, copy_minerals_income_modifier, copy_rare_crystals_income_modifier, copy_volatile_motes_income_modifier | none | Astral plane mirror: copies one country's income into another by a scripted variable; copying it again would double it |
| enclave_trade_1..5_mut, _rig, _xur (15 keys) | Muutagan, Riggan, Xuran Deal | Purchased enclave trade deals (resource for an energy cost) between one empire and a trader; copying duplicates the whole deal |
| prospectorium_techniques_overlord_1..3, prospectorium_techniques_subject_1..3 | Prospectorium Techniques | Tradable action between an overlord and a subject; the partner has no such counterpart |
| sacrifice_bounty_mod_overlord | Additional Sacrifice: Bounty (overlord) | Overlord-subject relation bonus |
| hegemony_joint_operation_project_in_progress | Federation Monument Contributions | Penalty tied to a federation project in progress, removed when it ends |

### Clear yes (general)

The clear-yes entries are small to medium, plain empire-wide percentage bonuses to resources or job output (about 5% to 20%) from anomalies, astral rifts, biogenesis and federation events, or one-off event options, with no side effects.
