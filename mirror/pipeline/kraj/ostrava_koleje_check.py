"""check.py for the Ostrava page (its cards come from an adapter, which check.py skips):  python3 kraj/ostrava_koleje_check.py
- the 22 source cards are all here, each under its own id, in its own register place; what the page adds to the 15 Dec state's card is only its stop
  list, its notes, the paint of an object and its change box; the rest is that card in plain words (ostrava_koleje_words.py: every rule finds its
  text, nothing of the working language is left);
- a card with nothing to type is word for word the published card, and its hash is the one the owner ticked;
- a card shows changed (its own hash) exactly when the game differs from it: change box, entry chg-<card> and data/ostrava_koleje_game.json agree,
  and the numbered stops of the entries are the ones in the card's list;
- every typed value is (real - 61) mod the interval, (real - 60) at a T stop or an Only load entry; the stops of the list are the ones of ostrava_koleje.py, both ways, fewer than 256 entries;
- the vehicles shown as used equal the count on the card and in the header; no counted vehicle is on two cards (7A's copies of 7B's four numbers, as in
  the game, apart); ids are unique, every #link lands;
- the baked register snapshot holds the marks."""
import importlib, json, re, sys
import build as b
SLUGS = ('ostrava-tram-vypravenost', 'ostrava-trolleybus-vypravenost')
raw = open(b.os.path.join(b.ROOT, 'Ostrava trams and trolleybuses.html'), encoding='utf-8').read(); page = b.as_source(raw)
C = {re.search(r'\bid="([^"]+)"', m.group(0)).group(1): b.element(page, m.start(), 'article') for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page)}
D = lambda f: json.load(open(b.os.path.join(b.HERE, 'data', f), encoding='utf-8'))
STOPS, GAME = D('ostrava_koleje_stops.json'), D('ostrava_koleje_game.json')
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
def drop(h, start, tag):
    while (m := re.search(start, h)): h = h[:m.start()] + h[m.start() + len(b.element(h, m.start(), tag)):]
    return h
A = importlib.import_module('adapters.ostrava-koleje'); COPIES = {'1758', '1771', '1722', '1256'}
MARK = {**b.REG[SLUGS[0]]['lines'], **b.REG[SLUGS[1]]['lines']} if all(s in b.REG for s in SLUGS) else None
SRC = SLUGS; want = {}; tot = {}; seen = {}; built = 0
for slug in SRC:
    s = b.src(slug); tot[slug] = 0
    for cid, info in s.lines.items():
        want[cid] = slug; new = C.get(cid); old = s.article(cid)
        if new is None: fail(slug, cid, 'no card'); continue
        if b.thash(old) != info['hash']: fail(slug, cid, 'source card text differs from the index')
        # the card without what the page adds = the source card without its Stops box
        n = re.sub(r'<!--chg-->[\s\S]*?<!--/chg-->', '', new); n = drop(n, r'<div class="stops">', 'div')
        added = re.findall(r'<p class="lnote">[\s\S]*?</p>', n); keep = re.findall(r'<p class="lnote">[\s\S]*?</p>', A.W.plain(A.state_article(slug, cid)))
        for x in added:
            if x not in keep: n = n.replace(x, '', 1)
        n = re.sub(r'<p class="need"><b>Simutrans line \d+[AB]</b></p>', '', n)
        st = A.state_article(slug, cid); o = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', A.W.plain(A.paints(st)))
        if b.text_of(n) != b.text_of(o): fail(cid, 'text differs from the card of the 15 Dec state')
        tag = re.match(r'<article\b[^>]*>', new).group(0)
        if f'data-src="{slug}#{cid}"' not in tag: fail(cid, 'not in its register place')
        same = b.text_of(st) == b.text_of(old)
        amber = f'data-hash="{info["hash"]}"' not in tag
        if amber != ('class="chgbox"' in new) or amber != (f'id="chg-{cid}"' in page): fail(cid, 'changed', amber, 'but change box / entry', 'class="chgbox"' in new, f'id="chg-{cid}"' in page)
        if not amber and not same: fail(cid, 'differs from the published card but shows as built')
        if MARK and not amber and MARK[cid]['hash'] != info['hash']: fail(cid, 'not the hash the owner ticked')
        built += not amber
        # vehicles: counted ones outside the "Not needed" lists
        cnt = 0; off = False
        for x in re.finditer(r'<p class="brsub">([\s\S]*?)</p>|<li class="v([^"]*)">([\s\S]*?)</li>', new):
            if x.group(1) is not None: off = b.text_of(x.group(1)).startswith('Not needed'); continue
            if off or 'spare' in x.group(2): continue
            cnt += 1
            for v in re.findall(r'data-v="([^"]+)"', x.group(3)):
                for u in v.split('+'):
                    if u.strip() in seen and not (cid == 'l7' and u.strip() in COPIES): fail('vehicle counted twice', u, cid, seen[u.strip()])
                    seen[u.strip()] = cid
        need = int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', new).group(1))); tot[slug] += need
        if cnt != need: fail(cid, cnt, 'vehicles shown,', need, 'needed')
