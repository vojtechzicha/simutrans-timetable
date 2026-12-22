"""Plain words for the Ostrava trams and trolleybuses page (kb/rules/sheet-wording.md; 22 Dec 2026): the cards and tables of the two pipelines carry
the working language of the sheets (chaining, round trip need, roster coverage, course numbers, records). plain(html) says the same for someone who
only knows the game. It changes text only: no typed value, stop, vehicle or game line name. Used by adapters/ostrava-koleje.py (cards) and
ostrava_koleje_spec.py (carried sections); ostrava_koleje_check.py proves that every rule still finds its text and that nothing of the old kind is left."""
import collections, re
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
day = lambda s: f'{int(s[8:])} {MON[int(s[5:7]) - 1]} {s[:4]}'
def both(s):
    """'104, 103' / '101, 102 a 108' -> '101, 102 and 108'"""
    p = re.findall(r'\d+', s); return p[0] if len(p) == 1 else ', '.join(p[:-1]) + ' and ' + p[-1]

def need_tram(m):
    a, z, n, k, rnd, x, y, w1, w2 = m.groups(); assert n == k, m.group(0)
    end = a.split(': ', 1)[1] if a.startswith('Simutrans line') else a
    return f'<p class="brsub">{a} ⇄ {z} · {n} trams needed. One round takes {rnd} min: {x} + {y} min on the road, then {w1} min at {end} and {w2} min at {z}</p>'
def need_trol(m):
    n, k, bat = m.groups(); assert n == k, m.group(0)
    return f' · {n} trolleybuses needed{bat or ""}</p>'
def dep_trol(m):
    """one trolleybus in the depot table: where it ran on 29 Sep (live) and on 25 Sep (record), 'přejezd na linku' = went over to line"""
    out = []; rec = []
    for t in m.group(1).split('; '):
        if t.startswith('live '): out.append('29 Sep: this line')
        elif t.startswith('later on line '): out[-1] += ', then ' + both(t)
        elif t.startswith('designed, not recorded'): out.append('29 Sep: not seen on this line')
        else:
            r = re.fullmatch(r'Fri 25 Sep: line (\d+), course \d+(?: \(přejezd na link[uy] ([\d, a]+)\))?', t); assert r, t
            rec.append(r.group(1) + (f', then {both(r.group(2))}' if r.group(2) else ''))
    return f"<td class='stc'>{' · '.join(out + (['25 Sep: ' + '; '.join(rec)] if rec else []))}</td>"
def dep_tram(m):
    p = [re.fullmatch(r'(\d+) on (?:line ([\d, ]+)|(this line), course [\d, ]+)', t) for t in m.group(1).split('; ')]; assert all(p), m.group(1)
    say = [x.group(3) or both(x.group(2)) for x in p]
    return "<td class='stc'>" + ('; '.join(f'{x.group(1)} on {t}' for x, t in zip(p, say)) if len(p) > 1 else f'on {say[0]}') + '</td>'

