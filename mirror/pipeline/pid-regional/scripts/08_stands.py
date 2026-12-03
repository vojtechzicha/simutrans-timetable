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
A = json.load(open(os.path.join(D, 'stands_answer.json'), encoding='utf-8'))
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

def dest_match(dest, g, stop):
    d = [x.strip() for x in re.split(r'/', dest)]
    after = g['stops'][g['stops'].index(stop) + 1:] if stop in g['stops'] else g['stops']
    return any(town(x) == town(g['to']) or x == g['to'] or any(town(x) == town(y) or x == y for y in after) for x in d)

line_re = re.compile(r'^((?:MHD )?[A-Z]*\d+[A-Z]?)(.*)$')
stats = collections.Counter(); unmatched = []
new_st = collections.defaultdict(list); new_marks = collections.defaultdict(lambda: collections.defaultdict(dict))
for pid, ans in A.items():
    stop = ans['sheet_name']; sheets = set(); rows = []
    for row in ans['rows']:
        stands = []
        for st in row['stands']:
            texts = []
            for raw in st['lines']:
                m = line_re.match(raw)
                if not m: texts.append(raw); continue
                label, rest = m.group(1), m.group(2)
                found = find_line(label, stop)
                kind = 'arr' if rest.startswith(':') and 'sets down' in rest else 'turn' if rest.lstrip().startswith('in ') else 'dep'
                dest = rest.split('→', 1)[1].strip() if '→' in rest else ''
                dest = re.sub(r'\s*\(.*?\)', '', dest); dest = re.sub(r'\s*:\d.*$', '', dest).strip()
                hit = None
                for o, k in found:
                    for s, g, kd, ms, P in legs_at(o, k, stop):
                        if kind == 'arr' and kd == 'arr':
                            hit = (o, k, s, g, kd, ms, P); break
                        if kind in ('dep', 'turn') and kd == 'dep' and dest_match(dest, g, stop):
                            hit = (o, k, s, g, kd, ms, P); break
                    if hit: break
                if not hit:
                    stats['kept as the session wrote it'] += 1; unmatched.append((pid, raw)); texts.append(raw); continue
                o, k, s, g, kd, ms, P = hit; sheets.add(o); lab = C[o][k].get('label', k)
                name = s['name'] if s['name'] != lab else lab
                if kind == 'arr':
                    t = f"{name} sets down here, then waits in a waiting bay" if 'waits' in rest else f"{name} sets down here"
                    new_marks[o][k].setdefault(stop, {})['arrive'] = f"sets down at {stop} row {row['row']}, then a waiting bay" if 'waits' in rest else f"sets down at {stop} row {row['row']}"
                else:
                    t = f"{name} → {g['to'].split(', ')[0] if town(g['to']) != town(stop) else g['to']} {minutes(ms, P)}".strip()
                    if kind == 'turn': t = f"{name} ends and starts here → {g['to'].split(', ')[0]} {minutes(ms, P)}".strip()
                    marks = new_marks[o][k].setdefault(stop, {})
                    if g['to'] in marks and marks[g['to']] != st['stand']: stats['line on two stands (kept the first)'] += 1
                    else: marks[g['to']] = st['stand']
                stats['written from the card'] += 1
                if t not in texts: texts.append(t)
            stands.append(dict(stand=st['stand'], lines=texts))
        rows.append(dict(direction=row['direction'], stands=stands))
    note = 'First cut: a bus station where many lines start, lay it out by platform if you prefer.' if 'first cut' in ans.get('note', '') else ''
    entry = dict(name=stop, rows=rows, waiting_bays=ans.get('waiting_bays') or 0, note=note, pid=pid)
    for o in sheets: new_st[o].append(entry)
    if not sheets: stats['stop with no card line'] += 1
print(dict(stats))
for x in unmatched[:25]: print('  kept:', x)
if not DRY:
    for o in OB:
        h = H[o]
        # keep the stops set by hand (Ostředek, Divišov), replace the generated ones
        keep = [s_ for s_ in h.get('stations', []) if not s_.get('pid')]
        h['stations'] = keep + sorted(new_st.get(o, []), key=lambda e: e['name'])
        for k, mk in new_marks.get(o, {}).items():
            cur = h['lines'][k].setdefault('stands', {})
            for stop, m in mk.items():
                if stop not in cur: cur[stop] = m
        json.dump(h, open(os.path.join(HOME, 'oblasti', o, 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written:', {o: len(v) for o, v in new_st.items()})
