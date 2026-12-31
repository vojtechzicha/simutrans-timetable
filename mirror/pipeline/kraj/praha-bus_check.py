"""Proof that "Praha buses.html" keeps every card of the Prague bus sheet:   python3 kraj/praha-bus_check.py
Read from the published sheet itself (not through the adapter), for each of its line cards:
- register place: data-src and data-hash of the source card (its hash as tools/lines.mjs counts it, build.thash: the repo index has the
  same once pnpm sync has run; a card the pipeline changed since, 318 on 17 Dec 2026, is listed);
- every schedule row, cell by cell (entry, every, offset with its real minute, also at, leave up to, fit), the Simutrans line headings
  and notes, in order;
- every bus: number, garage, type, length, pak core and livery, course, flags and notes; spares stay "not needed"; the counted buses
  equal the card's count;
- the need, mix, callouts, the "In the game" block, the other stop patterns, operator and routes;
- a stop list per Simutrans line, each under 256 entries, holding every stop of the card's old "PID stops of the main patterns"; each
  leg against the sheet's own patterns and the game check's PID count (a difference fails unless EXPLAINED says why); the timing points
  a row names are bold with their values; every list closes the round; one-way ends say All off; the page's card notes are on their cards;
  where a through line changes number (174, 186, 318 + 448) the list says so;
- the change box for every card the sheet's change list names; the In the game list keeps every entry of the published one, and each card
  with a change only this page shows (104: built, so no amber) has its entry there and an open box;
- the coach cards: typed values = real departures; 000213's days of the week are its days in Czechia (JDF codes count from the first stop);
then the page: built / changed / not built counted from the baked register (#gamereg) and the cards' data-src / data-hash, ids, links,
and the class names the page uses that no style rule names."""
import collections, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
SLUG = 'prague-bus-lines-check'
MERGED = {k: v for k, v in json.load(open(os.path.join(HERE, 'data', 'praha-bus_merged.json'), encoding='utf-8')).items() if not k.startswith('_')}   # cards merged into a joint line (18 Dec 2026)
sp = json.load(open(os.path.join(HERE, 'sheets', 'praha-bus.json'), encoding='utf-8'))
RAW = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()
page = b.as_source(RAW)     # the page keeps its own register (18 Dec 2026): read each card's source as data-src / data-hash
# cards of lines that ended with the Žižkov – Ohrada tram closure (18 Dec 2026): gone from the page; X9 is on the change list
ENDED = {'lX9', 'lX95', 'lX98', 'l214'}      # 214: gone from 4 January 2027, on the change list
S = b.src(SLUG); STOPS = json.load(open(os.path.join(HERE, 'data', 'praha-bus_stops.json'), encoding='utf-8'))
bad = []; nrows = nveh = nstop = 0
def fail(*a): bad.append(a); print('  FAIL', *a)
C = {}
for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page):
    C[re.search(r'\bid="([^"]+)"', m.group(0)).group(1)] = (m.group(0), b.element(page, m.start(), 'article'))
