"""The per-kraj page of Novojičínsko: kraj/sheets/novojicinsko.json (buses from the kraj-wide handout, authoring/vehicles.py; cards drawn by kraj/adapters/novojicinsko.py; sections To check (with Stops with a gap), In the game (trains only: no bus
line of the page is built), Left out, Operators, Pak128 objects). Trains from kraj/data/novojicinsko_rail.json when it exists.
python3 -X utf8 authoring/page_spec.py   then   python3 kraj/build.py novojicinsko   (from pipeline/)"""
import collections, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'authoring')); import vehicles as VE; from full_names import full
E = lambda s: html.escape(str(s), quote=False)
ld = lambda p: json.load(open(p, encoding='utf-8'))
CF = ld(os.path.join(ROOT, 'config.json')); S = ld(os.path.join(ROOT, 'data', 'derived', 'schedule.json')); cov = S.pop('_coverage'); SL = ld(os.path.join(ROOT, 'page', 'slots.json'))
PL = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'plan.json'))['S']['novojicinsko']

# ---------------------------------------------------------------------------------------- buses: the kraj-wide handout
sims = [(L, y) for L, x in S.items() for y in x['sim']]; BUS = [(y['name'], v) for _, y in sims for v in VE.of(y['name'], y['need'])]
need = len(BUS); src = collections.Counter(v['src'] for _, v in BUS)
twice = [k for k, n in collections.Counter(v['plate'] or v['num'] for _, v in BUS).items() if n > 1]; assert not twice, ('a bus on two lines', twice)

# ---------------------------------------------------------------------------------------- To check
tm = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
sh = lambda s: re.sub(r'^(Nový Jičín|Kopřivnice|Bílovec|Odry|Hranice|Valašské Meziříčí), (autobusové nádraží|autobusová stanice|restaurace Beseda)$', r'\1', s).replace('Ostrava, Mor.Ostrava, ', 'Ostrava, ')
tr = ''
for L, x in S.items():
    own = [L] + [k for k, v in CF['on_card'].items() if v == L]; no = collections.OrderedDict()
    for q in own:
        for t in SL['lines'].get(q, {}).get('noslot', []): no.setdefault((q if len(own) > 1 else '', t['fr'], t['to']), []).append(t['dep'])
    gh = []
    for y in x['sim']:
        for k, v in SL['rows'][y['name']].items():
            g = y['legs'][int(k)]; miss = [z for z in v if 'dep' not in z]
            if g['untimed'] or not miss: continue
            if y['every'] < 480: gh.append(f'{y["name"]} from {sh(g["fr"])}: {len(miss)} of {len(v)}')
            else: gh.append(f'{y["name"]} from {sh(g["fr"])}: ' + ', '.join(z['t'] + (f' (really {z["other"]})' if z['other'] else '') for z in miss))
    if not no and not gh: continue
    a = '; '.join((f'{q}: ' if q else '') + f'{E(sh(f))} → {E(sh(t))} {", ".join(v)}' for (q, f, t), v in no.items())
    tr += f'<tr><td><a href="#l-{L}">{E(L)}</a></td><td>{a or "–"}</td><td>{"<br>".join(E(z) for z in gh) or "–"}</td></tr>'
sp = lambda v: ' · '.join(map(sh, v)) if len(v) < 4 else f'{sh(v[0])} – {sh(v[-1])} ({len(v)} stops)'
few = sorted(SL['fewer'].items(), key=lambda q: q[1][1] - q[1][0])
gaps = ('<details id="gaps"><summary>Stops with a gap</summary><p class="sub">Every stop with a bus between 13:00 and 19:00 is on a line of this page or of a neighbouring one'
        + (', except ' + '; '.join(f'<b>{E(s)}</b>, {E(CF["coverage_exceptions"][s])}' for s in cov['uncovered']) if cov['uncovered'] else '.') + '</p>'
        '<p class="sub"><b>Fewer buses than in reality</b> between 12:00 and 20:00: ' + '; '.join(f'{E(s)} {b} instead of {a}' for s, (a, b) in few) + '.</p>'
        '<p class="sub"><b>A direct bus missing.</b> Some buses of a line take a second road or run on farther than the row here. These real buses have no direct one here:</p>'
        '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b>{E(x["line"])}</b> {", ".join(x["at"])}: {E(sp(x["stops"]))} → {E(", ".join(x["towns"]) if len(x["towns"]) < 5 else x["towns"][0] + " – " + x["towns"][-1])}</li>' for x in SL['lost']) + '</ul></details>')
