"""Checks for the PID okres pages (17 Dec 2026), on top of check.py:  python3 kraj/melnicko_check.py melnicko mladoboleslavsko nymbursko
- every card on the page is one the spec names, with the data-src / data-hash of its source (moved cards: the repo index's hash);
- new train cards (@<id>_rail): every typed entry (stop, direction, every, offset, also at) is the part JSON's (local-rail/jr27_<id>.py);
- coach cards: the typed rows are data/melnicko_coaches.json's;
- every card lists its stops both ways, and no Simutrans line has 256 or more schedule entries;
- built / changed / not built per page from the register (repo data/built.json), as the page's script reads it."""
import collections, json, os, re, sys
import build as b
REG = b.REG
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
def cards(page):
    for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page):
        yield m.group(0), b.element(page, m.start(), 'article')
def stops_of(a):
    """per Simutrans line (sched div): the stop lists it gives ("Stops:" of a PID card, "Stations:" of a train card, <ol> of a coach)"""
    out = []
    for s in re.split(r'<div class="sched', a)[1:]:
        t = b.text_of('<div class="sched' + s)
        L = re.findall(r'Stops: (.*?)(?= Buses on | Simutrans line | [^ ]+ → real departures| Window |$)', t)
        if not L:
            st = re.search(r'Stations(?:, in order)?: (.*?)(?: Real workday trains| Vehicles|$)', t)
            if st:
                x = re.sub(r'; and again\.?$', '', st.group(1)); parts = re.split(r'\. Back: |; then ', x)
                L = [re.sub(r', then the same back\.?$', '', p) for p in parts] + ([re.sub(r', then the same back\.?$', '', parts[0])] if 'then the same back' in x else [])
        ol = re.findall(r'<ol>([\s\S]*?)</ol>', s)
        n = sum(len(re.split(r' – ', x)) for x in L) if L else sum(o.count('<li') for o in ol)
        out.append((len(L) or len(ol), n))
    return out
for sid in sys.argv[1:]:
    sp = json.load(open(os.path.join(b.HERE, 'sheets', sid + '.json'), encoding='utf-8'))
    page = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()
    want = {}
    for g in sp['groups']:
        for c in g['cards']:
            want[('t-' if g['mode'] == 'rail' and not c[0].startswith('%') else '') + c[1]] = (c[0], g['mode'], c[2] if len(c) > 2 else {})
    st = collections.Counter(); seen = set(); maxn = (0, '')
    RL = json.load(open(os.path.join(b.HERE, 'data', sid + '_rail.json'), encoding='utf-8')) if os.path.exists(os.path.join(b.HERE, 'data', sid + '_rail.json')) else {'lines': []}
    PE = {l['id']: l for l in RL['lines']}
    CO = json.load(open(os.path.join(b.HERE, 'data', sid + '_coaches.json'), encoding='utf-8')) if os.path.exists(os.path.join(b.HERE, 'data', sid + '_coaches.json')) else {}
    for head, a in cards(page):
        cid = re.search(r'\bid="([^"]+)"', head).group(1); seen.add(cid)
        if cid not in want: fail(sid, cid, 'card not in the spec'); continue
        slug, mode, opt = want[cid]
        src = re.search(r'data-src="([^"]+)"', head).group(1); hs = re.search(r'data-hash="([^"]+)"', head).group(1)
        if not slug.startswith(('@', '%')):
            if src != f'{slug}#{cid[2:] if mode == "rail" else cid}': fail(sid, cid, 'data-src', src)
            if hs != {l['id']: l for l in b.IDX[slug]['lines']}[cid[2:] if mode == 'rail' else cid]['hash']: fail(sid, cid, 'data-hash differs from the index')
        e = REG.get(src.split('#')[0]); m = e and (e.get('lines') or {}).get(src.split('#')[1])
        st['none' if not m else 'built' if m['hash'] == hs else 'changed'] += 1
        if slug.startswith('@') and mode == 'rail':
            L = PE[cid[2:]]
            t = re.search(r'<table class="st2 rl">[\s\S]*?</table>', a).group(0)
            got, d = [], None
            for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', t)[1:]:
                c = [b.text_of(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)]
                if len(c) == 1: d = c[0].lstrip('→ ').strip(); continue
                got.append((c[0], 'towards ' + d, c[1], c[2], c[3].replace('–', '').strip() if len(c) > 4 else ''))
            exp = [(x['stop'], x['dir'], str(L['every']), str(x['off']), ', '.join(map(str, x['also']))) for x in L['entries']]
            if got != exp: fail(sid, cid, 'train entries', got, exp)
            if f'<b>{L["vehicles"]}</b>' not in a: fail(sid, cid, 'vehicle count')
        if opt.get('coach'):
            x = CO[opt['coach']]
            vals = re.findall(r'<td class="n sv">(\d+)</td><td class="n"><span class="sv">(\d+)</span>', a)
            if [(int(v), int(o)) for v, o in vals] != [(480, s_[0]) for s_ in x['typed']]: fail(sid, cid, 'coach values', vals, x['typed'])
        for k, (nl, n) in enumerate(stops_of(a)):
            if nl < 1: fail(sid, cid, f'Simutrans line {k + 1}: no stop list')
            if n >= 256: fail(sid, cid, f'Simutrans line {k + 1}: {n} schedule entries')
            if n > maxn[0]: maxn = (n, cid)
    if set(want) - seen: fail(sid, 'cards missing', set(want) - seen)
    print(sid, len(seen), 'cards;', dict(st), '; longest stop list', maxn)
