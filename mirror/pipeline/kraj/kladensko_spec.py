"""sheets/kladensko.json: the per-kraj page of okres Kladno (17 Dec 2026).
python3 kraj/kladensko_spec.py, then python3 kraj/build.py kladensko, python3 kraj/check.py kladensko and python3 kraj/kladensko_check.py.

- Regional buses: every card of PID Kladensko (repo data/kraje.json), word for word; its own sections carried for them.
- Town buses: the Kladno town lines (MHD Kladno, Arriva City, licences 2256xx), which are not in PID: designed here with the bus method
  in pipeline/kladensko (cards "%kladensko" with {"town": licence}, drawn by adapters/kladensko.py on regional.py's Region).
- Coach: 000183 Tjačiv – Kladno (data/kladensko_coaches.json from kladensko_coaches.py, drawn by adapters/kladensko.py).
- Trains: the plan's train cards (Trains PID), their change list cut to this page, and the trains the rail sheet lists as not modelled."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
SID = 'kladensko'
E = lambda s: html.escape(str(s), quote=False)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
ME = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == SID)
num = lambda lab: (int(re.sub(r'\D', '', lab) or 0), lab)
bus = [c for c in ME['cards'] if c[0].startswith('pid-')]
rail = [c for c in ME['cards'] if c[0].startswith('trains-')]
lab = {(s, c): b.src(s).lines[c]['label'] for s, c in ME['cards']}
bus.sort(key=lambda c: num(lab[tuple(c)]))
ORDER = ['s5', 's45', 'r45', 's40', 's40l']
rail.sort(key=lambda c: ORDER.index(c[1])); assert len(rail) == len(ORDER)

need = nsim = 0
for s, c in bus:
    a = b.src(s).article(c)
    need += int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1)))
    m = re.search(r'<b>(\d+) Simutrans lines?', a); nsim += int(m.group(1)) if m else 1

# ------------------------------------------------------------------ the new town lines (pipeline/kladensko) and the coach
F = os.path.join(PIPE, SID); town = []; ap = []; lo = []; town_need = town_sim = 0
if os.path.exists(os.path.join(F, 'data', 'derived', 'schedule.json')):
    S = json.load(open(os.path.join(F, 'data', 'derived', 'schedule.json'), encoding='utf-8')); COV = S.pop('_coverage')
    CF = json.load(open(os.path.join(F, 'config.json'), encoding='utf-8')); LB = CF.get('line_labels', {})
    for L, x in S.items():
        if not x['sim']: continue
        names = {y['name'] for y in x['sim']}
        label = ' + '.join(sorted(names)) if len(names) == 1 and ' + ' in next(iter(names)) else LB.get(L)
        town.append(['%' + SID, 'l-' + L, dict({'label': label} if label else {}, town=L)])
        town_need += sum(y['need'] for y in x['sim']); town_sim += len(x['sim'])
    # typed departures with no real bus leaving that stop within 3 minutes, 13:00-19:00 (pipeline/kladensko/scripts/claims_check.py)
    GH = json.load(open(os.path.join(F, 'data', 'derived', 'ghosts.json'), encoding='utf-8'))
    byk = {}
    for z in GH: byk.setdefault((z['name'], z['fr'], z['inwin']), []).append(z)
    for inwin in (True, False):
        for (nm_, fr, w), zs in byk.items():
            if w != inwin: continue
            ts = ', '.join(z['clock'] + (f" ({E(z['knot'])})" if z['knot'] else '') for z in zs)
            ap.append((inwin, f"<b>{E(nm_)}</b> from {E(fr)}: {ts}"))
    town.sort(key=lambda c: c[1])
    for s_, v in COV.get('uncovered', {}).items(): lo.append(f"<b>{E(s_)}</b> ({E(', '.join(LB.get(l, l) for l in v['lines']))}): {E(v.get('why') or CF.get('coverage_exceptions', {}).get(s_, ''))}")
    for L, why in CF.get('unmodelled', {}).items(): lo.append(f"<b>{E(LB.get(L, L))}:</b> {E(why)}")
    OC = CF.get('owner_checks', [])
else:
    CF = {}; OC = []
COACH = json.load(open(os.path.join(HERE, 'data', 'kladensko_coaches.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'data', 'kladensko_coaches.json')) else {}
coach = [['%kladensko', 'c-' + lic[-3:], {'coach': lic}] for lic in sorted(COACH)]

def body(sec):
    return re.sub(r'^<h2[^>]*>[\s\S]*?</h2>', '', b.src('pid-kladensko').h2(sec))

# the rail change list, cut to this page's train cards that still have something to type: a card marked built with its current hash
# (the owner entered its change, S5 + S45, S45 and R45 on 11 and 12 Dec) is named, not listed (in-game rule: the list is for the amber lines)
def mark(c):
    m = b.REG.get(c[0], {}).get('lines', {}).get(c[1]); return m if m and m['hash'] == b.src(c[0]).lines[c[1]]['hash'] else None
DMY = lambda d: f'{int(d[8:10])} Dec' if d and d[5:7] == '12' else d
entered = [(lab[tuple(c)], mark(c)['at']) for c in rail if mark(c)]
def rail_changes(keep):
    h = b.only_items(b.src('trains-pid').h2('changes'), keep, 't-', None)
    if not h: return ''
    lis = re.findall(r'<ul class="sub" style="padding-left:20px">([\s\S]*)</ul>$', h)[0]
    return re.sub(r'<li>(\s*<b>)?(\s*)<a href="#t-([^"]+)"', lambda m: f'<li id="chg-t-{m.group(3)}">{m.group(1) or ""}{m.group(2)}<a href="#t-{m.group(3)}"', lis)
chg = rail_changes([c for s, c in rail if not mark([s, c])])
assert {'t-' + c for s, c in rail if c in b.change_items(s) and not mark([s, c])} <= set(re.findall(r'id="chg-(t-[^"]+)"', chg))
nochg = [lab[tuple(c)] for c in rail if b.REG.get(c[0], {}).get('lines', {}).get(c[1]) and not mark(c) and f'id="chg-t-{c[1]}"' not in chg]
inline = [lab[tuple(c)] for c in rail if f'id="chg-t-{c[1]}"' in chg and c[1] not in b.change_items(c[0]) and b.REG.get(c[0], {}).get('lines', {}).get(c[1]) and not mark(c)]
game_rail = dict(id='chg', nav='In the game', place='top', html='<h2 id="chg">In the game: trains</h2><p class="sub">What to type for the trains, compared with your save of 28 December 2026. '
                 + ('Built as their cards show, nothing to type: ' + ', '.join(f'{n} (marked on {DMY(d)})' for n, d in entered) + '. ' if entered else '')
                 + (f'{", ".join(inline)}: the change is in this list only (no box on the card). ' if inline else '')
                 + 'The buses of okres Kladno are not built yet (their lines in the save are listed under "In the game: buses"; the Kladno town lines and coach 183 are not in the save).'
                 + (f' {", ".join(nochg)}: marked as changed since you built it, but the train sheet has no entry for it.' if nochg else '') + '</p><ul class="sub" style="padding-left:20px">' + chg + '</ul>')

def pick(slug, sec, keys):
    lis = re.findall(r'<li>[\s\S]*?</li>', b.src(slug).h2(sec))
    out = [li for li in lis if any(k in b.text_of(li) for k in keys)]
    assert out, (slug, sec, keys)
    return out
nm = pick('trains-pid', 'notmodelled-3', ['Praha times below', 'R45 peak trains', 'R45 and Sp to and from Blatno', 'S5, S45 and S50', 'S45 extra', 'Single trains', 'S40 peak extras'])
X = os.path.join(HERE, 'data', SID + '_extra.json')
EXTRA = json.load(open(X, encoding='utf-8')) if os.path.exists(X) else {}
# Trains: PID names the Praha – Slaný pair by its old numbers: the 2027 timetable has 2494 / 2495 (Slaný – Praha-Vršovice, via Praha-Holešovice)
nm = [li.replace('Sp 1494 / 1495, one way each', 'Sp 1494 / 1495, one way each; 2494 / 2495 in the 2027 timetable, Slaný 6:26 → Praha-Vršovice and back from Praha-Vršovice 15:40') for li in nm]
assert sum('2494 / 2495 in the 2027' in li for li in nm) == 1
nm += EXTRA.get('rail_not_modelled', [])
rail_nm = dict(id='notmodelled', nav='Trains not modelled', html='<h2 id="notmodelled">Trains not modelled</h2><p class="sub">From the train sheet, for the lines on this page.</p><ul class="sub" style="padding-left:20px">' + ''.join(nm) + '</ul>')

groups = []
if town: groups.append(dict(id='town', label='Town', title='Kladno town buses', mode='town', sub=EXTRA.get('town_sub', ''), cards=town))
groups.append(dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[list(c) for c in bus]))
if coach: groups.append(dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=coach))
groups.append(dict(id='rail', label='Trains', title='Trains', mode='rail', sub='S50 Kladno – Rakovník and R24 Praha – Kladno – Rakovník are on the Berounsko · Rakovnicko page.', cards=[list(c) for c in rail]))

sections = [game_rail]
chk = ''
if OC: chk += ''.join(f'<p class="sub"><b>{E(CF.get("line_labels", {}).get(L, L))}:</b> {E(what)} The other way: {E(alt)}</p>' for L, what, alt in OC)
if ap:
    chk += ('<p class="sub">Kladno town lines: typed departures with no real bus leaving that stop within 3 minutes (13:00 – 19:00). In the hours the line is timed for:</p>'
            '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{a}.</li>' for w, a in ap if w) + '</ul>'
            '<p class="sub">Outside them (the pattern repeating through the afternoon):</p><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{a}.</li>' for w, a in ap if not w) + '</ul>')
sections.append(dict(id='checks', nav='To check', place='top', html='<h2 id="checks">To check</h2>' + (f'<h3 class="okres" style="margin:14px 0 4px">Kladno town buses</h3>{chk}<h3 class="okres" style="margin:14px 0 4px">Regional buses</h3>' if chk else '') + body('checks')))
sections.append(dict(from_='pid-kladensko'))
sections[-1] = dict(id='stations', nav='Transfer stops', **{'from': 'pid-kladensko'})
um = '<h2 id="unmodelled">Not modelled</h2>' + (('<h3 class="okres" style="margin:14px 0 4px">Kladno town buses and coaches</h3><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo + EXTRA.get('left_out', [])) + '</ul><h3 class="okres" style="margin:14px 0 4px">Regional buses</h3>') if lo or EXTRA.get('left_out') else '') + body('unmodelled')
sections.append(dict(id='unmodelled', nav='Not modelled', html=um))
sections.append(rail_nm)
if EXTRA.get('lines_html'): sections.append(dict(id='lines', nav='Every line', html=EXTRA['lines_html']))
if EXTRA.get('partners_html'): sections.append(dict(id='partners', nav='Through buses', html=EXTRA['partners_html']))
game_bus = re.sub(r'^<h2 id="game">In the game</h2>', '<h2 id="game">In the game: buses</h2>', b.src('pid-kladensko').h2('game'), count=1)
assert game_bus.startswith('<h2 id="game">In the game: buses</h2>')
sections += [dict(id='coverage', nav='Coverage', **{'from': 'pid-kladensko'}), dict(id='game', nav='Buses in the save', html=game_bus)]
if town: sections.append(dict(id='depots-town', nav='Town operators', html=EXTRA.get('town_ops_html', '')))
sections += [dict(id='depots', nav='Operators', **{'from': 'pid-kladensko'}), dict(id='pak', nav='Pak128 objects', **{'from': 'pid-kladensko'})]
sections = [s for s in sections if s.get('html', True)]
cneed = sum(x['need'] for x in COACH.values())
stats = [[str(need + town_need + cneed), 'buses and coaches needed'], [str(nsim + town_sim + len(COACH)), 'bus lines in Simutrans']]
spec = dict(slug=SID, page_title='Kladensko', output='Kladensko.html', title='Kladensko',
            eyebrow='Středočeský kraj · okres Kladno · buses: timetable of Tuesday 15 Dec 2026 · trains: 11–15 Jan 2027',
            lede=('The town buses of Kladno, the regional buses, the coach and the trains of okres Kladno on one page. ' if town else 'The regional buses and the trains of okres Kladno on one page. ')
                 + 'Regional buses: the PID timetable of Tuesday 15 Dec 2026 (valid from 13 Dec), buses as seen on the PID live map on Monday 2 Nov 2026, designed ones from Tuesday 3 Nov. '
                 + ('Kladno town buses and the coach: the CIS JŘ bus timetables valid on Tuesday 15 Dec 2026 (export of 9 Dec); their buses are still to be picked. ' if town else '')
                 + 'Trains: an ordinary workday of 11–15 Jan 2027 (timetable 2027), compared with the save of 2 Dec 2026. Each bus card lists its stops in the order to build them.',
            stats=stats,
            how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real minute is shown under it. Every 0 = no timetable (the bus leaves on arrival).',
                 '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others. L = odd hours, S = even hours, (x) = request stop.',
                 '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'],
            groups=groups, sections=sections)
json.dump(spec, open(os.path.join(HERE, 'sheets', SID + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(SID, {g['id']: len(g['cards']) for g in groups}, 'buses', need, '+', town_need, '+ coaches', cneed, 'Simutrans lines', nsim, '+', town_sim, '+', len(COACH), 'no real bus', len(ap), 'left out', len(lo), 'entered', entered)