checks = ('<h2 id="checks">To check</h2><p class="sub">Lines with four or more real buses each way run at even intervals here, so many departures are not the real minute. '
          f'{SL["nstops"] - len(few)} of the {SL["nstops"]} stops have at least as many departures as in reality; the other {len(few)} are under Stops with a gap. The first table lists the real buses between 12:00 and 20:00 that have no departure here within '
          '3 minutes, and the departures here with no real bus. "Really 5:13" = a real bus at that time in the morning or evening, eight or sixteen hours apart.</p>'
          '<p class="sub"><b>677:</b> three real buses an afternoon (15:01, 16:02 and 18:02) take Klimkovice, Josefovice to Studénka and Nový Jičín; here none does. The other way, with the same 3 buses: every 120, four rows instead of two, from Nový Jičín at Offset 65 and 5, from Svinov at 34 by Josefovice and at 94 by Bravantice.</p>'
          '<details><summary>Line by line</summary><div class="types"><table class="tlist"><thead><tr><th>Line</th><th>Real buses with no departure here</th><th>Departures with no real bus</th></tr></thead><tbody>' + tr + '</tbody></table></div></details>' + gaps)

# ---------------------------------------------------------------------------------------- trains, In the game, Left out, Stops with a gap
rf = os.path.join(PIPE, 'kraj', 'data', 'novojicinsko_rail.json'); RL = ld(rf) if os.path.exists(rf) else None
new = [l['id'] for l in (RL or {}).get('lines', []) if not l['id'].endswith('-built')]
rail = [[c[0], c[1]] for c in PL['cards'] if c[0].startswith('trains-') and c[1] not in new and c[1] not in (RL or {}).get('gone', {})] + [['@novojicinsko_rail', i, {}] for i in new]
chg = ''
if RL and RL.get('changes'):
    chg = ('<h2 id="changes">In the game: changes for the trains</h2><p class="sub">Your save against the cards. No bus line of this page has times in the save: build the buses from their cards.</p>'
           '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li id="chg-t-{c["id"].removeprefix("chg-")}"><a href="#t-{c["id"].removeprefix("chg-")}">{E(c["line"])}</a>: {E(c["text"])}</li>' for c in RL['changes']) + '</ul>')
lo = [f'<b>{E(L)}:</b> {E(w)}' for L, w in sorted(CF['unmodelled'].items())] + [f'<b>{E(k)}:</b> on the card of <a href="#l-{v}">{E(v)}</a>.' for k, v in sorted(CF['on_card'].items())]
lo += [f'<b>{E(a)}:</b> {E(b)}' for st, a, b in CF['network_state'] if st == 'out']
unm = full(''.join(f'<li>{x}</li>' for x in lo)) + ((RL.get('sections') or {}).get('unmodelled') or RL.get('not_modelled_html') or '' if RL else '')
# ---------------------------------------------------------------------------------------- Operators and Pak128 objects, from the same buses
ops = collections.defaultdict(list); pk = collections.Counter()
for n, v in BUS: ops[v['operator'], 'extra' if v['src'] == 'extra' else v['garage']].append((n, v)); pk[v['type'], v['paint'], VE.pak(v)] += 1
said = [f'{src["seen"]} seen on their lines'] + ([f'{src["designed"]} free buses of the same garage'] if src['designed'] else []) + ([f'{src["extra"]} extra buses, where the operator has no free one left'] if src['extra'] else [])
place = lambda g: 'extra buses' if g == 'extra' else f'garage {g}' if g else 'garage not in the register'
opsh = '<h2 id="depots">Operators</h2>' + f'<p class="sub">{need} buses{", all seen on their lines" if src["seen"] == need else ": " + ", ".join(said)}.</p><div class="depots">' + ''.join(
    f'<div class="depot"><header><h3>{E(o)}<small>{E(place(g))}</small></h3><b class="core">{len(v)}</b></header><ul class="vs">' + ''.join(VE.li(b, n) for n, b in sorted(v, key=lambda q: VE.num(q[1]))) + '</ul></div>'
    for (o, g), v in sorted(ops.items(), key=lambda kv: (kv[0][1] == 'extra', -len(kv[1])))) + '</div>'
