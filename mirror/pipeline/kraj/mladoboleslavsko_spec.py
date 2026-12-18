"""sheets/mladoboleslavsko.json -> "Mladoboleslavsko.html" (17 Dec 2026):  python3 kraj/north_lines.py mladoboleslavsko && python3 kraj/mladoboleslavsko_spec.py && python3 kraj/build.py mladoboleslavsko && python3 kraj/check.py mladoboleslavsko

Okres Mladá Boleslav on the per-kraj page (the town lines of Mladá Boleslav are on their own page). Cards, as repo data/kraje.json places them:
- the 45 PID regional cards of "PID Mladoboleslavsko" (pid-mladoboleslavsko), word for word (same hash, so the register's marks stay on them);
- the three Trains PID cards of the okres (062, 064, 064N);
- new here: the trains of the okres that had no card (data/mladoboleslavsko_rail.json, local-rail/jr27_mladoboleslavsko.py), when it exists.
Sections: the PID sheet's own (transfer stops, to check, not modelled, coverage, in the game, operators, pak objects), the Trains PID change
list cut to this page's train cards, and this page's own (data/mladoboleslavsko_sections.json, written by melnicko_rail_game.py mladoboleslavsko)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable')
SID, SRC = 'mladoboleslavsko', 'pid-mladoboleslavsko'
K = next(s for k in json.load(open(os.path.join(REPO, 'data', 'kraje.json'), encoding='utf-8'))['kraje'] for s in k.get('sheets', []) if s['id'] == SID)
bus = [list(c) for c in K['cards'] if c[0] == SRC]
rail = [list(c) for c in K['cards'] if c[0].startswith('trains-')]
assert len(bus) + len(rail) == len(K['cards']), 'a card of another sheet: place it'
ld = lambda f: json.load(open(os.path.join(HERE, 'data', f), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'data', f)) else None
CO = ld(f'{SID}_coaches.json') or {}
RL = ld(f'{SID}_rail.json')
XS = ld(f'{SID}_sections.json') or {}
# bus totals of the PID sheet's design (pid-regional schedule.json: the needs and the Simutrans lines it renders), not typed by hand
def _pid_totals(oid):
    _S = json.load(open(os.path.join(os.path.dirname(HERE), 'pid-regional', 'oblasti', oid, 'data', 'derived', 'schedule.json'), encoding='utf-8')); _S.pop('_coverage', None)
    return sum(s['need'] for x in _S.values() for s in x['sim']), sum(len(x['sim']) for x in _S.values())
PID_NEED, PID_SIM = _pid_totals(SID)
# the page's own "Every line of the okres" and "Buses that run on as another line" (north_lines.py, 18 Dec 2026)
NL = ld(f'{SID}_lines.json') or {}
new_rail = [['@' + SID + '_rail', l['id'], {'lead': XS['lead'][l['id']]} if l['id'] in XS.get('lead', {}) else {}] for l in (RL or {}).get('lines', []) if not l['id'].endswith('-built')]
groups = [dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=bus)]
if CO: groups.append(dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=[['%' + SID, 'c-' + v['label'], {'coach': k}] for k, v in CO.items()]))
groups.append(dict(id='rail', label='Trains', title='Trains', mode='rail', cards=rail + new_rail,
                   sub=XS.get('rail_sub', '')))
buses = PID_NEED + sum(v['need'] for v in CO.values())
import build as b_
trains = sum(int(b_.rail_parts(b_.src(c[0]).section(c[1]))['n']) for c in rail) + sum(l['vehicles'] for l in (RL or {}).get('lines', []) if not l.get('temporary'))
# the Trains PID change list, cut to this page's amber train cards (built, card changed since): a card the owner marked at its
# current hash has nothing left to type (in-game.md: one entry per amber line)
_REG = json.load(open(os.path.join(REPO, 'data', 'built.json'), encoding='utf-8'))['sheets']
_IDX = {s['slug']: {l['id']: l['hash'] for l in s.get('lines', [])} for s in json.load(open(os.path.join(REPO, 'data', 'sheets.json'), encoding='utf-8'))['sheets']}
amber = [c[1] for c in rail if (m := _REG.get(c[0], {}).get('lines', {}).get(c[1])) and m['hash'] != _IDX[c[0]].get(c[1])]
sections = [x for x in XS.get('top', [])] + [
    dict({'from': 'trains-pid', 'id': 'changes', 'only_cards': amber, 'rename': 't-', 'title': 'In the game: trains, changes from the 2026 sheets',
          'nav': 'Train changes', 'new_id': 'chg-trains'})] * bool(amber) + [
    # the PID sheet's bus change list (built lines whose card changed: 412 on 18 Dec 2026); skipped when the sheet has none
    *([{'from': SRC, 'id': 'changes', 'new_id': 'chg-buses', 'nav': 'Changes: buses', 'place': 'top', 'title': 'In the game: buses to change',
       'only_cards': [c[1] for c in bus]}] if b_.src(SRC).h2('changes') else []),
    {'from': SRC, 'id': 'stations', 'nav': 'Transfer stops'},
    {'from': SRC, 'id': 'checks', 'nav': 'To check'},
    {'from': SRC, 'id': 'unmodelled', 'nav': 'Not modelled'},
    *([dict(id='lines', nav='Every line', html=NL['lines_html']), dict(id='partners', nav='Buses that run on', html=NL['partners_html'])] if NL else []),
    {'from': SRC, 'id': 'coverage', 'nav': 'Coverage'},
    {'from': SRC, 'id': 'game', 'nav': 'In the game'},
    {'from': SRC, 'id': 'depots', 'nav': 'Operators'},
    {'from': SRC, 'id': 'pak', 'nav': 'Pak128 objects'}] + [x for x in XS.get('bottom', [])]
spec = dict(
    slug=SID, page_title='Mladoboleslavsko', output='Mladoboleslavsko.html', title='Mladoboleslavsko',
    eyebrow='Středočeský kraj · okres Mladá Boleslav · buses: timetable of Tuesday 15 Dec 2026 · trains: workdays 11–15 Jan 2027',
    lede=('The regional buses' + (', a coach' if CO else '') + ' and the trains of okres Mladá Boleslav, with the Prague lines 315, 345, 403 and 412 and the long lines of the Liberecký and Královéhradecký kraj that reach the okres. '
          'The town buses of Mladá Boleslav are on their own page. '
          'Buses: PID timetable of Tuesday 15 Dec 2026, buses as seen on the PID live map on Monday 2 Nov 2026. '
          + ('Coach: CIS JŘ timetable of Tuesday 15 Dec 2026, no bus recorded. ' if CO else '')
          + 'Trains: JR2027, an ordinary workday 11–15 Jan 2027. Each card lists its stops in the order to build them.'),
    stats=[[str(buses), 'buses needed'], [str(PID_SIM) + (f' + {len(CO)}' if CO else ''), 'bus lines in Simutrans'], [str(trains), 'trains needed']],
    how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real minute is shown under it.',
         '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others. L = odd hours, S = even hours, (x) = request stop.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'],
    groups=groups, sections=sections)
json.dump(spec, open(os.path.join(HERE, 'sheets', SID + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(SID, {g['id']: len(g['cards']) for g in groups}, 'buses', buses, 'trains', trains, 'amber trains', amber)
