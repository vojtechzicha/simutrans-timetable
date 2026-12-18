"""Writes sheets/frydek-mistek.json, sheets/trinec.json and sheets/frydecko-tesinsko.json from the 15 Dec 2026 state of the ODIS Těšínsko /
Třinecko / Frýdecko sheet (odis-regional-tfj/states/2026-12-15) and the per-kraj plan (cr-plan/data/derived/structure.json), and prints the
plan's lines of each page: on a card, on another card, or left out with the reason.   python3 -I kraj/tfj_pages.py; then build.py / check.py.
Cards are drawn by adapters/<page>.py (tfj_common.py). The change list compares every Simutrans line with the 20 Oct state (old -> new)."""
import html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
NEW = json.load(open(os.path.join(PIPE, 'odis-regional-tfj/states/2026-12-15/data/derived/schedule.json'), encoding='utf-8'))
OLD = json.load(open(os.path.join(PIPE, 'odis-regional-tfj/data/derived/schedule.json'), encoding='utf-8'))
CN = json.load(open(os.path.join(PIPE, 'odis-regional-tfj/states/2026-12-15/config.json'), encoding='utf-8'))
HOME = {'365': ('odis-regional-havirovsko-karvinsko-orlovsko', 'odis-regional-hko'), '371': ('odis-novojicinsko-bilovecko', 'odis-regional-novojicinsko'),
        '662': ('odis-novojicinsko-bilovecko', 'odis-regional-novojicinsko')}
for L, (_, folder) in HOME.items():
    OLD[L] = json.load(open(os.path.join(PIPE, folder, 'data/derived/schedule.json'), encoding='utf-8'))[L]
ST = json.load(open(os.path.join(PIPE, 'cr-plan/data/derived/structure.json'), encoding='utf-8'))['sheets']
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
num = lambda L: int(re.sub(r'\D', '', L) or 0)

def typed(s, g):
    if g['untimed']: return 'no timetable (Departure every 0)'
    v = g['set']; P = s['every']
    return f"every {P}, Offset {v[0]}" + (f", Also at {', '.join(map(str, v[1:]))}" if len(v) > 1 else '')
def short(x):
    """the stop without its town, unless that leaves only a generic name (autobusová stanice, železniční stanice, …)"""
    t = x.split(', ', 1)[-1] if x.count(', ') >= 1 else x
    return x if t in ('autobusová stanice', 'železniční stanice', 'autobusové nádraží', 'konečná', 'střed', 'náměstí', 'škola') else t
def change_items(lines):
    out = []
    for L in sorted(lines, key=num):
        n = NEW.get(L); o = OLD.get(L)
        if not n: continue
        items = []
        on = {s['name']: s for s in (o or {}).get('sim', [])}; nn = {s['name']: s for s in n['sim']}
        for name, s in nn.items():
            os_ = on.get(name)
            if not os_:
                items.append(f"<li><b>{E(name)}</b>: a line to build, {E(s['need'])} bus{'es' if s['need'] != 1 else ''}: " + '; '.join(
                    f"{E(short(g['fr']))} {E(typed(s, g))}" for g in s['legs']) + '</li>'); continue
            ch = []
            for g in s['legs']:
                h = next((x for x in os_['legs'] if x['fr'] == g['fr'] and x['to'] == g['to'] and x['untimed'] == g['untimed']), None)
                if not h: ch.append(f"{E(short(g['fr']))}: new entry, {E(typed(s, g))}")
                elif (os_['every'], h['set']) != (s['every'], g['set']): ch.append(f"{E(short(g['fr']))}: {E(typed(os_, h))} → {E(typed(s, g))}")
            for h in os_['legs']:
                if not any(x['fr'] == h['fr'] and x['to'] == h['to'] and x['untimed'] == h['untimed'] for x in s['legs']):
                    ch.append(f"{E(short(h['fr']))} → {E(short(h['to']))}: entry no longer in the line")
            if os_['need'] != s['need']: ch.append(f"buses {os_['need']} → {s['need']}")
            # stops the line gains or loses (a stop renamed shows as one out, one in)
            so = {z for x in os_['legs'] for z in x['stops']}; sn = {z for x in s['legs'] for z in x['stops']}
            if sn - so: ch.append('stops in: ' + ', '.join(sorted(map(short, sn - so))))
            if so - sn: ch.append('stops out: ' + ', '.join(sorted(map(short, so - sn))))
            if ch: items.append(f"<li><b>{E(name)}</b>: " + '; '.join(ch) + '</li>')
        for name in on:
            if name not in nn: items.append(f"<li><b>{E(name)}</b>: no longer a line of its own; delete it in the game</li>")
        if items: out.append(f'<li id="chg-l-{E(L)}"><a href="#l-{E(L)}">{E(L)}</a><ul>{"".join(items)}</ul></li>')
    return out

def section_changes(lines, extra=()):
    it = change_items(lines) + list(extra)
    if not it: return None
    return dict(id='chg', nav='Changes', place='top', html='<h2 id="chg">Changes from the sheet of 25 Oct 2026</h2><p class="sub">The register has '
                'none of these lines in the game. If you built from the earlier sheet, this is what to type: old → new values per entry, '
                'and buses.</p><ul class="sub" style="padding-left:20px">' + ''.join(it) + '</ul>')
