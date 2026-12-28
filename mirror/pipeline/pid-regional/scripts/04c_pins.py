"""After the last 04_vehicles run: put 4544 on 355 (Praha-západ, built) in place of 04's pick. python3 -I scripts/04c_pins.py <pid-regional dir>   (after every 04_vehicles, then 05b, 06, 07)
Why by hand: 04 reads the 2 Nov polls and has no pin; the 15 Dec poll (pid-regional/data/raw/live/2026-12-15/polls.jsonl) has 4544 (SOR BN 12, Řepy)
on 355 from 4:57 to 22:12 and on no other line, on no page; 4534 (published on 355) ran 161 / 312 from 14:11 to 18:49 (Praha: buses), and 04's
pick 4141 ran 326 / 327 / 331. 355 is built, so the owner types this bus: it must be the real one. FRAGILE: the next 04 run undoes it; rerun this
after every 04 (then 05b, 06, 07)."""
import json, os, sys
H = sys.argv[1]


def pin_north_first():
    """North (18 Dec 2026), run before the other pins: the new run-on lines of Mělnicko, Mladoboleslavsko and Nymbursko (not built) take
    their 04 picks "a free <operator> bus" before the other oblasti's lines do (04 goes oblast by oblast). Where such a pick is a bus another
    pin puts elsewhere (9406: west's 640 Beroun), it is swapped for the real bus of the run on the live map of 15 Dec if that bus is on no
    page, else for a free bus of the same operator that ran the oblast's lines that day (on no page). Not built: no change list."""
    import collections
    REAL = {'466 + 646': '8088', '480 + 482': '1531', '693 + 695 + 696': '1359', '697 + 693': '1364', '697 + 693 Libovice': '1365', '668 + 690': '1362',
            '315 + 738': '8549', '712 + 732': '9606', '731 + 712': '9606', '732 + 737': '9590', '714 Sobotka + 736': '1814', '736 + 714': '9513',
            '736 + 714 Dolní Bousov': '9762', '739 + 714': '9087', '739 + 736': '9062', '726 + 766': '9423', '733 + 345': '8621',
            '734 + 733 + 345': '8662', '735 + 585': '7013', '463 + 541': '9822', '497 + 897': '8556', '497 Kamenné Zboží + 897': '8565'}
    PINNED = {'9406', '1251', '1264', '8371', '4544', '7838', '7898', '7834', '7510', '9913', '9908', '7859', '8025', '8020', '8213', '8275',
              '1364', '1366', '8202', '8980'}
    R = {}; cnt = collections.Counter()
    for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
        if os.path.exists(q):
            R[o] = json.load(open(q, encoding='utf-8'))
            for ss in R[o]['lines'].values():
                for x in ss:
                    for b in x['seen'] + x['designed']: cnt[b['num']] += 1
    live = {}; ran = collections.defaultdict(set)
    for ln in open(os.path.join(H, 'data', 'raw', 'live', '2026-12-15', 'vehicles.jsonl'), encoding='utf-8'):
        d = json.loads(ln); v = str(d['vehicle']); live.setdefault(v, d); ran[v].add(d.get('seen_route', ''))
    for o in ('melnicko', 'mladoboleslavsko', 'nymbursko'):
        mine = set(R[o]['lines']); changed = False
        for L, ss in R[o]['lines'].items():
            for s in ss:
                if s['name'] not in REAL: continue
                for b in list(s['designed']):
                    if b['num'] not in PINNED: continue
                    new = REAL[s['name']] if not cnt[REAL[s['name']]] and REAL[s['name']] in live else None
                    if not new:
                        c_ = sorted(v for v, d in live.items() if not cnt[v] and v not in PINNED and d.get('operator') == b['operator'] and ran[v] & mine)
                        new = c_[0] if c_ else None
                    if not new: print(f"{s['name']}: {b['num']} is pinned elsewhere and no free bus found; left"); continue
                    d = live[new]
                    nb = dict(b, num=new, type=d.get('type', b['type']), full=d.get('type', b['full']), car_id=d.get('car_id', ''), course=d.get('course', ''),
                              note='', why=('designed: ran this round on the PID live map of Tue 15 Dec 2026, on no other page' if new == REAL[s['name']] else
                                            f"designed: a free {d.get('operator')} bus that ran this oblast's lines on 15 Dec 2026, on no page"))
                    s['designed'] = [nb if x['num'] == b['num'] else x for x in s['designed']]
                    cnt[b['num']] -= 1; cnt[new] += 1; changed = True
                    for ss2 in R[o]['lines'].values():
                        for x in ss2:
                            for y in x.get('not_needed', []):
                                if y['num'] == b['num'] and y.get('elsewhere', '').endswith(s['name']): y.pop('elsewhere', None)
                    print(f"{s['name']}: {b['num']} -> {new} (the other bus is pinned elsewhere)")
        if changed:
            json.dump(R[o], open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_north_first()


def pin_north_restore():
    """North (18 Dec 2026), run before the other pins: 04 hands out "a free <operator> bus" oblast by oblast, so the north's new run-on lines
    (not built) took ARRIVA / ČSAD picks that the later oblasti's lines had before (all of them designed picks of lines that are not built), and
    464 + 466 took 691's 7983. Each such line gets its earlier bus back, by swapping it with the bus 04 gave it instead (the north line takes
    that one). Guarded: a line or bus not where expected is left and printed."""
    WANT = [('praha-zapad', '309', '419 + 309', '9771', "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30"),
            ('praha-zapad', '309', '419 + 309', '9602', 'designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day, not on any line 15:30–17:30'),
            ('pribramsko', '472', '393 Březnice', '9766', "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30"),
            ('pribramsko', '472', '393 Březnice', '9831', "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30"),
            ('pribramsko', '503', '505 + 503', '9856', "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30"),
            ('praha-zapad', '664', '419 + 664', '9611', 'designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day, not on any line 13:00–15:00'),
            ('pribramsko', '521', '495 + 521', '9531', 'designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day, not on any line 15:30–17:30'),
            ('melnicko', '691', '691', '7983', "seen on 692 at 19:00, free in this line's window 15:30–17:30")]
    NEWL = {'466 + 646', '464 + 466', '480 + 482', '693 + 695 + 696', '697 + 693', '697 + 693 Libovice', '668 + 690', '315 + 738', '712 + 732',
            '731 + 712', '732 + 737', '714 Sobotka + 736', '736 + 714', '736 + 714 Dolní Bousov', '739 + 714', '739 + 736', '726 + 766', '733 + 345',
            '734 + 733 + 345', '735 + 585', '463 + 541', '497 + 897', '497 Kamenné Zboží + 897'}
    R = {}
    for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
        if os.path.exists(q): R[o] = json.load(open(q, encoding='utf-8'))
    def holder(num):
        for o, r in R.items():
            for L, ss in r['lines'].items():
                for x in ss:
                    for k in ('seen', 'designed'):
                        if any(b['num'] == num for b in x[k]): return o, x, k
    dirty = set(); moved = {}
    for o, L, name, num, why in WANT:
        v = next((x for x in R.get(o, {}).get('lines', {}).get(L, []) if x['name'] == name), None)
        if not v: print(f'{name}: not there; not restored'); continue
        if any(b['num'] == num for b in v['seen'] + v['designed']): continue
        wanted = {w[3] for w in WANT if w[2] == name}
        extra = [b for b in v['designed'] if b['num'] not in wanted]
        h = holder(num)
        if not extra: print(f'{name}: no other bus to give back for {num}; not restored'); continue
        if h and not (h[1]['name'] in NEWL or any(w[2] == h[1]['name'] for w in WANT)):
            print(f'{name}: {num} is on {h[0]} {h[1]["name"]}; not restored'); continue
        e = extra[-1]
        if h:
            ho, hx, hk = h; hb = next(b for b in hx[hk] if b['num'] == num)
            hx[hk] = [dict(e, why=hb.get('why', e.get('why', ''))) if b['num'] == num else b for b in hx[hk]]
            moved[e['num']] = f"{ho} {hx['name']}"; dirty.add(ho)
            nb = dict({k: w for k, w in hb.items() if k not in ('dist', 'seen')}, why=why)
        else:
            print(f'{name}: {num} is free; not restored (no record)'); continue
        v['designed'] = [nb if b['num'] == e['num'] else b for b in v['designed']]
        moved[num] = f'{o} {name}'; dirty.add(o)
        print(f'{name}: {num} back (it was on {ho} {hx["name"]}, which takes {e["num"]})')
    for o in dirty | set(R):
        ch = False
        for ss in R[o]['lines'].values():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] in moved and y.get('elsewhere') and y['elsewhere'] != moved[y['num']]: y['elsewhere'] = moved[y['num']]; ch = True
        if ch or o in dirty:
            json.dump(R[o], open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_north_restore()


def pin_north():
    """North (18 Dec 2026, run-on lines and the open items of the north check; Mělnicko, not built: no change list). 04 reads the 2 Nov polls; these
    buses come from the 15 Dec poll (data/raw/live/2026-12-15). Each pin checks first that the bus is counted on no line of any page.
    (1) 697 + 693 and 697 + 693 Libovice (new, 04 left both short): 1364 ran 697 13:15 / 14:15 and 693 15:02 / 15:45 that day (counted nowhere);
        the 1365 of the second round is counted on 693 + 695 + 696, so a free bus of the same Kokořínský SOK pool and type takes it: 1366
        (ROŠERO First FCLLI XL, ran 689 / 696 at noon).
    (2) 349 + 369: 8209 (counted, but not on the 15 Dec poll) out, 8202 in (Crossway LE LINE 14,5M like it; ran 349 / 369 13:40-18:19, on no page).
    (3) 316: 8948 out (it ran 324 / 627 on Kladensko; the west designer counts it there), 8980 in (SOR NB 18, the same type; ran 316 all afternoon
        of 15 Dec, 13:20-19:15, on no page)."""
    q = os.path.join(H, 'oblasti', 'melnicko', 'data', 'derived', 'roster.json'); R = json.load(open(q, encoding='utf-8'))
    def counted(num):
        out = []
        for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
            p = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
            if not os.path.exists(p): continue
            for L, ss in json.load(open(p, encoding='utf-8'))['lines'].items():
                for x in ss:
                    if any(b['num'] == num for b in x['seen'] + x['designed']): out.append(f"{o} {x['name']}")
        return out
    def live(num):
        p = os.path.join(H, 'data', 'raw', 'live', '2026-12-15', 'vehicles.jsonl')
        for ln in open(p, encoding='utf-8'):
            d = json.loads(ln)
            if str(d['vehicle']) == num: return d
    def rec(num, tpl):
        for ss in R['lines'].values():
            for x in ss:
                for b in x['seen'] + x['designed'] + x.get('not_needed', []):
                    if b['num'] == num: return {k: v for k, v in b.items() if k not in ('elsewhere', 'seen', 'dist', 'why', 'note')}
        for ss in R['lines'].values():
            for x in ss:
                for b in x['seen'] + x['designed'] + x.get('not_needed', []):
                    if b['num'] == tpl:
                        v = live(num) or {}
                        return dict({k: w for k, w in b.items() if k not in ('elsewhere', 'seen', 'dist', 'why', 'note')}, num=num,
                                    type=v.get('type', b['type']), full=v.get('type', b['full']), car_id=v.get('car_id', ''), course=v.get('course', ''))
    def line(L, name):
        try: return next(x for x in R['lines'][L] if x['name'] == name)
        except (KeyError, StopIteration): return None
    changed = False
    for L, name, num, tpl, why in (
            ('697', '697 + 693', '1364', '1359', 'designed: ran this round on the PID live map of Tue 15 Dec 2026 (697 13:15, 14:15; 693 15:02, 15:45), on no other page'),
            ('697', '697 + 693 Libovice', '1366', '1365', 'designed: a free Kokořínský SOK bus of the real bus\'s type (1365 ran this round on 15 Dec and is counted on 693 + 695 + 696); 1366 ran 689 / 696 at noon that day')):
        s = line(L, name)
        if not s: print(f'{name}: not there; nothing pinned'); continue
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); continue
        if len(s['seen']) + len(s['designed']) >= s['need']: print(f'{name}: no bus missing; {num} not pinned'); continue
        if counted(num): print(f'{name}: {num} is counted on {counted(num)}; not pinned'); continue
        s['designed'].append(dict(rec(num, tpl), note='', why=why)); R['totals']['designed'] += 1; changed = True
        print(f'{name}: {num} in (was short)')
    for L, name, out, num, tpl, why in (
            ('349', '349', '8209', '8202', '8209', 'designed: ran 349 and the 369 stream 13:40-18:19 on the PID live map of Tue 15 Dec 2026, on no other page (8209 was not seen that day)'),
            ('316', '316', '8948', '8980', '8948', 'designed: ran 316 all afternoon on the PID live map of Tue 15 Dec 2026 (13:20-19:15), on no other page (8948 ran 324 / 627 on Kladensko)')):
        s = line(L, name)
        if not s: print(f'{name}: not there; nothing swapped'); continue
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); continue
        if not any(b['num'] == out for b in s['seen'] + s['designed']): print(f'{name}: {out} not there; nothing swapped'); continue
        if counted(num): print(f'{name}: {num} is counted on {counted(num)}; not swapped'); continue
        b = dict(rec(num, tpl), note='', why=why)
        kind = 'seen' if any(x['num'] == out for x in s['seen']) else 'designed'
        s[kind] = [x for x in s[kind] if x['num'] != out]; s['designed'].append(b)
        if kind == 'seen': R['totals']['seen'] -= 1; R['totals']['designed'] += 1
        s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num]
        for ss in R['lines'].values():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] == num: y['elsewhere'] = f'melnicko {name}'
        changed = True; print(f'{name}: {out} -> {num}')
    if changed: json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_north()

