"""Role balance sheet (hook check unit 0.8).

Computes, from 4.6.1 job, district, building and megastructure values:
  1. the day-1 position of a pair after the homeworld re-tool, against the pooled starting stockpiles;
  2. the break-even ratio: Industrialist working pops needed per Scholar pop, at +0/25/50/100% basic output;
  3. what each megastructure stage is worth in Industrialist worker jobs.

Every input is listed in INPUTS with its source. Inputs marked ASSUMED are not settled by the files and
should be replaced by in-game readings (the probe in unit 0.12 logs a fresh empire's day-1 production
and income per resource). Units: one job = 100 workforce = one pop's worth of output.

Usage: python -I tools/balance_sheet.py <out_dir>
"""
import os
import sys

INPUTS = {
    # job output and upkeep per job
    'technician_energy': (6, 'common/pop_jobs/03_worker_jobs.txt:145-149'),
    'miner_minerals': (4, 'common/pop_jobs/03_worker_jobs.txt:307-311'),
    'farmer_food': (6, 'common/pop_jobs/03_worker_jobs.txt:525-529'),
    'artisan_cg': (6, 'common/pop_jobs/02_specialist_jobs.txt:3199-3201'),
    'artisan_minerals_upkeep': (6, 'common/pop_jobs/02_specialist_jobs.txt:3227-3231'),
    'foundry_alloys': (3, 'common/pop_jobs/02_specialist_jobs.txt:3036 (foundry)'),
    'foundry_minerals_upkeep': (6, 'common/pop_jobs/02_specialist_jobs.txt:3036 (foundry, default upkeep)'),
    'researcher_cg_upkeep': (1.5, 'common/pop_jobs/02_specialist_jobs.txt:104-106 (physicist)'),
    'politician_unity': (5, 'common/pop_jobs/01_ruler_jobs.txt:240-244'),
    'politician_cg_upkeep': (3, 'common/pop_jobs/01_ruler_jobs.txt:240-244'),
    'civilian_trade': (1, 'common/pop_jobs/00_other_jobs.txt (civilian, base trade 1)'),
    # pop upkeep per pop, living standard normal
    'food_per_pop': (1.0, 'common/scripted_variables/01_scripted_variables_megacorp.txt:38; traits/02_species_traits_basic_characteristics.txt:240-247'),
    'cg_ruler': (1.0, 'common/species_rights/living_standards/00_living_standards.txt:928-931; scripted_variables/01_scripted_variables_megacorp.txt:45'),
    'cg_specialist': (0.5, 'same, :46'),
    'cg_worker': (0.25, 'same, :47'),
    'cg_civilian': (0.25, 'same, :47'),
    # districts and buildings
    'rural_district_jobs': (2, 'common/scripted_variables/100_scripted_variables_zones.txt:11 (@base_rural_district_jobs = 200)'),
    'rural_district_cost_minerals': (300, 'common/districts/02_rural_districts.txt:1'),
    'rural_district_energy_upkeep': (1, 'common/districts/02_rural_districts.txt (resources upkeep energy = 1)'),
    'city_district_energy_upkeep': (2, 'common/districts/00_urban_districts.txt:11-14'),
    'capital_energy_upkeep': (5, 'common/buildings/00_capital_buildings.txt:122-211'),
    'factory_energy_upkeep': (2, 'common/scripted_variables/00_scripted_variables.txt (@b1_upkeep = 2)'),
    # homeworld on day 1 (regular empire, Prosperous Unification, organic)
    'hw_generator_districts': (3, 'common/inline_scripts/game_start/rural_districts_initializer.txt:10-21 + origin_default.txt:15-52'),
    'hw_mining_districts': (2, 'same'),
    'hw_farming_districts': (4, 'same'),
    'hw_city_districts': (2, 'common/inline_scripts/game_start/authority_regular.txt:21-24'),
    'hw_artisan_jobs': (2, 'authority_regular.txt:36-39 (building_factory_1, 200 artisan)'),
    'hw_politician_jobs': (2, 'common/buildings/00_capital_buildings.txt:189-192'),
    'hw_enforcer_jobs': (1, 'common/buildings/00_capital_buildings.txt:194-197'),
    'hw_pops': (32, 'common/scripted_effects/01_start_of_game_effects.txt:2062-2075, 2111-2118 (2800 + 400 units)'),
    # starting stockpiles per empire
    'start_energy': (200, 'common/scripted_effects/01_start_of_game_effects.txt:3671'),
    'start_minerals': (200, 'same, :3672'),
    'start_alloys': (200, 'same, :3673'),
    'start_food': (200, 'same, :3718'),
    'start_cg': (100, 'same, :3728'),
    # ASSUMED (not settled by the files)
    'scholar_energy_per_pop': (0.5, 'ASSUMED: city districts (2 energy per ~10 pops) plus research building upkeep (@b1_upkeep 2 per 3 jobs)'),
    'industrialist_energy_per_pop': (0.6, 'ASSUMED: rural districts (1 energy per 2 jobs) plus buildings'),
    'researcher_share': (0.45, 'DESIGN.md role balance section (Scholar runs about 45% researchers)'),
    'industrialist_worker_share': (0.9, 'ASSUMED: 10% of Industrialist pops in ruler, enforcer and soldier jobs'),
    'avg_cg_per_pop_scholar': (0.4, 'ASSUMED: mix of specialist 0.5, worker/civilian 0.25, ruler 1.0'),
    'avg_cg_per_pop_industrialist': (0.3, 'ASSUMED: mostly workers 0.25'),
}


