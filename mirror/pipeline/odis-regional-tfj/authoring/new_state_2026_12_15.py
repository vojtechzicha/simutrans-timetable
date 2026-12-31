"""The 15 Dec 2026 state of this sheet (per-kraj pages Frýdek-Místek, Třinec, Frýdecko · Těšínsko):
python3 -I authoring/new_state_2026_12_15.py, then from ../odis-regional-hko/scripts: python3 -X utf8 run.py --base odis-regional-tfj/states/2026-12-15

Written from the 20 Oct state (config.json here, which still rebuilds the published sheet byte-identical); this script only writes
states/2026-12-15/ (config.json, data/raw, data/published). Both states write "ODIS Tesinsko Trinecko Frydecko.html": run the 20 Oct
state first if you need it, the 15 Dec state last.
- Timetable: CIS JŘ bus JDF export of 11 Dec 2026 (../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip), Tue 15 Dec 2026. Every licence of
  the sheet has a version from 13 Dec 2026 to 11 Dec 2027; the trips that run on Tuesday also run Monday to Friday (checked per trip).
- Buses: the live map of Tue 20 Oct 2026 (no newer poll). Its trips name JDF trip numbers of the old versions, so each seen trip is
  mapped to the new trip of the same licence with the same ends and the nearest departure (data/raw/2026-10-20/trips_frozen.json);
  live.dir points nowhere, so 01_live keeps that file. keep_roster = the roster of the 25 Oct rebuild (what the published sheet shows).
- Lines: config.lines of the 20 Oct state, with the lines in LINES below re-set for the new trips (each with its reason).
"""
import copy, json, os, re, shutil, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE); PIPE = os.path.dirname(BASE)
ST = os.path.join(BASE, 'states', '2026-12-15')
sys.path.insert(0, HERE)
old = json.load(open(os.path.join(BASE, 'config.json'), encoding='utf-8'))
c = copy.deepcopy(old)

def up(p):                    # a path relative to the 20 Oct base, seen from states/2026-12-15
    return p if os.path.isabs(p) else os.path.normpath(os.path.join('..', '..', p))
for k, v in c['other_sheets'].items():
    for f in ('derived', 'schedule'):
        if f in v: v[f] = up(v[f])
c['live']['fleet'] = up(c['live']['fleet'])
c['live']['dir'] = 'data/raw/2026-10-20/no-poll'          # nothing there: 01_live keeps the frozen compact file
c['live']['label'] = 'Tue 20 Oct 2026'
c['jdf']['zip'] = up('../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip')
c['jdf']['export_label'] = 'CIS JŘ bus JDF export of 11 Dec 2026'
c['vehicle_day'] = '2026-12-15'
c['vehicle_day_label_en'] = 'Tuesday 15 Dec 2026 (buses as seen on Tuesday 20 Oct 2026)'
c['network_state_label'] = '15 Dec 2026'
c['keep_roster'] = 'data/published/roster_2026-10-25.json'
c['post_roster'] = ['../../authoring/msk_buses.py']        # the buses of the kraj-wide handout, registers/MSK/<date>/roster.json
c['keep_roster_why'] = ('The sheet of 25 Oct 2026 may be in the game. A rebuild keeps each of its buses on its Simutrans line wherever the bus is '
                        'still evidence for that line (the live map of 20 Oct, its trips mapped to the 15 Dec timetable).')
c['regular_not_diversion'] = {}            # 731's Stonava diversion ended on 30 Nov

# the pages these cards go to (22 Dec 2026): 365 is on Karvinsko; 371 and 662 on Novojičínsko; 383 and 387 leave the Ostrava bus sheet for here
c['other_sheets']['ostrava']['lines'] = []
c['other_sheets']['karvinsko'] = dict(lines=['365'], label='Karvinsko · Orlovsko · Havířovsko', short='Karvinsko page', url='/sheet/karvinsko-orlovsko-havirovsko',
                                      heading='On the Karvinsko page', why='365 Havířov – Frýdek-Místek is on the page')
c['other_sheets']['novojicinsko_page'] = dict(lines=['331', '379', '621', '655', '662', '670', '690', '698'], label='Novojičínsko', short='Novojičínsko page', url='/sheet/novojicinsko',
                                      heading='On the Novojičínsko page', why='These lines are on the page')
