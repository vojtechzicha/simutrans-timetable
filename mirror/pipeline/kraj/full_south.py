"""R17 and Ex7 as the full real lines (Praha - České Budějovice), next to the built part on jr27_ld_south (Praha - Veselí).
python3 full_south.py  ->  data/full_south.json  (RAIL_YEAR 2027, the shared rail builder unchanged)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(os.path.dirname(HERE), 'local-rail')
os.environ['RAIL_YEAR'] = '2027'; os.makedirs(os.path.join(HERE, 'data'), exist_ok=True)
os.environ['RAIL_PART'] = os.path.join(HERE, 'data', 'full_south.json')
sys.path.insert(0, L); os.chdir(L)
import jr27_ld_south as m
IMP = 'important station'; CB = 'České Budějovice'; VE = 'Veselí nad Lužnicí'
F = []
for x in m.LINES:
    y = dict(x); y.pop('cut_at', None); y['area'] = 'Praha – České Budějovice'
    wp = {}
    for d in ('out', 'in'):
        for st in (('Benešov u Prahy', 'Tábor', VE) if x['id'] == 'r17' else ('Tábor',)): wp[(d, st)] = IMP
    y['wait_points'] = wp
    if x['id'] == 'r17':
        y['legs'] = ['721', '712']
        y['notes'] = ['The real R17: every hour from Praha hl. n. at :45 and from České Budějovice at :10. A few afternoon trains run to České Velenice or Gmünd instead; they are left out here.',
                      'Vehicles: a 193 Vectron (RAILL) with six or seven coaches.']
    else:
        y['legs'] = ['537', '530']
        y['notes'] = ['The real Ex7: every hour from Praha hl. n. at :20 and from České Budějovice at :58. Every few hours a train goes on to Linz or Český Krumlov; left out here.',
                      'Vehicles: a 193 Vectron (RAILL) with seven or eight coaches; the Linz trains a ČD 380.']
    F.append(y)
m.base.inventory = lambda *a, **k: []      # the inventory belongs to jr27_ld_south; this is a second view of the same trains
m.base.run(F, None, set(), along=True, inv_svcs={'7', '17'}, shared={'Praha – České Budějovice': []}, not_modelled=[])
