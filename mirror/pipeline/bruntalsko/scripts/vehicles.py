"""The buses of this page, from the kraj-wide handout registers/MSK/<date>/roster.json (the newest dated folder that has one; written by registers/MSK/roster.py, never here).
load(schedule) -> {Simutrans line: [bus, ...]}, each bus with obj (the pak128 object, '' = to draw) and until (the object used while obj is still to come).
Stops with the line's name when a line is missing in the handout, has not exactly its need, or a bus is on two lines. Used by render.py, make_spec.py, check_page.py, write_method_check.py.
python3 -X utf8 scripts/vehicles.py : counts, and what is to draw."""
import collections, glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT); PAGE = 'bruntalsko'
ld = lambda p: json.load(open(p, encoding='utf-8'))
FILE = max(glob.glob(os.path.join(PIPE, 'registers', 'MSK', '20*', 'roster.json')), key=lambda p: os.path.basename(os.path.dirname(p)), default=None)
if not FILE: sys.exit('vehicles: no registers/MSK/<date>/roster.json')
RJ = ld(FILE); PAK = ld(os.path.join(PIPE, 'kraj', 'data', 'pak_MSK.json'))
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); day = lambda d: f'{int(d[8:])} {MON[int(d[5:7]) - 1]}'
DAYS = ', '.join(day(d) for d in sorted(RJ['days'], reverse=True)) + ' and 20 Oct 2026'      # the ODIS live map, 20 Oct = the old timetable
# type -> the name's core; the livery follows from the paint. A pair that is in neither is "to draw"
KRNOV = {'Iveco Streetway 12M': 'Streetway_12M', 'SOR BN 9,5': 'SOR_BN_9_5', 'SOR NS 12': 'SOR_NS_12'}
TRANSDEV = {'SOR CN 9,5': 'SOR_CN_9_5', 'SOR CN 10,5': 'SOR_CN_10_5', 'SOR CN 12': 'SOR_CN_12', 'SOR C 12': 'SOR_C_12', 'SOR CNG 10,5': 'SOR_CNG_10_5', 'SOR CNG 12': 'SOR_CNG_12', 'SOR ICNG 12': 'SOR_ICNG_12', 'Iveco Crossway LE LINE 12M': 'Crossway_LE_Line_12M'}
def pak(b):
    """(object, object until then)"""
    v = PAK.get(f"{b['type']}|{b['paint']}")
    if v: return (v, '') if isinstance(v, str) else tuple(v)
    t, p = b['type'], b['paint']
    if 'Krnov' in p and t in KRNOV: return f'VZ-MHDKrnov-{KRNOV[t]}-krnovbila', ''
    if t == 'SOR CNG 12' and p.startswith('bílá & logo dopravy'): return ('VZ-MHDBruntal-SOR_CNG_12-bruntalbila' if b['garage'] == 'Bruntál' else 'VZ-ODIS-SOR_CNG_12-bila'), ''      # 83-1052 is the Bruntál town bus
    if 'logo Transdev' in p and t in TRANSDEV: return f'VZ-ODIS-{TRANSDEV[t]}-transdev', ''
    return '', ''
def load(S):
    out = {}; seen = {}; bad = []
    for L, x in S.items():
        if L.startswith('_'): continue
        for y in x['sim']:
            bs = RJ['lines'].get(f"{PAGE}/{y['name']}")
            if bs is None: bad.append(f"{y['name']}: not in {FILE}"); continue
            if len(bs) != y['need']: bad.append(f"{y['name']}: {len(bs)} buses, {y['need']} needed")
            for b in bs:
                if b['num'] in seen: bad.append(f"{b['num']} is on {seen[b['num']]} and {y['name']}")
                seen[b['num']] = y['name']; b['obj'], b['until'] = pak(b)
            out[y['name']] = bs
    if bad: sys.exit('vehicles: ' + '; '.join(bad) + '\n(run python3 -I registers/MSK/roster.py <date> in pipeline/)')
    return out
def totals(V): c = collections.Counter(b['src'] for v in V.values() for b in v); return {k: c[k] for k in ('seen', 'designed', 'extra')}
def to_draw(V): return sorted({f"{b['type']} | {b['paint']}" for v in V.values() for b in v if not b['obj']})
if __name__ == '__main__':
    V = load(ld(os.path.join(ROOT, 'data', 'derived', 'schedule.json'))); print(FILE, '\n', sum(map(len, V.values())), 'buses', totals(V), '; seen on', DAYS)
    print('to draw:', to_draw(V) or 'nothing', '; still to come:', sorted({b['obj'] for v in V.values() for b in v if b['until']}) or 'nothing')