c['other_sheets']['novojicinsko']['lines'] = []
c['jdf']['extra_lics'] = dict(old['jdf']['extra_lics'])

import lines_2026_12_22 as NL                # every line, the left-out reasons and the texts
if os.path.exists(os.path.join(ST, 'data', 'derived', 'trips.json')):
    import importlib.util
    spec = importlib.util.spec_from_file_location('jlib', os.path.join(PIPE, 'ostrava', 'scripts', 'lib.py')); J = importlib.util.module_from_spec(spec); spec.loader.exec_module(J)
    import later_725; later_725.run(J, ST)
    _n = J.make_nm(c); nm = lambda x: re.sub(r'\s+', ' ', _n(re.sub(r',\s*,', ',', x))).replace(' ,', ',').strip()
    import through_trips
    c['cross_trips'] = {k: 'data/derived/through_trips.json' for k in through_trips.run()}
    NL.init(nm, c['terminus_alias']); NL.apply(c)
else:
    c['lines'] = {}; print('no trips.json yet: run 02_timetable for the state, then this script again')

os.makedirs(os.path.join(ST, 'data', 'raw', '2026-10-20'), exist_ok=True)
os.makedirs(os.path.join(ST, 'data', 'published'), exist_ok=True)
shutil.copyfile(os.path.join(BASE, 'data', 'derived', 'roster.json'), os.path.join(ST, 'data', 'published', 'roster_2026-10-25.json'))
shutil.copyfile(os.path.join(BASE, 'data', 'raw', '2026-10-20', 'plates.json'), os.path.join(ST, 'data', 'raw', '2026-10-20', 'plates.json'))
json.dump(c, open(os.path.join(ST, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- the live map's trips, mapped to the new timetable: same licence, same first and last stop, nearest departure (within 20 min),
# identical stops and times first. Written once 02_timetable of the new state has run (it needs data/derived/trips.json).
nt = os.path.join(ST, 'data', 'derived', 'trips.json')
live = json.load(open(os.path.join(BASE, 'data', 'raw', '2026-10-20', 'live_compact.json'), encoding='utf-8'))
if os.path.exists(nt):
    O = json.load(open(os.path.join(BASE, 'data', 'derived', 'trips.json'), encoding='utf-8'))
    N = json.load(open(nt, encoding='utf-8'))
    on = {(t['lic'], t['sp']): t for tr in O.values() for t in tr}
    nn = collections.defaultdict(list)
    for tr in N.values():
        for t in tr: nn[t['lic']].append(t)
    tf = {}; miss = []
    def short(s): return s.split(',')[-1]
    for (lic, sp), t in on.items():
        cand = [u for u in nn.get(lic, []) if short(u['fr']) == short(t['fr']) and short(u['to']) == short(t['to']) and abs(u['dep'] - t['dep']) <= 20]
        if not cand: miss.append((lic, sp)); continue
        u = min(cand, key=lambda u: (u['times'] != t['times'], abs(u['dep'] - t['dep']), u['sp'] != sp))
        tf[f'{lic}/{sp}'] = u['sp']
    out = {'plates': {}}
    for k, v in live.items():
        if k != 'plates': out[k] = v
    for pl, rows in live['plates'].items():
        rr = []
        for f, l, lic, line, sp, br in rows:
            k = f'{lic}/{sp}'
            if k in tf: rr.append([f, l, lic, line, tf[k], br])
        out['plates'][pl] = rr
    json.dump(out, open(os.path.join(ST, 'data', 'raw', '2026-10-20', 'live_compact.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(dict(mapped=tf, lost=[f'{a}/{b}' for a, b in miss]), open(os.path.join(ST, 'data', 'raw', '2026-10-20', 'trips_frozen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('live trips mapped', len(tf), 'lost', len(miss))
else:
    shutil.copyfile(os.path.join(BASE, 'data', 'raw', '2026-10-20', 'live_compact.json'), os.path.join(ST, 'data', 'raw', '2026-10-20', 'live_compact.json'))
    print('no new trips.json yet: run 02_timetable for the state, then this script again')
print('wrote', ST)
