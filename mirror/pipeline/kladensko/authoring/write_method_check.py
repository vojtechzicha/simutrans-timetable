"""method-check-2026-12-17.md: the bus method checks of the Kladno town lines, per Simutrans line and leg, from schedule.json and the audits.
The reasoning per line is in config.json (lines.<L>.note, sim.why) and in the header written here. Run after scripts/run.py --audits."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')); COV = S.pop('_coverage')
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
import re
A = lambda n: open(os.path.join(ROOT, n), encoding='utf-8').read()
st4 = re.search(r'## kladensko: (.*)', A('audit-step4.md')).group(1); cl = A('audit-claims.txt')
nin = int(re.search(r"inside the line's own window: (\d+)", cl).group(1)); nout = int(re.search(r'outside the window .*?: (\d+)', cl).group(1))
o = ['# Method check, Kladno town lines (Kladensko), 17 Dec 2026 (revised after the two independent reviews the same day)', '',
     'Timetable: CIS JŘ bus export of 9 Dec 2026, versions valid on Tue 15 Dec 2026 (the diversion versions of 16 Nov for the Sítenský most works on '
     '601, 603, 610, 612, 613; 25 Sep on 614; 31 Aug on 605). The lines are not in PID (no route 601–614 in the PID GTFS of 3 Dec 2026), so they are '
     'designed here with the bus schedule method v4 (Kladno is a small-town network like Havířov: whole day read at core points, repeating interval).', '',
     '## Changes after the second review (17 Dec 2026)', '',
     '- 601 Smečenská and 602 + 601 run the same road between náměstí Svobody and OAZA a minute or two apart once an hour: back from OAZA in even hours '
     '(:26 and :27; real 14:27 the 602 + 601 bus, spoj 601/311; 16:30 a Smečenská trip from Okrsek 0; 12:26 and 18:26 none), and, found with the widened check, '
     'towards OAZA in odd hours (602 + 601 out of náměstí Svobody :05 untimed, 601 Smečenská past it :06; real 13:05 and 15:05 the 602 + 601 bus, 601/308 and 316; '
     '17:06 the Smečenská trip 601/260). One real bus at most each time. It follows from the two lines the rules require (601 Smečenská every 120 with its round '
     'to OAZA, 602 + 601 every 60 for the joined trips), so the design stays; both cards now say so (config.json lines.225601 / 225602 note; declared in '
     'config.json doubles). The claims check has a new rule 1b, two typed departures for one bus: two typed buses that pass the same stop on the same road '
     'within 3 min, 12:30-18:30, at every stop of every leg, untimed legs included, with fewer real departures than buses. It finds 6, all this pair, all declared; '
     'kraj/kladensko_check.py fails on an undeclared pair or a card that does not say it. Rule 1 (0) could not see it: 05_schedule gives each real trip to one '
     'leg only. The To check notes of the OAZA slots name the other line.',
     '- Card 602, whole-day lists: the 15:52 from náměstí Svobody (M row 601/313 -> 602/129) is listed and counted under 602 + 601 (its :49, 3 min), '
     'no longer under 602 next to 15:53 (kraj/adapters/kladensko.py; schedule.json unchanged). Fit now: 602 + 601 from náměstí Svobody 0 of 14 on the minute, '
     '6 within 3; 602 from náměstí Svobody 38 of 52, 43 within 3. The joined trips are tagged "on as 601" / "on from 601" in the lists.',
     '- Whole-day lists of legs not read at a knot now say where a trip starts when it starts before the leg\'s first stop (604 náměstí Svobody: 14:53 from U zvonečku).',
     '- The JDF Navaznosti M rows of all versions valid on 15 Dec were listed again: 601 ⇄ 602 (modelled), 612/18 -> 601/290 (15:43 > 15:44) and '
     '601/293 -> 604/1 (náměstí Svobody 4:30 > 4:34, morning, once): the last is now named on card 604 and in the page\'s through-bus list. There are no others.',
     '- The page\'s through-bus list (kraj/kladensko_lines.py) was checked against the PID live map of 2 and 3 Nov: 593 -> 595 13:45 > 13:50, 389 -> 580 17:12 > 17:18 '
     'and 580 -> 588 16:43 > 16:48 are the same bus once an afternoon (named only, fewer than three); 588 -> 580 only in the morning and at midday.',
     '', '## Changes after the first review (17 Dec 2026)', '',
     '- 602 + 601: the JDF Navaznosti M rows (601 batch 13003, 602 batch 7233) join one 602 bus an hour with the 601 short trips náměstí Svobody – OAZA, '
     '13:00–16:00 (and 6:00–9:00). Through vehicles are modelled always (bus-sheets.md, 11 Dec 2026), so it is one Simutrans line, 602 + 601 every 60: '
     'Ronovka :46, náměstí Svobody untimed (in :04, out :05 as 601: the bus runs straight on), OAZA :27, náměstí Svobody :49 (in :45, it waits: timed like a terminus). '
     '602 keeps four departures an hour each way. :49 rather than :48: the real departures are 13:48, 14:46, 15:52; :49 has all three within 3 min (Step 4 rule 2), '
     ':48 only two. The owner check is gone.',
     '- 614: the :43 from Dříň runs to Belgická at 12:43, 13:43, 16:43, 18:43, to u Tesca at 14:45 and 15:43, to náměstí Svobody at 17:43; the row follows '
     'the Belgická road (city-fleet-sheets.md, every line lists its stops: the variant of the row\'s own minutes), lets everyone off there and runs empty to '
     'u Tesca for the :47 (fork-schedule.md, directions need not join up). In the window 15:30–17:30 it is one each; the card says so.',
     '- Turns under 3 min with no record of the buses (602 at Ronovka, 605 at Okrsek 0): the usual 3 min (Step 10). The short turns of 603 hřbitovy, 612 and 614 '
     'are each the only bus there, so they stay.',
     '- The "no real bus" test now takes real departures at the terminal, matched one to one (scripts/claims_check.py); slots of legs read at a knot whose '
     'trip starts at the knot are listed with the trip they meet there. The cards\' whole-day lists of such legs give the real knot times (kraj/adapters/kladensko.py).',
     '- The diversions are said on the cards: Kladno, C.Boudy has no bus during the works; 610 and 613 run via J.Hory instead of Central.',
     '- 601 as one circuit over both west ends (Okrsek 0 twice) was sized: 5 buses, as the two lines apart (the east-end waits are the same); no vehicle record '
     'shows the buses swapping, so the two lines stay and the card says so.',
     '', '## Checks before publishing (bus-schedule-method.md)', '',
     '1. Whole day read at core points: yes, core points per line below (config lines.<L>.core).',
     '2. Model hour: the line anchor (busiest 2 h of 13:00–18:00, or 16:00); set by hand on 603 (13:00, the hřbitovy trips stop at 17:00), 612 and 614 '
     '(16:00: the busiest 2 h are shift trips and short trips whose stops are on the line, 282 precedent). 602 + 601 has its own window, 13:00–16:00, the hours the round runs.',
     '3. Intervals divide 1440 and are at most 480; offsets (real − 61) mod every (all termini loops); real times under every value.',
     '4. Timetables only at terminals and where the bus waits on changing number (602 + 601 at náměstí Svobody :49); legs read at a knot (604 at náměstí Svobody, '
     '603 hřbitovy at V.Lanny, 601 Smečenská at Okrsek 0, 614 at u Tesca) give the knot no timetable.',
     '5. Ends at the same rate: every leg of a Simutrans line has the same number of slots per interval (kraj/kladensko_check.py).',
     '6. Variants at a shared knot: 603 / 603 hřbitovy, 604 / 604 náměstí Svobody interleave, no shared minute; 614 runs its two kinds in one line.',
     f'7. Coverage: {COV["served"]} stops served 13:00–19:00, {COV["here"]} on these Simutrans lines, uncovered {len(COV["uncovered"])} (608 and 613, left out, have every stop on other lines).',
     '8. Need from the pattern (pattern_need / slot_need of 05_schedule), 3 min at every terminal unless the timetable has only one bus there.',
     f'9. Off-pattern trips per row on the cards (whole-day lists, orange); doubtful rows on To check (601\'s timing hours, and every typed departure with no real bus '
     f'leaving within 3 min: {nin} in the hours a line is timed for, {nout} outside them).',
     f'10. Step 4 audit (audit-step4.md): {st4}. The one EMPTY leg is 602 + 601 náměstí Svobody → Ronovka 15:49: its real bus is 15:52 (the M row from 601 15:51); '
     '05_schedule gives that trip to 602\'s :53 slot because 15:53 also leaves, and the claims check pairs them one to one (15:52 to :49, 15:53 to :53). '
     'Branch audit: all legs read at a midpoint ok. Path audit: 0. Claims rule 1: no real trip given to two legs; rule 1b: one pair of Simutrans lines typing two buses for one '
     '(601 Smečenská and 602 + 601 between náměstí Svobody and OAZA, 6 times 12:30-18:30), declared and said on both cards.',
     '', '## Passing audit (audit-passing.txt): verdicts', '',
     '- 605 EACH WAY at u Kauflandu: the 13:01–15:46 trips are the same line ten minutes earlier (the pattern moves at 15:56); timed at 16:00, said on the card.',
     '- 601 EACH WAY at náměstí Svobody: the 14:40–17:15 peak buses and the evening trips (on the card and To check); 14:05 náměstí Svobody → OAZA is the 602 + 601 '
     'bus (its untimed leg passes at :04); 15:44 → OAZA is a 612 bus, once.',
     '- 604 EACH WAY at železniční zastávka město: 13:55, 14:45, 17:17, 17:55, 18:25, 18:55, the trips outside the 20-minute pattern (after 17:30 the line runs about hourly); same road, listed.',
     '- 614 EACH WAY at ČSAD: the u Tesca – sokolovna short trips 13:02–15:02 (3 out, 2 back) and the 14:02 shift trip; stops on 614, timed at 16:00.',
     '- 602 ONE WAY at Ronovka: 16:41 and 17:41 from náměstí Svobody (8 min before the 602 + 601 :49, which stands for the joined trip), 16:04 from Ronovka (4 min after :00), '
     '12:45, 18:30, 18:35 at the ends of the afternoon; same road, listed.',
     '- 612 ONE WAY at zdravotní středisko: the shift trips 13:17–15:20; timed at 16:00.',
     '', '## Through running', '',
     '- JDF Navaznosti M rows: 601 ⇄ 602 at náměstí Svobody (6 a day each way, 3 in the afternoon): modelled as 602 + 601. 612 → 601 once (15:43 > 15:44) and '
     '601 → 604 once in the morning (4:30 > 4:34): named on the page.',
     '- No other evidence (no block data for these lines; at náměstí Svobody the arrivals of 604 short, 612 and 601 short trips against the departures of 602, 604 and 612 show no constant wait).',
     '', '## Lines', '']
for L, x in S.items():
    c = CF['lines'].get(L, {})
    o.append(f'### {CF["line_labels"].get(L, L)} ({L})'); o.append('')
    o.append(f'Core points: {" · ".join(c.get("core", []))}. Anchor: {hm(x["anchor"]["anchor"]) if isinstance(x.get("anchor"), dict) else x.get("anchor", "")}. {c.get("note", "")}'); o.append('')
    for y in x['sim']:
        o.append(f'- **{y["name"]}**, every {y["every"]}, {y["need"]} bus{"es" if y["need"] != 1 else ""}, window {hm(y["window"][0])}–{hm(y["window"][1])}: {y.get("why", "")}')
        for g in y['legs']:
            if g['untimed']: o.append(f'  - {g["fr"]} → {g["to"]}: untimed'); continue
            st = g['stat']; w = g['window']
            o.append(f'  - {g["fr"]} → {g["to"]}: real {", ".join(":%02d" % (r % 60) if y["every"] <= 60 else hm(r + 60) for r in g["real"])}; typed {g["set"]}; '
                     f'{st["exact"]} of {st["n"]} on the minute, {st["w3"]} within 3, worst {st["worst"]}; window slots {len(w["slots"])}, real {len(w["deps"])}, '
                     f'empty {[hm(t) for t in w["empty"]]}; off the pattern {[hm(t) for t in g["off"]][:12]}')
    o.append('')
o += ['## Left out', ''] + [f'- {CF["line_labels"].get(L, L)}: {w}' for L, w in CF['unmodelled'].items()] + ['', '## To check', ''] + [f'- {CF["line_labels"].get(L, L)}: {a} Other way: {b_}' for L, a, b_ in CF['owner_checks']]
open(os.path.join(ROOT, 'method-check-2026-12-17.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('written', len(o), 'lines')