LINE = {   # the cards' own notes
    '2×T line. Shares its courses with line 2 and swaps trams with it at Hlavní nádraží at some time of day. At the peak it turns on its own in 3 min (arrives :08, leaves :11), which is shorter than the 8 min a swap would take, so it is modelled on its own.':
        'Mostly long trams (30 m). In the game 1 turns at Hlavní nádraží on its own, in 3 min (in at :08, out at :11).',
    '2×T line. Coupled Vario LF pairs fill in where KT8D5R.N1 and Vario LF3 run out. Swaps trams with line 1 at some time of day. At the peak it turns on its own at Hlavní nádraží in 3 min (arrives :03, leaves :06) rather than 8 min as a swap.':
        'Mostly long trams (30 m), with coupled pairs of the short Vario LF. In the game 2 turns at Hlavní nádraží on its own, in 3 min (in at :03, out at :06).',
    'Peak-only line, about 04:30–18:00.': 'Runs only from about 4:30 to 18:00.',
    'Peak-only express Hranečník – Dubina, runs until about 18:00.': 'Fast line, runs only in the peak, until about 18:00.',
    'Peak-only line, runs until about 17:30.': 'Runs only in the peak, until about 17:30.',
    ' The minutes are the real ones, so the two branches interleave on the shared section exactly as in the timetable.': ' On the road they share they leave in turn, as in reality.',
    ' Their minutes interleave to 10 min at Výškovice as in the timetable.': ' Together they leave Výškovice every 10 min.',
    'The 5-minute Poruba trunk. While the Hlučínská underpass is closed, it runs as two Simutrans lines, 8A to Hlavní nádraží and 8B to Moravská Ostrava, Plynárny, each every 10 min and interleaved to 5 min from Poruba, Vřesinská.':
        'While the Hlučínská underpass is closed, 8 is two Simutrans lines, 8A to Hlavní nádraží and 8B to Moravská Ostrava, Plynárny, each every 10 min. Together they leave Poruba, Vřesinská every 5 min.',
    ', each every 20 min and interleaved to 10 min at Dubina.': ', each every 20 min. Together they leave Dubina every 10 min.',
    ' Together they give a 10-minute trunk. The 27Tr courses 801/802 come from the 104 duty group.': ' Together they leave Hlavní nádraží every 10 min. Some of the long 27Tr of line 104 also run here.',
    'Every 20 min to Koblov. Its duties also work line 105.': 'Every 20 min to Koblov.',
    'Every 20 min, Karolina U lávky – Koblov; buses continue as 103 at Koblov.': 'Every 20 min, Karolina U lávky – Koblov.',
    ', each every 20 min and interleaved to 10 min.': ', each every 20 min, together every 10 min.',
    '1 trolleybus designed: fewer were seen live at the peak than the round trips need.': 'One trolleybus (dashed) was not seen on 29 Sep; it is chosen from those that have run on the line.',
}
RULES = [   # (what, pattern, words); a rule that finds nothing any more fails the check
    ('trams needed', r'<p class="brsub">([^<]*?) ⇄ ([^<]*?) · (\d+) counted, (\d+) needed \(round (\d+) min on the suggested pattern \(every \d+\): (\d+) \+ (\d+) min running, waits (\d+) and (\d+) min at the termini; minimum by runtime \d+\)(?: · \d+ more from the timetable chaining, not needed)?</p>', need_tram),
    ('trolleybuses needed', r' · (\d+) assigned \(\d+ seen live\), (\d+) needed \(round trip \d+ min with 3 min layovers; minimum by runtime \d+\)( · battery branch)?(?: · \d+ more seen, not needed)?</p>', need_trol),
    ('spare trams', r'Not needed: (\d+) more cars from the line’s history \(weekday records Sep 2025 – Jun 2026\), active and free that day \(not counted\)', r'Not needed: \1 more trams that have run on this line'),
    ('spare trolleybuses', r'Not needed: (\d+) more trolleybuses from the line’s history \(weekday records Mar–Jun 2026\), free that day \(not counted\)', r'Not needed: \1 more trolleybuses that have run on this line'),
    ('spare vehicle', r'not needed · last on line (\d+) (\d{4}-\d\d-\d\d)(?: · \d+ records)? · free that day', lambda m: f'not needed · last on line {m.group(1)}: {day(m.group(2))}'),
    ('spare, chaining', r'not needed · the chaining at 16:00 gives more units than this line needs \(one of each type kept, then the best picks\)', 'not needed'),
    ('spare, 20 Oct', r'not needed since 20 Oct 2026: the suggested pattern needs \d+ \(it was counted on the sheet before; park it\)', 'not needed'),
    ('spare, seen', r'not needed · course \d+ · seen \d+:\d\d; more seen than this line needs \(one of each type kept, then the lowest courses\)', 'not needed · seen on this line on 29 Sep'),
    ('type of the line', r'covers a roster type of the line \(roster coverage rule\)', 'this type runs on the line too'),
    ('old swap', r'<div class="addn">replaces \d+ \([^)]*\): that type runs on line \d+ only on late-evening courses, not at 16:00</div>', ''),
    ('course', r'<div class="vt">course \d+</div>', ''),
    ('chosen', r'designed, not recorded: covers the [^<]*? type of the line roster; \d+ weekday records on line (\d+), last (\d{4}-\d\d-\d\d)', lambda m: f'not seen on 29 Sep · last on line {m.group(1)}: {day(m.group(2))}'),
    ('to the depot', r'depot run or one-off at ([\d:, ]+), not scheduled\. Its slot is included in the ([^<]*?) row\.', r'to the depot at \1. Nothing to type here: these departures are in the \2 row.'),
    ('fit', r"<td class='fit'>exact (\d+:\d\d–\d+:\d\d) \((\d+) dep\.\)", r"<td class='fit'>\2 at these minutes, \1"),
    ('fit, others', r'<small>outside the run: ([\d:, ]+)</small>', r'<small>others at \1</small>'),
    ('fit, other end', r'<small>matched to the other end[^<]*</small>', ''),
    ('column fit', r'<th>Fit</th>', '<th>Real departures</th>'),
    ('column headway', r'<th class="n">Headway</th><th class="n">Leaves 16:xx</th><th class="n">Runtime</th>', '<th class="n">How often</th><th class="n">Leaves 16:00–16:59</th><th class="n">Running time</th>'),
    # carried sections
    ('trolleybus depot rows', r"<td class='stc'>((?:live |designed, )[^<]*)</td>", dep_trol),
    ('tram depot rows', r"<td class='stc'>(\d+ on [^<]*)</td>", dep_tram),
    ('trolleybus depot column', r'Live feed Tue 29 Sep · record Fri 25 Sep', 'Where it ran on 29 and 25 Sep'),
    ('tram depot column', r'<th>Seen on Mon 28 Sep</th>', '<th>Where it ran on 28 Sep</th>'),
    ('trolleybus depot', r'The last column shows what the live feed showed for the bus that afternoon, and its record for Friday 25 Sep\.', 'The last column shows the lines it ran on two days in September 2026.'),
    ('tram depot count', r'units out at 16:00 · (\d+) active cars', r'trams needed · \1 in service'),
    ('trolleybus depot count', r'trolleybuses out at 16:30 · (\d+) active', r'trolleybuses needed · \1 in service'),
    ('legend', r'<b>Each trolleybus</b>: number and depot, full type and length, pak128 core name\.|Each trolleybus: number and depot, full type and length, pak128 core name\.', 'Each trolleybus: number and depot, type and length, its name in the game.'),
    ('legend, green', r': seen on this line in the live feed at the peak\.', ': seen on this line on 29 Sep.'),
    ('legend, dashed', r': designed, not seen, with the reason\.', ': not seen that day, chosen for the line.'),
    ('legend, dimmed', r': not needed, shown but not counted\.', ': not needed.'),
    ('wire', r'Pak128 trolleybuses need no wire in the game, so this table is for placing wire; it does not change the schedule\.', 'Trolleybuses need no wire in the game, so this is only for placing the wire.'),
    ('pak, trams', r'Each real type at 16:00 and its object in VZ-DPOstrava-tram\.pak\. Vehicle cells show only the core name, the object’s last segment\. “≈”: nearest substitute\. Length', 'Each real type and its vehicle in the game (VZ-DPOstrava-tram.pak). The cards give only the last part of the name. Length'),
    ('pak, trolleybuses', r'Each real type at 16:30 and its object in VZ-DPOstrava-trolleybus\. Vehicle cells show only the core name, the object’s last segment\. “≈”: nearest substitute\. Length', 'Each real type and its vehicle in the game (VZ-DPOstrava-trolleybus.pak). The cards give only the last part of the name; “≈” means the nearest one. Length'),
    ('pak, unused', r'Not used at the peak: 21Tr \(retired type\), (?:27TrSolaris_partial \(no battery 27Tr in the fleet\), )?SolarisTrollino_15AC \(DPO(?:&#x27;|\')s only Trollino 15 is a museum car\), SolarisTrollino_18AC \(retired\)\.', 'Not needed: 21Tr, SolarisTrollino_15AC and SolarisTrollino_18AC, which no longer run in Ostrava.'),
    ('pak, engine', r' · engine_type=(electric|battery)', r' · \1'),
    ('pak, paint', r"<div class='pak subst'>nearest: real paint ([^<]*?) is shown in ([^<]*?)</div>", lambda m: f"<div class='pak subst'>In the game {m.group(2)}; real paint {m.group(1).replace('advertising wrap', 'advertising').replace('DPO ', '')}</div>"),
    ('pak, real paint', r"<div class='lv'>real: ([^<]*)</div>", lambda m: f"<div class='lv'>real paint: {m.group(1).replace('advertising wrap', 'advertising').replace('DPO ', '')}</div>"),
    ('column paint', r'<th>Object livery</th>', '<th>Paint in the game</th>'),
    ('column object', r'<th>Pak128 object</th>', '<th>Vehicle in the game</th>'),
    ('column buses', r'<th class="n">Buses at 16:30</th>', '<th class="n">Trolleybuses needed</th>'),
    ('column units', r'<th class="n">Units at 16:00</th>', '<th class="n">Trams needed</th>'),
    ('column cars', r'<th class="n">Cars at 16:00</th>', '<th class="n">Cars needed</th>'),
    ('column at 16:30', r'<th class="n">At 16:30</th>', '<th class="n">Needed</th>'),
    ('count', r'<span>(trams|trolleybuses) at 16:[03]0</span>', r'<span>\1 needed</span>'),
    ('column active', r'<th class="n">Active</th>', '<th class="n">In service</th>'),
    ('column class', r'<th class="n">Class</th>', '<th class="n">Size</th>'),
    ('size', r"<td class='n'>(1|1\.5|2)×T</td>", lambda m: f"<td class='n'>{ {'1': 'short', '1.5': 'medium', '2': 'long'}[m.group(1)]}</td>"),
    ('sizes', r'DPO plans each turn by length class: 1×T \(15 m\), 1\.5×T \(20–27 m\) or 2×T \(30 m\)\. Lines 1 and 2 need 2×T\.', 'Short trams are 15 m, medium ones 20–27 m and long ones 30 m. Lines 1 and 2 run mostly long ones.'),
    ('trolleybus types', r'Seats and standing places as DPO’s live feed reports them\. Every line runs 12 m trolleybuses except 104, which is the articulated 18 m line, with 27Tr also on the 801/802 courses of 101\.', 'Every line runs 12 m trolleybuses except 104, which has the articulated 18 m ones; some of those also run on 101.'),
    ('since', r'since 4 Sep 2023 for every trip', 'since 4 Sep 2023'),
    ('variants', r'<p>Not this variant: ([^<]*?) (\d+:\d\d[\d:, ]*), which skip ([^<]*?)\.</p>', r'<p>The real trips from \1 at \2 skip \3.</p>'),
] + [(f'note {i + 1}', re.escape(a), (lambda z: (lambda m: z))(z)) for i, (a, z) in enumerate(LINE.items())]
FIRED = collections.Counter()
def plain(h):
    for name, p, w in RULES:
        h, n = re.subn(p, w, h); FIRED[name] += n
    return h
# words that must not be on the page any more
LEFTOVER = re.compile(r'přejezd|:xx|×T\b|chaining|roster|by runtime|layover|dep\.\)|live feed|seen live|not recorded|weekday record|JDF|\bcourses?\b|engine_type|modelled|\bduty|\bduties|outside the run|suggested pattern|interleav|\btrunk\b|its own pak object|free that day|Not this variant|wrap\b|at 16:[03]0\b', re.I)
