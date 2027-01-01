"""check.py for "Praha: trams, trolleybuses, metro, ferries" (its city cards come from an adapter, which check.py skips):
    cd pipeline/kraj && python3 -I -B praha_koleje_check.py
- every source card (the tram cards of the working-folder tram sheet, state 2026-12-22, but the deleted lines x30 / x37; the 5 of the
  trolleybus sheet) is on the page in its register place: data-src = <sheet>#<card>, data-hash = the working-folder card's hash; a card
  whose hash is not yet the repo index's (changed by the closure's end, or new) is a NOTE until the coordinator's pnpm sync;
- every schedule row (line, ends, Departure every, Offset with its real minute, Also at, Leave up to, Fit) and every Simutrans-line heading;
- every vehicle (fleet number, type and length, pak core, course, note), the vehicles counted equal the header count;
- the card's own words: what changed, the mix, callouts, typing notes, depot runs not modelled, battery sections;
- every card lists its stops per Simutrans line, each leg's stops in order, fewer than 256 per line;
- the carried sections (metro, ferries, pak, depots, fleet, line 42, not counted, trolleybus network) are word for word;
- the register: built / changed / not built per card (a card's mark, or its old card's: l9-10 for l9), counted; a changed card has its change box;
- In the game, trams: data/praha-koleje_game.json is the cards the owner built (each hash = its mark); every entry's old values are those
  cards', its new values the card's now, its trams in / out the difference of the counted trams, each named with where it comes from or
  goes; every card that changed has an entry, and none that did not; the moves agree with the praha state's courses (moves, withdrawals,
  trams back from the depot); deleted lines (30, 37) and X9 have an entry each;
- X25: In the game names where it is built, its buses out / in and values worked out here from the two pages; X9 is gone from the page."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as b
import tram_count as TC
sp = json.load(open(os.path.join(b.HERE, 'sheets', 'praha-koleje.json'), encoding='utf-8'))
page = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()
C = {re.search(r'\bid="([^"]+)"', m.group(0)).group(1): b.element(page, m.start(), 'article') for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page)}
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'praha-koleje_stops.json'), encoding='utf-8'))
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
T = lambda h: b.text_of(h)
def rows_old(h):
    t = re.search(r'<table class="st">([\s\S]*?)</table>', h)
    if not t: return [], []
    hd = [T(x) for x in re.findall(r'<th[^>]*>([\s\S]*?)</th>', t.group(1))]; ix = {k: i for i, k in enumerate(hd)}
    out = []; heads = []
    for a, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', t.group(1)).group(1)):
        if 'slh' in a: heads.append(T(tr)); continue
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        ent = T(re.split(r'<span class="lp', c[ix['Terminus entry']], maxsplit=1)[0])
        lps = [T(x) for x in re.findall(r'<span class="lp[^"]*">([\s\S]*?)</span>', c[ix['Terminus entry']])]
        out.append(dict(line=T(c[ix['Line']]) if 'Line' in ix else '', ent=ent, lps=lps,
                        vals=tuple(T(c[ix[k]]) for k in ('Departure every', 'Offset', 'Also at', 'Leave up to', 'Fit'))))
    return out, heads
def rows_new(h):
    out = []
    for t in re.findall(r'<table class="st2"><thead><tr><th>Entry</th>[\s\S]*?</table>', h):
        for a, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', t).group(1)):
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            if len(c) == 6: out.append(dict(ent=T(c[0]), vals=tuple(T(x) for x in c[1:])))
    return out
n_rows = n_veh = n_txt = 0; status = {}; notes = []
TCHG = json.load(open(os.path.join(b.HERE, 'data', 'praha-koleje_chg.json'), encoding='utf-8'))
PAGE = b.site_slug(sp['output']) if hasattr(b, 'site_slug') else ''
OWNREG = 'data-from="' in page
def wf_lines(slug):
    """{card id: index entry or None} of the working-folder sheet: the tram sheet's line and bus cards (not the deleted lines x…); the trolleybus index"""
    s = b.src(slug)
    if slug != 'prague-tram-peak-fleet': return {k: v for k, v in s.lines.items()}
    return {m.group(1): s.lines.get(m.group(1)) for m in re.finditer(r'<article class="lc[^"]*" id="([^"]+)"', s.html) if not m.group(1).startswith('x')}
