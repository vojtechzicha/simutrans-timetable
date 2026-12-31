"""The Olomouc page's spec with its "In the game" section -> sheets/olomouc.json      python3 kraj/olomouc_spec.py
Order: olomouc and olomouc-bus pipelines (--state 2026-12-15), olomouc_stops.py, this, build.py olomouc, check.py olomouc, olomouc_check.py.
In the game: the seven DPMO tram lines of the save (registers/OLK/<day>/save_entries.tsv, save_lines.tsv) against the cards, entry by entry
(stops in order, interval, value, trams by type), and the older DPMO bus lines 7000xx, which have no times. The register does not count any of them as built.
What the comparison finds is written out by itself; a difference in stops or interval that has no sentence stops the script."""
import collections, csv, html, json, os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); DAY = '2026-12-15'; SAVE = os.path.join(PIPE, 'registers', 'OLK', '2026-12-22')
E = html.escape; load = lambda *p: json.load(open(os.path.join(PIPE, *p), encoding='utf-8'))
STOPS = load('kraj', 'data', 'olomouc_stops.json'); TT = load('olomouc', 'data', 'derived', DAY, 'timetable.json'); CO = load('olomouc', 'data', 'derived', DAY, 'courses.json')['courses']
BT = load('olomouc-bus', 'data', 'derived', DAY, 'timetable.json'); FL = load('olomouc-bus', 'data', 'derived', DAY, 'fleet.json')['lines']; TS = load('olomouc', 'states', DAY + '.json'); BS = load('olomouc-bus', 'states', DAY + '.json')
tsv = lambda fn: list(csv.DictReader(open(os.path.join(SAVE, fn), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
ENT = collections.defaultdict(list); GL = {}
for r in tsv('save_entries.tsv'): ENT[r['name'].split(' ')[0]].append(r)
for r in tsv('save_lines.tsv'): GL[r['name'].split(' ')[0]] = r

# ---- names: the game's stop -> the timetable's
def norm(s):
    s = s.split(' / ')[-1]; s = re.sub(r'\[[^\]]*\]|<[^>]*>|\([^)]*\)?', '', s); s = re.sub(r'^Olomouc[,-]\s*', '', s.strip())
    return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()).strip()
SAME = {'odstavne stani fibichova': 'fibichova', 'vejvodskeho': 'vejdovskeho', 'u svateho morice': 'u sv morice', 'autobusove nadrazi': 'autobusove nadrazi podchod', 'trznice plocha': 'trznice'}
key = lambda s: SAME.get(norm(s), norm(s))

# ---- trams: Simutrans line -> card, game line
SIM = {'1': ('l1', '700001'), '2': ('l2', '700002'), '3': ('l3-5', '700003'), '4': ('l4', '700004'), '5': ('l3-5', '700005'), '6': ('l6', '700006'), '7': ('l7', '700007')}
def rows(s):
    b = TT['branches'].get('3/5', {}).get(s)
    return b['rows'] if b else TT['lines'][s]['schedule']
CORE = {'EVO1o': 'EVO1/o', 'VarioLF_plus_o': 'VarioLF plus/o', 'EVO1': 'EVO1', 'VarioLF': 'VarioLF', 'T3R_P': 'T3R.P', '01_Trio': '01 Trio'}
PAK = {'EVO 1/o': 'EVO1o', 'VarioLF+/o': 'VarioLF_plus_o', 'EVO 1': 'EVO1', 'T3R.P': 'T3R_P', 'VarioLFR.S': 'VarioLF', 'VarioLFR.E': 'VarioLF', 'VarioLF.E': 'VarioLF', 'Trio 2001': '01_Trio'}
def game_trams(no):
    out = collections.Counter(); odd = 0
    for part in GL[no]['objects'].split(' | '):
        n, objs = part.split('x ', 1); cores = [o.split('-', 4)[-1] if o.count('-') > 3 else o.split('-')[-1] for o in objs.split(' + ')]
        c = re.sub(r'_\d$|-reverse$', '', cores[0]) if cores[0] != 'EVO1' else 'EVO1'
        out[c] += int(n)
        if c in ('EVO1o', 'VarioLF_plus_o') and not cores[1].endswith('-reverse'): odd += int(n)
    return out, odd
def card_trams(s):
    out = collections.Counter()
    for c in CO:
        if c['uncertain'] in ('am', 'spare') or (c.get('branch') or c['line']) != s: continue
        out[PAK[next(v for v in c['veh'] if v['set'] == c['final'])['types'][0]]] += 1
    return out
sets = lambda c: ', '.join(f'{n} × {CORE[k]}{"" if k == "01_Trio" else " pair"}' for k, n in sorted(c.items()))
CHG = {}; need = collections.Counter(); have = collections.Counter(); nodd = {}
for s, (cid, no) in SIM.items():
    es = [e for e in ENT[no] if not e['stop'].startswith('[waypoint')]; calls = []
    for e in es:
        if calls and calls[-1][0] == key(e['stop']): calls[-1][1].append(e)
        else: calls.append((key(e['stop']), [e]))
    if calls[0][0] == calls[-1][0]: calls[0] = (calls[0][0], calls.pop()[1] + calls[0][1])
    legs = [g for g in STOPS[cid] if g['line'] == s and (g.get('sim') or s) == s]; first = next(g for g in legs if key(g['fr']) in (calls[0][0], calls[-1][0]) or key(g['fr']) == calls[0][0])
    legs = legs[legs.index(first):] + legs[:legs.index(first)]; mine = [z for g in legs for z in g['stops'][:-1]]
    i = [c[0] for c in calls].index(key(mine[0])); assert [key(z) for z in mine] == [c[0] for c in calls[i:] + calls[:i]], ('stops differ', no, [key(z) for z in mine], [c[0] for c in calls])
    todo = []; keep = []
    for r in rows(s):
        t = [e for c in calls if c[0] == key(r['o']) for e in c[1] if int(e['every'] or 0)]; assert len(t) == 1, (no, r['o'], t)
        t = t[0]; old, new = int(t['offset']), r['set'][0]; assert int(t['every']) == r['every'] and len(r['set']) == 1 and t['also_at'] in ('', str(old)), (no, r, t)
        if t['stop_type'] == '1': assert new == r['real'][0] and old == new, (no, r, t); keep.append((r['o'], old))
        elif old != new: todo.append((r['o'], old, new, r['every']))
        else: keep.append((r['o'], old))
    a, odd = game_trams(no); b = card_trams(s); need += b; have += a; out, inn = a - b, b - a
    if odd: nodd[no] = odd
    li = [f'{E(o)}: <b>Offset {x} → {y}</b>, every {ev} stays.' for o, x, y, ev in todo] + [f'{E(o)}: {x} stays (T stop).' for o, x in keep]
    li.append((f'Trams: {sum(a.values())} → {sum(b.values())}.' if sum(a.values()) != sum(b.values()) else f'Trams: {sum(a.values())}, as now.') + (f' In: {sets(inn)}.' if inn else '') + (f' Out: {sets(out)}.' if out else '') if (inn or out or sum(a.values()) != sum(b.values())) else f'Trams: the {sum(a.values())} it has.')
    CHG.setdefault(cid, []).append((no, s, li))
buy, park = need - have, have - need
tram = '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li id="chg-{cid}"><a href="#{cid}"><b>{" + ".join(x[1] for x in L)}</b></a><ul>' + ''.join(f'<li>Game line {no}{f" ({s})" if len(L) > 1 else ""}<ul>{"".join(f"<li>{t}</li>" for t in li)}</ul></li>' for no, s, li in L) + '</ul></li>' for cid, L in CHG.items()) + '</ul>'
trio = f' {", ".join(nodd)} has a VarioLF plus/o set of two front cars; the second car of such a pair is the -reverse one.' if nodd else ''

# ---- buses: the older lines have no times
OLD = {'11R+Z': ['700011', '700011R'], '11L': ['700011L'], '12+19': ['700012', '700019', '700019H'], '15': ['700015', '700015H'], '16': ['700016', '700016T'], '25': ['700025', '700025K']}
OLD.update({s['id']: ['7000' + s['id']] for s in BT['schedule'] if s['id'] not in OLD}); NOCARD = {'700010': '10', '700024': '24', '700029': '29'}
olds = [k for k, r in GL.items() if re.match(r'7000[1-9]\d', k)]; assert set(olds) == {x for v in OLD.values() for x in v} | set(NOCARD), set(olds) ^ ({x for v in OLD.values() for x in v} | set(NOCARD))
assert all(GL[k]['timed'] == '0' for k in olds)
bneed = {s['id']: s['need']['vehicles'] for s in BT['schedule']}
trs = ''.join(f'<tr><td><a href="#line-{E(s["id"])}"><b>{E(s["id"])}</b></a></td><td>{", ".join(OLD[s["id"]])}</td><td class="n">{sum(int(GL[k]["vehicles"]) for k in OLD[s["id"]])}</td><td class="n">{bneed[s["id"]]}</td></tr>' for s in BT['schedule'])
nob = sum(int(GL[k]['vehicles']) for k in olds)
NAMES = [('Farmak', 'Na Vlčinci CZECH-GEN'), ('Vejvodského', 'Vejdovského'), ('Hamerkská, MILO', 'Hamerská, ADM'), ('OLMO', 'Olma'), ('Slavonín, KOVO', 'Slavonín, Zolova'), ('Pavelkova, Koyo', 'Pavelkova'), ('Chomutov, škola', 'Chomoutov, škola'), ('Lošov, Slovinského', 'Lošov, Svolinského'),
         ('Droždín, dolní konec', 'Droždín, dol. konec'), ('Řepčín, Svatoplukova', 'Svatoplukova'), ('U Svatého Mořice', 'U Sv. Mořice'), ('Autobusové nádraží', 'Autobusové nádraží podchod')]
bus = (f'<h3>Buses</h3><p class="sub">The {len(olds)} older city bus lines in the save (700010 to 700061, {nob} buses) have no times. Build the lines from the cards, move the buses you can use, then delete the old lines, '
       f'but <b>keep 700010, 700024 and 700029</b>: these lines still run and have no card (see To check).</p><div class="tw"><table class="tlist"><thead><tr><th>Card</th><th>Old lines it replaces</th><th>Buses now</th><th>Needed</th></tr></thead><tbody>{trs}</tbody></table></div>'
       '<p class="sub"><b>Stops with another name in the game:</b> ' + '; '.join(f'{E(a)} = {E(b)}' for a, b in NAMES) + '; the stops of Horka are Horka nad Moravou there (Horka, Sedlisko = Horka nad Moravou, Sedisko). Tržnice and Tržnice, plocha are one stop in the game. <b>Not in the game yet:</b> Stiborova (26, between Profesora Fuky and Neředín, krematorium) and FN, Zdravotníků (42).</p>')
game = ('<h2 id="chg">In the game</h2><p class="sub">Your save of 22 Dec 2026 against the cards.</p><h3>Trams</h3><p class="sub">The seven tram lines have all the stops of the cards, in the right order, and the right intervals. '
        'Their loops leave on the real minute: set them 1 min earlier. The times stand at the All off entries (at Fibichova the one at odstavné stání); keep them there.'
        f' {sum(have.values())} trams → {sum(need.values())}: {("you need " + sets(buy) + " more") if buy else "you have the types"}{"; left over: " + sets(park) if park else ""}.{trio}</p>' + tram + bus)

# ---- the page
nb = sum(1 for us in FL.values() for u in us if not u.get('spare')); nsim = len(SIM) + len(BT['schedule']); vd = lambda d: __import__('datetime').date.fromisoformat(d)
day = lambda d: f'{vd(d):%A} {vd(d).day} {vd(d):%b} {vd(d).year}'
lt = len(TS.get('replaced_sets', {})); lb = sum(1 for us in FL.values() for u in us if u.get('late') and not u.get('spare')); nd = sum(1 for us in FL.values() for u in us if u.get('designed') and not u.get('spare'))
word = lambda n: ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'][n] if n < 10 else str(n)
late_days = sorted([d for x in TS.get('replaced_sets', {}).values() for d in x['dates']] + [u['late'] for us in FL.values() for u in us if u.get('late')])
span = f'{vd(late_days[0]).day} {vd(late_days[0]):%b} – {vd(late_days[-1]).day} {vd(late_days[-1]):%b} {vd(late_days[-1]).year}' if late_days else ''
vdays = f'Vehicles: trams as recorded on {day(TS["vehicle_date"])} and buses on {day(BS["vehicle_date"])}, but {word(lt)} tram sets and {word(lb)} buses as recorded on workdays of {span}; the {nd} buses marked designed have no record on their line on those days.'
tocheck = '<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in (
    '<b>25</b> every 30 min needs 3 buses. Every hour, only the trips to and from Nový Dvůr, would need 2, but then Hamerská has half of its real buses.',
    '<b>10, 24 and 29</b> have no card. As lines they would be: 10 every hour, 2 buses (Řepčín 14:07 and 15:07, Civilní obrana 14:20 and 15:20), a direct bus between Civilní obrana, Povel, Fakultní nemocnice and Řepčín; '
    '24 every 2 hours, 1 bus (in reality the bus of 42), a direct bus from Nová Ulice to Technologický park; 29 every 48 min at its morning minutes, 1 bus, with U Zlaté koule, a stop on no card.',
    '<b>42</b> every 18 min. The real rounds are uneven (12:45, 12:56, 13:08, 13:24, 13:59, 14:10, 14:22, 14:34, 15:09, 15:44).',
    '<b>12+19</b> is one line because the real buses change between the two numbers at Holice and Průmyslová. Two lines (12 to Holice, 19 to Průmyslová) need 9 buses too. <b>3 + 5</b> stay two lines: the trams change there too, but one line saves no tram.',
    '<b>Short turns:</b> 13 at Šlechtitelů, 15 at Bukovany (every second bus), 18 at Skrbeň and 26 at Topolany leave 1 min after they come in, 21 at Aquapark 0 to 2 min after, as the real buses do. If a bus is late there in the game, set that departure 1 min later; the number of buses stays the same.',
    "<b>61:</b> no bus is recorded on the line. The card has the Olympia centre's own bus, a SOR CN 12 of ARRIVA autobusy. In your save the line has a SOR NS 12 of MHD Třinec.")) + '</ul>'