def v(k):
    return INPUTS[k][0]


def day1():
    """The pair on day 1 after the re-tool, one homeworld each."""
    rural = v('hw_generator_districts') + v('hw_mining_districts') + v('hw_farming_districts')
    worker_jobs = rural * v('rural_district_jobs')
    pops = v('hw_pops')
    # Industrialist: keeps rural districts; Civilian Industries swapped to a foundry building (2 foundry jobs)
    ind_spec = v('hw_artisan_jobs') + v('hw_enforcer_jobs')         # foundry jobs replace the artisans
    ind_civ = pops - worker_jobs - ind_spec - v('hw_politician_jobs')
    # Scholar: rural districts swapped for city districts with no zone jobs; the workers become Civilians
    sch_spec = v('hw_artisan_jobs') + v('hw_enforcer_jobs')
    sch_civ = pops - sch_spec - v('hw_politician_jobs')
    prod = {
        'energy': v('hw_generator_districts') * v('rural_district_jobs') * v('technician_energy'),
        'minerals': v('hw_mining_districts') * v('rural_district_jobs') * v('miner_minerals'),
        'food': v('hw_farming_districts') * v('rural_district_jobs') * v('farmer_food'),
        'alloys': v('hw_artisan_jobs') * v('foundry_alloys'),
        'consumer_goods': v('hw_artisan_jobs') * v('artisan_cg'),
    }

    def pop_cg(rulers, spec, workers, civ):
        return rulers * v('cg_ruler') + spec * v('cg_specialist') + workers * v('cg_worker') + civ * v('cg_civilian')

    upkeep = {
        'food': 2 * pops * v('food_per_pop'),
        'minerals': v('hw_artisan_jobs') * (v('artisan_minerals_upkeep') + v('foundry_minerals_upkeep')),
        'consumer_goods': pop_cg(v('hw_politician_jobs'), ind_spec, worker_jobs, ind_civ)
                          + pop_cg(v('hw_politician_jobs'), sch_spec, 0, sch_civ)
                          + 2 * v('hw_politician_jobs') * v('politician_cg_upkeep'),
        'energy': (rural * v('rural_district_energy_upkeep') + v('hw_city_districts') * v('city_district_energy_upkeep')
                   + v('capital_energy_upkeep') + v('factory_energy_upkeep'))
                  + ((v('hw_city_districts') + rural) * v('city_district_energy_upkeep')
                     + v('capital_energy_upkeep') + v('factory_energy_upkeep')),
        'alloys': 0,
    }
    stock = {
        'energy': 2 * v('start_energy'), 'minerals': 2 * v('start_minerals'), 'food': 2 * v('start_food'),
        'consumer_goods': 2 * v('start_cg'), 'alloys': 2 * v('start_alloys'),
    }
    return prod, upkeep, stock, ind_civ, sch_civ


