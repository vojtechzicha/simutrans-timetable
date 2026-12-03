"""The stands at the transfer stops onto the sheets: data/derived/transfer_plan_2026-12-03/stands_answer.json (the village
session's rows and stands, 3 Dec 2026) -> each oblast's lines.json `stations` (Stop | Direction | Stand | Lines) and every line's
`stands` (the Stand column of its card).

The answer lists every real call 13:00-19:00 ("627 -> Slaný :10/:13/:31 (only at 13, 14 h)"); the sheets list the modelled
Simutrans lines, so a stand's lines are written from the cards: "LINE -> destination :MM" with the minute the card types at that
stop, "LINE in :MM, out :MM" for a bus that ends and starts there, "LINE sets down here, then waits in a bay". A call that
matches no card keeps the session's text. Stops already set by hand (Ostředek, Divišov, náměstí) are not in the answer.
usage: python 08_stands.py [--dry]
"""
import collections, json, os, re, sys
from common import HOME

D = os.path.join(HOME, 'data', 'derived', 'transfer_plan_2026-12-03')
A = json.load(open(os.path.join(D, next((a for a in sys.argv[1:] if a.endswith('.json')), 'stands_answer_waiting.json')), encoding='utf-8'))
DRY = '--dry' in sys.argv
OB = [o['id'] for o in json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8'))['oblasti']]
H = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'lines.json'), encoding='utf-8')) for o in OB}
S = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'schedule.json'), encoding='utf-8')) for o in OB}
C = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'line_class.json'), encoding='utf-8')) for o in OB}
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
town = lambda n: n.split(',')[0].strip()

def find_line(label, stop):
    """(oblast, key) of a PID line label as the answer writes it ("624", "X624", "MHD 1" = the town line of the stop's town)"""
    out = []
    for o in OB:
        for k, c in C[o].items():
            lab = c.get('label', k)
            if lab == label or (label.startswith('MHD ') and lab.startswith('MHD ') and lab.endswith(' ' + label[4:])
                                and lab.split(' ')[1] in stop):
                if k in H[o]['lines']: out.append((o, k))
    return out

def legs_at(o, k, stop):
    """per leg of the line: (sim, leg, kind, minutes) where the leg leaves `stop` (its terminal or a timed stop) or ends there"""
    ts = H[o]['lines'][k].get('timed_stops', [])
    for s in S[o].get(k, {}).get('sim', []):
        P = s['every']
        for g in s['legs']:
            if g['untimed']: continue
            if g['fr'] == stop: yield s, g, 'dep', sorted({r % P for r in g['real']}), P
            elif g['to'] == stop: yield s, g, 'arr', [], P
            else:
                for kk in g.get('knots', []):
                    if kk['stop'] == stop and stop in ts: yield s, g, 'dep', sorted({(r + kk['rt']) % P for r in g['real']}), P

def minutes(ms, P):
    if 60 % P == 0 or P == 60: return '/'.join(':%02d' % (m % 60) for m in sorted({m % 60 for m in ms}))
    return ', '.join(hm(t) for m in ms for t in sorted(x % 1440 for x in range(m, m + 1440, P)) if 720 <= t < 1200)

def same(a, b):
    """two stop / town names, either written with the feed's abbreviations ("Rožmitál p.Tř." = "Rožmitál pod Třemšínem")"""
    ta, tb = re.findall(r'\w+\.?', a.lower()), re.findall(r'\w+\.?', b.lower())
    if len(ta) != len(tb): return False
    return all(x == y or (x.endswith('.') and y.rstrip('.').startswith(x[:-1])) or (y.endswith('.') and x.rstrip('.').startswith(y[:-1])) for x, y in zip(ta, tb))
def town_eq(a, b): return same(town(a), town(b)) or same(a, b)
def dest_match(dest, g, stop):
    d = [x.strip() for x in re.split(r'/', dest)]
    after = g['stops'][g['stops'].index(stop) + 1:] if stop in g['stops'] else g['stops']
    return any(town_eq(x, g['to']) or any(town_eq(x, y) for y in after) for x in d)

line_re = re.compile(r'^((?:MHD )?[A-Z]*\d+[A-Z]?)(.*)$')
# owner, 3 Dec 2026: "only waiting lines need custom stand, all others can share": per direction row, a stand of its own for each
# line that waits there for its connection (arrival before departure on at least half its calls in that direction), then one
# shared stand for every line that only stops. 1 = the stand reached last: the waiting lines, which come in first and stand
# longest, get the low numbers; the shared stand is the last.
Q = json.load(open(os.path.join(D, 'stands_request.json'), encoding='utf-8'))
WS = json.load(open(os.path.join(D, 'waiting_stops.json'), encoding='utf-8'))
def tmn(s): h, m = s.split(':')[:2]; return int(h) * 60 + int(m)
stats = collections.Counter(); unmatched = []
new_st = collections.defaultdict(list); new_marks = collections.defaultdict(lambda: collections.defaultdict(dict))
def convert(raw, stop, rowname):
    """one line text of the session -> (label, text, mark or None, sheet); mark = (o, k, key, 'dep'|'arr', extra)"""
    m = line_re.match(raw)
    if not m: return None, raw, None, None
    label, rest = m.group(1), m.group(2)
    kind = 'arr' if rest.startswith(':') and 'sets down' in rest else 'turn' if rest.lstrip().startswith('in ') else 'dep'
    dest = rest.split('→', 1)[1].strip() if '→' in rest else ''
    dest = re.sub(r'\s*\(.*?\)', '', dest); dest = re.sub(r'\s*:\d.*$', '', dest).strip()
    for o, k in find_line(label, stop):
        for s, g, kd, ms, P in legs_at(o, k, stop):
            if kind == 'arr' and kd == 'arr':
                w = 'waits' in rest
                return label, (f"{label} sets down here, then waits in a waiting bay" if w else f"{label} sets down here"), (o, k, 'arrive', w), o
            if kind in ('dep', 'turn') and kd == 'dep' and dest_match(dest, g, stop):
                lab = C[o][k].get('label', k); name = s['name'] if s['name'] != lab else lab
                to = g['to'].split(', ')[0] if town(g['to']) != town(stop) else g['to']
                txt = (f"{name} ends and starts here → {to} {minutes(ms, P)}" if kind == 'turn' else f"{name} → {to} {minutes(ms, P)}").strip()
                return label, txt, (o, k, g['to'], None), o
    stats['line that only stops here: name and destination'] += 1
    if kind == 'arr': return label, f"{label} sets down here" + (", then waits in a waiting bay" if 'waits' in rest else ''), None, None
    if kind == 'turn': return label, f"{label} ends and starts here → {dest}", None, None
    return label, (f"{label} → {dest}" if dest else raw), None, None
