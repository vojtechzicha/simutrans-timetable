"""Checks the Mladá Boleslav city page against the pipeline (check.py skips adapter cards):  python3 kraj/mlada-boleslav_check.py
For every Simutrans line of pipeline/mlada-boleslav/data/derived/schedule.json: its card is on the page, its entry rows are the legs in order with the
typed Every / Offset / Also at (a row folded to a shorter interval must give the same slots), its stop list has the leg stops in order, and the buses
shown (or the placeholder count) equal its need; the card's count box is the sum. Also: no id twice, no link to nothing, every line of the scope is on a
card's name or in Left out."""
import json, os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
sys.path.insert(0, HERE)
import build as b
ld = lambda p: json.load(open(p, encoding='utf-8'))
F = os.path.join(PIPE, 'mlada-boleslav'); S = ld(os.path.join(F, 'data', 'derived', 'schedule.json')); S.pop('_coverage')
LC = ld(os.path.join(F, 'data', 'derived', 'line_class.json')); CF = ld(os.path.join(F, 'config.json')); SC = ld(os.path.join(F, 'scope.json')); sp = ld(os.path.join(HERE, 'sheets', 'mlada-boleslav.json'))
page = open(os.path.join(ROOT, sp['output']), encoding='utf-8').read()
bad = []; n_rows = n_stops = 0
def art(cid):
    m = re.search(rf'<article\b[^>]*\bid="{re.escape(cid)}"[^>]*>', page); return b.element(page, m.start(), 'article') if m else None
for c in sp['groups'][0]['cards']:
    L = c[1][2:]; a = art(c[1])
    if not a: bad.append((c[1], 'no card')); continue
    scheds = re.findall(r'<div class="sched">[\s\S]*?(?=<div class="sched">|$)', a)
    if len(scheds) != len(S[L]['sim']): bad.append((c[1], 'Simutrans lines', len(scheds), len(S[L]['sim'])))
    need = 0
    for y, h in zip(S[L]['sim'], scheds):
        if f'Simutrans line {html.escape(y["name"])} · every {y["every"]} min' not in h: bad.append((c[1], y['name'], 'heading'))
        rows = [[b.text_of(td) for td in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)] for tr in re.findall(r'<tr>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', h).group(1))]
        if len(rows) != len(y['legs']): bad.append((c[1], y['name'], 'rows', len(rows), len(y['legs'])))
        for g, r in zip(y['legs'], rows):
            n_rows += 1
            if g['untimed']:
                if r[1] != '0': bad.append((c[1], y['name'], g['fr'], 'untimed row', r[1]))
                continue
            Q = int(r[1]); off = int(r[2].split()[0]); also = [int(x.split()[0]) for x in re.findall(r'(\d+) (?=\S*:)', r[3])] if r[3] != '–' else []
            typed = {(v) % Q for v in [off] + also}; want = {v % Q for v in g['set']}
            if y['every'] % Q or typed != want or len([off] + also) > 8: bad.append((c[1], y['name'], g['fr'], 'typed', Q, sorted(typed), sorted(want)))
            # the slots over the whole interval are the same set
            if {t % y['every'] for t in range(0, y['every']) if t % Q in typed} != {v % y['every'] for v in g['set']} and Q != y['every']:
                if {s % Q for s in g['set']} != typed: bad.append((c[1], y['name'], 'fold'))
        ol = re.search(r'<ol>([\s\S]*?)</ol>', h).group(1); got = [re.sub(r'\s*\((?:numbered [^)]*|everyone gets off|All off)\)', '', b.text_of(x)).strip() for x in re.findall(r'<li>([\s\S]*?)</li>', ol)]
        want = []
        for i, g in enumerate(y['legs']):
            nx = y['legs'][(i + 1) % len(y['legs'])]; want += g['stops'][:-1] if nx['stops'][0] == g['stops'][-1] else g['stops']
        want = [re.sub(r' \d\.\d$', '', z) for z in want]; n_stops += len(got)
        if got != want: bad.append((c[1], y['name'], 'stops', len(got), len(want), next(((i, x, z) for i, (x, z) in enumerate(zip(got, want)) if x != z), None)))
        if len(got) >= 256: bad.append((c[1], y['name'], 'too many entries', len(got)))
        bus = re.search(r'<p class="brsub">Buses on [^<]*</p><ul class="vs">([\s\S]*?)</ul>', h).group(1)
        k = int(re.search(r'<span class="vt">(\d+) bus', bus).group(1)) if 'not handed out yet' in bus else bus.count('<li')
        if k != y['need']: bad.append((c[1], y['name'], 'buses', k, y['need']))
        need += y['need']
    # the header counts the trips of every line on the card (joint cards: all their lines)
    ls = sorted({L} | {q for y in S[L]['sim'] for g in y['legs'] for q in g['lines']}); tm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1])
    hd = f"licence {', '.join(sorted(k for q in ls for k in LC[q]['lics']))} · {sum(LC[q]['trips'] for q in ls)} trips on the day, " \
         f"{min((LC[q]['first'] for q in ls), key=tm)}–{max((LC[q]['last'] for q in ls), key=tm)}"
    if hd not in a: bad.append((c[1], 'header', hd))
    box = b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1))
    if box != str(need): bad.append((c[1], 'count box', box, need))
ids = re.findall(r'\sid="([^"]+)"', page); dup = {x for x in ids if ids.count(x) > 1}
if dup: bad.append(('double ids', sorted(dup)))
links = {x for x in re.findall(r'href="#([^"]+)"', re.sub(r'<script[\s\S]*?</script>', '', page))} - set(ids)
if links: bad.append(('links to nothing', sorted(links)))
# every licence: on a card's name, or Left out
names = ' + '.join(b.text_of(b.inner('a', art(c[1]), 'badge')) for c in sp['groups'][0]['cards'])
lab = CF['line_labels']; left = b.text_of(re.search(r'<h2 id="unmodelled">[\s\S]*?</ul>', page).group(0))
for x in SC['lines']:
    for l in x['lic']:
        if not re.search(rf'(^|\+ ){re.escape(lab[l])}( \+|$)', names) and f'{lab[l]}:' not in left: bad.append((l, lab[l], 'on no card and not left out'))
print(len(sp['groups'][0]['cards']), 'cards,', n_rows, 'entry rows,', n_stops, 'stops checked; badges:', names)
print('FAILED' if bad else 'all good', len(bad)); [print('  ', x) for x in bad]
