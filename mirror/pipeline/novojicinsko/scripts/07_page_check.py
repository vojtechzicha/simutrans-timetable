"""The built page Novojičínsko.html against its data:  python3 -X utf8 novojicinsko/scripts/07_page_check.py   (from pipeline/, after kraj/build.py novojicinsko)
Buses: every Simutrans line shows exactly the buses of the newest registers/MSK/<date>/roster.json, as many as it needs, none on two lines, the operators
section has the same ones. Times: Every / Offset / Also at give the clock times of schedule.json and their labels. Stops: as many as counted, all known.
Counts per card and page, links. Ends with FAILED and exit code 1 if anything differs."""
import collections, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(ROOT, 'authoring'))
import vehicles as VE; from full_names import full
t = open(os.path.join(os.path.dirname(PIPE), 'Novojičínsko.html'), encoding='utf-8').read(); S = json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')); S.pop('_coverage')
Y = {y['name']: y for x in S.values() for y in x['sim']}; STOPS = {full(s) for y in Y.values() for g in y['legs'] for s in g['stops']}
tx = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip(); bad = rows = 0; shown = collections.Counter(); seen = set(); page = []
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
for m in re.finditer(r'<article class="card[^"]*" id="l-([^"]+)"[\s\S]*?</article>', t):
    L, a = m.group(1), m.group(0); total = 0
    for name, ev, nb, body, after in re.findall(r'<div class="sched"><h4>Simutrans line (.*?) · every (\d+) min · (\d+) bus(?:es)?</h4>([\s\S]*?)</div></div><p class="brsub">([\s\S]*?</ul>)', a):
        name = html.unescape(name); y = Y[name]; seen.add(name); total += int(nb)
        if (int(ev), int(nb)) != (y['every'], y['need']): fail(name, 'every / buses', ev, nb)
        got = [html.unescape(x) for x in re.findall(r'data-v="([^"]*)"', after)]; want = [VE.num(v) for v in VE.of(name, y['need'])]
        if got != want: fail(name, 'buses', got, want)
        shown.update(got); page += got
        R = re.findall(r'<tr><td>([\s\S]*?)</td><td class="n sv">(\d+)</td><td class="n">([\s\S]*?)</td><td>([\s\S]*?)</td>', body)
        if len(R) != len(y['legs']): fail(name, 'rows', len(R), len(y['legs']))
        for (e, Q, o, al), g in zip(R, y['legs']):
            Q = int(Q)
            if (Q == 0) != bool(g['untimed']): fail(name, g['fr'], 'timed or not')
            if Q == 0: continue
            rows += 1; v = [int(x) for x in re.findall(r'<span class="sv">(\d+)</span>', o + al)]; lab = re.findall(r'<small class="real">(.*?)</small>', o + al)
            if html.unescape(re.sub(r'<[\s\S]*', '', e)).strip() != full(g['fr']) or len(v) > 8 or any(x >= Q for x in v): fail(name, g['fr'], 'entry', v)
            if sorted((x + 61 + k * Q) % 1440 for x in v for k in range(1440 // Q)) != sorted(r + k * y['every'] for r in g['real'] for k in range(1440 // y['every'])): fail(name, g['fr'], 'times', v)
            for x, l in zip(v, lab):
                h, mi = l.split(' ')[0].split(':')
                if (int(h or 0) * 60 + int(mi) - x - 61) % (Q if h else 60): fail(name, 'label', x, l)
        li = [tx(re.sub(r'<small>[\s\S]*?</small>', '', x)) for x in re.findall(r'<li>([\s\S]*?)</li>', re.search(r'<ol>([\s\S]*?)</ol>', body).group(1))]
        if int(re.search(r'in order \((\d+)\)', body).group(1)) != len(li) or set(li) - STOPS: fail(name, 'stops', len(li), set(li) - STOPS)
    if total != int(tx(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1))): fail(L, 'buses of the card', total)
if seen != set(Y): fail('Simutrans lines not on the page', set(Y) - seen)
two = [k for k, n in shown.items() if n > 1]
if two: fail('a bus on two lines', two)
dep = re.search(r'<h2 id="depots">([\s\S]*?)<h2 id="pak">', t).group(1)
if sorted(html.unescape(x) for x in re.findall(r'data-v="([^"]*)"', dep)) != sorted(page): fail('the operators section has other buses')
if 'to come' in tx(re.sub(r'<script[\s\S]*?</script>', '', t)).replace('object to come', ''): fail('"to come" on the page')
b = re.sub(r'<script[\s\S]*?</script>', '', t); dead = set(re.findall(r'href="#([^"]+)"', b)) - set(re.findall(r'\sid="([^"]+)"', b))
if dead: fail('links to nothing', sorted(dead)[:8])
print(f'{len(seen)} Simutrans lines, {rows} timed rows, {len(page)} buses from {os.path.relpath(VE.FILE, PIPE)}', dict(collections.Counter(v['src'] for n in Y for v in VE.LINES[n])))
print('FAILED' if bad else 'all good', bad); sys.exit(bool(bad))