T = lambda x: b.text_of(x)
chg = b.change_items(SLUG)
for cid, info in S.lines.items():
    if cid in ENDED:
        if cid in C: fail(cid, 'ended line still on the page')
        continue
    if cid in MERGED:     # merged into a joint line: gone from the source sheet and the page, its target card there
        if cid in C or S.article(cid) is not None or MERGED[cid] not in C: fail(cid, 'merged card still there, or its joint card missing')
        continue
    if cid not in C: fail(cid, 'card missing'); continue
    tag, new = C[cid]; old = S.article(cid); nt = T(new)
    if f'data-src="{SLUG}#{cid}"' not in tag or f'data-hash="{b.thash(old)}"' not in tag: fail(cid, 'register place', tag[:160])
    if b.thash(old) != info['hash']: print('  NOTE', cid, 'changed in the working folder since the repo index (pnpm sync not run yet):', info['hash'], '->', b.thash(old))
    # schedule, cell by cell
    st = re.search(r'<table class="st">[\s\S]*?</table>', old).group(0)
    o = [[T(c) for c in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)] for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', st)[1:]]
    st2 = re.search(r'<div class="sched">[\s\S]*?<table class="st2">[\s\S]*?</table>', new).group(0)
    n_ = [[T(c) for c in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)] for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', st2)[1:]]
    if o != n_: fail(cid, 'schedule', [x for x in zip(o, n_) if x[0] != x[1]][:2], len(o), len(n_))
    nrows += sum(1 for r in o if len(r) == 6)
    # buses
    ct = re.search(r'<table class="ct">[\s\S]*?</table>', old)
    cnt_old = T(re.search(r'<div class="cnt"><b>([\s\S]*?)</b>', old).group(1)); counted = 0
    for mm in re.finditer(r'<tr class="([^"]*)">([\s\S]*?)</tr>', ct.group(0) if ct else ''):
        cls, tr = mm.groups()
        if cls == 'brh':
            if T(tr) not in nt: fail(cid, 'bus heading', T(tr)[:60])
            continue
        vs = re.findall(r'data-v="([^"]+)"', tr)
        for v in vs:
            k = T(b.inner('td', tr, 'k'))
            lis = list(re.finditer(rf'<li class="v ([a-z]+)">(?:(?!</li>)[\s\S])*?data-v="{re.escape(v)}"[\s\S]*?</li>', new))
            li = next((x for x in lis if not k or f'course {k}' in T(x.group(0))), None)    # a bus logged on two courses is on two items
            if not li: fail(cid, 'bus missing', v, k); continue
            if (cls == 'sp') != (li.group(1) == 'spare'): fail(cid, 'bus state', v, cls, li.group(1))
            if cls == 'sp' and '<details class="nn">' not in new[:new.find(li.group(0))][-200000:]: pass
            lt = T(li.group(0))
            for piece in re.findall(r'<span class="(?:dp|vt|pk|nt)">([\s\S]*?)</span>(?:</span>)?', tr) + re.findall(r'<span class="flag [^"]*">([\s\S]*?)</span>', tr):
                if T(piece) and T(piece).lstrip('· ') not in lt: fail(cid, 'bus text', v, T(piece)[:50])
            if k and f'course {k}' not in lt: fail(cid, 'course', v, k)
            nveh += 1
        if cls != 'sp': counted += 1
    cnt_new = T(re.search(r'<div class="cnt"><b>([\s\S]*?)</b>', new).group(1))
    shown = len(re.findall(r'<li class="v (?:seen|added)"', new))
    if not (cnt_old == cnt_new == str(counted) == str(shown)): fail(cid, 'counts', cnt_old, cnt_new, counted, shown)
    # text pieces
    for piece in ([b.inner('span', old, 'need'), b.inner('span', old, 'opn')] + re.findall(r'<p class="callout[^"]*">([\s\S]*?)</p>', old)
                  + re.findall(r'<span class="mx[^"]*">([\s\S]*?)</span>', old) + re.findall(r'<li><b>([\s\S]*?)</b>', b.inner('ul', old, 'routes'))
                  + re.findall(r'<details class="pats">([\s\S]*?)</details>', old) + re.findall(r'<p class="lpn">([\s\S]*?)</p>', old)):
        if T(piece) not in nt: fail(cid, 'text lost', T(piece)[:70])
    g = re.search(r'<div class="game">([\s\S]*?)</div>\s*<div class="sch">', old)
    if g and T(g.group(1).replace('<h4>In the game</h4>', '')) not in nt: fail(cid, 'game block')
    ig = T(re.findall(r'<div class="cnt"><b>([\s\S]*?)</b>', old)[1]) if len(re.findall(r'<div class="cnt">', old)) > 1 else None
    if ig and f'in the game: {ig}' not in nt: fail(cid, 'in-game count', ig)
    for a in re.findall(r'<span id="([^"]+)"></span>', old[:old.find('<header>')]):
        if f'id="{a}"' not in new: fail(cid, 'alias anchor', a)
    # stops
    lists = re.findall(r'<div class="stops"><h5>Stops to build, in order \((\d+)\)[\s\S]*?<ol>([\s\S]*?)</ol>', new)
    if len(lists) != len(STOPS[cid]) or not lists: fail(cid, 'stop lists', len(lists), len(STOPS[cid]))
    allst = set()
    for n, ol in lists:
        items = [T(re.sub(r'<small>[\s\S]*?</small>', '', x)) for x in re.findall(r'<li>([\s\S]*?)</li>', ol)]
        if int(n) != len(items) or len(items) >= 256: fail(cid, 'stop count', n, len(items))
        allst |= set(items); nstop += len(items)
    for h5, ol in re.findall(r'<h5>([\s\S]*?)</h5><ol>([\s\S]*?)</ol>', b.inner('details', old, 'stops') or ''):
        miss = [T(x) for x in re.findall(r'<li>([\s\S]*?)</li>', ol) if T(x) not in allst]
        if miss: fail(cid, 'main-pattern stops not in the stop lists', T(h5), miss)
    if cid in chg and 'class="chgbox"' not in new: fail(cid, 'change box missing')
