"""JR2026 -> JR2027: what happens to the real trains each modelled line is built on (2 Dec 2026).

python pipeline/local-rail/jr_diff.py build_s9_s2 [--json out.json]

Imports the sheet's script with the JR2026 data (its own load() wrappers included), builds every line, and looks
up each leg's train in JR2027 (md-cr/data/derived/jr2027/trains.json), on all five days Mon–Fri 11–15 Jan 2027.
Per leg it prints the minute change at every station of the leg, stations added or dropped inside the leg, and,
when the number is gone or no longer runs every workday, the nearest JR2027 train over the same two stations.
"""
import datetime as dt
import importlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ['RAIL_YEAR'] = '2026'
mod = importlib.import_module(sys.argv[1])
base = sys.modules['build_012_014_235']
J27 = os.path.join(base.ROOT, 'pipeline', 'md-cr', 'data', 'derived', 'jr2027', 'trains.json')
WEEK27 = [dt.date(2027, 1, d) for d in range(11, 16)]


def load27():
    T = json.load(open(J27, encoding='utf-8'))
    by_num, wd = {}, []
    for t in T:
        stops = [l for l in t['locs'] if base.PA & set(l['act'])]
        if not stops:
            continue
        rec = {'num': stops[0]['num'], 'svc': stops[0]['svc'], 'all5': all(base.runs(t, d) for d in WEEK27),
               'raw': t['locs'], 'ru': stops[0]['ru'], 'tt': stops[0]['tt'],
               'stops': [{'name': base.full(l['name']), 'arr': l.get('arr'), 'dep': l.get('dep'), 'req': '0030' in l['act']} for l in stops]}
        rec['stops'][0]['arr'] = None
        rec['stops'][-1]['dep'] = None
        if rec['all5'] or rec['num'] not in by_num:
            by_num[rec['num']] = rec
        if rec['all5']:
            wd.append(rec)
    return by_num, wd


def tm(s):
    return s['dep'] if s['dep'] is not None else s['arr']


def compare(leg, r27):
    """minute change per station of the 2026 leg; stations of r27 inside the leg's span that the leg lacks"""
    n27 = {s['name']: s for s in r27['stops']}
    out, missing = [], []
    for s in leg['stops']:
        if s['name'] not in n27:
            missing.append(s['name'])
            continue
        a, b = s, n27[s['name']]
        da = None if a['arr'] is None or b['arr'] is None else int(b['arr']) - int(a['arr'])
        dd = None if a['dep'] is None or b['dep'] is None else int(b['dep']) - int(a['dep'])
        out.append((s['name'], da, dd))
    names = [s['name'] for s in r27['stops']]
    lnames = [s['name'] for s in leg['stops']]
    inside = [n for n in lnames if n in names]
    added = []
    if len(inside) >= 2:
        i0, i1 = names.index(inside[0]), names.index(inside[-1])
        added = [n for n in names[i0:i1 + 1] if n not in lnames]
    return out, missing, added


def nearest(leg, wd27, svc=None):
    """JR2027 workday trains over the leg's two end stations, ranked by: same CIS line number, share of the leg's
    stations served, then the minute difference at the leg's start"""
    o, d = leg['stops'][0]['name'], leg['stops'][-1]['name']
    lnames = [s['name'] for s in leg['stops']]
    t0 = tm(leg['stops'][0])
    best = []
    for r in wd27:
        nm = [s['name'] for s in r['stops']]
        if o in nm and d in nm and nm.index(o) < nm.index(d):
            t = tm(r['stops'][nm.index(o)])
            if t is None:
                continue
            delta = (int(t) - int(t0) + 720) % 1440 - 720
            span = nm[nm.index(o):nm.index(d) + 1]
            overlap = len(set(span) & set(lnames)) / len(set(span) | set(lnames))
            best.append(((r['svc'] != svc, -round(overlap, 2), abs(delta)), delta, r, overlap))
    best.sort(key=lambda x: x[0])
    return [(k, d_, r, ov) for k, d_, r, ov in best[:4]]


def suspicious(leg, r27):
    """a reused number: the JR2027 train misses an end of the leg, or moves more than 15 min there"""
    nm = {s['name']: s for s in r27['stops']}
    for s in (leg['stops'][0], leg['stops'][-1]):
        if s['name'] not in nm:
            return True
        a, b = tm(s), tm(nm[s['name']])
        if a is None or b is None or abs(int(b) - int(a)) > 15:
            return True
    return False


def main():
    by26, wd26 = base.load()
    by27, wd27 = load27()
    res = []
    for L in mod.LINES:
        try:
            x = base.build_line(L, by26, wd26)
        except Exception as ex:  # noqa: BLE001
            print(f"\n## {L['id']} {L['name']}: cannot build on JR2026: {ex!r}")
            continue
        print(f"\n## {L['id']} {L['name']} · {x['A']} – {x['B']} · every {L['every']} · {x['vehicles']} veh")
        for t in x['legs']:
            num = str(t['num']).split()[0]
            if t.get('depot') or not num[:1].isdigit():
                print(f"   leg {t['num']}: synthetic/depot, check by hand")
                res.append({'line': L['id'], 'leg': t['num'], 'status': 'synthetic'})
                continue
            r27 = by27.get(num)
            st = 'same number'
            if r27 is None or not r27['all5'] or suspicious(t, r27):
                st = 'GONE' if r27 is None else 'NOT EVERY WORKDAY' if not r27['all5'] else 'NUMBER REUSED'
                cands = nearest(t, wd27, t.get('svc'))
                cs = '; '.join(f"{c['num']} ({c['svc']}, {ov:.0%} of stations) {d:+d} min {c['stops'][0]['name']}–{c['stops'][-1]['name']}" for _, d, c, ov in cands)
                print(f"   leg {t['num']} {t['stops'][0]['name']} {base.hm(tm(t['stops'][0]))} → {t['stops'][-1]['name']}: {st}; candidates: {cs or 'none'}")
                res.append({'line': L['id'], 'leg': t['num'], 'status': st, 'nearest': [(c['num'], c['svc'], round(ov, 2), d) for _, d, c, ov in cands]})
                if not cands:
                    continue
                r27 = cands[0][2]
                st = f"→ {r27['num']}"
            diffs, missing, added = compare(t, r27)
            ch = [(n, a, d) for n, a, d in diffs if (a or 0) != 0 or (d or 0) != 0]
            flag = 'UNCHANGED' if not ch and not missing and not added else 'CHANGED'
            print(f"   leg {t['num']} ({st}, {r27['svc']}) {t['stops'][0]['name']} {base.hm(tm(t['stops'][0]))} → {t['stops'][-1]['name']}: {flag}")
            for n, a, d in ch:
                print(f"      {n}: arr {a:+d}" if a else f"      {n}:", f"dep {d:+d}" if d else '')
            if missing:
                print(f"      no longer stops at: {', '.join(missing)}")
            if added:
                print(f"      new stops: {', '.join(added)}")
            res.append({'line': L['id'], 'leg': t['num'], 'status': st, 'flag': flag, 'changes': ch, 'missing': missing, 'added': added})
    if '--json' in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
