"""check.py for the Ostrava page (its cards come from an adapter, which check.py skips):  python3 -I kraj/ostrava_koleje_check.py
- every schedule row (entry, every, offset, also at) and every vehicle of the 22 source cards is on the page, on its card or on the circuit
  card that replaced it; a card that keeps its source's register place carries the source card's hash and the source card's text is
  unchanged in the working folder (so a built card stays built);
- every card lists its stops; the vehicles shown as used equal the count in the header; ids are unique and every #link lands;
- the baked register snapshot holds both source sheets."""
import json, re, sys
import build as b
page = open(b.os.path.join(b.ROOT, 'Ostrava trams and trolleybuses.html'), encoding='utf-8').read()
C = {re.search(r'\bid="([^"]+)"', m.group(0)).group(1): b.element(page, m.start(), 'article') for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page)}
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
MERGED = {'l103': 'l103-105', 'l105': 'l103-105', 'l108': 'l108-109', 'l109': 'l108-109'}
def rows(h):
    out = []
    for t in re.findall(r'<table class="st2">[\s\S]*?</table>', h):
        for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]:
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            if len(c) >= 4: out.append(tuple(b.text_of(x) for x in c[:4]))
    return out
n = v = 0
for slug in ('ostrava-tram-vypravenost', 'ostrava-trolleybus-vypravenost'):
    s = b.src(slug)
    for cid, info in s.lines.items():
        old = s.article(cid); new = C.get(MERGED.get(cid, cid))
        if new is None: fail(slug, cid, 'no card'); continue
        if b.thash(old) != info['hash']: fail(slug, cid, 'source card text differs from the index')
        if cid not in MERGED and f'data-src="{slug}#{cid}" data-hash="{info["hash"]}"' not in new: fail(slug, cid, 'not in its register place')
        if cid in ('l103', 'l108') and (f'data-src="{slug}#{cid}"' not in new or f'data-hash="{info["hash"]}"' in new or 'class="chgbox"' not in new):
            fail(slug, cid, 'circuit card does not take the built place with a change box')
        o = rows(old); g = rows(new)
        miss = [r for r in o if r not in g]
        if miss: fail(slug, cid, 'rows lost', miss)
        n += len(o)
        ov = set(re.findall(r'data-v="([^"]+)"', old)); nv = set(re.findall(r'data-v="([^"]+)"', new))
        if ov - nv: fail(slug, cid, 'vehicles lost', ov - nv)
        v += len(ov)
for cid, h in C.items():
    if '<div class="stops">' not in h: fail(cid, 'no stop list')
    # a vehicle twice: among the counted ones on every card; anywhere on a circuit card (the source tram cards list a spare of the
    # 16:00 chaining again in their history spares: that is in the built cards and stays)
    li = [b.element(h, m.start(), 'li') for m in re.finditer(r'<li class="v[^"]*">', h)]
    dv = [re.search(r'data-v="([^"]+)"', x).group(1) for x in li if '-' in cid or 'class="v spare"' not in x]
    dd = {x for x in dv if dv.count(x) > 1}
    if dd: fail(cid, 'vehicle listed twice', sorted(dd))
    need = b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', h).group(1))
    # Ostrava cards: counted vehicles are the <li> outside the "Not needed" lists
    cnt = 0
    for ul in re.finditer(r'(<p class="brsub">([\s\S]*?)</p>)?<ul class="vs">', h):
        hd = b.text_of(ul.group(2) or '')
        if hd.startswith('Not needed'): continue
        lst = b.element(h, ul.start() + (len(ul.group(1)) if ul.group(1) else 0), 'ul')
        cnt += len(re.findall(r'<li class="v(?: seen| added)?">', lst))
    if str(cnt) != need: fail(cid, f'{cnt} vehicles shown, {need} needed')
ids = re.findall(r'\sid="([^"]+)"', page); dup = {x for x in ids if ids.count(x) > 1}
links = set(re.findall(r'href="#([^"]+)"', re.sub(r'<script[\s\S]*?</script>', '', page))) - set(ids)
if dup: fail('double ids', sorted(dup)[:8])
if links: fail('links to nothing', sorted(links)[:8])
reg = json.loads(re.search(r'<script type="application/json" id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<'))
for slug in ('ostrava-tram-vypravenost', 'ostrava-trolleybus-vypravenost'):
    if slug not in reg: fail('register snapshot lacks', slug)
print(len(C), 'cards;', n, 'source rows checked;', v, 'source vehicles checked')
print('FAILED' if bad else 'all good', bad)
