"""The checks kraj/check.py does not do for adapter cards (it skips "%" cards):  python3 -X utf8 scripts/check_page.py   (after kraj/build.py)
1. on every bus card the buses shown are the handout's (registers/MSK/<date>/roster.json), as many as needed, per Simutrans line and per card; no bus is on two lines; each has a pak object and the installed pak has it;
2. every typed value on the page is the schedule's, in range (Offset and Also at below Departure every, at most 7 Also at), and the stop list is the rows' stops in order, under 256;
3. the simplified-card limits: every 480 two rows, four at most, 8 departures a row; longer than 2 rows or 4 a row only where LONG names it;
4. each way, typed departures 12:00-20:00 >= real runs (scripts/check_trips.py), except where THIN gives the reason; no row ends short of a real trip unless SHORT names it;
5. every minute under "Real departures, whole day" is a real departure from that very stop;
6. every stop left with less service one way (check_trips, ONE WAY) is named under To check;
7. every real trip listed under a row goes round the same way as the row;
8. the stops "with no bus between 13:00 and 19:00" have none of any licence (other_buses.json);
9. nothing left of the 12 Dec draft: no change box, no "In the game" list, no bus "to park"."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); W = os.path.dirname(os.path.dirname(ROOT))
P = open(os.path.join(W, 'Bruntálsko.html'), encoding='utf-8').read(); ld = lambda n: json.load(open(os.path.join(ROOT, 'data', 'derived', n), encoding='utf-8'))
S = ld('schedule.json'); S.pop('_coverage'); K = ld('check_trips.json'); sys.path.insert(0, HERE); import vehicles as VH; V = VH.load(S)
LONG = {'851 + 852': 'four rows, the two town lines one bus works', '865 + 866 Dětřichovice': 'four rows, a switching pair', '865 + 866': 'three rows, the through run and its way back', '817': 'three rounds of one bus',
        '833 + 902': 'three rows, one bus there and back', '874': 'three rows, one bus', '874 Životice': 'three rows, one bus'}
THIN = {'817': 'the 16:30 round goes the other way: 5 real, 5 typed in all', '851': 'rounds: 6 real, 6 typed with 852', '885': 'the 12:30 Ovčárna – Hvězda: 891 leaves at the same minute',
        '901': 'the 12:17 from Holčovice is the slot that leaves Zlaté Hory at 11:44', '833': 'the 12:04 Hlinka – Slezské Pavlovice is on the 11:56 slot'}
SHORT = {}
ROUND = {('851 + 852', 21): 'the 20:00 of 852 goes the other way round, as the card says'}
txt = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip(); bad = 0
def fail(*a):
    global bad; bad += 1; print('FAIL', *a)
A = {re.search(r'\bid="([^"]+)"', m.group(0)).group(1): m.group(0) for m in re.finditer(r'<article\b[\s\S]*?</article>', P)}
seen = {}; nv = 0
for L, x in S.items():
    if not x['sim']:
        if f'l-{L}' in A: fail(L, 'has a card but no line')
        continue
    a = A.get(f'l-{L}')
    if not a: fail(L, 'no card'); continue
    need = int(re.search(r'<div class="cnt"><b>(\d+)</b>', a).group(1)); tot = sum(y['need'] for y in x['sim'])
    if need != tot: fail(L, need, 'on the card,', tot, 'needed')
    blocks = re.findall(r'<div class="sched"><h4>Simutrans line ([\s\S]*?) · every (\d+) min · (\d+) bus[\s\S]*?<table class="st2">([\s\S]*?)</table>([\s\S]*?)<p class="brsub">Buses on [^<]*</p><ul class="vs">([\s\S]*?)</ul>', a)
    if [html.unescape(b[0]) for b in blocks] != [y['name'] for y in x['sim']]: fail(L, 'Simutrans lines on the card', [b[0] for b in blocks]); continue
    for y, (nm, ev, nb, tab, mid, vs) in zip(x['sim'], blocks):
        if int(ev) != y['every'] or int(nb) != y['need']: fail(nm, ev, nb)
        shown = re.findall(r'<li class="v (?:seen|added)"><span class="num veh" data-v="([^"]*)"', vs)
        if [html.unescape(v) for v in shown] != [b['num'] for b in V[y['name']]] or len(shown) != y['need']: fail(nm, shown, 'shown,', y['need'], 'needed, the handout has', [b['num'] for b in V[y['name']]])
        for v in filter(None, shown):
            if v in seen: fail('bus', v, 'on', seen[v], 'and', nm)
            seen[v] = nm
        trs = re.findall(r'<tr>([\s\S]*?)</tr>', tab)[1:]
        if len(trs) != len(y['legs']): fail(nm, 'rows'); continue
        for tr, g in zip(trs, y['legs']):
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr); Q = int(txt(c[1])); vals = [int(v) for v in re.findall(r'<span class="sv">(\d+)</span>', c[2] + c[3])]; nv += len(vals)
            if g['untimed']:
                if Q or vals: fail(nm, 'an empty run has a timetable')
                continue
            if len(vals) > 8 or any(v >= Q for v in vals): fail(nm, 'values', Q, vals)
            if sorted((v + 61) % y['every'] for k in range(y['every'] // Q) for v in [w + k * Q for w in vals]) != sorted(g['real']): fail(nm, g['fr'], 'typed', Q, vals, 'schedule', g['real'])
        st = [re.sub(r' \(.*$', '', txt(z)) for z in re.findall(r'<li>([\s\S]*?)</li>', re.search(r'<ol>([\s\S]*?)</ol>', mid).group(1))]
        want = []
        for i, g in enumerate(y['legs']):
            if g['untimed']: continue
            nx = y['legs'][(i + 1) % len(y['legs'])]; want += g['stops'][:-1] if nx['stops'][0] == g['stops'][-1] and not nx['untimed'] else g['stops']
        if st != want: fail(nm, 'stop list')
        if len(st) > 255: fail(nm, len(st), 'stops')
        tl = [g for g in y['legs'] if not g['untimed']]
        if y['every'] == 480 and (len(tl) > 4 or max(len(g['real']) for g in tl) > 8 or ((len(tl) > 2 or max(len(g['real']) for g in tl) > 4) and nm not in LONG)): fail(nm, 'over the limit', len(tl), 'rows')
T = ld('trips.json'); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
from lib import nm as NM, AL
DEP = {}
for L, tr in T.items():
    for t in tr:
        for z, m in list(zip(t['stops'], t['times']))[:-1]: DEP.setdefault((L, AL(NM(z))), set()).add('%d:%02d' % (m // 60 % 24, m % 60))
CFG = ld('../../config.json'); named = {(x['line'], z) for x in CFG['thin_stops'] for z in x['stops']}      # every stop the ONE WAY list of check_trips finds is on the page, and none of the texts is stale
for z in K['oneway']:
    if (z['L'], z['stop'].lstrip('~')) not in named: fail(z['L'], z['stop'], 'has less service that way and is not named under To check')
for x in CFG['thin_stops']:
    if x['text'] not in txt(P): fail(x['line'], 'the thin-stop sentence is not on the page')
OB = ld('other_buses.json'); m_ = re.search(r'Stops with no bus between 13:00 and 19:00, so on no line: (.*?)\. Buses that run on', txt(P))
for z in [re.sub(r' \([^()]*\)$', '', q) for q in m_.group(1).split('; ')]:      # no licence of the whole country stops there then
    if OB.get(z) != {}: fail('Left out:', z, 'has a bus between 13:00 and 19:00:', OB.get(z))
nr = 0
for L, x in S.items():
    if not x['sim'] or f'l-{L}' not in A: continue
    dts = re.findall(r'<details><summary>Real departures, whole day</summary>([\s\S]*?)</details>', A[f'l-{L}'])
    for y, d in zip(x['sim'], dts):
        ps = re.findall(r'<p><b>([^<]*) →</b> ([\s\S]*?)</p>', d); tl = [g for g in y['legs'] if not g['untimed']]
        if len(ps) != len(tl): fail(y['name'], 'real departures: rows'); continue
        for (z, body), g in zip(ps, tl):
            ms = re.findall(r'\d+:\d\d', txt(body)); nr += len(ms); ok = set().union(*[DEP.get((l, html.unescape(z)), set()) for l in g['lines']])
            for m in ms:
                if m not in ok: fail(y['name'], z, m, 'is no real departure')
PAKS = os.path.expanduser('~/Library/CloudStorage/OneDrive-Personal/Games/Simutrans/pak128.cs'); have = {}
for o in sorted({b['until'] or b['obj'] for v in V.values() for b in v} - {''}):
    f = os.path.join(PAKS, '-'.join(o.split('-')[:2]) + '-bus.pak')
    if os.path.isdir(PAKS) and (not os.path.exists(f) or o.encode() + b'-' not in have.setdefault(f, open(f, 'rb').read())): fail('pak object not installed:', o)
ops = re.search(r'<h2 id="depots">[\s\S]*?(?=<h2 id="pak">|</section>)', P).group(0)
if sorted(html.unescape(v) for v in re.findall(r'data-v="([^"]*)"', ops)) != sorted(b['num'] for v in V.values() for b in v): fail('the Operators section has other buses than the cards')
if sum(int(n) for n in re.findall(r'<td class="n">(\d+)</td></tr>', P[P.index('<h2 id="pak">'):])) != sum(map(len, V.values())): fail('the pak table counts other buses')
BY = {(t['lic'], str(t['sp'])): [AL(NM(z)) for z in t['stops']] for tr in T.values() for t in tr}
def inorder(a, b):      # longest common subsequence of two stop lists
    r = [0] * (len(b) + 1)
    for x in a:
        p = 0
        for j, y in enumerate(b, 1): p, r[j] = r[j], (p + 1 if x == y else max(r[j], r[j - 1]))
    return r[-1]
for L, x in S.items():
    for y in x['sim']:
        for g in y['legs']:
            for t in ([] if g['untimed'] or g.get('joined') else g.get('trips', [])):
                st = [z for z in BY[(t['lic'], str(t['sp']))] if z in set(g['stops'])]
                if len(st) > 3 and inorder(st, g['stops']) < 0.7 * min(len(st), len(g['stops'])) and (y['name'], t['sp']) not in ROUND: fail(y['name'], g['fr'], '%d:%02d' % (t['d'] // 60 % 24, t['d'] % 60), 'runs the other way round than its row')
for L, v in K['lines'].items():
    if any(t < r for t, r in zip(v['typed'], v['real'])) and L not in THIN: fail(L, 'typed', v['typed'], 'real', v['real'])
for z in K['short']:
    if z['lines'][0] not in SHORT: fail(z['d'], 'ends short on', z['sim'])
for w in ('chg15', 'park it', 'to park', 'changes from the sheet', 'October sheet', '>to come<', 'vehicles of 20 Oct', 'owner'):
    if w in re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', '', P.split('id="g-rail"')[0]): fail('left over:', w)
if re.findall(r'id="chg-l-(\w+)"', P) != list(json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))['changed']): fail('change list ids')
print(f'{len([a for a in A if a.startswith("l-")])} bus cards, {sum(len(x["sim"]) for x in S.values())} Simutrans lines, {sum(y["need"] for x in S.values() for y in x["sim"])} buses, {nv} typed values, {nr} real departures; buses {VH.totals(V)} of {os.path.basename(os.path.dirname(VH.FILE))}; to draw: {VH.to_draw(V) or "nothing"};', 'FAILED' if bad else 'all good', bad)
sys.exit(1 if bad else 0)
