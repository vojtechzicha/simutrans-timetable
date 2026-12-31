"""sheets/praha-bus.json: the per-kraj page "Praha: buses" (Prague city buses with their regional companions, the X lines, AE, BB1 + BB2,
BusAir, IKEA, and the coaches this page decides).
    python3 -I kraj/praha-bus_trips.py; python3 -I kraj/praha-bus_stops.py; python3 -I kraj/praha-bus_coaches.py; python3 -I kraj/praha-bus_switch.py;
    python3 -I kraj/praha-bus_feedcheck.py; python3 -I kraj/praha-bus_sections.py;
    python3 kraj/praha-bus_spec.py && python3 kraj/build.py praha-bus && python3 kraj/check.py praha-bus && python3 kraj/praha-bus_check.py
Cards: %praha-bus (adapters/praha-bus.py), in the order of the plan (repo data/kraje.json). Sections: the published sheet's change list
(with this page's entry for 104, data/praha-bus_sections.json "ingame"), game check, pak objects and garages; this page's own:
to check, through and switching buses, coaches."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
REPO = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable')
E = lambda s: html.escape(str(s), quote=False)
K = json.load(open(os.path.join(REPO, 'data', 'kraje.json'), encoding='utf-8'))
PLAN = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == 'praha-bus')
ids = [c[1] for c in PLAN['cards']]
# cards merged into another card's joint line (owner, 17 Dec 2026, "All pairs before publishing": switching buses are one Simutrans line); the plan
# (repo data/kraje.json) still lists them until its next run. The page's through section says where each went.
MERGED = {k: v for k, v in json.load(open(os.path.join(HERE, 'data', 'praha-bus_merged.json'), encoding='utf-8')).items() if not k.startswith('_')}
ids = [i for i in ids if i not in MERGED]
# lines that ended with the Nákladové nádraží Žižkov – Ohrada tram closure on 18 Dec 2026 (trams again from 19 Dec): their cards go; X9 is on
# the change list (praha-bus_sections.py, chg-lX9), X95 and X98 (night lines, no afternoon trips) had nothing in the game
ENDED = ['lX9', 'lX95', 'lX98', 'l214']      # 214 ended on 3 January 2027 (chg-l214)
ids = [i for i in ids if i not in ENDED]
REGIONAL = ['l333', 'l363', 'l318', 'l325', 'l364', 'l378']
OTHER = ['lX25', 'lX94', 'lX130', 'lAE', 'lBB1', 'lBusAir', 'lIKEA']
CITY = [i for i in ids if i not in REGIONAL + OTHER]
assert sorted(CITY + REGIONAL + OTHER) == sorted(ids)
CO = json.load(open(os.path.join(HERE, 'data', 'praha-bus_coaches.json'), encoding='utf-8'))
SEC = json.load(open(os.path.join(HERE, 'data', 'praha-bus_sections.json'), encoding='utf-8'))

# the source sheet's rules for the classes of its sections carried here (game check, pak objects, garages), and the variables they use
SRC_CSS = re.search(r'<style>([\s\S]*?)</style>', open(os.path.join(os.path.dirname(PIPE), 'Prague Bus Lines Check.html'), encoding='utf-8').read()).group(1)
OWN = {'lb', 'unit', 'units', 'vl', 'gn', 'gc', 'dc', 'chain', 'pt', 'sumt', 'filter', 'muted', 'mx', 'mix', 'small', 'opn', 'lh', 'mp', 'd', 'fix', 'core', 'dlines'}
PID_OWNED = {'card', 'badge', 'cnt', 'tw', 'st', 'hd', 'nav', 'controls', 'stat', 'stats', 'lede', 'eyebrow', 'top', 'sub', 'v', 'vs', 'veh', 'grid', 'need'}
keep = []
_flat = re.sub(r'/\*[\s\S]*?\*/', '', SRC_CSS)
while re.search(r'@[^{}]*\{[^{}]*(\{[^{}]*\}[^{}]*)*\}', _flat): _flat = re.sub(r'@[^{}]*\{[^{}]*(\{[^{}]*\}[^{}]*)*\}', '', _flat)   # no @media blocks
for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', _flat):
    cl = set(re.findall(r'\.([\w-]+)', sel))
    if cl & OWN and not cl & PID_OWNED or any(c.startswith('u-') for c in cl): keep.append(f'{sel.strip()}{{{body}}}')
VARS = re.search(r':root\{([^}]*)\}', SRC_CSS).group(1)
VARS = ';'.join(x.strip() for x in VARS.split(';') if re.match(r'\s*--(u\w+|bad|bad-soft|info|info-soft)\s*:', x))
CSS = """<style>
:root{""" + VARS + """}
""" + '\n'.join(keep) + """
.card .ig{white-space:nowrap}
.chip{display:inline-block;font:600 11px var(--font-display);padding:1px 7px;border-radius:999px;margin:0 4px 2px 0;border:1px solid var(--rule2);color:var(--ink2)}
.chip.st-ok{color:var(--ok);border-color:var(--ok)}.chip.st-bad{color:#b3261e;border-color:#b3261e}.chip.st-warn{color:var(--warn);border-color:var(--warn)}
details.game{margin:8px 0;font-size:13px}details.game .gl{font:600 13px var(--font-display);margin-top:6px}details.game .half{margin:2px 0 2px 10px}
details.game ul{margin:2px 0 2px 26px}details.game .miss,details.game .repl{color:#b3261e}details.game .xtra{color:var(--warn)}
.flag{display:inline-block;font:600 10.5px var(--font-display);padding:0 5px;border-radius:3px;background:var(--rule2);color:var(--ink2)}
.flag.ds{background:var(--warn-soft,#fbefd9);color:var(--warn)}.flag.swap,.flag.pm{background:color-mix(in srgb,var(--ok) 18%,transparent);color:var(--ok)}
li.v .num+.vt+.pak+.num{margin-top:4px}.lnote.warn{border-left:3px solid var(--warn);padding-left:8px}
.st2 td .k{color:var(--muted);margin-right:3px}.st2 tr.brh td small{display:block;font-weight:400;color:var(--muted)}
details.pats{font-size:12.5px;margin:6px 0}
.flag.am{background:var(--warn-soft,#fbefd9);color:var(--warn)}.chip.st-info{color:var(--info);border-color:var(--info)}.bad{color:var(--bad,#b3261e)}
.gc tr.fix td.d{font-weight:600}ul.chg{margin:0 0 8px;padding-left:20px;max-width:900px}ul.chg>li{margin:6px 0;padding:4px 8px;border-radius:6px}
ul.chg>li:target{background:var(--warn-soft,#fbefd9)}ul.chg ul{margin:2px 0 0;padding-left:20px}
.card .chgbox.pin{display:block}
</style><script>document.addEventListener('DOMContentLoaded',function(){var t=document.getElementById('gct'),c=document.getElementById('onlyfix');if(t&&c)c.addEventListener('change',function(){t.classList.toggle('onlyfix',c.checked)})});</script>"""

def opt(i):
    o = {}
    if i in SEC['notes']: o['notes'] = [SEC['notes'][i]]
    if i in SEC.get('chg_notes', {}): o['chg_notes'] = [SEC['chg_notes'][i]]
    if i in SEC.get('pin', {}): o['pin'] = SEC['pin'][i]          # a built card with something to type that the register does not show (104)
    return o
groups = [dict(id='bus', label='City buses', title='City buses (PID 100–299)', mode='bus', cards=[['%praha-bus', i, opt(i)] for i in CITY]),
          dict(id='reg', label='Regional', title='Regional lines with the city buses', mode='bus',
               sub='They run on city buses or between their departures; their own pages list them here (each card says why).',
               cards=[['%praha-bus', i, opt(i)] for i in REGIONAL]),
          dict(id='other', label='Other city lines', title='X lines, AE, BB1 + BB2, BusAir, IKEA', mode='bus', cards=[['%praha-bus', i, opt(i)] for i in OTHER])]
if CO:
    groups.append(dict(id='coach', label='Coaches', title='Coaches', mode='coach', sub=SEC['coach_sub'],
                       cards=[['%praha-bus', v['cid'], {'coach': k}] for k, v in sorted(CO.items())]))
spec = dict(
    slug='praha-bus', page_title='Praha: buses', output='Praha buses.html', title='Praha: buses',
    eyebrow='Hlavní město Praha · city sheet · PID timetable of Wed 30 Sep 2026, changed lines of Wed 4 Nov and Tue 15 Dec 2026 and Tue 12 Jan 2027',
    lede=('The Prague city buses (PID 100–299) in the afternoon peak, with the regional lines that share their buses or run between them, the X lines, '
          'AE, BB1 + BB2, BusAir, IKEA and the coaches whose stops in Czechia are all in Praha; each card lists its stops in the order to build them. '
          'Timetable of Wed 30 Sep 2026, lines changed since on that of Wed 4 Nov or Tue 15 Dec 2026 or Tue 12 Jan 2027 (378 on Tue 5 Jan); each card’s stop list names its day. '
          'Buses as recorded on Fri 25 Sep 2026, the X lines on 3–4 Nov, lines with no record as seen on the PID live map on 2–3 Nov.'),
    stats=[[str(len(CITY)), 'city lines'], [str(len(REGIONAL)), 'regional lines'], [str(len(OTHER)), 'other city lines']] + ([[str(len(CO)), 'coaches']] if CO else []),
    how=[CSS + '<b>Typing the values.</b> Offsets count from 01:00. Every terminus is a loop, so each value is 1 min early, with the real minute '
         'under it; at a T stop (the game’s Terminal stop type) type the real minute. Leave up to stays automatic. A card with several '
         'Simutrans lines has a heading row per line in its schedule, its stops and its buses.',
         '<b>Bus notes:</b> designed, not recorded = a real bus from the line’s history, free that day; not needed = in the line’s history but not needed at 16:00 '
         '(folded, not counted); swap = bus exchanged during the day, the last one counts; PM part = the afternoon part of a split course; from N / counted on N = '
         'a course of line N that goes over to this line.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it (the card’s box says what to type).'],
    groups=groups,
    sections=[dict(id='tocheck', nav='To check', place='top', html=SEC['tocheck']),
              dict(id='changes', nav='In the game', place='top', html=SEC['ingame']),
              dict(id='through', nav='Through buses', html=SEC['through']),
              dict(id='leftout', nav='Coaches', html=SEC['leftout']),
              dict(drop_vl=ENDED, **{'from': 'prague-bus-lines-check', 'id': 'check', 'nav': 'Game check'}),
              dict(drop_vl=ENDED, **{'from': 'prague-bus-lines-check', 'id': 'pak', 'nav': 'Pak objects'}),
              dict(drop_vl=ENDED, **{'from': 'prague-bus-lines-check', 'id': 'depots', 'nav': 'Garages'})])
json.dump(spec, open(os.path.join(HERE, 'sheets', 'praha-bus.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('praha-bus:', {g['id']: len(g['cards']) for g in groups})
