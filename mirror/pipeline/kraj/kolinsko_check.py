"""Proof for the PID okres pages Kolínsko, Kutnohorsko, Praha-východ (17 Dec 2026), on top of check.py:
python3 kraj/kolinsko_check.py kolinsko kutnohorsko praha-vychod

- every card the plan (repo data/kraje.json) gives the sheet is on the page once, nothing else from another sheet;
- each moved card carries data-src / data-hash of its source card, the hash is the published one (data/sheets.json), and the card text
  is the source card's word for word (bus cards: the text hash; train cards: Every / Offset / Also at of every entry and the note lines);
- every typed value and vehicle of the source card is on the new card (the numbers in the Entry table, the data-v vehicle ids);
- every Simutrans line of a bus card has a stop list for each of its terminal legs, under 256 entries in all;
- the new train card (@kutnohorsko_rail) has exactly the entries of kraj/data/kutnohorsko_rail.json;
- built / changed / not built per card from the register, as the page's script counts them;
- the source sheet's sections are on the page with their text unchanged; the one carried with cuts (Kolínsko To check) loses exactly the named rows;
- cards drawn by adapters/kolinsko.py (moved cards whose stop list or note this page corrects, 17 Dec 2026 review): the card is the source card
  with the named text edits, no edit touches a table or a bus, and every Entry table, typed value and data-v vehicle is the source card's;
- the "Buses that run on as another line" section names every pair of kraj/data/<id>_through.json (kolinsko_through.py: PID timetable block_id and
  the live poll of Tue 15 Dec 2026) that waits 0-30 min, and every pair seen twice or more over both wait bands (0-30 and 31-60 min) with every
  time of it in one item; and the page carries none of the working notes the second review flagged;
- (east fix, 18 Dec 2026) that section is read from the built page, and every pair in PID's own vehicle blocks of 15 Dec has an item with its verdict."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
from check import cards as page_cards
bad = 0; nedit = collections.Counter()
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
for sid in sys.argv[1:]:
    sp = json.load(open(os.path.join(HERE, 'sheets', sid + '.json'), encoding='utf-8'))
    # the page keeps its own register (build.own_register, 18 Dec 2026): read each card's source as data-src / data-hash, as praha-bus_check.py does
    page = b.as_source(open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()); C = page_cards(page)
    plan = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == sid)['cards']
    onpage = [((c[2]['from'] if c[0] == '%kolinsko' else c[0]), c[1]) for g in sp['groups'] for c in g['cards'] if not c[0].startswith('@')]
    if sorted(onpage) != sorted(map(tuple, plan)): fail(sid, 'cards differ from kraje.json', set(map(tuple, plan)) ^ set(onpage))
    st = collections.Counter(); per = collections.defaultdict(collections.Counter); nstops = 0; maxst = 0
    for g in sp['groups']:
        for c in g['cards']:
            slug, cid = c[:2]; out = ('t-' + cid) if g['mode'] == 'rail' else cid; a = C.get(out); edits = None
            if slug == '%kolinsko': slug, edits = c[2]['from'], c[2]['edits']
            if a is None: fail(sid, cid, 'not on the page'); continue
            ds = re.search(r'data-src="([^"]+)"', a).group(1); dh = re.search(r'data-hash="([^"]+)"', a).group(1)
            if slug.startswith('@'):
                part = json.load(open(os.path.join(HERE, 'data', slug[1:] + '.json'), encoding='utf-8'))
                L = next(l for l in part['lines'] if l['id'] == cid)
                t = re.search(r'<table class="st2 rl">[\s\S]*?</table>', a).group(0)
                got = [tuple(b.text_of(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr))[:3] for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]]
                want = [(e['stop'], str(L['every']), str(e['off'])) for e in L['entries']]
                if got != want: fail(sid, cid, 'new train entries', got, want)
                if ds != f'{sp["slug"]}#t-{cid}' or 'data-new="1"' not in a: fail(sid, cid, 'data-src of a new card', ds)
                if f'<b>{L["vehicles"]}</b>' not in a: fail(sid, cid, 'train count')
                state = 'none'
            else:
                info = b.IDX[slug]; line = {l['id']: l for l in info['lines']}[cid]
                if ds != f'{slug}#{cid}' or dh != line['hash']: fail(sid, cid, 'data-src / data-hash', ds, dh, line['hash'])
                s = b.src(slug)
                if g['mode'] == 'rail':
                    sec = s.section(cid)
                    if b.thash(sec) != line['hash']: fail(sid, cid, 'working copy of the train card is not the published one')
                    nums_old = re.findall(r'\d+', b.text_of(re.search(r'<table>[\s\S]*?</table>', b.rail_parts(sec)['entries']).group(0)))
                    nums_new = re.findall(r'\d+', b.text_of(re.search(r'<table class="st2 rl">[\s\S]*?</table>', a).group(0)))
                    if collections.Counter(nums_old) - collections.Counter(nums_new): fail(sid, cid, 'numbers of the entries table lost')
                else:
                    old = s.article(cid); new = re.sub(r'<!--chg-->[\s\S]*?<!--/chg-->', '', a)
                    if edits:
                        for o, n in edits:
                            if re.search(r'<t[dhr]|<table|data-v|class="cnt"', o + n): fail(sid, cid, 'an edit touches a table or a bus', o[:50])
                            if old.count(o) != 1: fail(sid, cid, 'edit not found once in the source card', o[:50])
                        tab = lambda h: re.findall(r'<table[\s\S]*?</table>', h)
                        if tab(old) != tab(new): fail(sid, cid, 'an Entry table differs from the source card')
                        if re.findall(r'<div class="cnt">[\s\S]*?</div>', old)[:1] != re.findall(r'<div class="cnt">[\s\S]*?</div>', new)[:1]: fail(sid, cid, 'bus count differs')
                        want = old
                        for o, n in edits: want = want.replace(o, n)
                        if b.text_of(want) != b.text_of(new): fail(sid, cid, 'card text differs from the source card plus its edits')
                        nedit[sid] += len(edits)
                    elif b.text_of(old) != b.text_of(new): fail(sid, cid, 'card text differs')
                    if set(re.findall(r'data-v="([^"]+)"', old)) - set(re.findall(r'data-v="([^"]+)"', new)): fail(sid, cid, 'vehicles lost')
                    for blk in re.split(r'<div class="sched">', new)[1:]:
                        # a through bus lists its parts with their line labels ("379: Praha, Černý Most – … · 666: …"): the list starts after the first label
                        lists = [re.sub(r'^[^:–]{1,12}: ', '', b.text_of(x)[len('Stops: '):]).split(' – ') for x in re.findall(r'<p class="win">(Stops:[\s\S]*?)</p>', blk)]
                        ends = {b.text_of(re.split(r'<span class="arr">|<br', tr.split('</td>')[0])[0]) for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', blk.split('</table>')[0])[1:]
                                if 'timing point on the way' not in tr and 'empty return' not in tr}   # an empty return carries nobody: its row is its stop
                        n = sum(len(x) for x in lists); nstops += 1; maxst = max(maxst, n)
                        if not lists: fail(sid, cid, 'a Simutrans line with no stop list')
                        elif {x[0] for x in lists} != ends: fail(sid, cid, 'stop lists do not start at the timed terminals', {x[0] for x in lists} ^ ends)
                        if n >= 256: fail(sid, cid, 'stops', n)
                e = b.REG.get(slug); m = e and (e.get('lines') or {}).get(cid)
                state = 'unrec' if not e else 'none' if not m else 'built' if m['hash'] == dh else 'changed'
            st[state] += 1; per[g['id']][state] += 1
    for x in sp['sections']:
        if x.get('carried'):     # the source section with named rows and paragraphs cut: nothing else differs
            h = b.src(x['carried']).h2(x['id']); cutn = 0
            for m in re.finditer(r'<tr class="chk">[\s\S]*?</tr>', h):
                if m.group(0) not in x['html']: cutn += 1; h = h.replace(m.group(0), '')
            # the pooling block cut whole (Kolínsko: no pooling choice is left; 675 / 679 is a through pair, under Buses that run on)
            POOL = ('<p class="sub">Pooling you could choose (not applied):</p><ul class="sub" style="margin:0 0 10px;padding-left:20px"><li>pooling the OAD Kolín and POLKOST lines, '
                    'whose buses swap lines at Český Brod and Kolín all day</li></ul>\n')
            if sid == 'kolinsko':
                if h.count(POOL) != 1 or POOL in x['html']: fail(sid, 'the pooling block is not cut once')
                h = h.replace(POOL, '')
            if h != x['html'] or cutn != {}.get(sid): fail(sid, 'carried section', x['id'], 'differs beyond the named cuts', cutn)
            if b.text_of(x['html']) not in b.text_of(page): fail(sid, 'carried section not on the page', x['id'])
        if x['id'] == 'through':
            # every pair of kraj/data/<id>_through.json (kolinsko_through.py: 15 Dec block_id + live poll) is named in one item of the section.
            # East fix (18 Dec 2026): the section is read from the built PAGE, not from the spec, so what the owner sees is what is checked
            m_ = re.search(r'<h2 id="through">', page)
            if not m_: fail(sid, 'no "Buses that run on" section on the page'); continue
            sec = page[m_.start():]; e_ = re.search(r'<h2\b|<script|</main>', sec[5:]); sec = sec[:5 + e_.start()] if e_ else sec
            if b.text_of(sec) != b.text_of(x['html']): fail(sid, 'the page\'s Buses that run on differs from the spec')
            items = [b.text_of(i) for i in re.findall(r'<li>([\s\S]*?)</li>', sec)]
            tok = lambda line, t: re.search(r'(?<![\d/:])' + re.escape(line) + r'(?![\d/:])', t)
            TD = json.load(open(os.path.join(HERE, 'data', f'{sid}_through.json'), encoding='utf-8')); TH = TD['pairs']
            # one event set per pair and stop over both wait bands (0-30 min `pairs`, 31-60 min `long`; east review 18 Dec 2026: a return after a
            # longer stand is still a return): a pair with a 0-30 min event is named; one seen twice or more in all is named in one item with every time
            allp = collections.defaultdict(lambda: [set(), False])
            for band, ps in (('pairs', TH), ('long', TD.get('long', []))):
                for p in ps:
                    ae = allp[(p['a'], p['b'], p['stop'])]; ae[0] |= {(e['arr'], e['dep']) for e in p['block'] + p['poll']}; ae[1] |= band == 'pairs'
            for (pa_, pb_, _st), (evs, short) in sorted(allp.items()):
                if not short and len(evs) < 2: continue
                its = [t for t in items if tok(pa_, t) and tok(pb_, t)]
                if not its: fail(sid, 'through section lacks', pa_, '->', pb_, sorted(evs)); continue
                if len(evs) >= 2 and not any(all(tok(a, t) and tok(d, t) for a, d in evs) for t in its): fail(sid, 'through item lacks times of', pa_, '->', pb_, sorted(evs))
            for need in {'kolinsko': ['354 (Praha-východ) and the 662 Kounice round', '821 (Kolínsko) and 772 (Kutnohorsko)', '675 and 679'],
                         'kutnohorsko': ['821 (Kolínsko) and 772 (Kutnohorsko)', '801 and 801 Vrchlice', '783 and 783 Žehušice', '770 and 483', '687 and 773', '387 and 381'],
                         'praha-vychod': ['354 (Praha-východ) and the 662 Kounice round', '335 and 444', '303, 344 and 343', '391 and 211']}[sid]:
                if need not in re.sub(r'\( ([^)]*) \)', r'(\1)', b.text_of(sec)): fail(sid, 'through section lacks', need)
            # every pair in PID's own vehicle blocks of 15 Dec (the east candidates, 18 Dec 2026) has an item that names it and gives its verdict
            # (a Simutrans line and its card, or "Typed apart" / "no change of line" with the reason)
            VERD = {'kolinsko': [('354', '662', 'One Simutrans line'), ('662', '354', 'One Simutrans line'), ('821', '772', '824 + 821 Vavřinec'), ('772', '821', '821 Vavřinec'),
                                 ('824', '821', '824 + 821 Vavřinec'), ('765', '435', 'Typed apart'), ('MHD Kolín 2', '9', 'Typed apart'), ('MHD Kolín 6', '1', 'Typed apart')],
                    'kutnohorsko': [('821', '772', '824 + 821 Vavřinec'), ('772', '821', '821 Vavřinec'), ('741', '740', '741 + 740 Bratčice'), ('743', '746', '743 + 746'),
                                    ('749', '780', 'Typed apart'), ('776', '778', '776 + 778'), ('776', '795', '795 + 776'), ('782', '786', 'Typed apart'),
                                    ('845', '842', 'Typed apart'), ('387', '381', 'Typed apart'), ('402', '740', 'pool')],
                    'praha-vychod': [('354', '662', 'One Simutrans line'), ('343', '353', 'no change of line'), ('367', '666', 'no longer reaches'), ('461', '462', '461 + 462'),
                                     ('490', '489', '490 + 489'), ('494', '685', '494 + 685'), ('582', '489', '582 + 489'), ('489', '582', '582 + 489'),
                                     ('669', '670', '669 + 670 Kostelní Hlavno'), ('670', '669', '670 + 669 Mečeříž'), ('765', '435', 'Typed apart')]}[sid]
            for a_, b_, v_ in VERD:
                if not any(tok(a_, t) and tok(b_, t) and v_ in t for t in items): fail(sid, 'no item gives the verdict of', a_, '->', b_, '(' + v_ + ')')
            print(sid, 'through pairs in the data:', len(TH), 'seen twice or more:', sum(1 for p in TH if max(p['n_block'], p['n_poll']) >= 2))
        if x.get('edited'):      # a source section with named text edits (Praha-východ: the Prague section under the page's name, links to its cards)
            h = b.src(x['edited']).h2(x['id'])
            for o, n_ in x['edits']:
                if h.count(o) != 1: fail(sid, x['id'], 'edit not found once', o[:50])
                h = h.replace(o, n_)
            h = re.sub(r'<a class="badge sm" href="https://claude\.ai/artifact/[^"]+">(\d+)</a>', r'<a class="badge sm" href="/sheet/praha-buses#l\1" target="_top">\1</a>', h)
            if h != x['html']: fail(sid, x['id'], 'differs beyond the named edits')
            if 'owner, ' in x['html'] or 'claude.ai' in x['html']: fail(sid, x['id'], 'owner attribution or artifact link left')
        if 'from' in x and not x.get('only_cards'):
            h = b.src(x['from']).h2(x['id'])
            if b.text_of(h) not in b.text_of(page): fail(sid, 'section changed or missing', x['id'])
    for w in ('to become one Simutrans line', 'until it is drawn', 'no record shows'):     # working notes and the claims the second review disproved
        if w in page: fail(sid, 'the page still says', w)
    print(sid, sum(st.values()), 'cards:', dict(st), {k: dict(v) for k, v in per.items()}, f'{nstops} Simutrans bus lines with stop lists, longest {maxst}; {nedit[sid]} text edits on moved cards')
print('FAILED' if bad else 'all good', bad)
