"""Buses that change line at a terminus (bus-sheets.md, "Through vehicles are modelled, always"), for the 15 Dec 2026 state.

    python3 -I scripts/switching_2026_12.py    -> data/derived/2026-12-15/switching.json and a table on stdout

Evidence:
1. ODIS live map of Tue 20 Oct 2026, one snapshot a minute 13:05-19:30 (../havirov-karvina-orlova/data/raw/2026-10-20/live): every DPO bus
   with its fleet number, line and JDF trip. For each bus the trips in order; a hand-over A -> B at X is A's trip ending at X followed by
   B's trip. Counted 13:00-19:00: for each line A and terminus X, how many of A's arrivals there went on as B, and by how many buses.
2. DPO live feed of Wed 30 Sep 2026 (data/raw/2026-09-30/live, 14:06-14:14, 16:01-16:15, 18:00-18:15): the same course number on two
   lines that afternoon.
3. The 15 Dec timetable (data/derived/2026-12-15/trips.json): the wait from each arrival of A at X to the next departure of B.
A pair is a regular hand-over (`rotation`) when on 20 Oct at least two of three of A's afternoon arrivals at X went on as B, by 2+
buses, and the pair shows on 30 Sep too. The 15 Dec wait (and how many of A's arrivals in its model hours meet B at about that wait) is
printed as a check. Everyone gets off at every one of these turns (the export links no two DPO trips), so they are switching joins: since
22 Dec 2026 none is one Simutrans line; the cards name the turn and the page lists the pairs (../kraj/ostrava_bus_spec.py)."""
import collections, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
LIVE20 = os.path.join(PIPE, 'havirov-karvina-orlova', 'data', 'raw', '2026-10-20', 'live')
LIVE30 = os.path.join(ROOT, 'data', 'raw', '2026-09-30', 'live')
OUT = os.path.join(ROOT, 'data', 'derived', '2026-12-15')
bus = lambda l: l.isdigit() and (20 <= int(l) <= 99 or l == '201')

seq = collections.defaultdict(list)
for f in sorted(os.listdir(LIVE20)):
    if not f.endswith('.json'): continue
    try: J = json.load(open(os.path.join(LIVE20, f), encoding='utf-8'))
    except Exception: continue
    for t in J.get('transmitters', []):
        if t.get('cr') != 'DPO' or not t.get('cn'): continue
        c = t['cn'].split('|'); m = re.search(r'(\d+)', c[11] if len(c) > 11 else '')
        if not m: continue
        k = (c[1], c[2], c[8], c[9]); tm = t['tm'][:5]; s = seq[int(m.group(1))]
        if s and s[-1][0] == k: s[-1][2] = tm
        else: s.append([k, tm, tm])
arr = collections.Counter(); nxt = collections.defaultdict(collections.Counter); who = collections.defaultdict(set); ex = collections.defaultdict(list)
for v, s in seq.items():
    s = [x for x in s if '13:00' <= x[2] <= '19:00']
    for a, c in zip(s, s[1:]):
        A, X = a[0][0], a[0][3]
        if not bus(A): continue
        arr[(A, X)] += 1; nxt[(A, X)][c[0][0]] += 1
        if c[0][0] != A: who[(A, X, c[0][0])].add(v); ex[(A, X, c[0][0])].append(f'{v} {a[2]} -> {c[1]}')
c30 = collections.defaultdict(set)
for f in sorted(os.listdir(LIVE30)):
    if not f.endswith('.json') or not ('1300' <= f[9:13] <= '1900'): continue
    for x in json.load(open(os.path.join(LIVE30, f), encoding='utf-8')):
        if x.get('r'): c30[x['s']].add(x['r'])
both30 = collections.Counter(tuple(sorted(p)) for ls in c30.values() for p in __import__('itertools').combinations(sorted(ls), 2))
TR = json.load(open(os.path.join(OUT, 'trips.json'), encoding='utf-8'))
PK = json.load(open(os.path.join(ROOT, 'data', 'derived', 'peaks.json'), encoding='utf-8'))
def waits(A, B, X):
    t0 = PK.get(A, {}).get('anchor', 960)                     # A's model hours (its anchor -60 .. +120)
    a = sorted(t['arr'] for t in TR.get(A, []) if X.split(',')[-1].lower() in t['to'].lower() and t0 - 60 <= t['arr'] < t0 + 120)
    X2 = 'Vozovna trolejbusů' if 'B.Němcové' in X else X.split(',')[-1]          # the loop: arrive at sad B. Němcové, leave from Vozovna
    d = sorted(t['dep'] for t in TR.get(B, []) if X2.lower() in t['fr'].lower() and 780 <= t['dep'] < 1160)
    return [next((y - x for y in d if y >= x + 1), None) for x in a]
rows = []
for (A, X), n in arr.items():
    for B, k in nxt[(A, X)].items():
        if B == A or k < 3 or not bus(B): continue
        w = waits(A, B, X); cw = collections.Counter(x for x in w if x is not None).most_common(1)
        const = sum(1 for x in w if x is not None and cw and abs(x - cw[0][0]) <= 2) if cw else 0
        rows.append(dict(a=A, b=B, at=X, handed=k, arrivals=n, share=round(k / n, 2), buses=len(who[(A, X, B)]), seen_30_sep=both30.get(tuple(sorted((A, B))), 0),
                         wait_15dec=cw[0][0] if cw else None, constant=f'{const} of {len(w)}', const_ok=bool(w) and const >= 2 and const >= 2 * len(w) / 3, examples=ex[(A, X, B)][:6]))
rows.sort(key=lambda r: -r['share'])
json.dump(rows, open(os.path.join(OUT, 'switching.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for r in rows:
    ok = r['share'] >= 2 / 3 - 1e-9 and r['buses'] >= 2 and r['seen_30_sep']
    r['rotation'] = bool(ok)
    print(f"{r['a']:>3} -> {r['b']:>3} at {r['at'][:24]:24} {r['handed']:2}/{r['arrivals']:2} {r['share']:.0%}  buses {r['buses']}  30 Sep {r['seen_30_sep']}  wait {r['wait_15dec']} min ({r['constant']} in the model hours)  {'ROTATION' if ok else ''}")
json.dump(rows, open(os.path.join(OUT, 'switching.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
