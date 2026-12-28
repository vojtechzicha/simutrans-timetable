"""Checks of the two pages (kraj/check.py skips adapter cards):
1. every line of the plan for the two pages (cr-plan structure.json, with the coordinator's changes of 22 Dec 2026) has a card or is named under Left out;
2. every card shows exactly the values of schedule.json (every, offset, also at; a real minute under each), one stop list per Simutrans line (< 256 entries,
   first and last stop as the rows run), and as many buses as needed; no every-480 line has more than 4 typed rows (6 when it changes number)
   or 8 departures a row; every interval divides 1440;
3. no bus is on two lines, all come from the kraj-wide handout (vehicles.py); the buses of the lines built in the game are the game's (save export of 22 Dec 2026);
4. In the game: only 075, 290 and 292 of the buses, each with id chg-l-..., old values as in the save, new values as on the card;
5. every line name with " + " used in a text exists; no text names 555 except the pointer; every link has its target.
Run: python3 -X utf8 authoring/check_1222.py"""
import collections, csv, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(os.path.dirname(HERE)); ROOT = os.path.dirname(PIPE)
sys.path.insert(0, os.path.join(PIPE, 'kraj')); os.chdir(os.path.join(PIPE, 'kraj'))
import build as B
from adapters import opavsko as A
import vehicles as VE
import texts_1222 as TX
bad = []
def fail(*a): bad.append(a); print('  FAIL', *a)
PG = {'opava': 'Opava.html', 'opavsko': 'Opavsko - Hlucinsko.html'}; H = {p: open(os.path.join(ROOT, f), encoding='utf-8').read() for p, f in PG.items()}
save = list(csv.DictReader(open(os.path.join(PIPE, 'local-rail/data/raw/save/2026-12-22/msk_line_entries.tsv'), encoding='utf-8'), delimiter='\t'))
def game(n): return [(int(r['every_min']), sorted([int(r['offset_min'] or 0)] + [int(x) for x in (r['also_at_min'] or '').split(',') if x])) for r in save if r['line_name'].startswith(n) and r['every_min']]
plates = collections.Counter(); cards = {}; nv = 0
for p, h in H.items():
    for m in re.finditer(r'<article class="card[^"]*" [^>]*>', h): cards[re.search(r'\bid="([^"]+)"', m.group(0)).group(1)] = (p, B.element(h, m.start(), 'article'))
names = set()
for f in ('opavsko', 'opava'):
    b = A.base('245' if f == 'opavsko' else '201')
    for L, x in b.S.items():
        if f'l-{L}' not in cards: fail('no card', L); continue
        a = cards[f'l-{L}'][1]; tabs = re.findall(r'<table class="st2"><thead><tr><th>Entry</th>[\s\S]*?</table>', a); st = re.findall(r'<div class="stops">[\s\S]*?</ol>', a)
        if len(tabs) != len(x['sim']) or len(st) != len(x['sim']): fail(L, 'tables', len(tabs), 'stop lists', len(st), 'lines', len(x['sim']))
        for y, t, s in zip(x['sim'], tabs, st):
            names.add(y['name']); want = []
            for g in y['legs']:
                if g['untimed']:
                    if not A.is_on(g): want.append((0, []))
                else: want.append(A.fold(y['every'], g['set']))
            got = []
            for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]:
                td = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr); got.append((int(B.text_of(td[1])), [int(v) for v in re.findall(r'<span class="sv">(\d+)</span>', td[2] + td[3])]))
            if got != [(q, sorted(v)) for q, v in want]: fail(y['name'], 'values', got, want)
            nv += sum(len(v) + 1 for _, v in got)
            typed = [v for q, v in got if q]; k = len({l for r in y['rows'] for l in r['lines']})
            if 1440 % y['every']: fail(y['name'], 'interval', y['every'])
            if y['every'] == 480 and (len(typed) > (6 if k > 1 else 4) or any(len(v) > 8 for v in typed)): fail(y['name'], 'too many rows or departures', len(typed))
            n = len(re.findall('<li>', s)); hd = int(re.search(r'in order \((\d+)\)', a[a.index(s):]).group(1))
            if n != hd or n >= 256: fail(y['name'], 'stop list', n, hd)
            if B.text_of(re.search(r'<li>([\s\S]*?)</li>', s).group(1)).split(' (')[0] != A.nice(y['legs'][0]['stops'][0]): fail(y['name'], 'first stop')
            if len(VE.of(b.folder, y['name'], y['need'])) != y['need'] or not y['need']: fail(y['name'], 'buses', y['need'])
        shown = re.findall(r'<li class="v (?:seen|added)"><span class="num veh" data-v="([^"]+)">[\s\S]*?</li>', a); need = int(B.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1)))
        if len(shown) != need or need != sum(y['need'] for y in x['sim']): fail(L, 'buses shown', len(shown), 'need', need)
        if 'to come' in B.text_of(a) or 'old sheet' in B.text_of(a): fail(L, 'old wording')
        for q in shown: plates[q] += 1