for slug in ('prague-tram-peak-fleet', 'prague-trolleybus-peak-fleet'):
    s = b.src(slug)
    for cid, info in wf_lines(slug).items():
        if cid.startswith('nX') and not any(g['id'] == 'nad' for g in sp['groups']):
            if cid in C: fail(cid, 'on the page although NAD_ON_PAGE is off')
            continue     # NAD_ON_PAGE = False: built from Praha: buses
        old = s.article(cid); new = C.get(cid); hs = b.thash(old)
        if new is None: fail(slug, cid, 'no card'); continue
        if info is None: notes.append(f'{cid}: new card, not in the repo index until the sync')
        elif hs != info['hash']: notes.append(f'{cid}: card text differs from the repo index (changed for 19 Dec; the index has it after the sync)')
        sid = TCHG.get(cid, {}).get('pred', cid) if slug == 'prague-tram-peak-fleet' else cid      # l9 continues the game's l9-10, l10 l10-9, l16 x16
        tag = re.search(r'<article\b[^>]*>', new).group(0)
        if OWNREG:      # build.own_register: the page's own register, the card's source in data-from / data-fromhash (carry-kraj-marks.mjs)
            if f'data-src="{PAGE}#{cid}"' not in tag or f'data-from="{slug}#{sid}" data-fromhash="{hs}"' not in tag: fail(slug, cid, 'not in its register place (own register)')
        elif f'data-src="{slug}#{sid}" data-hash="{hs}"' not in tag: fail(slug, cid, 'not in its register place')
        nt = T(new)
        # schedule rows, in order
        ro, heads = rows_old(old); rn = rows_new(new)
        if len(ro) != len(rn): fail(cid, 'schedule rows', len(ro), len(rn))
        for x, y in zip(ro, rn):
            if x['vals'] != y['vals']: fail(cid, 'row values', x['vals'], y['vals'])
            if not y['ent'].startswith((x['line'] + ' ' if x['line'] else '') + x['ent']): fail(cid, 'row entry', x['ent'], y['ent'])
            for lp in x['lps']:
                sq = lambda z: re.sub(r'[\s·]+', '', z)
                if sq(lp) not in sq(y['ent']): fail(cid, 'loop / stand note', lp, y['ent'])
        for hh in heads:
            if hh not in nt: fail(cid, 'Simutrans line heading lost', hh)
        n_rows += len(ro)
        # vehicles: every unit's number, type, pak core; every row's course and note
        for tr in re.findall(r'<tr class="[^"]*"><td class="k">[\s\S]*?</tr>', old):
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            for u in re.finditer(r'<div class="unit[^"]*">', c[1]):
                uh = b.element(c[1], u.start(), 'div'); v = re.search(r'data-v="([^"]+)"', uh).group(1)
                li = next((b.element(new, m.start(), 'li') for m in re.finditer(r'<li class="v[^"]*">', new) if f'data-v="{v}"' in b.element(new, m.start(), 'li')), None)
                if not li: fail(cid, 'vehicle lost', v); continue
                for part in (T(b.inner('span', uh, 'vt')), T(re.search(r'<span class="pk">([\s\S]*)</span>', uh).group(1))):
                    if part not in T(li): fail(cid, v, 'lost', part)
                for part in [T(c[0])] + [T(x) for x in re.findall(r'<span class="(?:nt|src)">([\s\S]*?)</span>', c[2])]:
                    if part and part not in T(li): fail(cid, v, 'course or note lost', part[:60])
                n_veh += 1
        need = T(re.search(r'<div class="cnt"><b>(.*?)</b>', new).group(1))
        used = len(re.findall(r'<li class="v (?:seen|added)">', new))
        if str(used) != need: fail(cid, f'{used} vehicles counted, {need} needed')
        if cid in ('nX9', 'nX25'):     # one bus, one sheet: counted on Praha: buses only (18 Dec 2026)
            if need != '0' or 'counted on Praha: buses, not here' not in T(new): fail(cid, 'X card counts buses here', need)
        elif need != T(re.search(r'<div class="cnt"><b>(.*?)</b>', old).group(1)): fail(cid, 'count differs from the source')
        # the card's words
        frag = [T(x) for x in re.findall(r'<div class="chg[^"]*">[\s\S]*?</div>\s*(?=<|$)', old)]
        frag = []
        for rx in (r'<div class="chg[^"]*">([\s\S]*?)</div>\n', r'<p class="callout[^"]*">([\s\S]*?)</p>', r'<p class="lpn">([\s\S]*?)</p>',
                   r'<details class="nm">([\s\S]*?)</details>', r'<div class="bat">([\s\S]*?)</div>\n', r'<span class="need">([\s\S]*?)</span>',
                   r'<span class="opn">([\s\S]*?)</span>', r'<tr class="brh"><td colspan="3">([\s\S]*?)</td>', r'<ul class="muted small">([\s\S]*?)</ul>', r'<h4 class="todo">([\s\S]*?)</h4>'):
            for x in re.findall(rx, old):
                for p in re.split(r'</(?:p|li|tr|summary|span|div)>|<br>', x):
                    t = T(p)
                    if t: frag.append(t)
        for t in frag:
            if t.replace(' ', '') not in nt.replace(' ', ''): fail(cid, 'words lost', t[:80])
        n_txt += len(frag)
        # stops
        legs = STOPS.get(cid, [])
        if True:
            sims = {g['sim'] for g in legs}
            if new.count('<div class="stops">') != len(sims) or not sims: fail(cid, 'stop lists', new.count('<div class="stops">'), sims)
            for x in sims:      # a label of an entry is not a game line (23, 1 Jan 2027: 'through stop · no time')
                if 'stop' in x or 'loop' in x: fail(cid, 'a label taken for a Simutrans line', x)
            ols = [re.findall(r'<li>([\s\S]*?)</li>', o) for o in re.findall(r'<ol>([\s\S]*?)</ol>', new)]
            ols = [[T(re.sub(r'<small>[\s\S]*?</small>', '', x)) for x in o] for o in ols]
            for g in legs:
                st = g['stops']; ok = False
                for o in ols:
                    for i in range(len(o)):
                        if o[i:i + len(st) - 1] == st[:-1] or o[i:i + len(st)] == st: ok = True
                if not ok: fail(cid, 'leg not in order', g['sim'], g['fr'], g['to'])
            for o in ols:
                if len(o) >= 256: fail(cid, 'stop list too long', len(o))
        # register
        if b.REG.get(PAGE):      # marks already carried to the page: its own register, the card's own hash
            e = b.REG[PAGE]; m = e.get('lines', {}).get(cid); hh = re.search(r'data-hash="([^"]+)"', tag).group(1)
        else:                    # marks still on the old sheets (the card's own id, or the card it continues)
            e = b.REG.get(slug); m = (e or {}).get('lines', {}).get(sid); hh = hs
        status[cid] = 'not recorded' if not e else 'not built' if not m else 'built' if m['hash'] == hh else 'changed'
        if status[cid] == 'changed' and 'class="chgbox"' not in new: fail(cid, 'changed card without its change box')
        if slug == 'prague-tram-peak-fleet' and (cid in TCHG) != ('class="chgbox"' in new): fail(cid, 'change box and In the game entry disagree')
