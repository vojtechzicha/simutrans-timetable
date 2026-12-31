"""Is each card still the timetable of Tue 12 Jan 2027?   python3 -I kraj/praha-bus_feedcheck.py -> data/praha-bus_feedcheck.json
For every card whose line was read from an older export (30 Sep, 4 Nov, 15 Dec 2026, the 4 Jan drafts), each typed row is read again on the PID export of
31 Dec 2026 (Tue 12 Jan 2027): its real departures o -> d in 15:00-17:59 against its slots (the rule for a feed change: exact hits, not typed values;
kb/rules/bus-sheets.md), and the stops of the row's variant. A row whose exact real departures moved, or whose stops changed, is listed.
Nothing is changed on the page: the list is a report."""
import collections, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def load(name):
    sp = importlib.util.spec_from_file_location(name.replace('-', '_'), os.path.join(HERE, name + '.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
TR = load('praha-bus_trips'); STP = load('praha-bus_stops')
OLD = {L for L, (raw, sd) in TR.FEED.items() if sd != '20270112' and L not in TR.S.get('jdf_lines', {})}
NEW = TR.feed_trips(os.path.join(TR.RAW, 'gtfs', '2026-12-31', 'gtfs.zip'), '20270112', OLD)
# a line the page itself reads on 15 Dec (TR.PAGE_FEED: 104) is compared from the state's own feed, as the card was made
OLDT = {}
for L in set(TR.PAGE_FEED) & OLD:
    raw, sd = TR.FEED[L]; OLDT[L] = TR.feed_trips(os.path.join(TR.RAW, 'gtfs', raw, 'gtfs.zip'), sd, {L}).get(L, [])
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def hits(ts, r):
    E = r['every']; sl = {(x + 60 + (1 if r['loop'] else 0)) % E for x in r['typed']}
    od = [t for t in ts if t['o'] == r['o'] and t['d'] == r['d'] and 900 <= t['dep'] < 1080]
    return sorted(t['dep'] for t in od if t['dep'] % E in sl), sorted(t['dep'] for t in od), collections.Counter(tuple(t['seq']) for t in od if t['dep'] % E in sl)
out = []
for cid in STP.b.src(STP.SLUG).lines:
    if cid in STP.MERGED or STP.b.src(STP.SLUG).article(cid) is None: continue
    lab, groups, main = STP.parse(cid)
    if lab not in OLD: continue
    saveT = STP.T
    if lab in OLDT: STP.T = dict(STP.T); STP.T[lab] = dict(trips=OLDT[lab])
    old = STP.with_companions(lab); STP.T = saveT
    STP.T = dict(STP.T); STP.T[lab] = dict(trips=NEW.get(lab, []))
    for how, R in STP.COMP[lab]:
        if R in NEW: STP.T[R] = dict(trips=NEW[R])
    new = STP.with_companions(lab); STP.T = saveT
    if not NEW.get(lab): out.append(dict(card=cid, line=lab, what='no trips on Tue 12 Jan 2027 in the export of 31 Dec')); continue
    for gr in groups:
        for r in gr['rows']:
            if 'empty' in r['fit'] and 'Back to' in r['fit']: continue
            h0, a0, s0 = hits(old, r); h1, a1, s1 = hits(new, r)
            d = {}
            if h0 != h1 or len(a0) != len(a1): d.update(old_on_slot=[hm(x) for x in h0], new_on_slot=[hm(x) for x in h1], old_all=[hm(x) for x in a0], new_all=[hm(x) for x in a1])
            v0 = s0.most_common(1)[0][0] if s0 else None; v1 = s1.most_common(1)[0][0] if s1 else None
            if v0 and v1 and v0 != v1: d.update(stops_gone=[x for x in v0 if x not in v1], stops_new=[x for x in v1 if x not in v0])
            if d: out.append(dict(card=cid, line=lab, sim=gr['sim'], row=f"{r['o']} -> {r['d']}", every=r['every'], **d))
json.dump(out, open(os.path.join(HERE, 'data', 'praha-bus_feedcheck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cards = sorted({x['card'] for x in out}, key=lambda c: STP.b.src(STP.SLUG).lines and list(STP.b.src(STP.SLUG).lines).index(c))
print(len(OLD), 'lines on an older export;', len(cards), 'cards with a row that moved by 12 Jan:', ' '.join(c[1:] for c in cards))
for x in out: print({k: v for k, v in x.items() if k not in ('old_all', 'new_all')})