def pin_355():
    p = os.path.join(H, 'oblasti', 'praha-zapad', 'data', 'derived', 'roster.json'); R = json.load(open(p, encoding='utf-8'))
    s = next(x for x in R['lines']['355'] if x['name'] == '355')
    nums = [b['num'] for b in s['seen']] + [b['num'] for b in s['designed']]
    if '4544' in nums: print('355: 4544 already there'); return
    tpl = next(b for b in s['seen'] if b['type'] == 'SOR BN 12')
    bus = dict(num='4544', operator=tpl['operator'], type='SOR BN 12', full='SOR BN 12', len='12 m', paint='schéma PID, červeno-bílo-modrá', garage='Řepy',
               course='#4544 na 355/1', car_id='76060', pak=dict(tpl['pak']), note='',
               why='designed: the bus on 355 all day on the PID live map of Tue 15 Dec 2026 (4:57–22:12), on no other page')
    out = [b for b in s['designed'] if b['num'] not in ('4534',)]
    assert len(s['seen']) + len(out) == s['need'] and len(out) == 1, (s['need'], [b['num'] for b in out])
    print('355: designed', out[0]['num'], '->', '4544'); s['designed'] = [bus]
    json.dump(R, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def pin_369():
    """Mělnicko card 369 (north fix, 18 Dec 2026): 04 keeps the card's published buses in its own order. 8213 (Iveco Crossway LE LINE 14,5M,
    seen on 369 16:45 from Ládví, a stream trip of 349 + 369; a 349 course bus on 2 Nov) goes to 349 + 369, and 8275 (MAN Lion's City 18C, seen
    on 369 16:30 from Ládví) to 369, where they ran. Not built: no change list."""
    p = os.path.join(H, 'oblasti', 'melnicko', 'data', 'derived', 'roster.json'); R = json.load(open(p, encoding='utf-8'))
    try:
        a = next(x for x in R['lines']['369'] if x['name'] == '369'); j = next(x for x in R['lines']['369'] if x['name'] == '349 + 369')
    except (KeyError, StopIteration):
        print('369: card 369 has no lines 369 and 349 + 369; nothing swapped (drop or adapt pin_369)'); return
    if any(b['num'] == '8213' for b in j['seen']) and any(b['num'] == '8275' for b in a['seen']): print('369: 8213 / 8275 already placed'); return
    try:
        b13 = next(b for b in a['seen'] if b['num'] == '8213'); next(b for b in j['designed'] if b['num'] == '8275')
        n75 = next(b for b in a['not_needed'] if b['num'] == '8275'); n13 = next(b for b in j['not_needed'] if b['num'] == '8213')
    except StopIteration:
        print('369: 04 placed 8213 / 8275 differently; nothing swapped (look at card 369 and drop or adapt pin_369)'); return
    a['seen'] = [b for b in a['seen'] if b['num'] != '8213'] + [dict({k: v for k, v in n75.items() if k != 'elsewhere'}, dist=0)]
    a['not_needed'] = [b for b in a['not_needed'] if b['num'] != '8275'] + [dict(n13, elsewhere='melnicko 349 + 369')]
    j['seen'] = j['seen'] + [dict(b13, dist=0)]
    j['designed'] = [b for b in j['designed'] if b['num'] != '8275']
    j['not_needed'] = [b for b in j['not_needed'] if b['num'] != '8213'] + [dict(n75, elsewhere='melnicko 369')]
    assert len(a['seen']) + len(a['designed']) == a['need'] and len(j['seen']) + len(j['designed']) == j['need']
    R['totals']['seen'] += 1; R['totals']['designed'] -= 1
    json.dump(R, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('369: 8213 -> 349 + 369, 8275 -> 369')

def pin_303():
    """Praha-východ card 303 (east fix, 18 Dec 2026): 344's trips are now typed on 303 Nehvizdy, so 344's published buses 8025 and 8020 go there
    (bus-sheets.md: a published bus goes with its trips; 04 moves it only within its own PID line's Simutrans lines, and 344 has none). Out: the
    designed 8071 (on 354 all afternoon on the 15 Dec live map) and 8063 (04's later pick; like 8073, which stays, a 2 Nov bus on a :03 slot that
    ran 303 and 344 on 15 Dec). 1011 (344's third published bus) stays. 8025 / 8020 go in as 04 lists a published bus moved to its line's other
    Simutrans line (designed, "kept from the published sheet, where it ran 344"): their 2 Nov evidence is on line 303's minutes. Not built: no change list."""
    p = os.path.join(H, 'oblasti', 'praha-vychod', 'data', 'derived', 'roster.json'); R = json.load(open(p, encoding='utf-8'))
    # c-east, 18 Dec 2026 (evening): 303 and 344 are apart again (switching at Černý Most; joined 8 buses, apart 7). 344 has its own
    # Simutrans line, where 04 puts 344's published buses 8025, 8020 and 1011 itself: nothing to pin.
    s = next((x for x in R['lines'].get('303', []) if x['name'] == '303 Nehvizdy'), None); m = next((x for x in R['lines'].get('303', []) if x['name'] == '303'), None)
    if s is None or m is None: print('303 Nehvizdy: not on card 303 (303 and 344 apart); nothing to pin'); return
    have = [b['num'] for b in s['seen']] + [b['num'] for b in s['designed']]
    if '8025' in have and '8020' in have: print('303 Nehvizdy: 8025 / 8020 already there'); return
    try:
        b25 = next(b for b in m['not_needed'] if b['num'] == '8025'); b20 = next(b for b in m['not_needed'] if b['num'] == '8020')
        o71 = next(b for b in s['designed'] if b['num'] == '8071'); o63 = next(b for b in s['seen'] if b['num'] == '8063')
    except StopIteration:
        print('303 Nehvizdy: 04 placed 8025 / 8020 / 8071 / 8063 differently; nothing swapped (look at card 303 and adapt pin_303)'); return
    if any(b['num'] in ('8025', '8020') for x in R['lines'].values() for y in x for b in y['seen'] + y['designed']):
        print('303 Nehvizdy: 8025 or 8020 is already on another line; nothing swapped'); return
    keep = lambda b: dict({k: v for k, v in b.items() if k not in ('elsewhere', 'seen', 'dist', 'note')}, note='',
                          why="kept from the published sheet, where it ran 344: 344's trips are typed on 303 Nehvizdy now")
    s['seen'] = [b for b in s['seen'] if b['num'] != '8063']
    s['designed'] = [b for b in s['designed'] if b['num'] != '8071'] + [keep(b25), keep(b20)]
    s['not_needed'] = [b for b in s['not_needed'] if b['num'] not in ('8025', '8020', '8063', '8071')] + [o63]
    m['not_needed'] = [dict(b, elsewhere='praha-vychod 303 Nehvizdy') if b['num'] in ('8025', '8020') else b for b in m['not_needed']]
    assert len(s['seen']) + len(s['designed']) == s['need'], (s['need'], [b['num'] for b in s['seen'] + s['designed']])
    R['totals']['seen'] -= 1; R['totals']['designed'] += 1
    json.dump(R, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('303 Nehvizdy: 8025, 8020 in; 8063, 8071 out')

pin_303()

def pin_west():
    """West fix 2 (18 Dec 2026): the joint lines of Kladensko, Rakovnicko and Berounsko were designed from the live map of Tue 15 Dec
    2026; 04 reads the 2 Nov polls. A bus seen on the joint round on 15 Dec and counted on no page goes on the line in place of a
    designed pick or a missing bus (one bus, one sheet: each is checked free first). Not built: no change list."""
    def load(o):
        p = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'); return p, json.load(open(p, encoding='utf-8'))
    def counted(num):
        out = []
        for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
            q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
            if not os.path.exists(q): continue
            for L, ss in json.load(open(q, encoding='utf-8'))['lines'].items():
                for x in ss:
                    if any(b['num'] == num for b in x['seen'] + x['designed']): out.append(f"{o} {x['name']}")
        return out
    def info(R, num):
        for ss in R['lines'].values():
            for x in ss:
                for b in x.get('not_needed', []) + x['seen'] + x['designed']:
                    if b['num'] == num: return {k: v for k, v in b.items() if k not in ('elsewhere', 'seen', 'dist', 'why')}
    def mark(R, num, where):
        for ss in R['lines'].values():
            for x in ss:
                for b in x.get('not_needed', []):
                    if b['num'] == num: b['elsewhere'] = where
    def put(o, L, name, num, why, out=None):
        p, R = load(o); s = next(x for x in R['lines'][L] if x['name'] == name)
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); return
        c = counted(num)
        if any(x != f'{o} {name}' for x in c): print(f'{name}: {num} is counted on {c}; not pinned'); return
        b = info(R, num)
        if not b: print(f'{name}: {num} not in the {o} roster; not pinned'); return
        b = dict(b, why=why)
        if out:
            if not any(x['num'] == out for x in s['designed']): print(f'{name}: designed {out} not there; not pinned'); return
            s['designed'] = [x for x in s['designed'] if x['num'] != out] + [b]
        else:
            if len(s['seen']) + len(s['designed']) >= s['need']: print(f'{name}: no bus missing; {num} not pinned'); return
            s['designed'].append(b); R['totals']['designed'] += 1
        s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num]
        mark(R, num, f'{o} {name}')
        json.dump(R, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{name}: {num} in' + (f' for {out}' if out else ' (was short)'))
    put('kladensko', '103399', 'X399', '1251', 'designed: on X399 on the PID live map of Tue 15 Dec 2026 until its 17:42 arrival, then on 330 from 17:55 (the X399 → 330 run-on named on this card)')
    put('kladensko', '103399', 'X399', '1264', 'designed: ran X399 17:35 on the PID live map of Tue 15 Dec 2026 (after 399 16:55; north, 18 Dec: 399 and X399 apart), on no other line')

pin_west()

def pin_west2():
    """West, 18 Dec 2026 (PID block run-ons as joint lines). 04 reads the 2 Nov polls; the joint lines are single real rounds of Tue 15 Dec 2026.
    place(): the bus that ran the round on 15 Dec goes on the line; the line's designed pick (or its last seen bus) takes the bus's old place, so no
    bus is on two lines. fill(): a line 04 left short gets a free bus of the line's operator and type (seen that day, counted nowhere). 8948 (ran
    324 + 627's 17:05 round on 15 Dec) leaves Mělnicko 316, where 8980 (on 316 all afternoon on 15 Dec, counted nowhere) takes its place: the 316
    side is the north area's (cross edit). Not built: no change list."""
    import glob
    def R_(o):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'); return q, json.load(open(q, encoding='utf-8'))
    def sv(q, R):
        R['totals']['seen'] = sum(len(x['seen']) for ss in R['lines'].values() for x in ss)
        R['totals']['designed'] = sum(len(x['designed']) for ss in R['lines'].values() for x in ss)
        json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    obl = sorted(x for x in os.listdir(os.path.join(H, 'oblasti')) if os.path.exists(os.path.join(H, 'oblasti', x, 'data', 'derived', 'roster.json')))
    def where(num):
        for o in obl:
            q, R = R_(o)
            for L, ss in R['lines'].items():
                for x in ss:
                    for k in ('seen', 'designed'):
                        if any(b['num'] == num for b in x[k]): return o, L, x['name'], k
    def info(num):
        for o in obl:
            q, R = R_(o)
            for ss in R['lines'].values():
                for x in ss:
                    for b in x['seen'] + x['designed'] + x.get('not_needed', []):
                        if b['num'] == num: return {k: v for k, v in b.items() if k not in ('elsewhere', 'seen', 'dist', 'why')}
    def line(R, L, name):
        return next((x for x in R['lines'].get(L, []) if x['name'] == name), None)
    def place(o, L, name, num, why):
        q, R = R_(o); s = line(R, L, name)
        if s is None: print(f'{name}: no such line; {num} not placed'); return
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); return
        b = info(num)
        if not b: print(f'{name}: {num} in no roster; not placed'); return
        pool = [x for x in s['designed'] if x['num'] not in PLACED] or [x for x in s['seen'] if x['num'] not in PLACED]
        vic = pool[-1:]
        w = where(num)
        if vic:
            v = vic[0]
            for k in ('seen', 'designed'): s[k] = [x for x in s[k] if x['num'] != v['num']]
        s['designed'].append(dict(b, why=why)); s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num]
        sv(q, R)
        if w and w[0] != o:      # another area's line: the bus leaves it; its replacement is that area's (cross edit)
            o2, L2, n2, k2 = w; q2, R2 = R_(o2); t = line(R2, L2, n2)
            t[k2] = [x for x in t[k2] if x['num'] != num]; sv(q2, R2)
            if vic:
                q, R = R_(o); s = line(R, L, name); s.setdefault('not_needed', []).append({k: x for k, x in vic[0].items() if k not in ('why',)}); sv(q, R)
        elif w:
            o2, L2, n2, k2 = w; q2, R2 = R_(o2); t = line(R2, L2, n2)
            t[k2] = [x for x in t[k2] if x['num'] != num]
            if vic:
                vv = {k: x for k, x in vic[0].items() if k not in ('seen', 'dist', 'why')}
                t['designed'].append(dict(vv, why=f'designed: a free bus of the line\'s operator (on {name} in the first pick; {num} ran that line\'s round on 15 Dec 2026)'))
            sv(q2, R2)
        elif vic:
            q, R = R_(o); s = line(R, L, name); s.setdefault('not_needed', []).append({k: x for k, x in vic[0].items() if k not in ('why',)}); sv(q, R)
        PLACED.add(num)
        print(f'{name}: {num} in' + (f', {vic[0]["num"]} to its place ({w[2] if w and w[0] == o else "spare"})' if vic else ''))
    def fill(o, L, name, num, why, tpl=None):
        q, R = R_(o); s = line(R, L, name)
        if s is None: print(f'{name}: no such line'); return
        if len(s['seen']) + len(s['designed']) >= s['need']: print(f'{name}: no bus missing; {num} not pinned'); return
        if where(num): print(f'{name}: {num} is counted on {where(num)}; not pinned'); return
        b = info(num)
        if not b and tpl:
            t = info(tpl); V = {}
            for ln in open(os.path.join(H, 'data', 'raw', 'live', '2026-12-15', 'vehicles.jsonl'), encoding='utf-8'):
                r = json.loads(ln)
                if str(r['vehicle']) == num: V = r; break
            if t and V: b = dict(t, num=num, course=V.get('course', ''), car_id=V.get('car_id', ''), note='')
        if not b: print(f'{name}: {num} in no roster; not pinned'); return
        s['designed'].append(dict(b, why=why)); sv(q, R); print(f'{name}: {num} in (was short)')
    D15 = 'the PID live map of Tue 15 Dec 2026'
    PLACED = set()
    before = {}
    for o in obl:
        q, R = R_(o)
        for L, ss in R['lines'].items():
            for x in ss:
                for b in x['seen'] + x['designed']: before[b['num']] = (o, L)
    # card 305: the buses that ran its rounds on 15 Dec (the 2 Nov evidence of 8392 / 8351 no longer fits these lines)
    # 19 Dec 2026 (owner: a split join never drops a real trip): card 305 is joined again as before 18 Dec evening
    place('rakovnicko', '305', '304 + 305 + 404 Kukulova', '8355', f'designed: ran this round on {D15} (304 12:10, 304 13:40, 305 14:05, 305 17:30, 404 20:00)')
    place('rakovnicko', '305', '304 + 305 + 404', '8345', f'designed: ran this round on {D15} (304 13:50, 305 15:05, 305 18:30, 404 21:40)')
    place('rakovnicko', '305', '576 + 575 + 577 + 304 + 305 + 404', '8387', f'designed: ran this round on {D15} (576 13:30, 575 13:53, 577 14:45, 304 15:18, 305 16:05, 305 19:30, 404 22:40)')
    fill('rakovnicko', '305', '576 + 575 + 577 + 304 + 305 + 404', '8347', f'designed: a free Transdev Střední Čechy bus on {D15} (ran 305 10:05 and 14:30, 404 17:10)')
    place('rakovnicko', '305', '304 + 305', '8409', f'designed: ran this round on {D15} (305 12:05 from Zličín, after the 304 from Kukulova 11:40)')
    place('rakovnicko', '305', '305', '8349', f'designed: ran 305 13:05 and 16:30 on {D15}')
    place('rakovnicko', '305', '305', '8407', f'designed: ran 305 18:05 on {D15} (in from Kadaň as 415, home at 23:09 to Hořovičky)')
    place('rakovnicko', '304', '304 + 404', '8371', f'designed: ran this line\'s 14:10 round on {D15} (304 14:10, 304 15:45, 404 16:10)')
    place('rakovnicko', '304', '304 + 404 Kralovice', '8408', f'designed: ran this round on {D15} (304 16:00, 304 17:18, 404 17:40, 404 19:40)')
    place('berounsko', '640', '640 Beroun Hostomice', '9406', f'designed: ran this round on {D15} (641 16:20, 641 18:07, 640 18:28)')
    place('berounsko', '640', '640 Beroun', '9600', f'designed: ran this round on {D15} (641 14:20, 641 16:07, 640 16:28, 640 17:31)')
    place('berounsko', '640', '640 Beroun + 526', '9449', f'designed: ran this round on {D15} (641 12:50, 641 14:07, 640 14:43, 640 15:31, 526 16:15)')
    place('rakovnicko', '304', '404 + 304', '8402', f'designed: ran this round on {D15} (404 11:30, 304 12:17, 304 12:55)')
    fill('rakovnicko', '562', '562 + 561', '8383', f'designed: a free Transdev Střední Čechy SOR bus on {D15} (ran 563); the real bus 8360 is counted on 562 Lubná, its own other round')
    # Kladensko: 8948 on 324 + 627 (owner, 18 Dec 2026: 324 + 627 stays one joint line); the AKV run-on lines 04 left short
    q, R = R_('melnicko'); s316 = line(R, '316', '316')
    place('kladensko', '324', '324 + 627', '8948', f'designed: ran this line\'s 17:05 round on {D15} (324 17:05, 627 18:13), and 324 / 627 / 300 all day')
    q, R = R_('melnicko'); s316 = line(R, '316', '316')
    if s316 is not None and not any(b['num'] == '8980' for b in s316['seen'] + s316['designed']) and len(s316['seen']) + len(s316['designed']) < s316['need']:
        fill('melnicko', '316', '316', '8980', f'designed: on 316 all afternoon on {D15} (8948, published here, ran 324 / 627 / 300 that day: Kladensko 324 + 627)')
    tpl = '7324'
    fill('kladensko', '626', '626 + 597', '7322', f'designed: a free AKV bus on {D15} (ran 617 and 626); the real bus 7324 is counted on 617', tpl)
    fill('kladensko', '623', '626 + 623', '7321', f'designed: a free AKV bus on {D15}; the real bus 7304 is counted on 623', tpl)
    fill('kladensko', '623', '623', '7323', f'designed: a free AKV bus on {D15}', tpl)

    # The new Berounsko lines draw on the same free ARRIVA STŘEDNÍ ČECHY buses as the south's lines (04 hands out the oblasti in order, Berounsko
    # first): their picks of the plain rebuild go back to them, and the west lines left short get other free buses of the operator.
    F = 'designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day, not on any line '
    BACK = [('praha-zapad', '309', '419 + 309', '9602', F + '15:30–17:30', '9854'), ('praha-zapad', '664', '419 + 664', '9611', F + '13:00–15:00', '9856'),
            ('pribramsko', '503', '505 + 503', '9856', "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30", None),
            ('pribramsko', '521', '495 + 521', '9531', F + '15:30–17:30', None), ('pribramsko', '521', '393 Rožmitál', '9870', F + '15:30–17:30', None),
            ('pribramsko', '472', '393 Březnice', '9766', F + '15:30–17:30', '17262'), ('pribramsko', '472', '393 Březnice', '9831', F + '15:30–17:30', '9870')]
    INF = {n: info(n) for row in BACK for n in (row[3], row[5]) if n}
    for o, L, name, num, why, out in BACK:
        q, R = R_(o); s = line(R, L, name)
        if s is None or any(b['num'] == num for b in s['seen'] + s['designed']): continue
        b = INF.get(num)
        if not b: print(f'{name}: {num} in no roster; not put back'); continue
        if out: s['designed'] = [x for x in s['designed'] if x['num'] != out]; sv(q, R)
        if len(s['seen']) + len(s['designed']) >= s['need']: print(f'{name}: full; {num} not put back'); continue
        w = where(num)
        if w:
            q2, R2 = R_(w[0]); t = line(R2, w[1], w[2]); t[w[3]] = [x for x in t[w[3]] if x['num'] != num]; sv(q2, R2)
        q, R = R_(o); s = line(R, L, name)
        s['designed'].append(dict(b, why=why)); s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num]; sv(q, R)
        print(f'{name}: {num} back' + (f' (from {w[2]})' if w else ''))
    # 300 + 616: its real bus 8953 (04 took 1466, a bus the Praha-západ card lists as a spare); 307 Unhošť, where 8953 was, gets 8951, a free
    # bus of its type seen on 307 that day
    q, R = R_('kladensko'); a = line(R, '300', '300 + 616'); u = line(R, '307', '307 Unhošť')
    if a and u and not any(b['num'] == '8953' for b in a['seen'] + a['designed']) and any(b['num'] == '8953' for b in u['seen'] + u['designed']) and not where('8951'):
        b53 = info('8953'); t = dict(b53, num='8951', course='', car_id='', note='')
        for ln in open(os.path.join(H, 'data', 'raw', 'live', '2026-12-15', 'vehicles.jsonl'), encoding='utf-8'):
            r = json.loads(ln)
            if str(r['vehicle']) == '8951': t.update(course=r.get('course', ''), car_id=r.get('car_id', '')); break
        out = [x['num'] for x in a['designed']]
        a['seen'] = [x for x in a['seen'] if x['num'] != '8953']; a['designed'] = [dict(b53, why=f'designed: ran this round on {D15} (300 14:45, 616 15:24)')]
        for k in ('seen', 'designed'):
            if any(x['num'] == '8953' for x in u[k]): u[k] = [x for x in u[k] if x['num'] != '8953']
        u['designed'].append(dict(t, why=f'designed: a free ARRIVA CITY bus of the line\'s type seen on 307 on {D15} (8953 ran 300 + 616 that day)'))
        sv(q, R); print(f'300 + 616: 8953 in ({", ".join(out)} out); 307 Unhošť: 8951 in')
    SPARE = ['9924', '9915', '9886', '9983']   # free, seen only on Berounsko lines (384, 394, 380) that day: no other card lists them
    for o in ('berounsko',):
        q, R = R_(o)
        for L, ss in R['lines'].items():
            for x in ss:
                while len(x['seen']) + len(x['designed']) < x['need']:
                    v = next((n for n in SPARE if not where(n) and info(n)), None)
                    if not v: break
                    fill(o, L, x['name'], v, f'designed: a free ARRIVA STŘEDNÍ ČECHY bus on {D15} (the round\'s real bus is counted on another line)')
                    q, R = R_(o); x = line(R, L, x['name'])
    after = {}
    for o in obl:
        q, R = R_(o)
        for L, ss in R['lines'].items():
            for x in ss:
                for b in x['seen'] + x['designed']: after[b['num']] = (o, L)
    moved = {n for n in set(before) | set(after) if before.get(n) != after.get(n)}
    for o in obl:
        q, R = R_(o); n_ = 0
        for L, ss in R['lines'].items():
            for x in ss:
                for b in x.get('not_needed', []):
                    if b['num'] not in moved: continue
                    a = after.get(b['num'])
                    if a and (a[0], a[1]) != (o, L): b['elsewhere'] = f'{a[0]} {a[1]}'; n_ += 1
                    elif 'elsewhere' in b and not a: b.pop('elsewhere'); n_ += 1
        if n_: sv(q, R)