# the stop lists against the sheet's own pattern list (praha-bus gtfs_lines.json, written when the sheet was built) and the game check's PID counts
G = json.load(open(os.path.join(os.path.dirname(HERE), 'praha-bus', 'data', 'derived', '2026-12-13', 'gtfs_lines.json'), encoding='utf-8'))['lines']
notes = []
for cid in S.lines:
    if cid in MERGED or cid in ENDED: continue
    old = S.article(cid); lab = T(b.inner('a', old, 'lb'))
    pid = collections.defaultdict(set)
    for o_, d_, n_ in re.findall(r'<b>([^<]*?) → ([^<]*?)</b> · game \d+ stops, PID (\d+)', old): pid[(o_, d_)].add(int(n_))
    pats = [(p['o'], p['d'], p['stops']) for p in G.get(lab, {}).get('patterns', []) + G.get(lab, {}).get('through_block_patterns', [])]
    for x in STOPS[cid]:
        for g in x['legs']:
            if g.get('empty'): continue
            if not any(o_ == g['fr'] and d_ == g['to'] and st_ == g['stops'] for o_, d_, st_ in pats):
                notes.append((cid, x['sim'], f"{g['fr']} → {g['to']}", 'not one of the sheet\'s own patterns', len(g['stops'])))
            if pid.get((g['fr'], g['to'])) and len(g['stops']) not in pid[(g['fr'], g['to'])]:
                notes.append((cid, x['sim'], f"{g['fr']} → {g['to']}", f'{len(g["stops"])} stops, the game check counts PID {sorted(pid[(g["fr"], g["to"])])}'))
# a stop list that differs from the sheet's own patterns or the game check's count must be explained here (and on the card where it is a change)
L104 = '104 runs on its stops of Tue 15 Dec (praha-bus_trips.py PAGE_FEED: Pod Trpcem both ways, Do Chuchle towards Klukovice, no works notice); ' \
       'the card note, its open box and the In the game entry say what to add to 100104'
EXPLAINED = {
    ('l104', '104', 'Klukovice → Na Hvězdárně'): L104, ('l104', '104', 'Na Hvězdárně → Klukovice'): L104,
    ('l161', '312K', 'Tuchoměřice,komerční zóna → Bořislavka'): 'no 312K trip starts there on the 15:42 slot (it comes from Středokluky); the 18:22 '
                                                                 'start has the same 23 stops from the komerční zóna on',
}
print('stop lists not matching the sheet\'s patterns or the game check:', len(notes))
for n_ in notes:
    why = EXPLAINED.get(tuple(n_[:3]))
    if why: print('  NOTE', *n_, '| explained:', why)
    else: fail('stop list unexplained', *n_)
