"""Through buses of the 15 Dec 2026 state: the timetable's own links "na spoj A navazuje ... spoj B ... (bez přestupu)" (JDF Navaznosti.txt)
-> states/2026-12-15/data/derived/through_trips.json: {"340+351": [joined trips]} (the trips of one bus as one trip, longest chains only),
read by 05_schedule through config.cross_trips; and through_links.json: every link of the day. Run after 02_timetable, by
new_state_2026_12_15.py.
SAME_BUS: three links the timetable does not print, each run by one bus on the live map of 20 Oct 2026: 349/8 (Konečná 14:00) -> 348/28 (Bílá 14:31),
313/6 (station 12:38) -> 313/9 (Nošovice 13:00 to Sviadnov) and 313/10 (Sviadnov 14:23) -> 313/23 (Nošovice 15:00 to the station).
A link names the next bus by trip number. Where that number no longer runs (the 13 Dec timetable renumbered 783's trips to Jablunkov, but the
links of 732 still say spoj 2-10), the trip of the same line that leaves the stop for the same end within 0-20 min is taken.
FROM_OTHER: links from licences this state does not load; the whole JDF of 11 Dec was searched on 22 Dec 2026, 651/10 is the only one in the afternoon."""
import collections, csv, io, json, os, re, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE); PIPE = os.path.dirname(BASE); ST = os.path.join(BASE, 'states', '2026-12-15')
SAME_BUS = [(('864349', 8), ('864348', 28)), (('865313', 6), ('865313', 9)), (('865313', 10), ('865313', 23))]
FROM_OTHER = [(('883651', 10), ('883985', 62), '651', 'Kunčice p.Ondřejníkem,točna', 862, 876)]
def run():
    T = json.load(open(os.path.join(ST, 'data', 'derived', 'trips.json'), encoding='utf-8'))
    V = json.load(open(os.path.join(ST, 'data', 'derived', 'versions.json'), encoding='utf-8'))['chosen']
    BY = {(t['lic'], t['sp']): (L, t) for L, tr in T.items() for t in tr}
    z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip'))
    nxt = {}; links = []
    for lic, v in V.items():
        inner = zipfile.ZipFile(io.BytesIO(z.read(v['inner'])))
        n = [x for x in inner.namelist() if x.lower().startswith('navaznosti')]
        if not n: continue
        for r in csv.reader(io.StringIO(inner.read(n[0]).decode('cp1250').replace(';\r\n', '\n').replace(';\n', '\n'))):
            if len(r) < 11 or 'bez přestupu' not in r[10] or 'navazuje' not in r[10]: continue
            for q in re.split(r'(?=spoj \d+ linky)', r[10].split('navazuje')[1]):
                m = re.match(r'spoj (\d+) linky (\d+)(.*)', q)
                if not m or 'bez přestupu' not in m.group(3): continue
                l2 = m.group(2) if len(m.group(2)) == 6 else '866' + m.group(2)      # the Třinec town licences write the short number
                a, b = (lic, int(r[2])), (l2, int(m.group(1)))
                if a in BY and b not in BY:
                    ta = BY[a][1]; end = re.sub(r'\W', '', re.sub(r'\s*\(bez.*', '', m.group(3)).split(' do ')[-1]).lower()
                    c = [(t['dep'], k) for k, (l, t) in BY.items() if k[0] == l2 and t['fr'] == ta['to'] and re.sub(r'\W', '', t['to']).lower() == end and 0 <= t['dep'] - ta['times'][-1] <= 20]
                    if c: b = min(c)[1]
                if a in BY and b in BY: nxt[a] = b; links.append((a, b, r[10]))
    for a, b in SAME_BUS:
        if a in BY and b in BY: nxt[a] = b; links.append((a, b, 'same bus, not linked in the timetable'))
    out = collections.defaultdict(list); second = set(nxt.values())
    for a in sorted(nxt):
        if a in second: continue
        ch = [a]
        while ch[-1] in nxt: ch.append(nxt[ch[-1]])
        ts = [BY[k][1] for k in ch]; st, tm = list(ts[0]['stops']), list(ts[0]['times'])
        for t in ts[1:]:                        # the shared stop once, at the time the bus leaves it
            st = st[:-1] + t['stops']; tm = tm[:-1] + t['times']
        out['+'.join(BY[k][0] for k in ch)].append(dict(ts[0], stops=st, times=tm, to=ts[-1]['to'], arr=tm[-1], parts=[list(k) for k in ch]))
    json.dump(out, open(os.path.join(ST, 'data', 'derived', 'through_trips.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump([dict(a=list(a), la=BY[a][0], b=list(b), lb=BY[b][0], stop=BY[b][1]['fr'], arr=BY[a][1]['times'][-1], dep=BY[b][1]['dep'], text=x) for a, b, x in links]
              + [dict(a=list(a), la=la, b=list(b), lb=BY[b][0], stop=BY[b][1]['fr'], arr=arr, dep=BY[b][1]['dep'], text=f'{la} from {fr}') for a, b, la, fr, _, arr in FROM_OTHER if b in BY],
              open(os.path.join(ST, 'data', 'derived', 'through_links.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return dict(out)
if __name__ == '__main__':
    for k, v in run().items(): print(k, [f"{t['dep'] // 60}:{t['dep'] % 60:02d}" for t in v])