for x in sp['sections']:
    if 'pks' in x.get('html', '')[:40] or x['html'].startswith('<div class="pks">'):
        sec = x['html']; m = re.search(r'<h2 id="([^"]+)">', sec)
        if f'id="{m.group(1)}"' not in page: fail('section missing', m.group(1))
EDITS = json.load(open(os.path.join(b.HERE, 'data', 'praha-koleje_edits.json'), encoding='utf-8'))
for nm_, slug, rx in (('metro', 'prague-tram-peak-fleet', r'<h2 id="metro">'), ('ferry', 'prague-tram-peak-fleet', r'<h2 id="ferry">'),
                      ('pak-tram', 'prague-tram-peak-fleet', r'<h2 id="pak">'),
                      ('pak-trol', 'prague-trolleybus-peak-fleet', r'<h2 id="pak">'), ('dep-tram', 'prague-tram-peak-fleet', r'<h2 id="depots">'),
                      ('dep-trol', 'prague-trolleybus-peak-fleet', r'<h2 id="depots">'), ('notcounted', 'prague-tram-peak-fleet', r'<h2 id="notcounted">'),
                      ('line42', 'prague-tram-peak-fleet', r'<h2>Nostalgic line 42</h2>'), ('trolnet', 'prague-trolleybus-peak-fleet', r'<h2 id="network">'),
                      ('fleet-tram', 'prague-tram-peak-fleet', r'<h2>Fleet by line</h2>'), ('fleet-trol', 'prague-trolleybus-peak-fleet', r'<h2>Fleet by line</h2>')):
    h = b.src(slug).html; m = re.search(rx, h); e = re.search(r'<h2\b|<script|</main>', h[m.end():]); seg = h[m.start():m.end() + e.start()]
    for x_, z_ in EDITS.get(nm_, []):     # the named edits of the spec, each exactly once
        if seg.count(x_) != 1: fail('edit does not match once', nm_, x_[:60])
        seg = seg.replace(x_, z_, 1)
    old = T(re.sub(r'^[\s\S]*?</h2>', '', seg))
    m2 = re.search(rf'<h2 id="{nm_}">', page); e2 = re.search(r'<h2\b|<script|</main>', page[m2.end():])
    new = T(page[m2.end():m2.end() + e2.start()])
    new = new[new.index('</h2>') + 5:] if '</h2>' in new else new
    if T(re.sub(r'^[\s\S]*?</h2>', '', page[m2.start():m2.end() + e2.start()])).replace('</div>', '').strip() != old: fail('section not word for word', nm_)