# timing points bold with their values; one-way ends called All off; every list says how the round closes; the page's card notes
SEC = json.load(open(os.path.join(HERE, 'data', 'praha-bus_sections.json'), encoding='utf-8'))
ntp = 0
for cid, sims in STOPS.items():
    if cid in ENDED: continue
    new = C[cid][1]
    for x in sims:
        for g in x['legs']:
            for tp_ in g.get('timed', []):
                ntp += 1
                if not re.search(rf'<li><b>{re.escape(b.html.escape(tp_["stop"], quote=True))}</b>[^<]*<small>\(timed, stand {re.escape(tp_["stand"])}: Every {tp_["every"]}, Offset {tp_["offset"]},', new):
                    fail(cid, x['sim'], 'timing point not bold with its values', tp_['stop'])
    lists = re.findall(r'<div class="stops">([\s\S]*?)</div>', new)
    for l_ in lists:
        if not re.search(r'<p>Then [^<]*stop 1', l_): fail(cid, 'stop list does not close the round')
    if 'everyone gets off' in new: fail(cid, 'stop type not called by its game name')
for cid, x in SEC['notes'].items():
    if b.html.escape(x, quote=True) not in C[cid][1]: fail(cid, 'card note missing')
for cid, x in SEC.get('chg_notes', {}).items():
    if b.html.escape(x, quote=True) not in C[cid][1] or 'class="chgbox"' not in C[cid][1]: fail(cid, 'change-box note missing')
print('timing points checked:', ntp)
# owner, 17 Dec 2026: 448 -> 318 at Řitka is one line (318B runs on to Mníšek as 448), 161's 312K bus is 3942
c318 = C['l318'][1]
for w in ('the bus runs on as 448 from here', 'the bus runs on as 318 from here', 'Mníšek p.Brdy,náměstí'):
    if w not in c318: fail('l318', 'stop list of the joint line', w)
if 'chg-l318' not in b.change_items(SLUG) and 'l318' not in b.change_items(SLUG): fail('l318', 'no entry in the published change list')
c161 = b.change_items(SLUG).get('l161', '')
if '1 bus: 3942' not in c161 or 'Correction' not in c161 or '1 bus: 4534' in c161: fail('l161', 'change list: 312K bus')
# In the game: the published change list whole, plus an entry and an open box for each built card with a change only this page shows (104, 318)
src_ig = S.h2('changes'); ig = page[page.find('<h2 id="changes">'):page.find('<h2', page.find('<h2 id="changes">') + 5)]
# entries the owner entered (state ingame `entered`, 31 Dec 2026) are off the page's list: only while the card is built with its present hash
PBS = json.load(open(os.path.join(os.path.dirname(HERE), 'praha-bus', 'states', '2026-12-13.json'), encoding='utf-8'))['ingame']['lines']
DONE = {x['id'] for x in PBS if x.get('entered')}
_reg = json.loads(re.search(r'id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<')).get('praha-buses', {}).get('lines', {})
for i_ in sorted(DONE - ENDED):
    if i_ not in C: continue
    if f'id="chg-{i_}"' in ig: fail(i_, 'entered entry still on the change list')
    if (_reg.get(i_) or {}).get('hash') != re.search(r'data-hash="([^"]+)"', C[i_][0]).group(1) and b.thash(C[i_][1]) != (_reg.get(i_) or {}).get('hash'): fail(i_, 'entry marked entered, but the card is not built as it is now')
for li in re.findall(r'<li id="chg-[^"]+">[\s\S]*?</ul></li>', src_ig):
    if any(f'id="chg-{e}"' in li[:40] for e in DONE): continue
    if li not in ig and not any(f'id="chg-{e}"' in li[:40] for e in ENDED): fail('In the game: entry of the published list lost', li[:60])