if set(C) != set(want): fail('cards', set(C) ^ set(want))
stats = [int(x) for x in re.findall(r'<div class="stat"><b>(\d+)</b>', page)][:2]
if stats != list(tot.values()): fail('header totals', stats, tot)
# typed values
nv = 0
for p in ('ostrava', 'ostrava-trolleybus'):
    for L, rows in json.load(open(b.os.path.join(b.PIPE, p, 'data', 'derived', '2026-12-15', 'schedule.json'), encoding='utf-8')).items():
        for r in rows:
            if not r.get('every'): continue
            nv += 1
            if sorted((x - (60 if r.get('kind') else 61)) % r['every'] for x in r['real']) != sorted(r['set']): fail('typed value', L, r['fr'], r['set'], r['real'])
# stop lists on the page against the data, and the 256 limit
listed = 0
for cid, legs in STOPS.items():
    by = {}
    for g in legs: by.setdefault(g['sim'], []).append(g)
    html_ = [re.findall(r'<li>([\s\S]*?)</li>', b.element(C[cid], m.start(), 'div')) for m in re.finditer(r'<div class="stops">', C[cid])]
    if len(html_) != len(by): fail(cid, 'stop lists', len(html_), 'Simutrans lines', len(by)); continue
    for (sim, gs), li in zip(by.items(), html_):
        ch = b.chain(gs); seq = [z for g in ch for z in g['stops'][:-1]]; listed += len(seq)
        if [b.text_of(x) for x in li] != seq: fail(cid, sim, 'stop list differs from the data')
        if ch[-1]['to'] != ch[0]['fr'] or any(a['to'] != z['fr'] for a, z in zip(ch, ch[1:])): fail(cid, sim, 'the round does not close')
        if len(seq) >= 256: fail(cid, sim, len(seq), 'entries')
        # the stop numbers named in the change entries
        ent = re.search(rf'<li id="chg-{cid}">', page)
        if ent:
            for t in re.findall(r'<li>(Game line[\s\S]*?)</li>', b.element(page, ent.start(), 'li')):
                if f'({sim})' in t or len(by) == 1:
                    for z, k in re.findall(r'([^ ]+) \(stop (\d+) of the card', t):
                        if seq[int(k) - 1].split(', ')[-1] != z: fail(cid, sim, 'stop', k, 'is', seq[int(k) - 1], 'not', z)
for s, d in GAME.items():
    if (d['stops'] or d['vehicles']['missing'] or d['vehicles']['extra']) and f'id="chg-{d["card"]}"' not in page: fail(s, 'game differs, no entry')
for h_ in (A.state_html(s) for s in SLUGS): A.W.plain(h_)
for cid in STOPS: A.W.plain(A.card_stops(cid))
if idle := [r[0] for r in A.W.RULES if not A.W.FIRED[r[0]]]: fail('wording rules that find nothing', idle)
if left := sorted({m.group(0) for m in A.W.LEFTOVER.finditer(b.text_of(re.sub(r'<script[\s\S]*?</script>', '', page)))}): fail('working language left', left)
ids = re.findall(r'\sid="([^"]+)"', page); dup = {x for x in ids if ids.count(x) > 1}
links = set(re.findall(r'href="#([^"]+)"', re.sub(r'<script[\s\S]*?</script>', '', page))) - set(ids)
if dup: fail('double ids', sorted(dup)[:8])
if links: fail('links to nothing', sorted(links)[:8])
reg = json.loads(re.search(r'<script type="application/json" id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<'))
if 'ostrava-koleje' not in b.OWN_REGISTER and any(s not in reg for s in SRC): fail('register snapshot lacks a source sheet')
print(len(C), 'cards;', built, 'as ticked;', nv, 'typed rows;', listed, 'stops listed;', ', '.join(f'{v} {k.split("-")[1]}' for k, v in tot.items()), '; changed:', ' '.join(c for c in C if f'id="chg-{c}"' in page))
print('FAILED' if bad else 'all good', bad)
sys.exit(1 if bad else 0)
