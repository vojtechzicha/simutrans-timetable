"""Cards of the ODIS Těšínsko / Třinecko / Frýdecko sheet on the per-kraj pages Frýdek-Místek, Třinec and Frýdecko · Těšínsko.

The cards are the sheet's own (word for word, its 15 Dec 2026 state: odis-regional-tfj/states/2026-12-15 writes "ODIS Tesinsko Trinecko
Frydecko.html"), with the stop list of each Simutrans line added in building order (kraj/tfj_stops.py -> data/tfj_stops.json). data-src stays
the old sheet's card (odis-tesinsko-trinecko-frydecko#l-…), so the register reads its marks. opt {"from": "ostrava-bus-vypravenost"} takes a
card of the Ostrava bus sheet (383, 387: trips unchanged on 15 Dec) with its register hash kept, since nothing to type changed."""
import json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import build as b
STOPS = json.load(open(os.path.join(HERE, 'data', 'tfj_stops.json'), encoding='utf-8'))
SLUG = 'odis-tesinsko-trinecko-frydecko'

def card(cid, opt, spec, group):
    slug = opt.get('from', SLUG)
    s = b.src(slug); h = s.article(cid)
    assert h, (slug, cid)
    key = ('o-' + cid) if slug != SLUG else cid
    stops = b.tram_stops(STOPS, key) if key in STOPS else ''
    assert stops, ('no stop list', cid)
    if '<p class="brsub">' in h: h = h.replace('<p class="brsub">', stops + '<p class="brsub">', 1)
    else: h = h[:h.rindex('</article>')] + stops + '</article>'
    # the register's hash for a card whose typed values did not change (383, 387); a changed card gets the hash of its new text
    hs = s.lines[cid]['hash'] if slug != SLUG and opt.get('keep_hash') else 'HASH'
    home = opt.get('home', slug)      # 365, 371, 662: drawn from this sheet's 15 Dec state, their marks are on their old sheets' cards
    return re.sub(r'<article class="card"', f'<article class="card{b.MODE[group["mode"]]}" data-src="{b.E(home)}#{b.E(cid)}" data-hash="{hs}"', h, count=1)