for pid, ans in A.items():
    stop = ans['sheet_name']; sheets = set(); rows = []
    # which session row each call is in: by line and the town of its destination
    where = {}
    for row in ans['rows']:
        for st in row['stands']:
            for raw in st['lines']:
                m = line_re.match(raw)
                if m and '→' in m.group(2):
                    d = re.sub(r'\s*\(.*?\)', '', m.group(2).split('→', 1)[1]); d = re.sub(r'\s*:\d.*$', '', d).strip()
                    for x in d.split('/'): where[(m.group(1), town(x.strip()))] = row['row']
    waitrow = collections.defaultdict(lambda: [0, 0, 1440])         # (row, label) -> [waiting calls, calls, first arrival min]
    for b in Q.get(pid, {}).get('buses', []):
        if b['kind'] != 'through': continue
        r_ = next((v for (l, tw), v in where.items() if l == b['line'] and same(tw, town(b['headsign']))), None)
        if r_ is None: continue
        x = waitrow[(r_, b['line'])]; x[1] += 1
        if tmn(b['dep']) > tmn(b['arr']): x[0] += 1; x[2] = min(x[2], tmn(b['arr']) % 60)
    waiting_here = set(WS.get(pid, {}))
    for row in ans['rows']:
        items = []
        for st in row['stands']:
            for raw in st['lines']:
                label, txt, mark, o = convert(raw, stop, row['row'])
                if o: sheets.add(o)
                items.append((label, txt, mark))
        wl = sorted({l for l, _, _ in items if l and l in waiting_here and waitrow[(row['row'], l)][1]
                     and waitrow[(row['row'], l)][0] * 2 >= waitrow[(row['row'], l)][1]}, key=lambda l: waitrow[(row['row'], l)][2])
        own = {l: f"{row['row']}{i + 1}" for i, l in enumerate(wl)}
        shared = f"{row['row']}{len(wl) + 1}"
        stands = [dict(stand=own[l], lines=list(dict.fromkeys(tx for la, tx, _ in items if la == l)), waiting=True) for l in wl]
        rest_ = list(dict.fromkeys(tx for la, tx, _ in items if la not in own))
        if rest_: stands.append(dict(stand=shared, lines=rest_, shared=True))
        for la, tx, mk in items:
            if not mk: continue
            o, k, key, w = mk; sd = own.get(la, shared)
            marks = new_marks[o][k].setdefault(stop, {})
            if key == 'arrive': marks['arrive'] = f"sets down at {stop} {sd}" + (", then a waiting bay" if w else '')
            elif key not in marks: marks[key] = sd
            stats['written from the card'] += 1
        stats['own stands (waiting lines)'] += len(wl); stats['shared stands'] += 1 if rest_ else 0
        rows.append(dict(direction=row['direction'], stands=stands))
    note = 'First cut: a bus station where many lines start, lay it out by platform if you prefer.' if 'first cut' in ans.get('note', '') else ''
    entry = dict(name=stop, rows=rows, waiting_bays=ans.get('waiting_bays') or 0, note=note, pid=pid)
    for o in sheets: new_st[o].append(entry)
    if not sheets: stats['stop with no card line'] += 1
print(dict(stats))
if not DRY:
    for o in OB:
        h = H[o]
        # keep the stops set by hand (Ostředek, Divišov), replace the generated ones and their stand marks
        keep = [s_ for s_ in h.get('stations', []) if not s_.get('pid')]
        gen = {e['name'] for e in new_st.get(o, [])} | {s_['name'] for s_ in h.get('stations', []) if s_.get('pid')}
        h['stations'] = keep + sorted(new_st.get(o, []), key=lambda e: e['name'])
        for k, x in h['lines'].items():
            for s_ in list(x.get('stands', {})):
                if s_ in gen: x['stands'].pop(s_)
            if 'stands' in x and not x['stands']: x.pop('stands')
        for k, mk in new_marks.get(o, {}).items():
            cur = h['lines'][k].setdefault('stands', {})
            for stop, m in mk.items(): cur[stop] = m
        json.dump(h, open(os.path.join(HOME, 'oblasti', o, 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written:', {o: len(v) for o, v in new_st.items()})