# X25: the same trips as Praha: buses lX25. Every bus counted on both pages must be named on the card, and In the game must say where to build it.
# X9 ended with the closure: no card, one entry (delete the game line; its buses are on Praha: buses).
def counted_on(h):
    out = {}
    for m in re.finditer(r'<article\b[^>]*>', h):
        a_ = b.element(h, m.start(), 'article'); cid = re.search(r'\bid="([^"]+)"', m.group(0)).group(1); u = set()
        for lm in re.finditer(r'<li class="v (seen|added)"', a_): u.update(re.findall(r'data-v="([^"]+)"', b.element(a_, lm.start(), 'li')))
        lab = re.search(r'<a class="badge[^"]*"[^>]*>([\s\S]*?)</a>', a_); out[cid] = (u, T(lab.group(1)) if lab else cid)
    return out
BUSP = counted_on(open(os.path.join(b.ROOT, 'Praha buses.html'), encoding='utf-8').read())
XL = [k for k in C if k.startswith('nX')]
nad_on = bool(XL)
if 'nX9' in C: fail('nX9 still on the page: X9 ended with the closure')
for cid in XL:
    twin = 'l' + cid[1:]
    if twin not in BUSP: fail('Praha: buses has no', twin); continue
    mine = counted_on(C[cid])[cid][0]
    for k, (u, lab) in BUSP.items():
        for v in sorted(mine & u):
            if not re.search(rf'\b{v}\b[^.]*? on {re.escape(lab)}\b', T(C[cid])): fail(cid, 'bus counted on Praha: buses', lab, v, 'not named on the card')
    if 'Build ' + cid[1:] + ' from its card on Praha: buses' not in T(C[cid]): fail(cid, 'no pointer to Praha: buses')
chg_txt = T(page[page.index('<h2 id="chg">'):page.index('<h2 id="tocheck">')])
HB = open(os.path.join(b.ROOT, 'Praha buses.html'), encoding='utf-8').read()
def bart(cid_):
    mm = re.search(rf'<article[^>]*id="{cid_}"', HB); return b.element(HB, mm.start(), 'article') if mm else ''
BN = {'l' + cid_[1:]: re.search(r'<div class="cnt"><b>(\d+)</b>', bart('l' + cid_[1:])).group(1) for cid_ in XL}
def vals(h):     # {entry: (Every, Offset, Also at)} of either table kind
    t = re.search(r'<table class="st2?">([\s\S]*?)</table>', h).group(1); out = {}
    for tr in re.findall(r'<tr>(<td>[\s\S]*?)</tr>', t):
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        out[T(c[0].split('<span class="arr">')[0])] = tuple(T(re.sub(r'<small[\s\S]*?</small>', '', x)) for x in c[1:4])
    return out