leftout = ('<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px"><li><b>10</b> (Řepčín – Nová Ulice – Civilní obrana): few trips, seven from 13:20 to 15:55 and none later. All its stops are on other lines.</li>'
           '<li><b>24</b> (Nová Ulice – Technologický park): two afternoon trips, 13:39 and 15:20, by the bus of 42. Its stops are on 28 and 42.</li><li><b>29</b> (Tržnice – Globus): six morning trips, 5:44 to 7:44. Its stops are on other lines, except U Zlaté koule: 29 stops there three times in the morning, and regional buses stop there too.</li>'
           '<li><b>50, 51, 52:</b> night lines.</li><li><b>Short trips</b> of 12, 14, 19, 20, 21 and 25 that turn before the end, and trips to and from the garage.</li></ul>')
C = lambda sl, ids: [[sl, i] for i in ids]
spec = dict(page_title='Olomouc', output='Olomouc.html', title='Olomouc', eyebrow='Olomoucký kraj · city sheet · timetable of Tuesday 15 Dec 2026',
    lede=f'The trams and city buses of Olomouc in the afternoon peak, and the bus to the Olympia shopping centre. Timetable of Tuesday 15 Dec 2026; it is the same in January 2027. {vdays} Each card lists its stops in the order to build them.',
    stats=[[str(sum(need.values())), 'trams'], [str(nb), 'buses'], [str(nsim), 'Simutrans lines']],
    groups=[dict(id='tram', label='Trams', title='Trams', mode='tram', cards=C('olomouc-tram-peak-fleet', ['l1', 'l2', 'l3-5', 'l4', 'l6', 'l7'])),
            dict(id='bus', label='Buses', title='Buses', mode='bus', city_bus=True, cards=C('olomouc-bus-peak-fleet', ['line-' + s['id'] for s in BT['schedule']]),
                 join=[dict(id='line-11', label='11', cards=[['line-11R+Z', '11 Radíkov + ZOO'], ['line-11L', '11 Lošov']])])]      # one card per real line (owner, 31 Dec 2026)
   ,
    sections=[dict(id='chg', nav='In the game', place='top', html=game), dict(id='tocheck', nav='To check', place='top', html=tocheck), dict(id='leftout', nav='Left out', place=None, html=leftout)]
        + [dict(**{'from': f}, id=i, nav=n, new_id=k, h2=n) for f, i, n, k in (('olomouc-bus-peak-fleet', 'pak', 'Pak objects: buses', 'pak-bus'), ('olomouc-tram-peak-fleet', 'pak', 'Pak objects: trams', 'pak-tram'),
           ('olomouc-bus-peak-fleet', 'depots', 'Depot: buses', 'dep-bus'), ('olomouc-tram-peak-fleet', 'depots', 'Depot: trams', 'dep-tram'), ('olomouc-bus-peak-fleet', 'notcounted', 'Not counted', 'nc-bus'))]
        + [dict(id='stations', nav='Station objects', place=None, html='<h2 id="stations">Station objects</h2><ul class="sub" style="padding-left:20px"><li><b>Tram stop Hlavní nádraží:</b> <span class="pak">VZ-StationsOLK-Tram-HlavniNadrazi</span>, drawn after the real one, installed.</li><li>The station Olomouc hlavní nádraží itself is on the Olomoucko page.</li></ul>')],
    how=['<b>Typing the values.</b> Offsets count from 01:00. Where the vehicle turns on a loop the value is 1 min early, with the real minute under it; T stops (U Kapličky, Pavlovičky) and through stops keep the real minute. Leave up to stays automatic.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'],
    stops='olomouc_stops.json', slug='olomouc')
json.dump(spec, open(os.path.join(HERE, 'sheets', 'olomouc.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
txt = re.sub(r'<li[^>]*>', '\n- ', game + tocheck + leftout); print(re.sub(r'<[^>]+>', ' ', txt)); print('need', dict(need), 'have', dict(have))