pin_west2()

pin_355()
pin_369()


def pin_south():
    """South fix 3 (18 Dec 2026). (1) 459 + 452 (Benešovsko, built; need unchanged): 04 now lists 7898 for 7859 because the new 568 + 459
    line reads 459's Miličín trips; the published 7859 goes back (bus-sheets.md: a built line whose need is unchanged keeps its buses).
    (2) 393 Březnice (Příbramsko, not built): the real buses are Crossway LE LINE 14,5M (9875, 9876, 9880 on the 15 Dec live map; 9875 and
    9880 are counted on 395 and 392 Dobříš); 04's designed SOR CN 12,3 and Crossway 12M are replaced by free ARRIVA buses of that type that ran
    395 that day (9913, 9908). Each pin checks the bus is counted nowhere else first."""
    def load(o):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'); return q, json.load(open(q, encoding='utf-8'))
    def counted(num):
        out = []
        for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
            q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
            if not os.path.exists(q): continue
            for L, ss in json.load(open(q, encoding='utf-8'))['lines'].items():
                for x in ss:
                    if any(b['num'] == num for b in x['seen'] + x['designed']): out.append(f"{o} {x['name']}")
        return out
    def nn(R, num):
        for ss in R['lines'].values():
            for x in ss:
                for b in x.get('not_needed', []):
                    if b['num'] == num: return {k: v for k, v in b.items() if k not in ('elsewhere', 'why')}
    def swap(o, L, name, out, num, why, kind, order=None):
        q, R = load(o)
        try: s = next(x for x in R['lines'][L] if x['name'] == name)
        except (KeyError, StopIteration): print(f'{name}: not there; nothing pinned'); return
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); return
        if counted(num): print(f'{name}: {num} is counted on {counted(num)}; not pinned'); return
        cur = s['seen'] + s['designed']
        if not any(b['num'] == out for b in cur): print(f'{name}: {out} not there; not pinned'); return
        b = nn(R, num)
        if not b: print(f'{name}: {num} not in the {o} roster; not pinned'); return
        ob = next(x for x in cur if x['num'] == out)
        s['seen'] = [x for x in s['seen'] if x['num'] != out]; s['designed'] = [x for x in s['designed'] if x['num'] != out]
        b = dict(b, why=why) if kind == 'designed' else dict(b, dist=0)
        s[kind].append(b)
        if order and sorted(x['num'] for x in s['seen']) == sorted(order):
            s['seen'] = sorted(s['seen'], key=lambda x: order.index(x['num']))
        s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num] + [dict({k: v for k, v in ob.items() if k not in ('why', 'dist')}, seen=ob.get('seen', ''))]
        for ss in R['lines'].values():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] == num: y['elsewhere'] = f'{o} {name}'
                    if y['num'] == out and x is not s: y.pop('elsewhere', None)
        json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{name}: {out} -> {num}')
    def fill(o, L, name, num, why):
        q, R = load(o)
        try: s = next(x for x in R['lines'][L] if x['name'] == name)
        except (KeyError, StopIteration): print(f'{name}: not there; nothing pinned'); return
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); return
        if len(s['seen']) + len(s['designed']) >= s['need']: print(f'{name}: no bus missing; {num} not pinned'); return
        if counted(num): print(f'{name}: {num} is counted on {counted(num)}; not pinned'); return
        b = nn(R, num)
        if not b:
            for o2 in sorted(os.listdir(os.path.join(H, 'oblasti'))):
                q2 = os.path.join(H, 'oblasti', o2, 'data', 'derived', 'roster.json')
                if os.path.exists(q2): b = b or nn(json.load(open(q2, encoding='utf-8')), num)
        if not b: print(f'{name}: {num} in no roster; not pinned'); return
        s['designed'].append(dict(b, why=why)); R['totals']['designed'] += 1
        s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num]
        for ss in R['lines'].values():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] == num: y['elsewhere'] = f'{o} {name}'
        json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{name}: {num} in (was short)')
    swap('benesovsko', '459', '459 + 452', '7898', '7859', '', 'seen', order=['7931', '7859', '7846', '7809', '7774'])
    # (3) the run-on lines 04 left short: a free bus of the line's operator and type (the real 15 Dec buses are counted on other lines)
    fw = 'designed: a free ČSAD Benešov Setra S 415 LE business (the real bus of this run on 15 Dec is counted on another line)'
    swap('benesovsko', '752', '752 + 485', '7838', '7845', fw, 'designed')
    fill('benesovsko', '756', '756 + 755', '7838', 'kept: the bus of 756, which 756 + 755 extends (built line, need unchanged)')
    fill('benesovsko', '485', '488 + 485 + 755', '7898', fw)
    fill('benesovsko', '843', '842 + 843', '7834', fw)
    fill('pribramsko', '552', '551 + 552', '7510', 'designed: a free COMETT PLUS bus (the real bus of this run on 15 Dec, 7501, is counted on 551)')
    for out, num in (('9766', '9913'), ('9831', '9908')):
        swap('pribramsko', '472', '393 Březnice', out, num, 'designed: a free ARRIVA STŘEDNÍ ČECHY bus of the real buses\' type (Iveco Crossway '
             'LE LINE 14,5M: 9875, 9876, 9880 ran it on the live map of 15 Dec), seen on 395 that day', 'designed')