if XL and 'X25 is the same trips as its card on Praha: buses' not in chg_txt: fail('In the game does not say where X25 is built')
ul = page[page.index('<ul class="chg">'):page.index('<h2 id="tocheck">')]
tram_src = b.src('prague-tram-peak-fleet')
def counted_src(cid_):     # the buses the tram sheet's own card counts (its vehicle table: rows not spare and not out)
    out = set()
    for cl, row in re.findall(r'<tr class="([^"]*)"><td class="k">([\s\S]*?)</tr>', tram_src.article(cid_)):
        if not {'spare', 'out'} & set(cl.split()): out.update(re.findall(r'data-v="([^"]+)"', row))
    return out
for cid_ in XL:
    tw = 'l' + cid_[1:]; base = counted_src(cid_)
    if f'id="chg-{cid_}"' not in ul: fail('no change-list entry', cid_); continue
    e = T(b.element(ul, ul.index(f'<li id="chg-{cid_}"'), 'li')); theirs = BUSP[tw][0]
    bo, bi = sorted(base - theirs), sorted(theirs - base)
    for lab, vs in (('buses out:', bo), ('buses in:', bi)):
        if vs and not re.search(re.escape(lab) + r' ' + r'[^;]*?'.join(re.escape(v) for v in vs), e): fail(cid_, lab, vs, 'not in its entry')
        if not vs and lab in e: fail(cid_, lab, 'listed with nothing to move')
    if bi and f'{BN[tw]} buses on the line' not in e: fail(cid_, 'bus count of Praha: buses not in its entry', BN[tw])
    a_, z_ = vals(tram_src.article(cid_)), vals(bart(tw))
    if set(a_) != set(z_): fail(cid_, 'entries differ from Praha: buses', a_, z_)
    elif a_ == z_ and 'values the same on both cards' not in e: fail(cid_, 'values said to differ')
    elif a_ != z_ and 'values the same on both cards' in e: fail(cid_, 'values differ from Praha: buses but the entry says they are the same', a_, z_)
    if 'no save is checked for it' not in e: fail(cid_, 'entry does not say that no save is checked')
    if 'none to type' in e: fail(cid_, 'entry says "none to type" from a card comparison')
    if f'if your game has {cid_[1:]} as on Praha: buses' not in e or 'nothing to type' not in e: fail(cid_, 'no "as on Praha: buses: nothing to type" branch')
    for k_, (ev, of, al) in a_.items():
        if a_ == z_ and f'Every {ev}, Offset {of}' not in e: fail(cid_, 'values not named', k_)
    if f'({BN[tw]} buses on its card)' not in T(C[cid_]): fail(cid_, 'bus count of Praha: buses not on the card')
if 'id="chg-nX9"' not in ul or 'delete the game line' not in T(b.element(ul, ul.index('<li id="chg-nX9"'), 'li')): fail('X9: no entry that deletes game line 100009')
if 'href="#nX9"' in page: fail('X9: a link to a card that is not on the page')
lede = T(re.search(r'<p class="lede">([\s\S]*?)</p>', page).group(1)); net = T(page[page.index('<h2 id="network">'):page.index('<h2 id="leftout">')])
if nad_on != ('X25' in lede): fail('intro and the X25 card disagree')
if nad_on != ('X25: timetable' in net): fail('Network state and the X25 card disagree')
if 'X9' in lede or 'X9 and' in net: fail('X9 still in the intro or Network state')

# ---------------------------------------------------------------------------------------------------------------- In the game: trams
# The game: data/praha-koleje_game.json (the 12 Oct cards the owner built). Every entry is recomputed here from those cards and the cards now.
GAME = json.load(open(os.path.join(b.HERE, 'data', 'praha-koleje_game.json'), encoding='utf-8'))['cards']
MARKS = (b.REG.get('prague-tram-peak-fleet') or {}).get('lines', {})
for k, g_ in GAME.items():
    m = MARKS.get(k)
    if m is None: notes.append(f'{k}: no mark any more (the owner re-ticked or the marks were carried)')
    elif m['hash'] != g_['hash']: notes.append(f'{k}: the mark is on other text now ({m["hash"]}, the game copy has {g_["hash"]})')