def section_left(items):
    return dict(id='leftout', nav='Left out', html='<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px">' +
                ''.join(f'<li><b>{E(L)}</b> {E(r)}</li>' for L, r in items) + '</ul>')
def section_checks(keys):
    it = [x for x in CN['owner_checks'] if x[0].split()[0] in keys]
    if not it: return None
    return dict(id='tocheck', nav='To check', place='top', html='<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">' +
                ''.join(f'<li><b>{E(a)}</b>: {E(b)} <i>Slower option:</i> {E(c)}</li>' for a, b, c in it) + '</ul>')

HOW = ['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count '
       'from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real time is shown under it.',
       '<b>Stops.</b> Each Simutrans line lists its stops in the order to type them, both ways: the route its own typed minutes run. Other routes '
       'of the same trips are named under the list with their times. Bold = a timed entry.',
       '<b>Buses.</b> As seen on the ODIS live map on Tuesday 20 Oct 2026 (no newer poll), each kept on its line where it ran the same trip; '
       '“designed” buses are chosen from the operator’s fleet.']
CARD_LINES = [L for L in NEW if not L.startswith('_')]
def cards_of(prefixes=None, only=None, extra=()):
    ls = [L for L in CARD_LINES if (only and L in only) or (prefixes and any(lic.startswith(prefixes) for lic in NEW[L]['lics']))]
    return [[p, f'l-{L}'] for L in sorted(ls, key=num) for p in [None]] + list(extra)