def break_even(k, e_s):
    """Industrialist pops per Scholar pop, k = basic output multiplier, e_s = Scholar energy per pop."""
    w = v('industrialist_worker_share')
    cg_s = v('researcher_share') * v('researcher_cg_upkeep') + v('avg_cg_per_pop_scholar')
    cg_i = v('avg_cg_per_pop_industrialist')
    f, m, e = v('farmer_food') * k, v('miner_minerals') * k, v('technician_energy') * k
    # minerals feed the Scholar's artisans one for one (6 minerals -> 6 consumer goods)
    lhs = w - v('food_per_pop') / f - cg_i / m - v('industrialist_energy_per_pop') / e
    rhs = v('food_per_pop') / f + cg_s / m + e_s / e
    return rhs / lhs if lhs > 0 else float('inf')


MEGA = [
    # name, stage, monthly output, resource, source
    ('Dyson Sphere', 2, 1000, 'energy', 'common/megastructures/01_dyson_sphere.txt:335-435'),
    ('Dyson Sphere', 3, 2000, 'energy', '01_dyson_sphere.txt:498-531'),
    ('Dyson Sphere', 4, 3000, 'energy', '01_dyson_sphere.txt:605-639'),
    ('Dyson Sphere', 5, 4000, 'energy', '01_dyson_sphere.txt:713-746'),
    ('Matter Decompressor', 1, 500, 'minerals', 'common/megastructures/06_matter_decompressor.txt:166-207'),
    ('Matter Decompressor', 2, 1000, 'minerals', '06_matter_decompressor.txt:223-263'),
    ('Matter Decompressor', 3, 1500, 'minerals', '06_matter_decompressor.txt:278-318'),
    ('Matter Decompressor', 4, 2000, 'minerals', '06_matter_decompressor.txt:334-374'),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    prod, upkeep, stock, ind_civ, sch_civ = day1()
    L = ['# Role balance sheet', '',
         'Generated by `tools/balance_sheet.py` from the 4.6.1 files. One job is 100 workforce, one pop\'s worth '
         'of output. Inputs and their sources are listed at the end; rows marked ASSUMED are not settled by the '
         'files. Ship, starbase and army upkeep are **not** counted, nor is research. Confidence: low to medium. '
         'The in-game probe (unit 0.12) will log real day-1 figures and replace the model.', '',
         '## 1. Day 1 after the re-tool', '',
         'Model: two default homeworlds (32 pops each). The Industrialist keeps its 9 rural districts and swaps '
         'Civilian Industries for an alloy foundry. The Scholar swaps its 9 rural districts for city districts '
         f'with no zone jobs, so its {sch_civ} non-ruler, non-specialist pops are Civilians; the Industrialist has '
         f'{ind_civ} Civilians to staff new districts. Stockpiles are both empires\' starting amounts, pooled.', '',
         '| Resource | Production | Upkeep | Net per month | Pooled stockpile | Months until empty |',
         '| --- | --- | --- | --- | --- | --- |']
    for r in ('energy', 'minerals', 'food', 'consumer_goods', 'alloys'):
        net = prod[r] - upkeep[r]
        months = f'{stock[r] / -net:.0f}' if net < 0 else 'never'
        L.append(f'| {r} | {prod[r]:g} | {upkeep[r]:g} | {net:+g} | {stock[r]:g} | {months} |')
    L += ['', 'Reading: on these figures the pair starts short of consumer goods (about 10 months of pooled stock), '
          'food (about 2 years) and energy (about 2.5 years, less once fleet and starbase upkeep are added). '
          'Calibration warning: the same model applied to one vanilla homeworld gives consumer goods -4 a month, '
          'which suggests it overstates consumer goods upkeep by a few units; the probe will settle it. Each rural district '
          f'costs {v("rural_district_cost_minerals")} minerals and adds {v("rural_district_jobs")} jobs; two farming '
          'districts close the food gap, and the Scholar needs about four more artisan jobs to close the '
          'consumer goods gap, which in turn costs the Industrialist about 24 more minerals a month. The gap is '
          'real but small against the stockpiles, and the Industrialist has idle Civilians to staff districts. '
          'This comes back to the user with the options (DESIGN.md: "A survivable day 1").', '',
          '## 2. Break-even ratio', '',
          'Industrialist pops needed per Scholar pop to feed both empires\' basic upkeep and the Scholar\'s '
          'consumer goods, before alloys and fleet upkeep. Rows: basic output multiplier. Columns: Scholar '
          'energy upkeep per pop (ASSUMED range).', '',
          '| Basic output | 0.25 energy/pop | 0.5 energy/pop | 1.0 energy/pop |', '| --- | --- | --- | --- |']
    for k in (1.0, 1.25, 1.5, 2.0):
        L.append(f'| +{(k - 1) * 100:.0f}% | ' + ' | '.join(f'{break_even(k, e):.2f}' for e in (0.25, 0.5, 1.0)) + ' |')
    L += ['', 'Reading: about 0.9 Industrialist pops per Scholar pop at base output, falling to about 0.4 at '
          '+100%. DESIGN.md estimated "about 2 or more" early from pre-4.0 job values; 4.6 worker jobs make 4 to 6 '
          'units against 1 food and 0.25 consumer goods of pop upkeep, so the early ratio is closer to 1. The '
          'direction (the Industrialist carries the floors) holds; the size of the early squeeze is smaller than '
          'the spec says. Alloys for fleets come on top: each foundry job turns 6 minerals into 3 alloys, so 10 '
          'alloys a month costs about 3.3 foundry jobs plus 5 miners.', '',
          '## 3. Megastructures in worker jobs', '',
          '| Megastructure | Stage | Output per month | Equivalent Industrialist jobs | Source |',
          '| --- | --- | --- | --- | --- |']
    per = {'energy': v('technician_energy'), 'minerals': v('miner_minerals')}
    for name, st, amt, res, src in MEGA:
        L.append(f'| {name} | {st} | {amt} {res} | {amt / per[res]:.0f} | `{src}` |')
    L += ['| Arc Furnace | 1-4 | uncovers a minerals deposit on every planet, moon and asteroid in its system '
          '(1, then 2 minerals each; at stage 3-4 a chosen smelting mode: 4-6 minerals, or 2 minerals + 1-2 alloys, '
          'or 2-3 alloys per deposit), worked by stations, plus +25% to +100% station output | about 1 job per body '
          'at stage 2 | `common/megastructures/17_orbital_arc_furnace.txt`; `common/deposits/13_machine_age_deposits.txt:565-700` |',
          '| Dyson Swarm | 1-3 | +500% / +1500% / +3000% to station gatherers and researchers in its system | '
          'depends on the star deposit | `18_dyson_swarm.txt`; `static_modifiers/22_static_modifiers_machine_age.txt:1314-1329` |',
          '', 'Costs: Arc Furnace 500/1000/1500/2000 alloys and 500/1000/2000/4000 unity per stage, energy upkeep '
          '20/40/80/100, one per system with a molten planet. Dyson Swarm 500/1000/1500 alloys and 1000/2500/5000 '
          'unity, alloy upkeep 5/10/20. Dyson Sphere frame 5000 alloys, each later stage 10000 alloys and 5000 unity. '
          'Matter Decompressor frame 5000 alloys, each stage 12500 alloys and 5000 unity, energy upkeep 25-100. '
          'A Dyson Sphere at stage 5 equals about 670 technician jobs; a full Matter Decompressor about 500 miners. '
          'These lift the Industrialist out of the bottleneck late, as the spec says.', '',
          '## Inputs', '', '| Input | Value | Source |', '| --- | --- | --- |']
    for k, (val, src) in INPUTS.items():
        L.append(f'| `{k}` | {val:g} | {src} |')
    with open(os.path.join(out, 'balance_sheet.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    print('\n'.join(L[10:22]))
    print([f'{break_even(k, 0.5):.2f}' for k in (1.0, 1.25, 1.5, 2.0)])


if __name__ == '__main__':
    main()
