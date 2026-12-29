"""Proof for the Středočeský pages Benešovsko, Příbramsko, Praha-západ (17 Dec 2026):  python3 benesovsko_check.py benesovsko pribramsko praha-zapad

check.py proves the PID bus cards word for word and the moved train cards' entries; it skips adapter cards. This adds, per page:
- every card kraje.json gives the page is on it once, nothing else; data-src / data-hash are the source card's (register place and hash);
- every train card, adapter ones included: entries (stop, every, offset, also at), notes, stations and vehicles as on Trains: PID;
- every bus card: its text hash is the source's, every vehicle of the source card is there, every timed leg has its stop list, < 256 stops a line;
- built / changed / not built from the baked register snapshot, against the repo register read directly; every changed card has its change box;
- every licence of the plan's lines (cr-plan structure.json) and every plan train is on a card of the page, on another page, or left out (COVER);
- (after the review of 17 Dec 2026) every line with a stop in the okres (pid-regional stop_okres / stop_lines) is a card of the page or named in
  "Every line"; every plan train of another sheet with stops here is named there (TRAIN_ELSE); every through pair of PID GTFS block_id
  (pid-regional through_pairs.json, 13:00-19:00) touching the page with 2+ trips one way or 3+ both ways is named in "Buses that run on as
  another line"; every entry of the source change lists for a card of the page is on the page or was typed already (ENTERED); the carried
  sections have no owner quotes or method-step names; the 210 leads do not call the two lines one circuit.
- (after the 2nd review of 17 Dec 2026) no train card with no station in the okres under "Trains elsewhere" (TRAIN_NOT); no old sheet
  names or too-wide through-bus wording outside the cards (BAD_TEXT); the header legend names the save the game blocks compare with."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
ST = json.load(open(os.path.join(b.PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']
K = {s['id']: s for k in json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))['kraje'] for s in k['sheets']}
# plan licences / trains not on a card of the page itself: where they are (checked by hand, 17 Dec 2026)
COVER = {
    'benesovsko': {'200851': 'left out: school trips only, stops on 401 / 842 / 843 / 849 (PID Benešovsko, Not modelled)',
                   '205005': 'left out: no version valid on 15 Dec 2026 (JDF ends 12 Dec); trips are MHD Benešov 4',
                   '205006': 'left out: no version valid on 15 Dec 2026 (JDF ends 12 Dec); trips are MHD Benešov 4',
                   '300519': 'Příbramsko, card l-519 (kraje.json)', '301519': 'Příbramsko, card l-519 (kraje.json)'},
    'pribramsko': {'300513': 'card l-559 (its Vrchotice trips are legs of Simutrans line 559)',
                   '305565': 'left out as a card: no trip after 13:05, stops on 500 / 501 (PID Příbramsko, Not modelled); the 13:05 is typed on card 507 (565 + 507)'},
    'praha-zapad': {'290448': 'card l-448 (one line, licences 290448 + 291448; the card names 291448)',
                    '290751': 'left out: one trip a day at 7:08, stops on 311 / 672 (PID Praha-západ, Not modelled)'}}
TRAINS = {'benesovsko': {'1090': ['s220'], '1009': ['s9m', 's9b'], '1099': ['s222'], '1098': ['s223'], '1080': ['l212', 'l212s'],
                         '1149': ['r49', 'r49o'], '1008': ['l210c', 'l210e', 'l210u']},
          'pribramsko': {'1088': ['l210d'], '1060': ['s60']},
          'praha-zapad': {'1049': ['s49'], '1065': ['s65', 's65h'], '1054': ['s54'],
                          'Středočeský kraj: Hostivice – Praha-Zličín': []}}   # Os 25981 4:30: Trains: PID lists it (coverage-6 "Hostivice – Praha-Zličín
                                                                               # not modelled (listed)", notmodelled-6 "S65: the early and late trains that
                                                                               # start or end at Praha-Zličín or Hostivice"); this page carries that item
TRAIN_NM = {'praha-zapad': ['S65: the early and late trains that start or end at Praha-Zličín or Hostivice']}
# plan trains of other sheets with stops in this okres (structure.json mix): the card names the page's "Every line" must give
TRAIN_ELSE = {'benesovsko': {'17': ['R17', 'Ex7'], '1080': ['212 Havlíčkův Brod']},
              'pribramsko': {'1098': ['223'], '3160': ['S60 trains Blatná – Strakonice']},
              'praha-zapad': {'1008': ['210 Čerčany + Čisovice'], '1088': ['210 Čerčany + Dobříš'], '1007': ['S7', 'S7 Řevnice'], '1006': ['S6'],
                              '24': ['R24'], '1005': ['S5 + S45'], '1145': ['R45'], '1004': ['S4', 'S4 Ústí']}}
# not this okres: the plan matched a namesake station or stop (or the train has one stop visit here and no card anywhere)
# (after the review of 17 Dec 2026, 2nd round) train cards that must not be named under "Trains elsewhere": no station in the okres
# (S45 Kladno-Ostrovec runs Kladno – Kladno město – Kladno-Ostrovec only; the plan's 1145 through Hostivice is R45)
TRAIN_NOT = {'praha-zapad': ['S45 Kladno-Ostrovec']}
# wording the review found too wide or out of date (17 Dec 2026, 2nd round): must not be on the page outside the cards
BAD_TEXT = ['Prague bus sheet', 'Berounsko sheet', 'every 448 bus that reaches Řitka', 'every 390 Štěchovice short trip is a 440 bus']
TRAIN_NOISE = {'4003': 'Teplice line', '5231': 'Václavice in okres Náchod', '5225': 'Náchod line', '5230': 'Broumov line', '5203': 'Broumov line',
               'Pardubický kraj: Hanušovice – Ústí nad Orlicí': 'Hanušovice line', 'Pardubický kraj: Hanušovice – Lichkov': 'Hanušovice line',
               '7112': 'Jeseník line', '7106': 'Hanušovice line', '1144': 'one stop visit in okres Praha-západ, no card yet (Kladensko)'}
LINE_NOISE = {'pribramsko': {'404', '561', '570', '571'}}   # "Petrovice [PB 1]" / "Petrovice, statek" are Petrovice in okres Rakovník
OKRES = {'benesovsko': '200', 'pribramsko': '300', 'praha-zapad': '290'}
# a change-list entry of a card of the page that is not on the page: typed already (register commit), so not to be typed again
ENTERED = {('trains-pid', 's65'): 'entered 12 Dec 2026 (repo a7af632 "changes entered for S65"); unmarked 17 Dec only for the train count (a44ed3f)'}
PD = os.path.join(b.PIPE, 'pid-regional', 'data', 'derived')
SO = json.load(open(os.path.join(PD, 'stop_okres.json'), encoding='utf-8')); SL = json.load(open(os.path.join(PD, 'stop_lines.json'), encoding='utf-8'))
TP = json.load(open(os.path.join(PD, 'transfer_plan_2026-12-03', 'through_pairs.json'), encoding='utf-8'))
# a leg whose list starts one stop on: 755 Měřín leaves the zotavovna (last stop of the list out) and its list back starts at Rabyně, Měřín
LEG_OK = {('l-755', '755 Měřín', 'Rabyně, Měřín, zotavovna')}
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
def cards(page):
    out = {}
    for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page):
        out[re.search(r'\bid="([^"]+)"', m.group(0)).group(1)] = b.element(page, m.start(), 'article')
    return out
nostrip = lambda h: re.sub(r'<!--chg-->[\s\S]*?<!--/chg-->', '', h)
for name in sys.argv[1:]:
    sp = json.load(open(os.path.join(HERE, 'sheets', name + '.json'), encoding='utf-8'))
    page = b.as_source(open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()); C = cards(page)   # own register (18 Dec 2026): cards read as their sources
    snap = json.loads(re.search(r'<script type="application/json" id="gamereg">([\s\S]*?)</script>', page).group(1).replace('\\u003c', '<'))
    want = [tuple(c) for c in K[name]['cards']]; seen = []
    st = collections.Counter(); per = collections.defaultdict(list); legs = rows = veh = 0
    for cid_out, a in C.items():
        src_, hs = re.search(r'data-src="([^"]+)"', a).group(1), re.search(r'data-hash="([^"]+)"', a).group(1)
        slug, cid = src_.split('#'); seen.append((slug, cid))
        if (slug, cid) not in want: fail(name, cid_out, 'card not given to this page', src_)
        s = b.src(slug)
        if hs != s.lines[cid]['hash']: fail(name, cid_out, 'data-hash is not the source card hash')
        # built state, as the page computes it from its baked snapshot, and from the repo register directly
        e, e2 = snap.get(slug), b.REG.get(slug)
        m, m2 = e and (e.get('lines') or {}).get(cid), e2 and (e2.get('lines') or {}).get(cid)
        x = 'unrec' if not e else 'none' if not m else 'built' if m['hash'] == hs else 'changed'
        y = 'unrec' if not e2 else 'none' if not m2 else 'built' if m2['hash'] == hs else 'changed'
        if not e and name in b.OWN_REGISTER: x = y   # the page reads its own register (18 Dec 2026); the marks come over with tools/carry-kraj-marks.mjs
        if x != y: fail(name, cid_out, 'snapshot state', x, 'register', y)
        st[x] += 1; per[x].append(cid_out)
        if x == 'changed' and '<div class="chgbox">' not in a and b.change_items(slug).get(cid): fail(name, cid_out, 'changed, no change box')
        if slug.startswith('trains'):
            p = b.rail_parts(s.section(cid)); R = b.rows_of(p['entries']); hd = [b.text_of(z) for z in R[0]]
            old = [(b.text_of(r[0]), b.text_of(r[2]), b.text_of(r[3]), b.text_of(r[4]) if 'Also at' in hd else '') for r in R[1:]]
            t = re.search(r'<table class="st2 rl">[\s\S]*?</table>', a).group(0); al = 'Also at' in t
            got = [tuple(b.text_of(z) for z in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)) for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]]
            got = [(r[0], r[1], r[2], (r[3].replace('–', '') if al else '')) for r in got]
            if got != old: fail(name, cid_out, 'train entries differ')
            rows += len(old)
            for li in p['notes']:
                if b.text_of(li).split('Vehicles: ')[-1] not in b.text_of(a): fail(name, cid_out, 'note lost', b.text_of(li)[:50])
            if b.text_of(p['stations']) not in b.text_of(a): fail(name, cid_out, 'stations lost')
            opt = next((c[2] for g in sp['groups'] for c in g['cards'] if c[1] == cid and len(c) > 2), {})
            if opt.get('lead') and b.text_of(opt['lead']) not in b.text_of(a): fail(name, cid_out, 'lead missing')
        else:
            src_a = s.article(cid)
            if b.thash(nostrip(a)) != s.lines[cid]['hash']: fail(name, cid_out, 'bus card text differs')
            ov = set(re.findall(r'data-v="([^"]+)"', src_a)); nv = set(re.findall(r'data-v="([^"]+)"', a)); veh += len(nv)
            if ov - nv: fail(name, cid_out, 'vehicles lost', ov - nv)
            for sc in re.split(r'<div class="sched"', a)[1:]:
                sname = b.text_of(re.search(r'<h4>([\s\S]*?)</h4>', sc).group(1)).split(' · ')[0].replace('Simutrans line ', '')
                R = b.rows_of(re.search(r'<table class="st2">[\s\S]*?</table>', sc).group(0)); hd = [b.text_of(z) for z in R[0]]
                # every leg a bus carries passengers on (timing points on the way and empty returns are not legs of their own)
                pas = [b.text_of(r[0]).split(' → ')[0] for r in R[1:] if 'timing point' not in b.text_of(r[0]) and 'empty' not in b.text_of(r[-1])]
                lists = [re.sub(r'^[^:]{1,40}: ', '', b.text_of(z)) for z in re.findall(r'<p class="win">Stops: ([\s\S]*?)</p>', sc)]
                n = sum(len(z.split(' – ')) for z in lists); legs += len(pas)
                firsts = {z.split(' – ')[0] for z in lists}
                for l in pas:
                    if l in firsts: continue
                    if (cid, sname, l) in LEG_OK: continue
                    fail(name, cid_out, sname, 'leg without its stop list', l)
                if n >= 256: fail(name, cid_out, n, 'stops')
    linked = set(re.findall(r'href="#([^"]+)"', ''.join(re.findall(r'<h2 id="chg-[^"]+">[\s\S]*?(?=<h2|<p class="sub how"|<div class="grid")', page))))
    for i in per['changed']:
        if i not in linked and '<div class="chgbox">' not in C[i]: fail(name, i, 'changed card on no change list')
    for c in want:
        if c not in seen: fail(name, c, 'missing from the page')
    if len(seen) != len(set(seen)): fail(name, 'a card twice')
    for x in sp['sections']:
        i = x.get('new_id') or x['id']
        if not re.search(rf'<h2[^>]*\sid="{re.escape(i)}"', page): fail(name, 'section missing', i)
    # the plan
    onpage = set()
    for slug, cid in seen:
        if slug.startswith('trains'): continue
        hd = b.text_of(re.search(r'<header>[\s\S]*?</header>', b.src(slug).article(cid)).group(0))
        onpage |= set(re.findall(r'\d{6}', ' '.join(re.findall(r'licence ([\d, ]+)', hd))))
    for l in ST[name]['lines']:
        for k in l['lic']:
            if k not in onpage and k not in COVER[name]: fail(name, 'plan line on no card and not accounted for', k, l['name'])
    # every line with a stop in the okres, every train of another sheet that stops here, every through pair
    sec_text = lambda i: b.text_of(re.search(rf'<h2 id="{i}"[\s\S]*?(?=<h2|<script)', page).group(0))
    named = sec_text('lines'); part = re.search(r'<h2 id="partners"[\s\S]*?</ul>', page).group(0)
    tok = lambda n, t: re.search(rf'(?<![\w/]){re.escape(n)}(?![\w/])', t)
    labs = {b.text_of(b.inner('a', a, 'badge')) for a in C.values()}
    okres_lines = {l for st_, o in SO.items() if o == OKRES[name] for l in SL.get(st_, [])}
    for l in sorted(okres_lines):
        if l.startswith('9') and len(l) == 3: continue                        # night lines: Not modelled on the source sheets
        if l in LINE_NOISE.get(name, ()) or 'l-' + l in C or l in labs: continue
        if not tok({'200390': 'X390'}.get(l, l), named): fail(name, 'okres line on no card and not in Every line', l)
    for sid_, s_ in ST.items():
        if sid_ == name: continue
        for t in s_['trains']:
            if dict(t.get('mix') or []).get(name) and t['key'] not in TRAIN_NOISE:
                for lab_ in TRAIN_ELSE[name].get(t['key']) or [None]:
                    if lab_ is None or lab_ not in named: fail(name, 'train of another sheet not named in Every line', sid_, t['key'], lab_)
    els = next((b.text_of(li) for li in re.findall(r'<li>[\s\S]*?</li>', re.search(r'<h2 id="lines"[\s\S]*?(?=<h2|<script)', page).group(0))
                if b.text_of(li).startswith('Trains elsewhere')), '')
    for x in TRAIN_NOT.get(name, []):
        if tok(x, els): fail(name, 'train named under Trains elsewhere that has no station in the okres', x)
    outside = b.text_of(re.sub(r'<article class="card[\s\S]*?</article>', '', page))
    for x in BAD_TEXT:
        if x in outside: fail(name, 'old or too wide wording outside the cards', x)
    if 'save of 2 Dec 2026' not in b.text_of(re.search(r'<p class="sub how">[\s\S]*?(?=<h2)', page).group(0)): fail(name, 'legend lacks the save')
    for x in TRAIN_NM.get(name, []):
        if x not in sec_text('trains-nm'): fail(name, 'train not modelled item missing', x)
    pairs = collections.defaultdict(lambda: [0, 0])
    for p_ in TP:
        a_, c_ = p_['a'], p_['c']
        if not ({a_, c_} & labs or name in (p_['oa'], p_['oc'])): continue
        k = tuple(sorted((a_, c_))); pairs[k][0 if (a_, c_) == k else 1] += p_['aft']
    lis = [b.text_of(li) for li in re.findall(r'<li>[\s\S]*?</li>', part)]
    for (a_, c_), (n1, n2) in pairs.items():
        if max(n1, n2) >= 2 or n1 + n2 >= 3:
            if not any(tok(a_, t) and tok(c_, t) for t in lis): fail(name, 'through pair not named in Buses that run on', a_, c_, n1, n2)
    # change lists: every source entry for a card of the page is on the page, or the register shows it typed
    shown = set(re.findall(r'href="#([^"]+)"', ''.join(re.findall(r'<h2 id="chg-[^"]+">[\s\S]*?(?=<h2|<p class="sub how"|<div class="grid")', page))))
    for slug, cid in seen:
        h_ = b.src(slug).h2('changes')
        if not h_ or not re.search(rf'(href="#{re.escape(cid)}"|id="chg-{re.escape(cid)}")', h_): continue
        out_id = ('t-' if slug.startswith('trains') else '') + cid
        m3 = ((b.REG.get(slug) or {}).get('lines') or {}).get(cid)
        if out_id in shown or (m3 and m3['hash'] == b.src(slug).lines[cid]['hash']) or (slug, cid) in ENTERED: continue
        fail(name, 'change-list entry on no page list and not typed', slug, cid)
    # wording of the carried sections and leads
    for i in ('unmodelled', 'checks', 'prague', 'lines', 'partners', 'trains-nm'):
        m4 = re.search(rf'<h2 id="{i}"[\s\S]*?(?=<h2|<script)', page)
        if m4 and re.search(r'\(owner,|Step \d', b.text_of(m4.group(0))): fail(name, 'owner quote or method step in section', i)
    if re.search(r'One circuit with|this circuit', page): fail(name, '210 lead calls two lines one circuit')
    if 'Every 0' not in b.text_of(re.search(r'<p class="sub how">[\s\S]*?(?=<h2)', page).group(0)): fail(name, 'legend missing')
    for t in ST[name]['trains']:
        ids = TRAINS[name].get(t['key'])
        if ids is None: fail(name, 'plan train not mapped', t['key'])
        for i in ids or []:
            if ('trains-pid', i) not in seen: fail(name, 'plan train card not here', t['key'], i)
    print(f"{name}: {len(C)} cards ({', '.join(f'{g['id']} {len(g['cards'])}' for g in sp['groups'])}); {rows} train entries, {legs} timed bus legs with stop lists, "
          f"{veh} bus vehicles; built {st['built']}, changed {st['changed']}, not built {st['none']}, not recorded {st['unrec']}")
    for k in ('changed', 'none'): print(f'  {k}:', ' '.join(per[k]))
print('FAILED' if bad else 'all good', bad)