# new train cards against the save, leg by leg (review 17 Dec: build_trains.save_check compares stop sets and misses a stop that one
# direction lacks, Staré Místo u Jičína on Os061/1's way back): every stop one leg of the card has and the save's leg lacks, or the other
# way, must be named on the page's change list or Trains: to check
import melnicko_rail_game as rg  # noqa: E402  (PER: which save lines each new card stands for; bt: the save export)
bt = rg.bt
def save_legs(lids, starts):
    """the save lines' passenger stops, each line cut into legs at the card's leg ends, lines in the given order"""
    out = []
    for lid in lids:
        seq = [r['stop'] for r in bt.SAVE_ENT.get(str(lid), []) if not r['stop'].startswith('[')
               and not re.search(r'odstav|ONJ|skupina|depo|vlečk|\bdepot\b|^Praha-Malešice', r['stop'], re.I)]
        # the depot cut out leaves the same station twice in a row (R43: Praha hl. n. before and after the empty run): one stop, not a leg
        seq = [x for i, x in enumerate(seq) if i == 0 or bt.norms(x) != bt.norms(seq[i - 1])]
        if len(seq) > 1 and bt.norms(seq[-1]) == bt.norms(seq[0]): seq = seq[:-1]
        ends = [i for i, x in enumerate(seq) if any(bt.norm(n) in bt.norms(x) for n in starts)]
        if not ends: fail('save line', lid, 'no leg end of the card'); continue
        seq = seq[ends[0]:] + seq[:ends[0]] + [seq[ends[0]]]; ends = [i - ends[0] for i in ends] + [len(seq) - 1]
        out += [seq[a_:b_ + 1] for a_, b_ in zip(ends, ends[1:]) if b_ > a_]
    return out
for sid in sys.argv[1:]:
    if sid not in rg.PER: continue
    part = json.load(open(os.path.join(b.HERE, 'data', sid + '_rail.json'), encoding='utf-8'))
    secs = json.load(open(os.path.join(b.HERE, 'data', sid + '_sections.json'), encoding='utf-8'))
    # each item (<li>, nested items included) of the page's own sections, as text: a stop counts as named only in an item that also names
    # the card and the leg's direction (review 17 Dec: the name anywhere in the sections proved nothing)
    _top = ''.join(x['html'] for x in secs['top']); items = []
    for m_ in re.finditer(r'<li\b', _top):
        d_, j_ = 0, m_.start()
        for t_ in re.finditer(r'<(/?)li\b[^>]*>', _top[m_.start():]):
            d_ += -1 if t_.group(1) else 1
            if d_ == 0: j_ = m_.start() + t_.end(); break
        items.append(b.text_of(_top[m_.start():j_]))
    names = {l['id']: l['name'] for l in part['lines']}
    cs = bt.cards(part['areas_html'])
    for cid, lids in rg.PER[sid]['save'].items():
        legs = bt.stop_legs(cs[cid]['stations'])
        sl = save_legs(lids, {l[0] for l in legs} | {l[-1] for l in legs})
        if len(sl) != len(legs): fail(sid, cid, f'{len(legs)} legs on the card, {len(sl)} in the save'); continue
        for k, (cl, sv) in enumerate(zip(legs, sl)):
            if bt.norm(cl[0]) not in bt.norms(sv[0]): fail(sid, cid, f'leg {k + 1}: card from {cl[0]}, save from {sv[0]}'); continue
            only_card = [n for n in cl if not any(bt.norm(n) in bt.norms(x) for x in sv)]
            only_save = [x.split(' [')[0].split(' (')[0].split(' <')[0].split(' / ')[0].strip() for x in sv if not any(bt.norm(n) in bt.norms(x) for n in cl)]
            for n, what in [(n, 'card only') for n in only_card] + [(n, 'save only') for n in only_save]:
                ok = any(n in it and re.search(rf'(?<![\w-]){re.escape(names[cid])}(?![\w-])', it) and cl[-1] in it for it in items)
                print(f'  {sid} {cid} leg {k + 1} ({cl[0]} → {cl[-1]}): {n} {what}', '(on the change list / to check)' if ok else '')
                if not ok: fail(sid, cid, f'leg {k + 1}: {n} ({what}) not named on the page')
print('FAILED' if bad else 'all good', bad)