SUCC = {'l9-10': 'l9', 'l10-9': 'l10', 'x16': 'l16'}
if {k for k in MARKS if k not in GAME and k not in SUCC.values()}: fail('marked cards missing from the game copy', sorted(set(MARKS) - set(GAME) - set(SUCC.values())))
WFH = tram_src.html
NOW = {m.group(1): b.element(WFH, m.start(), 'article') for m in re.finditer(r'<article class="lc[^"]*" id="([^"]+)"', WFH)}
def facts(h):
    """counted trams {set: course} and entries [(o, d, every, offset, also)] of a tram sheet card"""
    veh = {}
    for cl, tr in re.findall(r'<tr class="([^"]*)">(<td class="k">[\s\S]*?)</tr>', h):
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if {'spare', 'out'} & set(cl.split()) or 'not counted' in T(c[2] if len(c) > 2 else ''): continue
        us = re.findall(r'data-v="([^"]+)"', c[1])
        if us: veh[us[-1]] = T(re.sub(r'<span[\s\S]*?</span>', '', c[0]))
    ro, _ = rows_old(h)
    return veh, [(re.split(r'\s*→\s*', r['ent'])[0], re.split(r'\s*→\s*', r['ent'])[1], r['vals'][0], r['vals'][1].split(' real ')[0], r['vals'][2].split(' real ')[0]) for r in ro]
newv = {k: facts(h)[0] for k, h in NOW.items() if not k.startswith(('x', 'n'))}
new_at = {v: k for k, vs in newv.items() for v in vs}
old_at = {v: k for k, g_ in GAME.items() if not k.startswith('n') for v in g_['veh']}
def entry(cid_):
    i = ul.find(f'<li id="chg-{cid_}"'); return T(b.element(ul, i, 'li')) if i >= 0 else None