for q, n in plates.items():
    if n > 1 and q != '?': fail('bus on two lines', q)
# 3, 4
cv = list(csv.DictReader(open(os.path.join(PIPE, 'local-rail/data/raw/save/2026-12-22/msk_convoys.tsv'), encoding='utf-8'), delimiter='\t')); b = A.base('290')
val = lambda L, n: [A.fold(y['every'], g['set']) for y in b.S[L]['sim'] if y['name'] == n for g in y['legs'] if not g['untimed']]
for L, n, g in (('075', '075', '800075 '), ('290', '290', '800290 '), ('292', '292', '800292 '), ('292', '292 Strahovice', '800292S ')):
    num = sorted(re.search(r'(\d\d-\d+(?:/II)?)', r['convoy_name']).group(1).replace('24-004', '24-0004') for r in cv if r['line_name'].startswith(g)); mine = sorted(v['num'] for v in VE.LINES['opavsko/' + n])
    if num != mine: fail(n, 'buses in the game', num, 'on the card', mine)
    print(' ', n, 'game', game(g), 'card', [(q, sorted(v)) for q, v in val(L, n)])
    want = {'292': [(160, [69]), (160, [0])], '292 Strahovice': [(160, [9]), (160, [75])]}.get(n, game(g))      # the change list of 22 Dec
    if n in ('292', '292 Strahovice') and game(g) != [(160, [{'292': 72, '292 Strahovice': 12}[n]]), want[1]]: fail(n, 'the save is not what the change list says')
    if [(q, sorted(v)) for q, v in val(L, n)] != want and n != '290': fail(n, 'values differ from the game and are not on the change list')
if game('800290 ')[0] != (120, [23, 48, 103, 118]) or val('290', '290')[0] != (120, [23, 53, 103, 118]) or val('290', '290')[1] != game('800290 ')[1]: fail('290 change list')
gm = re.search(r'<h2 id="game">[\s\S]*?(?=<h2)', H['opavsko']).group(0)
if re.findall(r'id="chg-l-(\w+)"', gm) != ['075', '290', '292'] + list(TX.CHANGED): fail('change list ids', re.findall(r'id="chg-([\w-]+)"', gm))
if 'id="game"' in H['opava'] or sum('class="chgbox"' in c for _, c in cards.values()) != 3: fail('change boxes')
# 1
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']
for p in PG:
    left = B.text_of(re.search(r'<h2 id="unmodelled">[\s\S]*?(?=<h2|<script)', H[p]).group(0))
    for l in ST[p]['lines'] + ([dict(no=x, lic=[]) for x in ('261', '678', '920', '555')] if p == 'opavsko' else []):
        if 'l-' + l['no'] not in cards and not re.search(rf'\b{l["no"]}\b', left): fail(p, 'plan line without a card or a reason', l['no'])
    b_ = A.base('245' if p == 'opavsko' else '201')
    for k in ('882261', '884678', '854920') if p == 'opavsko' else ():
        if not any(k in c['lics'] for c in b_.C.values()): fail('licence not read', k)
    if b_.cov['uncovered']: fail(p, 'stops without a line', list(b_.cov['uncovered']))
# 5
for p, h in H.items():
    t = B.text_of(re.sub(r'<script[\s\S]*?</script>', ' ', h))
    for m in set(re.findall(r'\b\d{3}(?: \+ \d{3})+\b', t)):
        if not any(n.startswith(m) for n in names): fail(p, 'text names a line that is not there', m)
    if p == 'opavsko' and len(re.findall(r'\b555\b', t)) > 1: fail('555 named', len(re.findall(r'\b555\b', t)))
    ids = set(re.findall(r'\sid="([^"]+)"', h)); links = set(re.findall(r'href="#([^"]+)"', re.sub(r'<script[\s\S]*?</script>', '', h)))
    if links - ids: fail(p, 'links to nothing', sorted(links - ids)[:5])
print({p: sum(1 for q, _ in cards.values() if q == p) for p in PG}, 'cards;', len(names), 'bus lines;', nv, 'values;', sum(plates.values()), 'buses shown'); print('FAILED' if bad else 'all good', len(bad))
sys.exit(1 if bad else 0)
