"""sheets/<id>.json for a new regional sheet (pipeline/<id>/ designed with the bus method, trains in data/<id>_rail.json):
python3 kraj/new_spec.py <id> [--status pilot|active]. Groups: town buses, regional buses, coaches, trains (cards that move here from other
sheets first, then the new ones). Sections: Approximate (typed slots with no real bus near them), Left out, Operators, Pak objects."""
import json, os, re, sys, collections, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
sid = sys.argv[1]; F = os.path.join(PIPE, sid)
E = lambda s: html.escape(str(s), quote=False)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda p: json.load(open(p, encoding='utf-8'))
SC = ld(os.path.join(F, 'scope.json')); CF = ld(os.path.join(F, 'config.json')); S = ld(os.path.join(F, 'data', 'derived', 'schedule.json'))
COV = S.pop('_coverage'); C = ld(os.path.join(F, 'data', 'derived', 'line_class.json'))
ST = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'))['sheets']; me = ST[sid]
KN = {'PHA': 'Hlavní město Praha', 'STC': 'Středočeský kraj', 'JHC': 'Jihočeský kraj', 'PLK': 'Plzeňský kraj', 'KVK': 'Karlovarský kraj', 'ULK': 'Ústecký kraj',
      'LBK': 'Liberecký kraj', 'HKK': 'Královéhradecký kraj', 'PAK': 'Pardubický kraj', 'VYS': 'Kraj Vysočina', 'JMK': 'Jihomoravský kraj', 'OLK': 'Olomoucký kraj',
      'ZLK': 'Zlínský kraj', 'MSK': 'Moravskoslezský kraj'}
kind = {}
for x in SC['lines']:
    for l in x['lic']: kind[l] = x['kind']
lab = CF.get('line_labels', {})
def key_kind(L): return kind.get(C[L]['lics'][0], 'reg')
town, bus, coach = [], [], []
for L, x in S.items():
    if not x['sim']: continue                                    # a line drawn on another card (850 / 851)
    names = {y['name'] for y in x['sim']}
    label = ' + '.join(sorted(names)) if len(names) == 1 and ' + ' in next(iter(names)) else None
    card = ['@' + sid, 'l-' + L, {'label': label} if label else {}]
    {'mhd': town, 'long': coach}.get(key_kind(L), bus).append(card)
srt = lambda c: (len(re.sub(r'\D', '', c[1])) > 3, c[1])
groups = []
if town: groups.append(dict(id='town', label='Town', title='Town buses', mode='town', cards=sorted(town, key=srt)))
groups.append(dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=sorted(bus, key=srt)))
if coach: groups.append(dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=coach))
R = ld(os.path.join(HERE, 'data', f'{sid}_rail.json')) if os.path.exists(os.path.join(HERE, 'data', f'{sid}_rail.json')) else None
moved = [list(c) for c in me.get('rail_cards', [])]
P = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'plan.json'))['S'][sid]
moved += [[c[0], c[1]] for c in P['cards'] if c[0].startswith('trains-') and [c[0], c[1]] not in moved]
new = [['@' + sid + '_rail', l['id'], {}] for l in (R or {}).get('lines', []) if not l['id'].endswith('-built')]
if moved or new: groups.append(dict(id='rail', label='Trains', title='Trains', mode='rail', cards=[c[:2] for c in moved] + new))
# hand additions: sheets/<id>.extra.json {"lead": {card id: html}, "vehicles": the vehicle part of the eyebrow, "simplified": {"intro": html}}; "simplified" (Jihomoravský
# kraj, 22 Dec 2026): the owner checks of simplified lines go into one folded list, and the no-real-bus list keeps only every-480 lines (an interval line is bent on purpose)
xf = os.path.join(HERE, 'sheets', sid + '.extra.json'); X = ld(xf) if os.path.exists(xf) else {}
SIMP = X.get('simplified')
# Approximate: every typed departure 12:00-20:00 with no real departure of its leg within 3 min (all trips of the line that leave there)
ap = []
for L, x in S.items():
    for y in x['sim']:
        P = y['every']
        for i_, g in enumerate(y['legs']):
            if g.get('untimed') or not g.get('real'): continue
            deps = [t['d'] for t in g.get('trips', [])] + CF.get('row_real', {}).get(y['name'], {}).get(str(i_), [])          # row_real: a real bus starts there but ends on the way (registers/JHC/row_words.py)
            miss = [t for t in range(720, 1201) if t % P in g['real'] and not any(abs(t - d) <= 3 for d in deps)]
            if miss and not (SIMP and P < 480): ap.append(f"<b>{E(y['name'])}</b> from {E(g['fr'])}" + (f" to {E(g['to'])}" if sum(1 for q in y['legs'] if q['fr'] == g['fr'] and not q.get('untimed')) > 1 and g['to'] != g['fr'] else '') + f": no real bus within 3 minutes of {', '.join(hm(t) for t in miss)}")
sections = list(X.get('sections', []))       # hand sections first (extra.json)
oc = CF.get('owner_checks', [])
if SIMP:
    ap_ = ('<p class="sub">These typed departures of the every-480 lines (12:00–20:00) have no real bus over the whole road of their row within 3 minutes; a shorter real bus, or one on another road, may leave then:</p><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{a}.</li>' for a in ap) + '</ul>') if ap else ''
    sections.append(dict(id='checks', nav='To check', place='top', html='<h2 id="checks">To check</h2><p class="sub">' + SIMP['intro'].replace('{n}', str(len(oc))) + '</p>'
        + f'<details class="sub"><summary>The {len(oc)} entries: what differs from the real buses, and the other way</summary>'
        + ''.join(f'<p class="sub"><b>{E(lab.get(L, L))}:</b> {E(what)} The other way: {E(alt)}</p>' for L, what, alt in oc) + ap_ + '</details>'))