lab = lambda k, src: (src[k]['label'] if src is GAME else T(re.search(r'<span class="lb[^"]*">([\s\S]*?)</span>', NOW[k]).group(1))).split(' ')[0]
n_ent = 0
G23 = json.load(open(os.path.join(b.HERE, 'data', 'tram-save-2027-01-01-l23.json'), encoding='utf-8'))
for ok, g_ in GAME.items():
    if ok.startswith('n'): continue
    k = SUCC.get(ok, ok)
    e = entry(k)
    if k == 'l23':      # against the game of 1 Jan 2027, not the 12 Oct card: every timed entry named, the new stops as on the card, the same trams
        vn, rn = facts(NOW[k]); kv = next(r for r in rn if r[0] == 'Královka'); gk = next(x for x in G23['entries'] if x['halt'] == 'Královka' and x['every'])
        if e is None: fail(k, 'no entry'); continue
        if f'Every {gk["every"]} → {kv[2]}, Offset {gk["offsets"][0]} → {kv[3]}' not in e: fail(k, 'Královka values', gk, kv)
        for x in G23['entries']:
            if x['every'] and f'{x["halt"]}, Hold, Every {x["every"]}, Offset {x["offsets"][0]}: delete' not in e and x['halt'] != 'Královka': fail(k, 'timed entry not named', x)
        rt = next(g for g in STOPS['l23'] if g['fr'] == 'Bílá labuť')['stops']; had = [x['halt'].split(' [')[0] for x in G23['entries']]
        new_ = rt[1:rt.index('Masarykovo nádraží')]
        if [x for x in new_ if x not in e] or not new_: fail(k, 'new stops not in its entry', new_)
        if [x for x in rt + STOPS['l23'][0]['stops'] if x not in had and x not in new_]: fail(k, 'card stops neither in the game nor new', [x for x in rt if x not in had and x not in new_])
        if set(vn) != set(g_['veh']) or len(vn) != G23['trams']: fail(k, 'trams', vn)
        n_ent += 1; continue
    if k not in NOW or k.startswith('x'):     # deleted line: every tram named with where it goes
        if e is None: fail(ok, 'deleted line without an entry'); continue
        if f'delete Simutrans line {g_["label"]}' not in e: fail(ok, 'entry does not delete the line')
        for v in g_['veh']:
            to = new_at.get(v); want = f'to {lab(to, NOW)}:' if to else 'to the depot:'
            seg = e[e.index(want):] if want in e else ''
            if v.replace('+', ' + ') not in seg.split(';')[0]: fail(ok, v, 'not listed', want)
        n_ent += 1; continue
    hn = NOW[k]; vn, rn = facts(hn); vo = g_['veh']
    ro = [(r['o'], r['d'], r['every'], r['offset'], r['also']) for r in g_['rows']]
    same = (vn.keys() == vo.keys() and rn == ro)
    # the game against the card (tram_count.py, owner 19 Dec 2026): a line still counted from midnight has the 01:00 item in place of
    # the card's value changes (same stops and trams); a line counted from 01:00 has an "as on the card" item where an entry differs
    ro_, _ = rows_old(hn); ints = lambda t: sorted(int(x) for x in re.findall(r'\d+', t if t not in ('—', '') else ''))
    rr = [(re.split(r'\s*→\s*', r['ent'])[0], int(r['vals'][0]),
           ints(r['vals'][1].split(' real ')[0] + ' ' + r['vals'][2].split(' real ')[0]),
           ints((r['vals'][1].split(' real ')[1] if ' real ' in r['vals'][1] else r['vals'][1]) + ' '
                + (r['vals'][2].split(' real ')[1] if ' real ' in r['vals'][2] else r['vals'][2])))
          for r in ro_ if r['vals'][0].isdigit()]
    sh = None if k.startswith('x') else TC.shift_item(TC.game_lines('1000', int(re.match(r'\D*(\d+)', lab(k, NOW)).group(1))), rr)
    rerouted = [x[:2] for x in rn] != [x[:2] for x in ro] and not ok.startswith('x')    # 9, 10, 11: the entry gives the new values
    if sh and not (sh[0] == 'midnight' and rerouted) and (e is None or T(sh[1]) not in e): fail(k, 'the game differs from the card, but the entry lacks', sh[1])
    if sh and sh[0] == 'midnight' and vn.keys() == vo.keys() and [x[:2] for x in rn] == [x[:2] for x in ro]:
        n_ent += 1; continue
    if same:
        if b.thash(hn) == g_['hash']:
            if e is not None: fail(k, 'unchanged card with an entry')
        elif e is None or 'nothing to type' not in e: fail(k, 'card text changed with nothing to type, but its entry does not say so')
        else: n_ent += 1
        continue
    if e is None: fail(k, 'changed in the game but no entry'); continue
    n_ent += 1
    if ok != k and f'id="chg-{ok}"' not in ul: fail(k, 'no anchor for the old card', ok)
    for o, d, ev, of, al in rn:       # new values named in the entry
        if f'{o} → {d}' not in e: fail(k, 'entry not named', o, d)
        seg = e[e.index(f'{o} → {d}'):].split(' · ')[0]
        old = next((x for x in ro if x[0] == o), None)
        if old is None:
            if f'Every {ev}, Offset {of}' not in seg: fail(k, o, 'new values not in its entry', ev, of)
        elif old[2:] == (ev, of, al):
            if old[1] != d and 'values stay' not in seg: fail(k, o, 'same values, new end, but not said to stay')
        else:
            if old[2] != ev and f'Every {old[2]} → {ev}' not in seg: fail(k, o, 'Every', old[2], ev)
            if old[3] != of and f'Offset {old[3]} → {of}' not in seg: fail(k, o, 'Offset', old[3], of)
            if old[4] != al and f'Also at {old[4]} → {al}' not in seg: fail(k, o, 'Also at', old[4], al)
    for o, d, ev, of, al in ro:       # old entries: kept (same stop), replaced or deleted, each named
        if not any(x[0] == o for x in rn) and f'{o} → {d}' not in e: fail(k, 'old entry not named', o, d)
    ins, outs = sorted(set(vn) - set(vo)), sorted(set(vo) - set(vn))
    if ins and f'trams in ({len(ins)})' not in e: fail(k, 'trams in', len(ins))
    if outs and f'trams out ({len(outs)})' not in e: fail(k, 'trams out', len(outs))
    if not ins and 'trams in' in e or not outs and 'trams out' in e: fail(k, 'trams in / out listed with none')
    for v in ins:
        fr = old_at.get(v); want = f'from {lab(fr, GAME)}:' if fr else 'from the depot:'
        seg = e[e.index(want):] if want in e else ''
        if v.replace('+', ' + ') not in seg.split(';')[0].split(' · ')[0]: fail(k, v, 'in, not under', want)
    for v in outs:
        to = new_at.get(v); want = f'to {lab(to, NOW)}:' if to else 'to the depot:'
        seg = e[e.index(want):] if want in e else ''
        if v.replace('+', ' + ') not in seg.split(';')[0].split(' · ')[0]: fail(k, v, 'out, not under', want)
    if (ins or outs) and f'{len(vn)} trams on the line' not in e: fail(k, 'tram count not in its entry', len(vn))