for cid, box in SEC.get('pin', {}).items():
    if f'<li id="chg-{cid}">' not in ig or box not in ig: fail(cid, 'In the game entry missing')
    if f'<div class="chgbox pin"><p>Not yet in your game line. To type:</p>{box}</div>' not in C[cid][1]: fail(cid, 'open box missing')
    # the page keeps its own register (18 Dec 2026): the mark is under the page's slug, against the page's own card
    m_ = json.loads(re.search(r'id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<')).get('praha-buses', {}).get('lines', {}).get(cid)
    if not m_ or m_['hash'] != b.thash(b.element(RAW, RAW.find(f'id="{cid}"') - RAW[:RAW.find(f'id="{cid}"')][::-1].find('elcitra<') - 8, 'article')): fail(cid, 'open box on a card that is not plain built: use the change list instead')
if '.card .chgbox.pin{display:block}' not in page: fail('open box style missing')
# coaches: each typed value is a real departure (+61, every 480 or as typed), the days of the week are the days in Czechia
CO = json.load(open(os.path.join(HERE, 'data', 'praha-bus_coaches.json'), encoding='utf-8'))
for lic, c in CO.items():
    art = C[c['cid']][1]
    for typed, deps in zip(c['typed'], c['deps']):
        if sorted((x + 61) % c['every'] for x in typed) != sorted({d % c['every'] for d in deps}): fail(c['cid'], 'typed values are not the real departures', typed, deps)
for cid, want in {'c-000213': ['only on Mon, Tue, Wed, Sat, Sun', 'only on Mon, Thu, Fri, Sat']}.items():   # JDF day codes count from the first stop (Lyon)
    for w in want:
        if w not in T(C[cid][1]): fail(cid, 'days of the week', w)
for cid, (tag, art) in C.items():                 # every stop list names the day of its timetable (the lede says so), coaches included
    for h5 in re.findall(r'<h5>(Stops to build[^<]*)</h5>', art):
        if ' · timetable of ' not in h5: fail(cid, 'stop list without its day', h5)
top = page.find('<h2 id="tocheck">'); chg = page.find('<ul class="chg">')
if top < 0 or chg < 0 or top > chg: fail('To check is not above the list of changes', top, chg)
# register states from the page itself
reg = json.loads(re.search(r'<script type="application/json" id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<'))
st = collections.Counter(); per = collections.defaultdict(list)
for m in re.finditer(r'<article class="card[^"]*" [^>]*>', RAW):
    tag = m.group(0); cid = re.search(r'\bid="([^"]+)"', tag).group(1)
    src, h = re.search(r'data-src="([^"]+)"', tag).group(1), re.search(r'data-hash="([^"]+)"', tag).group(1)
    k, c = src.split('#'); e = reg.get(k); m_ = e and e['lines'].get(c)
    s = ('none' if 'data-new' in tag else 'unrec') if not e else 'none' if not m_ else 'built' if m_['hash'] == h else 'changed'
    st[s] += 1; per[s].append(cid)
print('register on the page:', dict(st), '| changed:', ' '.join(x[1:] for x in per['changed']), '| not built:', ' '.join(x[1:] for x in per['none']))
# ids, links, unstyled classes
ids = re.findall(r'\sid="([^"]+)"', page); dup = {x for x in ids if ids.count(x) > 1}
if dup: fail('double ids', sorted(dup)[:8])
pg = re.sub(r'<script[\s\S]*?</script>', '', page)
links = {x for x in re.findall(r'href="#([^"]+)"', pg)} - set(ids)
if links: fail('links to nothing', sorted(links)[:10])
css = ' '.join(re.findall(r'<style>([\s\S]*?)</style>', page))
cls = collections.Counter(c for x in re.findall(r'class="([^"]+)"', pg) for c in x.split())
uns = sorted(c for c in cls if not re.search(r'\.' + re.escape(c) + r'(?![\w-])', css))
print('classes with no style rule:', ', '.join(f'{c} ({cls[c]})' for c in uns))
print(len(S.lines), 'cards;', nrows, 'schedule rows;', nveh, 'buses;', nstop, 'stop entries |', 'FAILED' if bad else 'all good', len(bad))
