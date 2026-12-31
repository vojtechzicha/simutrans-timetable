"""Every value typed into the game must survive the move to the new card: python3 check.py <spec>..."""
import json, re, sys
import build as b
def nums(h): return [b.text_of(x) for x in h]
def cards(page):
    out = {}
    for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page):
        a = b.element(page, m.start(), 'article')
        cid = re.search(r'\bid="([^"]+)"', m.group(0)).group(1); out[cid] = a
    return out
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
for name in sys.argv[1:]:
    sp = json.load(open(f'sheets/{name}.json', encoding='utf-8')); page = open(b.os.path.join(b.ROOT, sp['output']), encoding='utf-8').read(); C = cards(page); n = v = 0
    for g in sp['groups']:
        for c in g['cards']:
            slug, cid = c[:2]
            if slug.startswith('@') or slug not in b.IDX: continue
            s = b.src(slug)
            if len(c) > 2 and c[2].get('page_card'):      # a train card of another per-kraj page: word for word that card
                n += 1
                if b.text_of(C['t-' + cid]) != b.text_of(s.article('t-' + cid)): fail(name, cid, 'differs from the card on', slug)
                continue
            if g['mode'] == 'rail':
                new = C['t-' + cid]; p = b.rail_parts(s.section(cid)); R = b.rows_of(p['entries']); hd = [b.text_of(x) for x in R[0]]
                old = [(b.text_of(r[0]), b.text_of(r[2]), b.text_of(r[3]), b.text_of(r[4]) if 'Also at' in hd else '') for r in R[1:]]
                t = re.search(r'<table class="st2 rl">[\s\S]*?</table>', new).group(0); al = 'Also at' in t
                got = [tuple(b.text_of(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)) for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]]
                got = [(r[0], r[1], r[2], (r[3].replace('–', '') if al else '')) for r in got]
                if got != old: fail(slug, cid, 'entries', [x for x in zip(old, got) if x[0] != x[1]][:3], len(old), len(got))
                n += len(old)
                for li in p['notes']:
                    if b.text_of(li).split('Vehicles: ')[-1] not in b.text_of(new): fail(slug, cid, 'note lost', b.text_of(li)[:60])
            elif g['mode'] == 'tram' or g.get('city_bus'):
                ids_ = [cid] + [x[0] for x in (c[2].get('branches', []) if len(c) > 2 else [])]      # the line's card and the branch cards joined to it
                old = ''.join(s.article(x) for x in ids_); new = C[cid]
                ov = set(re.findall(r'data-v="([^"]+)"', old)); nv = set(re.findall(r'data-v="([^"]+)"', new))
                if ov - nv: fail(slug, cid, 'vehicles lost', ov - nv)
                v += len(nv)
                if g['mode'] == 'tram':
                    st = b.rows_of(re.search(r'<table class="st">[\s\S]*?</table>', old).group(0)); ix = {b.text_of(x): i for i, x in enumerate(st[0])}
                    o = [(b.text_of(r[ix['Departure every']]), b.text_of(r[ix['Offset']]), b.text_of(r[ix['Also at']])) for r in st[1:]]
                else:
                    o = [(b.text_of(r[1]), b.text_of(r[2]), b.text_of(r[3])) for i_ in ids_ for x in b.city_bus_schedules(s).get(i_, []) for r in x['rows']]
                    if not o: fail(slug, cid, 'no schedule found')
                got = [tuple(b.text_of(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr))[1:4] for t in re.findall(r'<table class="st2">[\s\S]*?</table>', new) for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]]
                if got != o: fail(slug, cid, 'values', o, got)
                n += len(o)
                if sp.get('stops') and new.count('<div class="stops">') < 1: fail(slug, cid, 'no stop list')
                used = len(re.findall(r'<li class="v (?:seen|added)"', new)); need = b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', new).group(1))
                if str(used) != need: fail(slug, cid, f'{used} vehicles shown, {need} needed')
            else:
                a = re.sub(r'<!--chg-->[\s\S]*?<!--/chg-->', '', C[cid])
                if b.thash(a) != s.lines[cid]['hash']: fail(slug, cid, 'bus card text differs')
    ids = re.findall(r'\sid="([^"]+)"', page); dup = {x for x in ids if ids.count(x) > 1}
    page = re.sub(r'<script[\s\S]*?</script>', '', page)
    links = {x for x in re.findall(r'href="#([^"]+)"', page)} - set(ids)
    if dup: fail('double ids', sorted(dup)[:8])
    if links: fail('links to nothing', len(links), sorted(links)[:8])
    print(name, len(C), 'cards;', n, 'entry rows checked;', v, 'city vehicles')
print('FAILED' if bad else 'all good', bad)