# the moves against the praha state's courses (an independent source): every tram that changes line or comes from / goes to the depot
PD = os.path.join(b.PIPE, 'praha', 'data', 'derived', '2026-12-22', 'courses.json')
PC = json.load(open(PD, encoding='utf-8'))
nin = sum(1 for c in PC['courses'] if c.get('change') == 'in'); nlv = len([x for x in PC['leaving'] if not x.get('from_depot')])
mv_in = {c['final']: (c['moved_from'], c['group']) for c in PC['courses'] if c.get('change') == 'in'}
for setv, (fr, grp) in mv_in.items():
    k = 'l' + grp.replace('/', '-'); e = entry(k) or ''
    want = 'from the depot:' if fr == 'depot' else f'from {fr.split("/")[0]}:'
    if want not in e or setv.replace('+', ' + ') not in e[e.index(want):].split(';')[0]: fail('state move', setv, 'not in', k, want)
for x in PC['leaving']:
    if x.get('from_depot'): continue
    v = x['set']; to = x['to'].split('/')[0] if x['to'] else None
    if to and new_at.get(v) != 'l' + to: fail('state move', v, 'to', to, 'but the cards have', new_at.get(v))
    if not to and v in new_at: fail('state withdrawal', v, 'is still on', new_at[v])
print(f'In the game, trams: {n_ent} entries checked against the game copy; {nin} trams in and {nlv} out agree with the praha state')
for w in ('lines to redo', 'Not yet double-checked', 'see NAD at the bottom', '(green row)', '(green frame)', '(red row)', 'would leave at once', 'route type', 'Prague bus lines check',
          'card under Tram replacement buses', 'the last at 14:05', 'none in the afternoon peak', 'This card is the 20 Oct route', 'Petřín has no other line', 'built and kept from their cards', '(the same trips on 15 Dec)', '136’s buses'):
    if w in T(page): fail('cut wording still on the page', w)
lo = T(page[page.index('<h2 id="leftout">'):])
if '275' in lo and 'none 15:00–17:00' not in lo: fail('275: its afternoon trips 13:15 and 14:05 lie in the 13:00–18:00 window; say "none 15:00–17:00"')
if 'l13' in C and 'until further notice' not in T(C['l13']): fail('l13: the card does not say the Náměstí Bratří Synků route is works')
reg = json.loads(re.search(r'<script type="application/json" id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<'))
for slug in ((PAGE,) if OWNREG else ('prague-tram-peak-fleet', 'prague-trolleybus-peak-fleet')):
    if slug not in reg and b.REG.get(slug): fail('register snapshot lacks', slug)
if 't-s34' not in C or 'data-new="1"' not in C['t-s34']: fail('S34 card')
cnt = {}
for k, v in status.items(): cnt[v] = cnt.get(v, 0) + 1
print(len(C), 'cards;', n_rows, 'schedule rows,', n_veh, 'vehicles,', n_txt, 'text pieces checked')
print('register:', cnt, '· changed:', sorted(k for k, v in status.items() if v == 'changed'), '· S34: new card, not in the register')
for x in notes: print('  NOTE', x)
print('FAILED' if bad else 'all good', bad)