def page(name, title, eyebrow, lede, groups, sections, plan_id):
    sp = dict(slug=name, page_title=title, output=f'{title}.html', title=title, eyebrow=eyebrow, lede=lede, stats=[], how=HOW, groups=groups,
              sections=[x for x in sections if x])
    json.dump(sp, open(os.path.join(HERE, 'sheets', name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # the plan's lines of this page: on a card, on another card, or left out
    on = {c[1] for g in groups for c in g['cards']}
    print(f'== {name}: {sum(len(g["cards"]) for g in groups)} cards')
    for l in sorted(ST[plan_id]['lines'], key=lambda l: int(l['no'])):
        L = l['no']; cid = f'l-{L}'
        where = ('card ' + cid) if cid in on else ('card l383/l387' if f'l{L}' in on else
                ('on the card of 316' if L == '315' else 'LEFT OUT: ' + CN['unmodelled'].get(L, 'no version on 15 Dec (none in the 11 Dec export)' if L == '317' else '??')))
        print(f'   {L} {"/".join(l["lic"])}: {where}')
    for t in ST[plan_id]['trains']: print('   train', t['key'], t['n'], t['ends'][:1])
    return sp

def G(id_, label, title, mode, cards, slug):
    return dict(id=id_, label=label, title=title, mode=mode, cards=[[f'%{slug}', c[1]] + ([c[2]] if len(c) > 2 else []) for c in cards])

# ---- Frýdek-Místek: MHD 865xxx
fm_lines = [L for L in CARD_LINES if any(x.startswith('865') for x in NEW[L]['lics'])]
LEFT_FM = [('315', 'Its trips are the way out of the 316 bus: on the card of 316.'),
           ('317', 'No timetable valid on 15 Dec 2026 in the CIS JŘ export of 11 Dec (the old one ended on 12 Dec): left out, to recheck.')] + \
          [(L, CN['unmodelled'][L]) for L in ('319', '320')]
page('frydek-mistek', 'Frýdek-Místek', 'Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
     'The town buses of Frýdek-Místek (Transdev Slezsko) on the timetable of Tuesday 15 Dec 2026, which changed the network on 13 Dec; '
     'buses as seen on Tuesday 20 Oct 2026. Each card lists its stops in the order to build them.',
     [G('town', 'Town buses', 'Town buses', 'town', cards_of(only=fm_lines), 'frydek-mistek')],
     [section_checks({'302'}), section_changes(fm_lines), section_left(LEFT_FM),
      dict(id='notes', nav='Notes', html='<h2 id="notes">Notes</h2><ul class="sub" style="padding-left:20px"><li>Through buses: 315 and 316 are one '
           'bus round (on the card of 316).</li><li>Not shown to switch: 307 arrivals followed by 306, 309 or 312 departures at the station and '
           'the poliklinika within 3–5 min. These are the two hubs where most lines leave at those minutes, and the live map of 20 Oct predates '
           'the 13 Dec network, so there is no evidence that the buses run on; to recheck at the next poll.</li></ul>')], 'frydek-mistek')

# ---- Třinec: MHD 866xxx
tr_lines = [L for L in CARD_LINES if any(x.startswith('866') for x in NEW[L]['lics'])]
page('trinec', 'Třinec', 'Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
     'The town buses of Třinec (ARRIVA autobusy) on the timetable of Tuesday 15 Dec 2026; buses as seen on Tuesday 20 Oct 2026. Each card lists '
     'its stops in the order to build them.',
     [G('town', 'Town buses', 'Town buses', 'town', cards_of(only=tr_lines), 'trinec')],
     [section_checks({'702', '703', '706', '708'}), section_changes(tr_lines), section_left([(L, CN['unmodelled'][L]) for L in ('705', '710', '711')]),
      dict(id='notes', nav='Notes', html='<h2 id="notes">Notes</h2><ul class="sub" style="padding-left:20px"><li>At Třinec, Dolní Líštná, Sosna nemocnice '
           'the 701 and 715 buses sometimes swap (the live map of 20 Oct: 8 swaps, most buses stayed on one line all afternoon), so they stay two '
           'lines. Třinec, autobusová stanice and Třinec, autobusová stanice pod Kanadou are two stands of the bus station; the stop lists show '
           'which one a trip uses.</li></ul>')], 'trinec')

# ---- Frýdecko · Těšínsko: regional 861/863/864/871 + MHD Český Těšín 875 + 365, 371, 662 + 383, 387 (Ostrava bus sheet) + trains
ct_lines = [L for L in CARD_LINES if any(x.startswith('875') for x in NEW[L]['lics'])]
reg_lines = [L for L in CARD_LINES if L not in fm_lines + tr_lines + ct_lines and L != '355']
reg_cards = [[None, f'l-{L}'] for L in sorted(reg_lines + ['383', '387'], key=num)]
bus = dict(id='bus', label='Regional buses', title='Regional buses', mode='bus',
           cards=[['%frydecko-tesinsko', c[1] if c[1] not in ('l-383', 'l-387') else c[1].replace('l-', 'l'),
                   *([{'from': 'ostrava-bus-vypravenost', 'keep_hash': True}] if c[1] in ('l-383', 'l-387') else
                     [{'home': HOME[c[1][2:]][0]}] if c[1][2:] in HOME else [])] for c in reg_cards])
rail = dict(id='rail', label='Trains', title='Trains', mode='rail', cards=[['trains-odis', x] for x in ('o-s1', 'o-s2', 'o-s5', 'o-s6', 'o-s6v', 'o-s6f', 'o-s7')])
LEFT_R = [(L, CN['unmodelled'][L]) for L in sorted(CN['unmodelled'], key=num) if L not in ('315', '319', '320', '705', '710', '711')
          and not CN['unmodelled'][L].startswith('No trips on the day')]
page('frydecko-tesinsko', 'Frýdecko · Těšínsko', 'Moravskoslezský kraj · okresy Frýdek-Místek and Karviná (Těšínsko) · timetable of Tuesday 15 Dec 2026',
     'The regional buses of Frýdecko-Místecko, Frýdlantsko, Jablunkovsko–Třinecko and Českotěšínsko, the town buses of Český Těšín and the '
     'trains of the area. Buses: timetable of Tuesday 15 Dec 2026, vehicles as seen on Tuesday 20 Oct 2026; trains: 11–15 Jan 2027.',
     [G('town', 'Town', 'Town buses of Český Těšín', 'town', cards_of(only=ct_lines), 'frydecko-tesinsko'), bus, rail],
     [section_checks({'770', '722', '786', '980', '985', '346'}), section_changes(ct_lines + reg_lines, extra=[
         '<li><a href="#l-743">748</a><ul><li><b>748</b> (Střítež – Řeka): since 13 Dec numbered 743; rename it to 743 Střítež (rename service) '
         'and type the values on the 743 card. Line 748 itself has one round a day and no line of its own.</li></ul></li>']),
      section_left(LEFT_R),
      dict(id='notes', nav='Through buses', html='<h2 id="notes">Through and switching buses</h2><ul class="sub" style="padding-left:20px">'
           '<li><b>348 and 349</b> at Bílá, zámeček: the 349 rounds are run by 348 buses (zámeček 15:25 → 349 15:26 → back 16:02 → 348 16:06 '
           'to Ostravice; 16:36 → 16:50 → 17:06 the same; the timetable links them and the live map of 20 Oct showed it). Still two lines here: '
           'to be designed as one.</li><li><b>357 → 358</b> at Nošovice, střed: 357’s way back (Vojkovice 14:32) runs on as 358 14:50 to '
           'Frýdek; modelled on 357.</li><li><b>340 → 351</b> at Frýdek, Revoluční: the 14:15 from Ostrava runs on as 351 15:00 to Morávka, '
           'Lipové (once a day; 352 17:27 → 351 18:00 the same).</li><li><b>Into other sheets:</b> 365 with 366 / 369 at Havířov (Havířov '
           'sheet), 371 with 374 / 376 at Ostrava, Dubina (Novojičínsko), 980 with 985 at Ostrava, Náměstí Republiky (both here).</li></ul>'),
      dict(**{'from': 'odis-tesinsko-trinecko-frydecko', 'id': 'pak', 'nav': 'Pak128 objects'}),
      dict(**{'from': 'odis-tesinsko-trinecko-frydecko', 'id': 'depots', 'nav': 'Operators'})], 'frydecko-tesinsko')