pakh = ('<h2 id="pak">Pak128 objects</h2><div class="types"><table class="tlist"><thead><tr><th>Type and paint</th><th>Object</th><th class="n">Buses</th></tr></thead><tbody>'
        + ''.join(f'<tr><td>{E(t)}<br><span class="pak">{E(p)}</span></td><td class="mono">{VE.pak_text(*o)}</td><td class="n">{c}</td></tr>' for (t, p, o), c in sorted(pk.items(), key=lambda kv: (kv[0][2][1], -kv[1]))) + '</tbody></table></div>')

# ---------------------------------------------------------------------------------------- groups
LABEL = {'601': '601–604', '288': '288 + 674', '371': '371 + 372', '637': '637 + 636'}
town = [L for L in S if L in ('601', '611')]
card = lambda L: ['%novojicinsko', 'l-' + L, {'label': LABEL[L]} if L in LABEL else {}]
groups = [dict(id='town', label='Town', title='Town buses', mode='town', cards=[card(L) for L in sorted(town, key=int)]),
          dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[card(L) for L in sorted((L for L in S if L not in town), key=int)]),
          dict(id='rail', label='Trains', title='Trains', mode='rail', cards=rail)]
spec = dict(slug='novojicinsko', page_title='Novojičínsko', output='Novojičínsko.html', title='Novojičínsko',
            eyebrow='Moravskoslezský kraj · okres Nový Jičín · buses: timetable of Tuesday 15 Dec 2026 · trains: 11–15 Jan 2027',
            lede='The town buses of Nový Jičín and Studénka, the regional buses of Novojičínsko and Bílovecko, and the trains of okres Nový Jičín.',
            stats=[[str(need), 'buses needed'], [str(len(sims)), 'bus lines in Simutrans']],
            how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7); Leave up to stays automatic. Offsets count from 01:00 and every terminal is a loop, so each value is the departure minus 61 (mod the interval); the time of the departure is shown under it.',
                 '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others.',
                 f'<b>Buses:</b> as seen on {VE.days()} (ODIS live map) and 20 Oct 2026.'],
            groups=groups,
            sections=[dict(id='checks', nav='To check', place='top', html=full(checks))] + ([dict(id='changes', nav='In the game', place='top', html=chg)] if chg else [])
                     + [dict(id='unmodelled', nav='Left out', html=f'<h2 id="unmodelled">Left out</h2><ul class="sub" style="padding-left:20px">{unm}</ul>'), dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(PIPE, 'registers', 'MSK', 'stations.json'), encoding='utf-8'))['novojicinsko']), dict(id='depots', nav='Operators', html=opsh), dict(id='pak', nav='Pak128 objects', html=pakh)])
json.dump(spec, open(os.path.join(PIPE, 'kraj', 'sheets', 'novojicinsko.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sheets/novojicinsko.json:', {g['id']: len(g['cards']) for g in groups}, 'Simutrans lines', len(sims), 'buses', need, dict(src), 'from', os.path.relpath(VE.FILE, PIPE))
print('no object in the game:', [(t, p, c, VE.pak_text(*o)) for (t, p, o), c in pk.items() if not o[1]] or 'none')