def pin_east():
    """East run-on lines (18 Dec 2026). A new joint line takes the buses of the cards it comes from where the need allows; 04 picks by
    evidence and size, so: (1) 824 + 821 Vavřinec keeps 1640, published on 821 Vavřinec (821's Vavřinec rounds need 2 buses, as before);
    (2) 670 + 669 Mečeříž keeps 8120, published on 669 Mečeříž, which it replaces; (3) 669 + 670 Kostelní Hlavno gets 8074 (Iveco Crossway LE
    LINE 12M NP, seen on 669 on the live map of 15 Dec) for 04's articulated 8292; (4) 494 + 685 gets 1627 (MAN Lion's Intercity LE 12 of the
    Strančice pool, seen on 461 and 582 on 15 Dec) for 04's articulated 1684; (5) 756 + 755 (Benešovsko, built): when 776's published 7880 is
    free (the 776 loop is typed on 795 + 776), 04 puts it on 756 + 755; the line's own 7838 goes back (built line, need unchanged).
    (6) 795 + 776 (south's cross edit) gets 7880. Each pin checks the bus is counted nowhere else first."""
    obl = sorted(os.listdir(os.path.join(H, 'oblasti')))
    def rp(o, f='roster.json'): return os.path.join(H, 'oblasti', o, 'data', 'derived', f)
    def counted(num):
        out = []
        for o in obl:
            if not os.path.exists(rp(o)): continue
            for L, ss in json.load(open(rp(o), encoding='utf-8'))['lines'].items():
                for x in ss:
                    if any(b['num'] == num for b in x['seen'] + x['designed']): out.append(f'{o} {x["name"]}')
        return out
    def record(num):
        for o in obl:
            for f in ('roster.json', 'roster_published.json'):
                if not os.path.exists(rp(o, f)): continue
                for ss in json.load(open(rp(o, f), encoding='utf-8'))['lines'].values():
                    for x in ss:
                        for b in x.get('not_needed', []) + x.get('seen', []) + x.get('designed', []):
                            if b['num'] == num: return {k: v for k, v in b.items() if k not in ('elsewhere', 'why', 'dist', 'seen')}
    def put(o, L, name, out, num, why):
        R = json.load(open(rp(o), encoding='utf-8'))
        s = next((x for x in R['lines'].get(L, []) if x['name'] == name), None)
        if not s: print(f'{name}: not there; nothing pinned'); return
        if any(b['num'] == num for b in s['seen'] + s['designed']): print(f'{name}: {num} already there'); return
        if not any(b['num'] == out for b in s['seen'] + s['designed']): print(f'{name}: {out} not there; not pinned'); return
        if counted(num): print(f'{name}: {num} is counted on {counted(num)}; not pinned'); return
        b = record(num)
        if not b: print(f'{name}: no record of {num}; not pinned'); return
        ob = next(x for x in s['seen'] + s['designed'] if x['num'] == out)
        for k in ('seen', 'designed'):
            if any(x['num'] == out for x in s[k]): R['totals'][k] -= 1
        s['seen'] = [x for x in s['seen'] if x['num'] != out]; s['designed'] = [x for x in s['designed'] if x['num'] != out]
        s['designed'].append(dict(b, why=why)); R['totals']['designed'] += 1
        # the bus taken out stays in the line's not_needed only if it was seen there (a designed bus has no evidence on the line)
        s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num] + ([{k: v for k, v in ob.items() if k not in ('why', 'dist')}] if 'seen' in ob else [])
        for ss in R['lines'].values():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] == num: y['elsewhere'] = f'{o} {name}'
                    if y['num'] == out: y.pop('elsewhere', None)
        json.dump(R, open(rp(o), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{name}: {out} -> {num}')
    def cur(o, L, name):
        R = json.load(open(rp(o), encoding='utf-8'))
        s = next((x for x in R['lines'].get(L, []) if x['name'] == name), None)
        return [b['num'] for b in s['seen'] + s['designed']] if s else []
    for o, L, name, num, why in (
            ('kolinsko', '821', '824 + 821 Vavřinec', '1640', 'kept: published on 821 Vavřinec, whose Vavřinec rounds this line now types (821 needs 2 buses for them, as before)'),
            ('praha-vychod', '669', '670 + 669 Mečeříž', '8120', 'kept: published on 669 Mečeříž, which this line replaces'),
            ('praha-vychod', '669', '669 + 670 Kostelní Hlavno', '8074', 'designed: a free ČSAD Střední Čechy bus seen on 669 on the live map of 15 Dec (the real bus of this run, 1242, is counted on 670)'),
            ('praha-vychod', '685', '494 + 685', '1627', 'designed: a free ČSAD POLKOST bus of the Strančice pool (seen on 461 and 582 on 15 Dec; the real bus of this run, 1632, is counted on 582)')):
        b = [x for x in cur(o, L, name) if x != num]
        if len(b) == 1: put(o, L, name, b[0], num, why)
        else: print(f'{name}: buses {cur(o, L, name)}; not pinned')
    if '7880' in cur('benesovsko', '756', '756 + 755'):
        put('benesovsko', '756', '756 + 755', '7880', '7838', 'kept: the bus of 756, which 756 + 755 extends (built line, need unchanged)')
    # (6) with south's cross edit (795 + 776 on Benešovsko card 795): 776's published 7880 goes with the loop
    b = cur('benesovsko', '795', '795 + 776')
    if len(b) == 1 and b[0] != '7880':
        put('benesovsko', '795', '795 + 776', b[0], '7880', 'kept: published on 776, whose 14:15 loop this line now types (Kutnohorsko card 776)')

# 04 moves Benešovsko buses onto each other's lines when an east line frees or takes one (7880, 7838, 7859, 7898); south's pins and these
# free them for each other in turn, so the two run twice (both are idempotent: a bus already in place is left)


def pin_south4():
    """South run-ons of 18 Dec 2026 (afternoon). (1) 314 + 748 (Příbramsko, not built) had no bus: 7911, a free ČSAD Benešov Setra S 415 LE
    business (the type of 7914, which ran the 18:50 + 19:38 on the 15 Dec live map but is counted on 314), seen on 314 17:50 and 748 that day,
    counted on no sheet (PID pages and Praha: buses). (2) 393 Březnice: the new line 472 12:55 takes 9766 (seen on 472), so 04 fills 393 Březnice
    with another type; put back 9913 (Crossway LE LINE 14,5M, the real buses' type, as pin_south does)."""
    def load(o):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'); return q, json.load(open(q, encoding='utf-8'))
    def counted(num):
        for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
            q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
            if os.path.exists(q) and any(b['num'] == num for ss in json.load(open(q, encoding='utf-8'))['lines'].values() for x in ss for b in x['seen'] + x['designed']):
                return o
    q, R = load('pribramsko')
    s = next((x for x in R['lines'].get('314', []) if x['name'] == '314 + 748'), None)
    if s and len(s['seen']) + len(s['designed']) < s['need'] and not counted('7911'):
        tpl = next(b for x in R['lines']['314'] for b in x['seen'] if b['num'] == '7914')
        b = {k: v for k, v in tpl.items() if k not in ('seen', 'dist', 'note', 'why')}
        b.update(num='7911', course='#7911 na 317/52', car_id='117074', why='designed: a free ČSAD Benešov Setra S 415 LE business (the type of 7914, '
                 'which ran this run on 15 Dec and is counted on 314), seen on 314 17:50 and 748 that day; counted on no other line or page')
        s['designed'].append(b); R['totals']['designed'] += 1
        json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('314 + 748: 7911 in (was short)')
    q, R = load('pribramsko')
    s = next((x for x in R['lines'].get('472', []) if x['name'] == '393 Březnice'), None)
    if s and not any(b['num'] == '9913' for b in s['seen'] + s['designed']) and not counted('9913'):
        out = next((b for b in s['designed'] if 'LINE 14,5M' not in (b.get('type') or '')), None)
        src = next((b for x in R['lines']['393'] for b in x.get('not_needed', []) if b['num'] == '9913'), None)
        if out and src:
            s['designed'] = [b for b in s['designed'] if b['num'] != out['num']] + [dict({k: v for k, v in src.items() if k not in ('elsewhere', 'why')},
                why='designed: a free ARRIVA STŘEDNÍ ČECHY bus of the real buses\' type (Iveco Crossway LE LINE 14,5M: 9875, 9876, 9880 ran it on the live map of 15 Dec), seen on 395 that day')]
            for ss in R['lines'].values():
                for x in ss:
                    for y in x.get('not_needed', []):
                        if y['num'] == '9913': y['elsewhere'] = 'pribramsko 393 Březnice'
            json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(f"393 Březnice: {out['num']} -> 9913")

    # (3) 565 + 507 (new, a Příbram town run): 04 designs a coach (Integro II L); put 9521 instead, the MHD Příbram Conecto LF II that ran 507's
    # 15:08 / 15:45 round on 15 Dec, counted on no line (the real 565 + 507 bus 9829 stays on 507, its published line)
    q, R = load('pribramsko')
    s = next((x for x in R['lines'].get('507', []) if x['name'] == '565 + 507'), None)
    if s and not any(b['num'] == '9521' for b in s['seen'] + s['designed']) and not counted('9521'):
        out = next((b for b in s['designed'] if 'Integro' in (b.get('type') or '')), None)
        src = next((b for L in ('502', '506') for x in R['lines'].get(L, []) for b in x.get('not_needed', []) if b['num'] == '9521'), None)
        if out and src:
            s['designed'] = [b for b in s['designed'] if b['num'] != out['num']] + [dict({k: v for k, v in src.items() if k not in ('elsewhere', 'why')},
                why='designed: a free ARRIVA STŘEDNÍ ČECHY town bus (Mercedes-Benz Conecto LF II), which ran 507\'s 15:08 / 15:45 round on 15 Dec; '
                    'the real bus of this run, 9829, is counted on 507')]
            for ss in R['lines'].values():
                for x in ss:
                    for y in x.get('not_needed', []):
                        if y['num'] == '9521': y['elsewhere'] = 'pribramsko 565 + 507'
            json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(f"565 + 507: {out['num']} -> 9521")

    # (4) 04's knock-on of the new 472 12:55 (it takes 9766, seen on 472; 04 then fills 393 Březnice with 9856 from 505 + 503, which takes 9531
    # from 495 + 521): after (2) 9856 is free again, so both lines get their buses back (need unchanged: keep the buses)
    q, R = load('pribramsko')
    ORIG = {   # the records of the published-state rebuild (sbx/test roster of 18 Dec), so the cards read as before
        '9531': {"num": "9531", "operator": "ARRIVA STŘEDNÍ ČECHY", "type": "Mercedes-Benz Conecto LF II", "full": "Mercedes-Benz Conecto LF II", "len": "12 m", "paint": "MHD Příbram, červeno-černá", "garage": "Příbram", "course": "#9531 na 501/12", "car_id": "85609", "pak": {"ok": False, "core": "Conecto_LF", "liv": "", "obj": None, "want": "VZ-PID-Conecto_LF-<MHD Příbram, červeno-černá> (Mercedes-Benz Conecto LF II)"}, "note": "", "why": "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day, not on any line 15:30–17:30"},
        '9856': {"num": "9856", "operator": "ARRIVA STŘEDNÍ ČECHY", "type": "Setra S 419 UL", "full": "Setra S 419 UL", "len": "12 m", "paint": "schéma PID, šedá s červenými svislými pruhy & celolep zádi - Hornické muzeum Příbram, fotopolep", "garage": "Příbram", "course": "#9856 na 395/34", "car_id": "84388", "pak": {"ok": True, "core": "Setra_S_419_UL", "liv": "pidsedocervena", "obj": "VZ-PID-Setra_S_419_UL-pidsedocervena-Setra_S_419_UL", "length": 9}, "note": "", "why": "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30"}}
    WHY = {'9856': "designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran this oblast's lines that day, not on any line 15:30–17:30",
           '9531': 'designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day, not on any line 15:30–17:30'}
    def give_back(L, name, out, num):
        s = next((x for x in R['lines'].get(L, []) if x['name'] == name), None)
        if not s: return False
        cur = s['seen'] + s['designed']
        if not any(b['num'] == out for b in cur) or any(b['num'] == num for b in cur) or counted(num): return False
        src = ORIG.get(num)
        prev = next((b for b in cur if b['num'] == out))
        if not src: return False
        kind = 'seen' if any(b['num'] == out for b in s['seen']) else 'designed'
        s[kind] = [b for b in s[kind] if b['num'] != out] + [dict({k: v for k, v in src.items() if k not in ('elsewhere',)}, **{})]
        for ss in R['lines'].values():
            for x in ss: x['not_needed'] = [y for y in x.get('not_needed', []) if y['num'] != num]
        print(f'{name}: {out} -> {num} (back)'); return True
    for L, name, out, num in (('503', '505 + 503', '9531', '9856'), ('521', '495 + 521', '9777', '9531')):
        if give_back(L, name, out, num):
            json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); q, R = load('pribramsko')

    # (5) 843 13:12 (new, Benešovsko card 843, built card): its real bus 7838 is counted on 756 + 755 (756's built bus); a free ČSAD Benešov bus
    # of the same type, counted on no line or page
    q, R = load('benesovsko')
    s = next((x for x in R['lines'].get('843', []) if x['name'] == '843 13:12'), None)
    if s and len(s['seen']) + len(s['designed']) < s['need'] and not counted('7816'):
        tpl = next(b for x in R['lines']['843'] for b in x['seen'] + x['designed'] if b.get('type') == 'Setra S 415 LE business')
        b = {k: v for k, v in tpl.items() if k not in ('seen', 'dist', 'note', 'why')}
        b.update(num='7816', course='#7816 na 408/77', car_id='96088', why='designed: a free ČSAD Benešov Setra S 415 LE business (the type of 7838, '
                 'which ran this trip on 15 Dec and is counted on 756 + 755); counted on no other line or page')
        s['designed'].append(b); R['totals']['designed'] += 1
        json.dump(R, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('843 13:12: 7816 in (was short)')

pin_east(); pin_south(); pin_east(); pin_south()
pin_south4()

def pin_north_split():
    """North, 18 Dec 2026 (switching joins kept only where they save a bus): 399 + X399, 349 + 369, 443 + 493, 679 + 675 and the 305 rounds that went
    home as 404 or came in as 304 were split or cut. data/pins_north_split_2026-12-18.json gives each line touched its buses: the bus that ran the
    piece on 15 Dec (2 Nov where the card was matched then), else the line's published bus; 415 and 304 + 404 keep their published buses, which the
    first pick had moved, and so do Kladensko 300 + 627, 300 + 324 and 324 + 300 (324 + 627 now needs 2 buses, 8994 is free). Each bus leaves every other line of every page. Not built: no change list."""
    T = json.load(open(os.path.join(H, 'data', 'pins_north_split_2026-12-18.json'), encoding='utf-8'))['targets']
    R = {}
    for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
        if os.path.exists(q): R[o] = (q, json.load(open(q, encoding='utf-8')))
    for t in T:
        s = next((x for x in R[t['oblast']][1]['lines'].get(t['line'], []) if x['name'] == t['name']), None)
        if not s or s['need'] != len(t['seen']) + len(t['designed']):
            print(f"pin_north_split: {t['oblast']} {t['name']} missing or need changed; nothing pinned"); return
    nums = {b['num']: t for t in T for b in t['seen'] + t['designed']}
    moved = set()
    for o, (q, r) in R.items():
        for L, ss in r['lines'].items():
            for x in ss:
                mine = next((t for t in T if (t['oblast'], t['line'], t['name']) == (o, L, x['name'])), None)
                if mine:
                    old = {b['num'] for b in x['seen'] + x['designed']}
                    x['seen'] = [dict(b) for b in mine['seen']]; x['designed'] = [dict(b) for b in mine['designed']]
                    new = {b['num'] for b in x['seen'] + x['designed']}
                    x['not_needed'] = [b for b in x.get('not_needed', []) if b['num'] not in new]
                    if old != new: print(f"pin_north_split: {o} {x['name']}: {sorted(old)} -> {sorted(new)}")
                    moved.update(old ^ new)
                else:
                    for k in ('seen', 'designed'):
                        out = [b for b in x[k] if b['num'] in nums]
                        if out:
                            x[k] = [b for b in x[k] if b['num'] not in nums]
                            moved.update(b['num'] for b in out)
                            print(f"pin_north_split: {o} {x['name']}: {[b['num'] for b in out]} out (pinned elsewhere)")
        r['totals']['seen'] = sum(len(x['seen']) for ss in r['lines'].values() for x in ss)
        r['totals']['designed'] = sum(len(x['designed']) for ss in r['lines'].values() for x in ss)
    # "not needed here" notes of the buses that moved: name where each is counted now (or nowhere)
    at = {}
    for o, (q, r) in R.items():
        for L, ss in r['lines'].items():
            for x in ss:
                for b in x['seen'] + x['designed']: at[b['num']] = (o, L, x['name'])
    for o, (q, r) in R.items():
        for L, ss in r['lines'].items():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] not in moved: continue
                    w = at.get(y['num'])
                    if w and w != (o, L, x['name']): y['elsewhere'] = f"{w[0]} {w[2]}"
                    else: y.pop('elsewhere', None)
        json.dump(r, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_north_split()

def pin_pribram_split():
    """Příbramsko, 18 Dec 2026 (switching joins that save no bus split): 04 hands the free buses out again when lines are regrouped, so a line
    that stays could lose its published bus. data/pins_pribram_split_2026-12-18.json gives each named Příbramsko line exactly its published bus,
    and each new line the published bus of the line whose trips it runs. A bus counted on a line not named there is left, and nothing is pinned.
    Runs after pin_merge (which frees 9870 from 739 + 714); it touches none of pin_merge's buses."""
    q = os.path.join(H, 'data', 'pins_pribram_split_2026-12-18.json')
    if not os.path.exists(q): return
    T = json.load(open(q, encoding='utf-8'))['targets']
    R = {}
    for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        p = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
        if os.path.exists(p): R[o] = json.load(open(p, encoding='utf-8'))
    def line(o, L, name): return next((x for x in R[o]['lines'].get(L, []) if x['name'] == name), None)
    mine = {(t['oblast'], t['line'], t['name']) for t in T}
    want = {b['num']: (t['oblast'], t['line'], t['name']) for t in T for b in t['seen'] + t['designed']}
    for o, r in R.items():
        for L, ss in r['lines'].items():
            for x in ss:
                for b in x['seen'] + x['designed']:
                    w = want.get(b['num'])
                    if w and w != (o, L, x['name']) and (o, L, x['name']) not in mine:
                        print(f"pin_pribram_split: {b['num']} is counted on {o} {x['name']}, not a line set here; nothing pinned"); return
    for t in T:
        s = line(t['oblast'], t['line'], t['name'])
        if not s: print(f"pin_pribram_split: {t['name']} not there; nothing pinned"); return
        if len(t['seen']) + len(t['designed']) != s['need']: print(f"pin_pribram_split: {t['name']} needs {s['need']}, {len(t['seen']) + len(t['designed'])} given; nothing pinned"); return
    freed = set()
    for t in T:
        s = line(t['oblast'], t['line'], t['name'])
        nums = {b['num'] for b in t['seen'] + t['designed']}; old = {b['num'] for b in s['seen'] + s['designed']}
        freed |= old - set(want)
        s['seen'] = [dict(b) for b in t['seen']]; s['designed'] = [dict(b) for b in t['designed']]
        s['not_needed'] = [b for b in s.get('not_needed', []) if b['num'] not in nums]
        if old != nums: print(f"pin_pribram_split: {t['name']}: {sorted(old)} -> {sorted(nums)}")
    for o, r in R.items():
        r['totals']['seen'] = sum(len(x['seen']) for ss in r['lines'].values() for x in ss)
        r['totals']['designed'] = sum(len(x['designed']) for ss in r['lines'].values() for x in ss)
        for L_, ss in r['lines'].items():
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] in want and want[y['num']] != (o, L_, x['name']): y['elsewhere'] = '{} {}'.format(want[y['num']][0], want[y['num']][1])
                    elif y['num'] in freed and y.get('elsewhere'): y.pop('elsewhere')
        json.dump(r, open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def pin_19dec():
    """19 Dec 2026 (owner: a split join never drops a real trip): the new line 419 12:10 (Praha-západ, card 419) takes a designed bus.
    04 may hand it a bus that a later pin (pin_merge, the split files, the hard-coded pins above) puts elsewhere, and pin_merge then pins nothing;
    so if its bus is one of those, it takes instead the first free ARRIVA STŘEDNÍ ČECHY bus (by number) that no pin names."""
    import re as _re
    R = {}
    for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        q = os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
        if os.path.exists(q): R[o] = (q, json.load(open(q, encoding='utf-8')))
    reserved = set(_re.findall(r"'(\d{2,5})'", open(os.path.abspath(__file__), encoding='utf-8').read()))
    for f in os.listdir(os.path.join(H, 'data')):
        if f.startswith('pins_') and f.endswith('.json'):
            reserved |= set(_re.findall(r'"num": "(\d+)"', open(os.path.join(H, 'data', f), encoding='utf-8').read()))
    counted = {b['num'] for o, (q, r) in R.items() for ss in r['lines'].values() for x in ss for b in x['seen'] + x['designed']}
    # a published designed bus that an earlier pin could not give back (it was still on another line then) and that is free now
    # (19 Dec 2026: 691's 7983, which 04 put on 369 :45 before pin_north_split freed it)
    for o_, L_, n_, num_, why_ in (('melnicko', '691', '691', '7983', "seen on 692 at 19:00, free in this line's window 15:30–17:30"),):
        q_, r_ = R[o_]; s_ = next((x for x in r_['lines'].get(L_, []) if x['name'] == n_), None)
        if not s_ or num_ in counted or any(b['num'] == num_ for b in s_['seen'] + s_['designed']): continue
        rec = next((b for o2, (q2, r2) in R.items() for ss in r2['lines'].values() for x in ss for b in x.get('not_needed', []) if b['num'] == num_), None)
        if not rec or not s_['designed']: print(f'pin_19dec: {n_}: {num_} has no record; left'); continue
        old_ = s_['designed'][-1]; s_['designed'][-1] = {k: v for k, v in rec.items() if k not in ('elsewhere',)} | {'why': why_}
        s_['not_needed'] = [x for x in s_.get('not_needed', []) if x['num'] != num_]
        counted.discard(old_['num']); counted.add(num_)
        json.dump(r_, open(q_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(f'pin_19dec: {n_}: {old_["num"]} -> {num_}')
        # the "not needed here" notes of both buses on every page: where each is counted now
        for o2, (q2, r2) in R.items():
            ch = False
            for L2, ss2 in r2['lines'].items():
                for x2 in ss2:
                    for y in x2.get('not_needed', []):
                        if y['num'] == num_ and (o2, L2, x2['name']) != (o_, L_, n_): y['elsewhere'] = f'{o_} {n_}'; ch = True
                        elif y['num'] == old_['num'] and y.get('elsewhere') == f'{o_} {n_}': y.pop('elsewhere'); ch = True
            if ch and o2 != o_: json.dump(r2, open(q2, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            elif ch: json.dump(r_, open(q_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    q, r = R['praha-zapad']
    s = next((x for x in r['lines'].get('419', []) if x['name'] == '419 12:10'), None)
    if not s: print('pin_19dec: 419 12:10 not there'); return
    bad = [b for b in s['seen'] + s['designed'] if b['num'] in reserved]
    if not bad: print('pin_19dec: 419 12:10 keeps', [b['num'] for b in s['seen'] + s['designed']]); return
    pool = sorted({b['num']: b for o, (q2, r2) in R.items() for ss in r2['lines'].values() for x in ss for b in x.get('not_needed', [])
                   if b.get('operator') == 'ARRIVA STŘEDNÍ ČECHY' and b['num'] not in counted and b['num'] not in reserved}.items())
    if not pool: print('pin_19dec: no free ARRIVA bus; 419 12:10 left as 04 gave it'); return
    num, b = pool[0]
    for k in ('seen', 'designed'): s[k] = [x for x in s[k] if x['num'] not in {y['num'] for y in bad}]
    b = {k: v for k, v in b.items() if k not in ('elsewhere', 'seen_on')}
    s['designed'].append(dict(b, why="designed: a free ARRIVA STŘEDNÍ ČECHY bus that ran PID lines that day (in reality the 664 bus, 9776, runs the 12:10)"))
    s['not_needed'] = [x for x in s.get('not_needed', []) if x['num'] != num]
    r['totals']['seen'] = sum(len(x['seen']) for ss in r['lines'].values() for x in ss)
    r['totals']['designed'] = sum(len(x['designed']) for ss in r['lines'].values() for x in ss)
    json.dump(r, open(q, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"pin_19dec: 419 12:10: {[y['num'] for y in bad]} -> {num}")

pin_19dec()

def pin_merge():
    """Coordinator, 18 Dec 2026: the four areas' run-on designs were made apart; run together, 04 hands out the free buses in another order
    (oblast by oblast), so some new lines got another area's bus or none. data/pins_merge_2026-12-18.json gives each such line exactly the
    buses its area chose (the 393 Březnice Crossway LE LINE 14,5M buses, 419 + 309 / 419 + 664, the Berounsko 526 / 641 / 642 lines, 324 + 627
    with 8948) and two Mladoboleslavsko lines free ARRIVA buses that ran 737 courses on 15 Dec (9970 and 9777, first picked there, run
    Berounsko lines). Runs last: a bus counted on another line leaves it only when that line is also set here; otherwise nothing is pinned."""
    T = json.load(open(os.path.join(H, 'data', 'pins_merge_2026-12-18.json'), encoding='utf-8'))['targets']
    R = {}
    def ros(o):
        if o not in R: R[o] = json.load(open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'), encoding='utf-8'))
        return R[o]
    for o in sorted(os.listdir(os.path.join(H, 'oblasti'))):
        if os.path.exists(os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')): ros(o)
    def line(o, L, name): return next((x for x in ros(o)['lines'].get(L, []) if x['name'] == name), None)
    mine = {(t['oblast'], t['line'], t['name']) for t in T}
    want = {b['num']: (t['oblast'], t['line'], t['name']) for t in T for b in t['seen'] + t['designed']}
    for o, r in R.items():
        for L, ss in r['lines'].items():
            for x in ss:
                for b in x['seen'] + x['designed']:
                    w = want.get(b['num'])
                    if w and w != (o, L, x['name']) and (o, L, x['name']) not in mine:
                        print(f"pin_merge: {b['num']} is counted on {o} {x['name']}, not a line set here; nothing pinned"); return
    for t in T:
        s = line(t['oblast'], t['line'], t['name'])
        if not s: print(f"pin_merge: {t['oblast']} {t['name']} not there; nothing pinned"); return
        if len(t['seen']) + len(t['designed']) != s['need']: print(f"pin_merge: {t['name']} needs {s['need']}, {len(t['seen']) + len(t['designed'])} given; nothing pinned"); return
    for t in T:
        s = line(t['oblast'], t['line'], t['name'])
        nums = {b['num'] for b in t['seen'] + t['designed']}
        old = {b['num'] for b in s['seen'] + s['designed']}
        s['seen'] = [dict(b) for b in t['seen']]; s['designed'] = [dict(b) for b in t['designed']]
        s['not_needed'] = [b for b in s.get('not_needed', []) if b['num'] not in nums]
        if old != nums: print(f"pin_merge: {t['oblast']} {t['name']}: {sorted(old)} -> {sorted(nums)}")
    for o, r in R.items():
        r['totals']['seen'] = sum(len(x['seen']) for ss in r['lines'].values() for x in ss)
        r['totals']['designed'] = sum(len(x['designed']) for ss in r['lines'].values() for x in ss)
        for L_, ss in r['lines'].items():   # a bus pinned elsewhere: "not needed" lists name where it is counted now
            for x in ss:
                for y in x.get('not_needed', []):
                    if y['num'] in want and want[y['num']] != (o, L_, x['name']): y['elsewhere'] = '{} {}'.format(want[y['num']][0], want[y['num']][1])
        json.dump(r, open(os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_merge()

def pin_csouth_berounsko():
    """c-south, 18 Dec 2026: with 419 + 309 split, west's pin that took 9602 back to 419 + 309 (and gave 639 + 640 9924) no longer
    fires, so 04's 9602 stays on Berounsko 639 + 640. Put 9924 back there as published by the merged run, when 9924 is free."""
    def rp(o): return os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
    obl = [o for o in sorted(os.listdir(os.path.join(H, 'oblasti'))) if os.path.exists(rp(o))]
    R = {o: json.load(open(rp(o), encoding='utf-8')) for o in obl}
    s = next((x for x in R['berounsko']['lines'].get('640', []) if x['name'] == '639 + 640'), None)
    if not s or [b['num'] for b in s['seen'] + s['designed']] != ['9602']: print('pin_csouth_berounsko: nothing to do'); return
    if any(b['num'] == '9924' for o in obl for ss in R[o]['lines'].values() for x in ss for b in x['seen'] + x['designed']):
        print('pin_csouth_berounsko: 9924 counted elsewhere; not pinned'); return
    rec = None
    for o in obl:
        for ss in R[o]['lines'].values():
            for x in ss:
                for b in x.get('not_needed', []):
                    if b['num'] == '9924' and not rec: rec = {k: v for k, v in b.items() if k not in ('elsewhere', 'why', 'dist', 'seen')}
    if not rec: print('pin_csouth_berounsko: no record of 9924'); return
    old = s['designed'][0]
    s['designed'] = [dict(rec, why='designed: a free ARRIVA STŘEDNÍ ČECHY bus on the PID live map of Tue 15 Dec 2026 (the round\'s real bus is counted on another line)')]
    for ss in R['berounsko']['lines'].values():
        for x in ss:
            for y in x.get('not_needed', []):
                if y['num'] == '9924': y['elsewhere'] = 'berounsko 640'
    json.dump(R['berounsko'], open(rp('berounsko'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('pin_csouth_berounsko: 639 + 640: 9602 -> 9924')

pin_csouth_berounsko()

def pin_csouth_326():
    """c-south, 18 Dec 2026: 326 + 331 (one circuit, 5 buses, against 6 as built: 326 4147, 5137; 331 4135, 4138, 4145, 4151) keeps
    the published buses: 04 picks 5130 and 5141 (seen on 326, not published) for 4147 and 4138. 4145 leaves (one bus fewer)."""
    def rp(o, f='roster.json'): return os.path.join(H, 'oblasti', o, 'data', 'derived', f)
    obl = [o for o in sorted(os.listdir(os.path.join(H, 'oblasti'))) if os.path.exists(rp(o))]
    R = {o: json.load(open(rp(o), encoding='utf-8')) for o in obl}
    s = next((x for x in R['praha-zapad']['lines'].get('326', []) if x['name'] == '326 + 331'), None)
    if not s: print('pin_csouth_326: 326 + 331 not there'); return
    for out, num in (('5130', '4147'), ('5141', '4138')):
        have = [b['num'] for b in s['seen'] + s['designed']]
        if num in have or out not in have: print(f'pin_csouth_326: {out} -> {num}: nothing to do'); continue
        if any(b['num'] == num for o in obl for ss in R[o]['lines'].values() for x in ss for b in x['seen'] + x['designed']):
            print(f'pin_csouth_326: {num} counted elsewhere; not pinned'); continue
        nb = next((b for b in s.get('not_needed', []) if b['num'] == num), None)
        if not nb: print(f'pin_csouth_326: no record of {num} on the line'); continue
        ob = next(b for b in s['seen'] + s['designed'] if b['num'] == out)
        k = 'seen' if ob in s['seen'] else 'designed'
        s[k] = [dict({kk: vv for kk, vv in nb.items() if kk not in ('elsewhere',)}, why='kept: published on 326 / 331, which this line joins') if b['num'] == out else b for b in s[k]]
        s['not_needed'] = [b for b in s['not_needed'] if b['num'] != num] + [{kk: vv for kk, vv in ob.items() if kk not in ('why', 'dist')}]
        print(f'pin_csouth_326: 326 + 331: {out} -> {num}')
    json.dump(R['praha-zapad'], open(rp('praha-zapad'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_csouth_326()

def pin_csouth():
    """c-south, 18 Dec 2026 evening: with 459 and 452 back on their own lines, 04 keeps 7859 on 459 and leaves 795 + 776 with no bus, so
    pin_east step (6), which only swaps a bus, does not fire. 776's published 7880 (free once 756 + 755 takes back 7838) goes on 795 + 776
    when the line is short and 7880 is counted nowhere else. Runs last."""
    def rp(o, f='roster.json'): return os.path.join(H, 'oblasti', o, 'data', 'derived', f)
    obl = [o for o in sorted(os.listdir(os.path.join(H, 'oblasti'))) if os.path.exists(rp(o))]
    R = {o: json.load(open(rp(o), encoding='utf-8')) for o in obl}
    o, L, name, num = 'benesovsko', '795', '795 + 776', '7880'
    s = next((x for x in R[o]['lines'].get(L, []) if x['name'] == name), None)
    if not s: print(f'pin_csouth: {name} not there'); return
    have = [b['num'] for b in s['seen'] + s['designed']]
    if num in have or len(have) >= s['need']: print(f'pin_csouth: {name} has {have}; nothing to do'); return
    if any(b['num'] == num for p in obl for ss in R[p]['lines'].values() for x in ss for b in x['seen'] + x['designed']):
        print(f'pin_csouth: {num} is counted elsewhere; not pinned'); return
    rec = None
    for p in obl:
        for f in ('roster.json', 'roster_published.json'):
            if rec or not os.path.exists(rp(p, f)): continue
            for ss in json.load(open(rp(p, f), encoding='utf-8'))['lines'].values():
                for x in ss:
                    for b in x.get('not_needed', []) + x.get('seen', []) + x.get('designed', []):
                        if b['num'] == num and not rec: rec = {k: v for k, v in b.items() if k not in ('elsewhere', 'why', 'dist', 'seen')}
    if not rec: print(f'pin_csouth: no record of {num}'); return
    s['designed'].append(dict(rec, why='kept: published on 776, whose 14:15 loop this line now types (Kutnohorsko card 776)'))
    R[o]['totals']['designed'] += 1
    s['not_needed'] = [b for b in s.get('not_needed', []) if b['num'] != num]
    for ss in R[o]['lines'].values():
        for x in ss:
            for y in x.get('not_needed', []):
                if y['num'] == num: y['elsewhere'] = f'{o} {L}'
    json.dump(R[o], open(rp(o), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'pin_csouth: {name} + {num}')

pin_csouth()

pin_pribram_split()

def pin_2026_12_28():
    """Coordinator, 28 Dec 2026: the lines whose buses were set by hand on 23 Dec (300 Kladno, 300 Libušín, 300 Hřebeč, 805 Kutná Hora, 415 Nové Strašecí,
    711 Třeboc) and those 04 changes because of them (300 + 322, 347 + 358, 417 + 628, 664, 304 + 305, 415, 711), exactly as published: data/pins_2026-12-28.json.
    Runs last. Nothing is pinned when a bus stands on a line that is not set here, or a line needs another number of buses now."""
    T = json.load(open(os.path.join(H, 'data', 'pins_2026-12-28.json'), encoding='utf-8'))['targets']
    def rp(o): return os.path.join(H, 'oblasti', o, 'data', 'derived', 'roster.json')
    R = {o: json.load(open(rp(o), encoding='utf-8')) for o in sorted(os.listdir(os.path.join(H, 'oblasti'))) if os.path.exists(rp(o))}
    key = lambda t: (t['oblast'], t['line'], t['name'])
    mine = {key(t) for t in T}; want = {b['num']: key(t) for t in T for b in t['seen'] + t['designed']}
    for o, r in R.items():
        for L, ss in r['lines'].items():
            for x in ss:
                for b in x['seen'] + x['designed']:
                    if b['num'] in want and (o, L, x['name']) not in mine:
                        print(f"pin_2026_12_28: {b['num']} is counted on {o} {x['name']}, not a line set here; nothing pinned"); return
    at = {(o, L, x['name']): x for o, r in R.items() for L, ss in r['lines'].items() for x in ss}
    for t in T:
        s = at.get(key(t))
        if not s or s['need'] != t['need']: print(f"pin_2026_12_28: {t['oblast']} {t['name']}: {'gone' if not s else 'needs ' + str(s['need']) + ', not ' + str(t['need'])}; nothing pinned"); return
    moved = set()
    for t in T:
        s = at[key(t)]; old = [b['num'] for b in s['seen'] + s['designed']]; new = [b['num'] for b in t['seen'] + t['designed']]
        for k in ('seen', 'designed', 'not_needed'): s[k] = [dict(b) for b in t[k]]
        moved |= set(old) - set(new)
        if old != new: print(f"pin_2026_12_28: {t['oblast']} {t['name']}: {old} -> {new}")
    counted = {b['num'] for x in at.values() for b in x['seen'] + x['designed']}
    for o, r in R.items():
        for ss in r['lines'].values():
            for x in ss:
                for y in x['not_needed']:
                    if y.get('elsewhere') and y['num'] in moved and y['num'] not in counted: y.pop('elsewhere')      # its line lost it here
        r['totals']['seen'] = sum(len(x['seen']) for ss in r['lines'].values() for x in ss)
        r['totals']['designed'] = sum(len(x['designed']) for ss in r['lines'].values() for x in ss)
        json.dump(r, open(rp(o), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

pin_2026_12_28()
