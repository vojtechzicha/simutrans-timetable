"""The stops of every Simutrans line of the Ostrava bus page, in building order (the order the stop entries are typed), both ways
-> data/ostrava-bus_stops.json {card id: [{sim, legs: [{line, fr, to, stops, times, other, untimed, note}]}]}.

Sources: the 15 Dec 2026 trips (pipeline/ostrava-bus/data/derived/2026-12-15/trips.json, written by new_state_2026_12_15.py), the rows of
the published cards (Ostrava Bus Vypravenost.html) and the rows the 15 Dec state changes (states/2026-12-15.json).
As pardubice_stops.py: the route variant of a row is the one its own typed minutes belong to. The trips of the row's line that run from
the row's stop to its end (alias pairs of the pipeline count as one end: sad Boženy Němcové / Vozovna trolejbusů, Nová huť garáže / jižní
brána), on the row's path (its "via" / "not via" label), and leave at the row's real minutes (+-1) within 2 h of the line's model hour
vote; the trip nearest the model hour breaks a tie. Every other variant of the row in 12:00-20:00 is kept in `other` with its times.
Both stops of an alias pair stay in the list (a bus arrives at one and leaves from the other).
Fixes of the export: Svinov, PZ Dubí is named "Vítkovice, PZ Rudná" on 44 and 79 in the 11 Dec export (DPO's own timetable has PZ Dubí);
a stop the export repeats on consecutive calls is one stop.
Checks printed: each leg runs from its row's stop to its end; fewer than 256 entries a Simutrans line.   python3 -I kraj/ostrava_stops.py"""
import collections, html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
OB = os.path.join(PIPE, 'ostrava-bus'); D = '2026-12-15'
C = json.load(open(os.path.join(OB, 'config.json'), encoding='utf-8'))
TR = json.load(open(os.path.join(OB, 'data', 'derived', D, 'trips.json'), encoding='utf-8'))
ST = json.load(open(os.path.join(OB, 'states', D + '.json'), encoding='utf-8'))['cards']
PK = json.load(open(os.path.join(OB, 'data', 'derived', 'peaks.json'), encoding='utf-8'))
SRC = open(os.path.join(ROOT, C['output_html']), encoding='utf-8').read()
AL = C['terminus_alias']; al = lambda x: AL.get(x, x)
def nm(s):
    if s.startswith(C['stop_name_strip_prefix']): s = s[len(C['stop_name_strip_prefix']):]
    s = C['stop_name_fixed'].get(s, s)
    if ',' in s and ', ' not in s: s = s.replace(',', ', ')
    for a, b in C['stop_name_expansions']: s = s.replace(a, b)
    return re.sub(r',\s*$', '', s.replace('  ', ' ')).strip()
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
P = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def text(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

def seq(L, t):
    out = []
    for x in t['stops']:
        n = nm(x)
        if L in ('44', '79') and n == 'Vítkovice, průmyslová zóna Rudná': n = 'Svinov, průmyslová zóna Dubí'
        if not out or out[-1] != n: out.append(n)
    return out

def leg(L, fr, to, every, real, t0, via=None, notvia=None):
    """the stops of one row: (stops, times of this variant, other variants)"""
    P_ = []
    for t in TR[L]:
        ns = seq(L, t)
        if via and not any(via in x for x in ns): continue
        if notvia and any(notvia in x for x in ns): continue
        if al(ns[0]) == al(fr) and al(ns[-1]) == al(to): P_.append((tuple(ns), t['dep']))
        elif fr in ns and to in ns[ns.index(fr) + 1:]:                       # a trip that passes both: its time at the row's stop
            i = ns.index(fr); j = ns.index(to, i + 1)
            k = next(k for k, x in enumerate(t['stops']) if nm(x) == fr); P_.append((tuple(ns[i:j + 1]), t['times'][k]))
    own = [(s, m) for s, m in P_ if al(s[0]) == al(fr) and al(s[-1]) == al(to)]
    P_ = own or P_                            # trips that start and end there first; passing trips only where none do
    if not P_: return None
    W0 = [(s, m) for s, m in P_ if -120 <= m - t0 < 120]
    near = lambda m, r: min((m - r) % every, (r - m) % every)
    hit = []
    for w, tol in ((120, 1), (120, 3), (240, 1), (240, 3), (1440, 1)):          # the typed minutes, near the model hours first
        hit = [(s, m) for s, m in P_ if -w <= m - t0 < w and any(near(m, r) <= tol for r in real)] if real else [(s, m) for s, m in P_ if -w <= m - t0 < w]
        if hit: break
    hit = hit or W0 or P_                     # an approximate row: the trips of its model hours
    c = collections.Counter(s for s, _ in hit); top = max(c.values())
    best = min((x for x in hit if c[x[0]] == top), key=lambda x: abs(x[1] - t0))[0]
    other = collections.defaultdict(list)
    for s, m in P_:
        if s != best and 720 <= m < 1200: other[s].append(m)
    mine = sorted(m for s, m in P_ if s == best and 720 <= m < 1200)
    return dict(line=L, fr=fr, to=to, stops=list(best), times=[hm(m) for m in mine],
                other=[dict(times=[hm(m) for m in sorted(v)], without=[x for x in best if x not in s], also=[x for x in s if x not in best])
                       for s, v in sorted(other.items(), key=lambda kv: min(kv[1]))])

def card_rows(cid):
    """the published card's rows: [(sim heading, fr, to, via, notvia, every, real minutes)]"""
    m = re.search(rf'<article class="card" id="{cid}">', SRC); a = SRC[m.start():SRC.find('</article>', m.start())]
    st = re.search(r'<table class="st2">(.*?)</table>', a, re.S); out = []; cur = '-'
    for tr in re.findall(r'<tr([^>]*)>(.*?)</tr>', st.group(1), re.S):
        cells = re.findall(r'<t[dh]([^>]*)>(.*?)</t[dh]>', tr[1], re.S)
        if 'brh' in tr[0]: cur = text(cells[0][1]); continue
        if len(cells) < 5 or '<th' in tr[1][:5]: continue
        ent = cells[0][1]; lps = [text(x) for x in re.findall(r"<span class=.lp[^']*'>(.*?)</span>", ent)] + [text(x) for x in re.findall(r'<span class="lp[^"]*">(.*?)</span>', ent)]
        fr, _, to = text(re.sub(r"<span class=['\"]lp.*?</span>", '', ent)).partition('→')
        fr, to = re.sub(r',\s*$', '', fr.strip()), re.sub(r',\s*$', '', to.strip())
        via = next((x[4:].split(' (')[0] for x in lps if x.startswith('via ')), None)
        notvia = next((x[8:] for x in lps if x.startswith('not via ')), None)
        e = int(text(cells[1][1]) or 0); rv = []
        for x in re.findall(r"<small class='real'>(.*?)</small>", cells[2][1] + cells[3][1]):
            for mm in re.finditer(r'(\d+):(\d+)|(?:real |, )(\d+)\b', x):
                rv.append(int(mm.group(1)) * 60 + int(mm.group(2)) if mm.group(1) else int(mm.group(3)))
        out.append((cur, fr.strip(), to.strip(), via and via.split(',')[-1].strip(), notvia and notvia.split(',')[-1].strip(), e, [x % e for x in rv] if e else []))
    return out

OUT = {}; bad = []
ids = re.findall(r'<article class="card" id="(l\d+)">', SRC)
for cid in ids + ['l273']:
    L = cid[1:]
    if L not in TR and cid != 'l273': continue                                    # the Hranečník ODIS cards stay on their own sheets
    s = ST.get(cid, {}); t0 = PK.get(L, {}).get('anchor', 960)
    if s.get('kind') == 'stub': continue
    sims = collections.OrderedDict()
    if s.get('sims'):                                                             # rows set by the 15 Dec state
        for x in s['sims']:
            sims[x['label']] = [(g['line'], g['fr'], g['to'], g['via'], g['notvia'], g['every'], g['real'], x['t0'], g['untimed']) for g in x['rows']]
    elif cid == 'l273':
        for r in s['rows']:
            sims.setdefault('000273', []).append(dict(coach=r))
    else:
        for (h, fr, to, via, notvia, e, rv) in card_rows(cid):
            if cid == 'l49' and h.startswith('Simutrans line 49A'): continue      # 49A runs with 54 (card 54)
            if s.get('rename'): fr, to = s['rename'].get(fr, fr), s['rename'].get(to, to)
            if s.get('row') and (fr, to) == tuple(s['row']): rv = [P(s['real']) % s['every']]
            if s.get('kind') == 'every':
                r_ = next(x for x in s['rows_new'] if (x['fr'], x['to']) == (fr, to)); e = r_['every']; rv = [P(r_['real']) % e]
            sims.setdefault(h, []).append((L, fr, to, via, notvia, e, rv, t0, e == 0))
    res = []
    for h, rows in sims.items():
        legs = []
        for r in rows:
            if isinstance(r, dict):                                               # the coach: its Czech calls
                c = r['coach']; legs.append(dict(line='000273', fr=c['fr'], to=c['to'], stops=[x['stop'] for x in c['calls']], times=[c['real']], other=[])); continue
            L_, fr, to, via, notvia, e, rv, t_, untimed = r
            if untimed:                                                           # no afternoon trip runs this way: the stops of the trips at other times
                u = leg(L_, fr, to, 60, [], t_)
                if u: u.update(untimed=True, times=[], other=[], note='no timetable: no trip runs this way in the afternoon'); legs.append(u)
                else: legs.append(dict(line=L_, fr=fr, to=to, stops=[], times=[], other=[], untimed=True, empty=True))
                continue
            g = leg(L_, fr, to, e, rv, t_, via, notvia)
            if not g: bad.append((cid, h, fr, to)); continue
            g['untimed'] = False; legs.append(g)
            if L_ == '41' and to == 'Výškovice, Klášterského':                    # the 41 circuit runs on to Poliklinika on 27's road (untimed)
                u = leg('27', 'Výškovice, Klášterského', 'Hrabůvka, Poliklinika', 30, [], t_)
                u.update(untimed=True, note='no timetable here: in reality the bus runs this stretch as line 27'); legs.append(u)
        res.append(dict(sim=h, legs=legs))
    OUT[cid] = res

for cid, v in OUT.items():
    for x in v:
        n = 0
        for g in x['legs']:
            if g['stops'] and (g['stops'][0] != g['fr'] or g['stops'][-1] != g['to']) and al(g['stops'][0]) != al(g['fr']): print('ENDS', cid, g['fr'], g['to'], g['stops'][:1], g['stops'][-1:])
            n += len(g['stops'])
        if n >= 256: print('256 OR MORE ENTRIES', cid, x['sim'], n)
        print(cid, x['sim'][:40], n, 'entries;', [(g['line'], len(g['stops']), g['times'][:3], len(g['other'])) for g in x['legs']])
print('NOT FOUND', bad)
json.dump(OUT, open(os.path.join(HERE, 'data', 'ostrava-bus_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False)
