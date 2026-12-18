"""sheets/mlada-boleslav.json: the Mladá Boleslav city page (python3 kraj/mlada-boleslav_spec.py [--force], then python3 kraj/build.py mlada-boleslav).
The general new_spec.py writes regional groups, trains and recorded-bus wording a city page with no buses yet does not have, so this sheet has
its own: one group of town-bus cards drawn by adapters/mlada-boleslav.py (spec slug "%mlada-boleslav"), a joint card for lines whose buses change
number (label "20 + 70 + 72", "40 + 41"), and the sections To check (typed slots 12:30-18:30 with no real bus within 3 minutes), Left out and
Buses (the count per Simutrans line, for handing out the buses)."""
import json, os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); F = os.path.join(PIPE, 'mlada-boleslav')
E = lambda s: html.escape(str(s), quote=False)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda p: json.load(open(p, encoding='utf-8'))
CF = ld(os.path.join(F, 'config.json')); S = ld(os.path.join(F, 'data', 'derived', 'schedule.json')); COV = S.pop('_coverage')
C = ld(os.path.join(F, 'data', 'derived', 'line_class.json')); lab = CF['line_labels']
JOINT = {'265170': '20 + 70 + 72', '265141': '40 + 41'}           # host line: the card's name (the other lines have no card of their own)
order = lambda L: (not lab[L].isalpha(), int(re.sub(r'\D', '', lab[L]) or 0) if not lab[L].isalpha() else 0, lab[L])
cards = []
for L in sorted((L for L, x in S.items() if x['sim']), key=lambda L: order(L) if L != '265170' else order('265120')):
    cards.append(['%mlada-boleslav', 'l-' + L, {'label': JOINT[L]} if L in JOINT else {}])
groups = [dict(id='town', label='Town', title='Town buses', mode='town', cards=cards)]
# To check: every typed departure 12:30-18:30 with no real departure of its leg within 3 min
ap = []
for L, x in S.items():
    for y in x['sim']:
        P = y['every']
        for g in y['legs']:
            if g.get('untimed') or not g.get('real'): continue
            deps = [t['d'] for t in g.get('trips', [])]
            miss = [t for t in range(750, 1111) if t % P in g['real'] and not any(abs(t - d) <= 3 for d in deps)]
            if miss: ap.append(f"<b>{E(y['name'])}</b> from {E(g['fr'])}: no real bus within 3 minutes of {', '.join(hm(t) for t in miss)}")
sections = []
oc = CF.get('owner_checks', [])
if ap or oc: sections.append(dict(id='checks', nav='To check', place='top', html='<h2 id="checks">To check</h2>'
    + ''.join(f'<p class="sub"><b>{E(lab.get(L, L))}:</b> {E(what)} The other way: {E(alt)}</p>' for L, what, alt in oc) + '<p class="sub">The pattern stands for the '
    'busiest afternoon hours; at these typed departures the real line has no bus within 3 minutes (fewer buses at that hour, or none):</p>'
    '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{a}.</li>' for a in ap) + '</ul>'))
lo = []
for s_, v in COV.get('uncovered', {}).items():
    if set(v['lines']) <= set(CF.get('unmodelled', {})): continue      # said in that line's own entry below (H: zimní stadion)
    lo.append(f"<b>{E(s_)}</b> ({E(', '.join(lab.get(l, l) for l in v['lines']))}): {E(v.get('why') or CF.get('coverage_exceptions', {}).get(s_, ''))}")
for L, why in CF.get('unmodelled', {}).items(): lo.append(f"<b>{E(lab.get(L, L))}:</b> {E(why)}")
lo.append('<b>Regional buses in the town</b> (PID lines to Mladá Boleslav, autobusové stanoviště and beyond) are on the Mladoboleslavsko sheet.')
sections.append(dict(id='unmodelled', nav='Left out', html='<h2 id="unmodelled">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo) + '</ul>'))
rows = ''; tot = 0
for c in cards:
    L = c[1][2:]
    for y in S[L]['sim']:
        rows += f'<tr><td><a href="#{c[1]}">{E(c[2].get("label") or lab[L])}</a></td><td>{E(y["name"])}</td><td class="n">{y["every"]}</td><td class="n">{y["need"]}</td></tr>'; tot += y['need']
sections.append(dict(id='buses', nav='Buses', html=f'<h2 id="buses">Buses</h2><p class="sub">All lines are run by Dopravní podnik Mladá Boleslav. '
    f'{tot} buses for {sum(len(S[c[1][2:]]["sim"]) for c in cards)} Simutrans lines; which buses is not settled yet.</p><div class="types"><table class="tlist"><thead><tr>'
    f'<th>Card</th><th>Simutrans line</th><th class="n">Every</th><th class="n">Buses</th></tr></thead><tbody>{rows}</tbody></table></div>'))
nlines = len(S)                                                   # lines on the cards (20, 40 and 72 on joint cards)
spec = dict(slug='mlada-boleslav', page_title='Mladá Boleslav', output='Mladá Boleslav.html', title='Mladá Boleslav',
            eyebrow='Středočeský kraj · town buses · timetable of Tuesday 15 Dec 2026 · buses as recorded on seznam-autobusu.cz up to 17 Dec 2026',
            lede=f'The town buses of Mladá Boleslav, Dopravní podnik Mladá Boleslav: {nlines} lines on {len(cards)} cards.',
            stats=[(str(sum(len(S[c[1][2:]]['sim']) for c in cards)), 'Simutrans lines'), (str(tot), 'buses needed')],
            how=['<b>Typing the buses.</b> Scheduling tab of each timed entry (bold in the stop list), calendar on: Departure every, Offset, Also at (at most 7); '
                 'Leave up to stays automatic. Offsets count from 01:00 and every end stop counts as a loop, so each value is the real departure minus 61 (mod the '
                 'interval); the real time is shown under it.',
                 '<b>Every 480:</b> a line whose afternoon trips fit no regular interval is typed as its buses run in the afternoon, one circuit repeating every 8 hours '
                 '(71 every 6 hours: its eight afternoon loops then also fall on a real morning one).',
                 '<b>All off:</b> a stop marked so in a stop list gets the stop type All off; the bus then runs empty (no timetable) to the stop where its next trip starts.',
                 '<b>Buses:</b> each Simutrans line lists its buses: ones recorded on that line first, then free buses of the same garage, the longest on the busiest lines.'],
            groups=groups, sections=sections)
out = os.path.join(HERE, 'sheets', 'mlada-boleslav.json')
if os.path.exists(out) and '--force' not in sys.argv: sys.exit(f'{out} exists (--force)')
json.dump(spec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(out, len(cards), 'cards;', tot, 'buses; approximate', len(ap), '; left out', len(lo))
