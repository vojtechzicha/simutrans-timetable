"""sheets/berounsko-rakovnicko.json: the per-kraj page of okresy Beroun and Rakovník (17 Dec 2026).
python3 kraj/berounsko-rakovnicko_spec.py, then python3 kraj/build.py berounsko-rakovnicko and python3 kraj/check.py berounsko-rakovnicko.

Two PID sheets become one page: every card of PID Berounsko and PID Rakovnicko (repo data/kraje.json), word for word, and the
trains the plan gives the page (Trains PID, Trains long distance). The two sheets' own sections are carried for their cards: one
transfer-stop table (the two tables have no stop in common), and each other section once, with a part per okres. The rail change
list is cut to this page's train cards. The trains the rail sheets list as not modelled on this page's lines are carried too.
Nothing on a card is changed: build.py checks each card's text hash against the register's."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
SID = 'berounsko-rakovnicko'
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
ME = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == SID)
SRC = [('pid-berounsko', 'Okres Beroun'), ('pid-rakovnicko', 'Okres Rakovník')]
num = lambda lab: (int(re.sub(r'\D', '', lab) or 0), lab)

bus = [c for c in ME['cards'] if c[0].startswith('pid-')]
rail = [c for c in ME['cards'] if c[0].startswith('trains-')]
lab = {(s, c): b.src(s).lines[c]['label'] for s, c in ME['cards']}
bus.sort(key=lambda c: num(lab[tuple(c)]))
ORDER = ['s6', 's7', 's7r', 's76', 's70', 'p170h', 's75', 's50', 'p161', 'r24']
rail.sort(key=lambda c: ORDER.index(c[1]))
assert len(rail) == len(ORDER)
NEW_RAIL = json.load(open(os.path.join(HERE, 'data', SID + '_rail.json'), encoding='utf-8'))['lines'] if os.path.exists(os.path.join(HERE, 'data', SID + '_rail.json')) else []

# buses needed and Simutrans lines, from the cards themselves
need = nsim = 0
for s, c in bus:
    a = b.src(s).article(c)
    need += int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1)))
    m = re.search(r'<b>(\d+) Simutrans lines?', a); nsim += int(m.group(1)) if m else 1

def body(slug, sec):
    """a source section without its own h2"""
    h = b.src(slug).h2(sec)
    return re.sub(r'^<h2[^>]*>[\s\S]*?</h2>', '', h)
def merged(sec, title, nav, place=None):
    h = f'<h2 id="{sec}">{title}</h2>' + ''.join(f'<h3 class="okres" style="margin:14px 0 4px">{html.escape(name)}</h3>' + body(slug, sec) for slug, name in SRC)
    d = dict(id=sec, nav=nav, html=h)
    if place: d['place'] = place
    return d

# transfer stops: one table (no stop is on both sheets' tables)
st = [b.src(slug).h2('stations') for slug, _ in SRC]
stops = [re.findall(r'<td rowspan="\d+"><b>([^<]+)</b>', h) for h in st]
assert not set(stops[0]) & set(stops[1]), 'a stop on both tables'
intro = re.search(r'<p class="sub">[\s\S]*?</p>', st[0]).group(0)
assert intro == re.search(r'<p class="sub">[\s\S]*?</p>', st[1]).group(0)
tb = [re.search(r'<tbody>([\s\S]*?)</tbody>', h).group(1) for h in st]
head = re.search(r'<div class="types"><table class="tlist"><thead>[\s\S]*?</thead>', st[0]).group(0)
stations = dict(id='stations', nav='Transfer stops', html=f'<h2 id="stations">Transfer stops</h2>{intro}{head}<tbody>{tb[0]}{tb[1]}</tbody></table></div>')

# the rail change list, cut to this page's train cards that still have something to type: a card marked built with its current hash is named,
# not listed (in-game rule: the list is for the amber lines)
def mark(c):
    m = b.REG.get(c[0], {}).get('lines', {}).get(c[1]); return m if m and m['hash'] == b.src(c[0]).lines[c[1]]['hash'] else None
DMY = lambda d: f'{int(d[8:10])} Dec' if d and d[5:7] == '12' else d
entered = [(lab[tuple(c)], mark(c)['at']) for c in rail if mark(c)]
def rail_changes():
    items = []
    for slug in ('trains-pid', 'trains-long-distance'):
        ids = [c for s, c in rail if s == slug and not mark([s, c])]
        h = b.only_items(b.src(slug).h2('changes'), ids, 't-', None)
        for li in re.findall(r'<ul class="sub" style="padding-left:20px">([\s\S]*)</ul>$', h)[0:1]:
            items.append(li)
    lis = ''.join(items)
    lis = re.sub(r'<li>(\s*<b>)?(\s*)<a href="#t-([^"]+)"', lambda m: f'<li id="chg-t-{m.group(3)}">{m.group(1) or ""}{m.group(2)}<a href="#t-{m.group(3)}"', lis)
    return lis
chg = rail_changes()
assert {'t-' + c for s, c in rail if c in b.change_items(s) and not mark([s, c])} <= set(re.findall(r'id="chg-(t-[^"]+)"', chg)), chg[:300]
inline = [lab[tuple(c)] for c in rail if f'id="chg-t-{c[1]}"' in chg and c[1] not in b.change_items(c[0]) and b.REG.get(c[0], {}).get('lines', {}).get(c[1]) and not mark(c)]
game_rail = dict(id='chg', nav='In the game', place='top', html='<h2 id="chg">In the game: trains</h2><p class="sub">What to type for the trains, compared with your save of 28 December 2026. '
                 + ('Built as their cards show, nothing to type: ' + ', '.join(f'{n} (marked on {DMY(d)})' for n, d in entered) + '. ' if entered else '')
                 + (f'{", ".join(inline)}: the change is in this list only (no box on the card). ' if inline else '')
                 + 'The buses of okres Beroun and Rakovník are not built yet (their lines in the save are listed under "In the game: buses").</p><ul class="sub" style="padding-left:20px">' + chg + '</ul>')

# the trains the rail sheets list as not modelled, on this page's lines
def pick(slug, sec, keys):
    lis = re.findall(r'<li>[\s\S]*?</li>', b.src(slug).h2(sec))
    out = [li for li in lis if any(k in b.text_of(li) for k in keys)]
    assert len(out) >= 1, (slug, sec, keys)
    return out
nm = (pick('trains-pid', 'notmodelled-6', ['Beyond the game', 'S7:', 'S76 Liteňka', 'S70 and Os']) + pick('trains-pid', 'notmodelled-5', ['S75 at other', 'Rakovník západ', 'S58'])
      + pick('trains-pid', 'notmodelled-3', ['R45 and Sp to and from Blatno', 'S5, S45 and S50', 'evening S50', 'S57 at other']) + pick('trains-long-distance', 'notmodelled-3', ['R24']))
# Trains: PID says the S76 shorts run morning and evening; they run in the afternoon too (To check)
nm = [li.replace('S76 Liteňka:</b> the morning and evening shorts Zadní Třebaň – Liteň', 'S76 Liteňka:</b> the shorts Zadní Třebaň – Liteň, in the morning, the afternoon and the evening (see To check)')
      .replace('S76 Liteňka: the morning and evening shorts Zadní Třebaň – Liteň', 'S76 Liteňka: the shorts Zadní Třebaň – Liteň, in the morning, the afternoon and the evening (see To check)') for li in nm]
assert sum('in the morning, the afternoon and the evening (see To check)' in li for li in nm) == 1, [li for li in nm if 'Liteň' in li]
X = os.path.join(HERE, 'data', SID + '_extra.json')
EXTRA = json.load(open(X, encoding='utf-8')) if os.path.exists(X) else {}
rail_nm = dict(id='notmodelled', nav='Trains not modelled', html='<h2 id="notmodelled">Trains not modelled</h2><p class="sub">From the train sheets, for the lines on this page.</p><ul class="sub" style="padding-left:20px">'
               + ''.join(nm) + '</ul>')

groups = [dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[list(c) for c in bus]),
          dict(id='rail', label='Trains', title='Trains', mode='rail',
               sub='S50 (Kladno – Rakovník) and R24 (Praha – Kladno – Rakovník) run through okres Kladno too; they are on this page only.',
               cards=[list(c) for c in rail] + [['@' + SID + '_rail', l['id'], {}] for l in NEW_RAIL if not l['id'].endswith('-built')])]
chk = merged('checks', 'To check', 'To check', 'top')
if EXTRA.get('checks_html'): chk['html'] = chk['html'].replace('</h2>', '</h2>' + EXTRA['checks_html'], 1)
sections = [game_rail, chk, stations, merged('unmodelled', 'Not modelled', 'Not modelled'), rail_nm]
if EXTRA.get('lines_html'): sections.append(dict(id='lines', nav='Every line', html=EXTRA['lines_html']))
if EXTRA.get('partners_html'): sections.append(dict(id='partners', nav='Through buses', html=EXTRA['partners_html']))
sections += [merged('coverage', 'Coverage', 'Coverage'), merged('game', 'In the game: buses', 'Buses in the save'), merged('depots', 'Operators', 'Operators'), merged('pak', 'Pak128 objects', 'Pak128 objects')]
spec = dict(slug=SID, page_title='Berounsko · Rakovnicko', output='Berounsko · Rakovnicko.html', title='Berounsko · Rakovnicko',
            eyebrow='Středočeský kraj · okresy Beroun and Rakovník · buses: timetable of Tuesday 15 Dec 2026 · trains: 11–15 Jan 2027',
            lede='The regional buses and the trains of okres Beroun and okres Rakovník on one page. Buses: the PID timetable of Tuesday 15 Dec 2026 '
                 '(valid from 13 Dec), buses as seen on the PID live map on Monday 2 Nov 2026, designed ones from Tuesday 3 Nov. Trains: an ordinary workday '
                 'of 11–15 Jan 2027 (timetable 2027), compared with the save of 2 Dec 2026. Each bus card lists its stops in the order to build them.',
            stats=[[str(need), 'buses needed'], [str(nsim), 'bus lines in Simutrans']],
            how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real minute is shown under it.',
                 '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others. L = odd hours, S = even hours, (x) = request stop.',
                 '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'],
            groups=groups, sections=sections)
json.dump(spec, open(os.path.join(HERE, 'sheets', SID + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(SID, {g['id']: len(g['cards']) for g in groups}, 'buses', need, 'Simutrans lines', nsim, 'rail changes', chg.count('id="chg-t-'))