elif ap or oc: sections.append(dict(id='checks', nav='To check', place='top', html='<h2 id="checks">To check</h2>'
    + (''.join(f'<p class="sub"><b>{E(lab.get(L, L))}:</b> {E(what)} The other way: {E(alt)}</p>' for L, what, alt in oc))
    + ('<p class="sub">These typed departures (12:00–20:00) have no real bus on the road of their row within 3 minutes (the game repeats each line all day; a shorter real trip may leave then):</p><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{a}.</li>' for a in ap) + '</ul>' if ap else '')))
lo = []
if SIMP:   # stops left out for the same reason share one entry
    gr = collections.OrderedDict()
    for s_, v in COV.get('uncovered', {}).items(): gr.setdefault((v.get('why') or CF.get('coverage_exceptions', {}).get(s_, ''), ', '.join(v['lines'])), []).append(s_)
    for (why, ls), ss in gr.items(): lo.append(f"<b>{E('; '.join(ss))}</b> ({E(ls)}): {E(why)}")
else:
  for s_, v in COV.get('uncovered', {}).items(): lo.append(f"<b>{E(s_)}</b> ({E(', '.join(v['lines']))}): {E(v.get('why') or CF.get('coverage_exceptions', {}).get(s_, ''))}")
for L, why in CF.get('unmodelled', {}).items(): lo.append(f"<b>{E(lab.get(L, L))}:</b> {E(why)}")
for st, what, why in CF.get('network_state', []):
    if st == 'out': lo.append(f'<b>{E(what)}:</b> {E(why)}')
# lines of other sheets that also serve this okres (from the dry run): the stops are on their sheets
ok = set(me.get('ok', []))
nb = collections.defaultdict(list)
# where a licence really is: a designed sheet's scope (partners included) wins over the plan
where = {}
for d in os.listdir(PIPE):
    f = os.path.join(PIPE, d, 'scope.json')
    if d in ST and os.path.exists(f):
        for x in ld(f)['lines']:
            for k in x['lic']: where[k] = d
        lcf = os.path.join(PIPE, d, 'data', 'derived', 'line_class.json')       # licences the sheet reads beyond its scope (Brno-venkov: DPMB's 738302, 738053)
        if os.path.exists(lcf):
            for v in ld(lcf).values():
                for k in v.get('lics', []): where.setdefault(k, d)
where.update(X.get('okres_home', {}))        # extra.json "okres_home" {licence: sheet}: two designs have the licence in their scope, this one has its card
for k, s in ST.items():
    for l in s['lines']:
        home = next((where[x] for x in l['lic'] if x in where), k)
        if home == sid or not l.get('trips') or set(l['lic']) & set(X.get('okres_skip', [])): continue   # extra.json "okres_skip": licences whose card is not where the plan puts them, or that no page has
        if ok & {o for o, _ in l.get('okmix', [])}: nb[ST[home]['name']].append('+'.join(l['lic']))
for k in nb: nb[k] = sorted(set(nb[k]))
if nb: lo.append('<b>Also in the okres, on the sheets of their own region (licences):</b> ' + '; '.join(f"{', '.join(sorted(v))} ({E(k)})" for k, v in sorted(nb.items())) + '.')
if R and R.get('not_modelled_html'): lo.append(R['not_modelled_html'])
if lo: sections.append(dict(id='unmodelled', nav='Left out', html='<h2 id="unmodelled">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' if not x.startswith('<li') else x for x in lo) + '</ul>'))
sections += [dict(id='depots', nav='Operators', region=sid), dict(id='pak', nav='Pak128 objects', region=sid)]
okres = CF.get('title', me['name'])
spec = dict(slug=sid if '--status' not in sys.argv or sys.argv[sys.argv.index('--status') + 1] != 'pilot' else 'pilot-' + sid,
            page_title=me['name'], output=f"{me['name']}.html".replace(' · ', ' - '), title=me['name'],
            eyebrow=f"{KN[me['kraj']]} · buses: timetable of Tuesday 15 Dec 2026, {X.get('vehicles', 'vehicles recorded up to 11 Dec')} · trains: 11–15 Jan 2027", lede=f"The {'town buses, ' if town else ''}regional buses{', coaches' if coach else ''} and trains of {me['name']}.",
            stats=[], how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7); Leave up to stays automatic. Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real time is shown under it.',
                           '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others.',
                           '<b>Buses:</b> a green frame is a real bus recorded on the line. A dashed one is chosen: no bus was recorded there, so it is one of the operator\'s, the longest on the busiest lines.'] + list(X.get('how', [])),   # extra.json "how": sentences of this page only
            groups=groups, sections=sections)
if X.get('lead'):
    for g in groups:
        for c in g['cards']:
            cid = c[1].removeprefix('l-') if not c[0].startswith('@' + sid + '_rail') else c[1]
            if c[1] in X.get('lead', {}) or cid in X.get('lead', {}):
                while len(c) < 3: c.append({})
                c[2]['lead'] = X['lead'].get(c[1]) or X['lead'][cid]
out = os.path.join(HERE, 'sheets', sid + '.json')
if os.path.exists(out) and '--force' not in sys.argv: sys.exit(f'{out} exists (--force)')
json.dump(spec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(out, {g['id']: len(g['cards']) for g in groups}, 'approximate', len(ap), 'left out', len(lo))
