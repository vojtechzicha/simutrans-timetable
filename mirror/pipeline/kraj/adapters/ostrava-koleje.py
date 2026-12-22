"""Cards of the Ostrava tram and trolleybus sheets on the per-kraj page "Ostrava: trams, trolleybuses" (sheets/ostrava-koleje.json,
spec slug "%ostrava-koleje").

The Ostrava cards are already in the card look (header with badge and count) but build.py has no reader for them: as a tram card
city_tram_card() expects the Olomouc layout, and as a bus card they would go in word for word, with no stop list.
card(cid, {"src": <sheet slug>, "notes": [...], "chg": <ul>}): the card of the pipeline's 15 Dec state (STATE, written by its run_state.py), its badge
made a link, its old "Stops" box replaced by the stops to build in order (data/ostrava_koleje_stops.json, from ../ostrava_koleje.py), the paint named
where the pak has two (paints), the text in plain words (ostrava_koleje_words.py), plus the notes. It keeps the source card's id and place in the register (data-src="<sheet>#<card>"):
- nothing to type: the state's card says exactly what the published one says; data-hash = that card's hash, so the owner's mark shows it as built;
- "chg" (the game differs from the card, data/ostrava_koleje_game.json): the change box, and data-hash = this card's own hash, so it shows
  as changed until the owner presses Entered (in-game.md: a card whose save differs is carried as changed).
build.py bakes the register snapshot (#gamereg) only for the sheets of its own cards; this module adds the source sheets' entries to the
caller's `reg` dict, so the page shows built / changed offline too (on the site /api/built repaints it anyway)."""
import html, json, os, re, sys
import build as b
import ostrava_koleje_words as W
E = lambda s: html.escape(str(s), quote=True)
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'ostrava_koleje_stops.json'), encoding='utf-8'))

def _bake(slug):
    """put the register entry of a source sheet into build()'s `reg` (the dict behind #gamereg)"""
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def card_stops(cid):
    by = {}
    for g in STOPS.get(cid, []): by.setdefault(g['sim'], []).append(g)
    return ''.join((f'<p class="need"><b>Simutrans line {E(k)}</b></p>' if len(by) > 1 else '') + b.stops_html(b.chain(v)) for k, v in by.items())

MODE = {'ostrava-tram-vypravenost': 'tram', 'ostrava-trolleybus-vypravenost': 'trolley'}
STATE = {'ostrava-tram-vypravenost': 'ostrava/data/derived/2026-12-15/Ostrava trams 15 Dec.html',
         'ostrava-trolleybus-vypravenost': 'ostrava-trolleybus/data/derived/2026-12-15/Ostrava trolleybuses 15 Dec.html'}
_H = {}
def state_html(slug):
    if slug not in _H: _H[slug] = open(os.path.join(b.PIPE, STATE[slug]), encoding='utf-8').read()
    return _H[slug]
def state_article(slug, cid):
    h = state_html(slug); return b.element(h, re.search(rf'<article class="card" id="{re.escape(cid)}">', h).start(), 'article')
def state_h2(slug, hid):
    h = state_html(slug); m = re.search(rf'<h2\b[^>]*\bid="{re.escape(hid)}"[^>]*>', h); e = re.search(r'<h2\b|<script|</main>', h[m.end():])
    return h[m.start():m.end() + e.start()]
def paints(h):
    """the paint after the pak object where the pak has two and the sheets' cards do not say which: Vario LF3 and LF3/2 (all three blue with white
    stripe) and the older 27Tr Solaris (3805-3810 blue-yellow, 3811 and 3812 blue with white stripe)"""
    tag = lambda n, o: 'blue-yellow' if o == '27TrSolaris' and int(n) <= 3810 else 'turquoise'
    return re.sub(r'(data-v="(\d+)"(?:(?!data-v=)[\s\S])*?<div class="pak(?: subst)?">)(VarioLF3_s2|VarioLF3|27TrSolaris)(</div>)',
                  lambda m: f'{m.group(1)}{m.group(3)} · {tag(m.group(2), m.group(3))}{m.group(4)}', h)

def card(cid, opt, spec, group):
    slug = opt['src']; s = b.src(slug); _bake(slug); mode = MODE[slug]
    h = state_article(slug, cid); hs = 'HASH' if opt.get('chg') else s.lines[cid]['hash']
    assert opt.get('chg') or b.text_of(h) == b.text_of(s.article(cid)), (cid, 'the 15 Dec state differs from the published card, but there is nothing to type')
    h = W.plain(paints(h))
    h = re.sub(r'<article class="card"', f'<article class="card{b.MODE[mode]}" data-src="{E(slug)}#{E(cid)}" data-hash="{E(hs)}"', h, count=1)
    h = re.sub(r'<span class="badge">([\s\S]*?)</span>', rf'<a class="badge{b.MODE[mode]}" href="#{cid}">\1</a>', h, count=1)
    h = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', h, count=1)
    m = re.search(r'<div class="sched">', h); sd = b.element(h, m.start(), 'div')
    h = h.replace(sd, sd + W.plain(card_stops(cid)), 1)
    i = h.index('<p class="brsub">')             # after the card's own notes, before its vehicles
    h = h[:i] + ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', [])) + h[i:]
    if opt.get('chg'): h = h.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{opt["chg"]}</div><!--/chg-->', 1)
    return h
