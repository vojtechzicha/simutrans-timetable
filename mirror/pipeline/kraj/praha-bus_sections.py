"""This page's own sections for "Praha: buses" -> data/praha-bus_sections.json (read by praha-bus_spec.py and adapters/praha-bus.py).
    python3 -I kraj/praha-bus_sections.py   (after praha-bus_switch.py, praha-bus_coaches.py, praha-bus_feedcheck.py)
through: buses that run on as another line, from PID's block ids of Tue 15 Dec 2026 (data/praha-bus_switch.json) and the cards. The owner,
  17 Dec 2026: 448 -> 318 at Ritka is one line on card 318 (the praha-bus pipeline, state regional.through_block, with its change list
  entry); 186 -> 396 at Nadrazi Satalice is already in the owner's game, not modelled;
tocheck: the choices and checks before building (312K's interval, the lines to recheck on pid.cz);
ingame: the published sheet's own change list ("In the game", with 318 + 448 and 161's corrected 312K bus since 17 Dec 2026) with one entry
  of this page: 104 (stops of Tue 15 Dec 2026, no works notice, so a changed line by kb/rules/city-fleet-sheets.md); the card still shows
  as built, so it also gets a box of its own (pin, adapters/praha-bus.py);
notes / chg_notes: card notes on the 15 Dec differences (data/praha-bus_feedcheck.json; works from PID's notices of 3 Dec 2026,
pipeline/pid-regional/data/raw/notices/2026-12-03/vyluky.json, read only: a temporary change keeps the regular route on the card,
kb/rules/city-fleet-sheets.md) and on a change box that disagrees with its card;
leftout: the coaches the plan gives this page (data/praha-bus_coaches_decisions.json).
Evidence for 448 -> 318 (on card 318 since 17 Dec 2026, in service from Ritka to Mnisek as 448; block ids 448_351 / 448_352 / 448_353, the same in the PID exports of 2 and 3 Dec 2026 for Tue 15 and
Wed 16 Dec): 448 Mnisek p.Brdy,namesti 13:14 / 14:14 / 15:15 -> Ritka 13:23 / 14:23 / 15:23, on as 318 Ritka 13:24 / 14:24 / 15:26 ->
Smichovske nadrazi. The way back from Ritka to Mnisek: blocks 318_776 (318 Smichov 6:40 -> Ritka 7:22, on as 448 Ritka 7:23 -> Mnisek 7:31)
and 318_792 (22:21 -> 23:02, on as 448 23:03 -> 23:10); no afternoon trip runs it (448 has no other Ritka -> Mnisek trip). The joint line
keeps 318B's round at 240 min (Smichov :48 -> Ritka :32, 8 min to Mnisek in service, :14 -> Ritka :23 -> Smichov :08, Trnova leg
as now), so 4 buses as now. 100318 in the saves of 2 Dec 19:49 and 4 Dec 08:24: Ritka arrival All off (no time), a second Ritka entry All off
with Every 60 / Offset 25, then Ritka Regular (no time). Praha-zapad's 448 types only Mnisek <-> Lety (every 120) and lists the short trips.
Klinec (the village stop) is served 13:00-19:00 only by these trips and by 449, whose Simutrans line on Praha-zapad ends at Spaleny Mlyn.
186 -> 396 at Nadrazi Satalice: blocks 186_644, 186_636, 186_1077 (Cerny Most 13:08, 13:58, 15:47 -> Satalice 13:22, 14:12, 16:01, on as 396
-> Svemyslice 13:42, 14:32, 16:21); each block ends at Svemyslice. Its stops on this page's stop lists: Satalice, Satalicka obora (201);
Radonice, Jenstejn,Hradni, Jenstejn,Dehtary, Svemyslice (378, timetable of 5 Jan 2027)."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'data'); sys.path.insert(0, HERE)
import build as b
E = lambda s: html.escape(str(s), quote=False)
SW = json.load(open(os.path.join(D, 'praha-bus_switch.json'), encoding='utf-8'))
DEC = json.load(open(os.path.join(D, 'praha-bus_coaches_decisions.json'), encoding='utf-8'))
FC = json.load(open(os.path.join(D, 'praha-bus_feedcheck.json'), encoding='utf-8'))
NAME = {'brno-bus': 'Brno: buses', 'plzen': 'Plzeň (city)', 'karvinsko': 'Karvinsko · Orlovsko · Havířovsko', 'hradecko-jicinsko': 'Hradecko · Jičínsko',
        'krumlovsko': 'Českokrumlovsko', 'olomoucko': 'Olomoucko', 'frydecko-tesinsko': 'Frýdecko · Těšínsko'}
thr = {(x['a'], x['b'], x['stop']): x for x in SW['through']}
def t(a, c, s): x = thr.get((a, c, s)); return f'{x["n"]} trip{"s" if x["n"] > 1 else ""} ({", ".join(sorted(x["times"])[:6])}{" …" if x["n"] > 6 else ""})' if x else 'none'
assert thr[('448', '318', 'Řitka')]['n'] == 3 and thr[('186', '396', 'Nádraží Satalice')]['n'] == 3
# buses that change line at a terminus, from the PID live poll of Tue 15 Dec 2026 (pid-regional/data/raw/live/2026-12-15: bus, trip, course label),
# 12:00-20:00; one Simutrans line where the switches are at least 3 one way by 2 buses and a quarter of the other line's departures there (owner, 17 Dec
# 2026: "All pairs before publishing"); the inventory with every pair is pairs/praha/inventory.md of the 18 Dec job (scratch), its bar in pipeline/praha-bus/README.md
MRG = {k: v for k, v in json.load(open(os.path.join(D, 'praha-bus_merged.json'), encoding='utf-8')).items() if not k.startswith('_')}
assert MRG == {'l229': 'l364', 'l169': 'l162'}, MRG
POOLS = ('<p class="sub">Buses that come in as one line and leave as another, on the PID live map of Tue 15 Dec 2026, 12:00–20:00.</p>'
         '<ul class="sub" style="padding-left:20px">'
         '<li><b>One line now</b> (each card says how): '
         '<a href="#l364">364 + 366 + 229</a> at Depo Hostivař (229 → 364 4, 364 → 229 4, 229 → 366 3, 366 → 229 4; all nine buses 229 courses); '
         '<a href="#l162">162 + 169</a> at Kobylisy (the same four buses on both lines all afternoon, 169 → 162 6 times, 162 → 169 6 times); '
         '<a href="#l211">211 + 391</a> at Nádraží Klánovice (the 391 buses 9466, 9187, 9186, 9122 run the 211 trips between their rounds: 391 → 211 13:22 → 13:37, '
         'then :20 → :28 hourly 14:22–19:20; 211 → 391 16:01 → 16:07, 18:01 → 18:07, 19:01 → 19:07; 391’s card on the Praha-východ page points here).</li>'
         '<li><b>Typed apart: one line would need no fewer buses</b> (each card names the turn): '
         '<a href="#l163">163</a> → <a href="#l208">208</a> at Depo Hostivař (163 → 208 10 times, 208 → 163 11 times; 9 buses either way); '
         '<a href="#l117">117</a> → <a href="#l203">203</a> at Poliklinika Budějovická (10 and 10; 7 buses apart, 8 as one line); '
         '<a href="#l245">245</a> ⇄ <a href="#l248">248</a> at Nádraží Radotín (9 and 7; 2 buses either way); '
         '<a href="#l246">246</a> with <a href="#l130">130</a> and <a href="#l249">249</a> at Zličín (8 buses either way); '
         '<a href="#l120">120</a> with <a href="#l231">231</a> and <a href="#l232">232</a> at Na Knížecí (9 buses either way).</li>'
         '<li><b>With Praha-východ, typed apart</b> (To check): '
         '302 → <a href="#l378">378</a> at Letňany (all four 378 buses, 4181, 4545, 4548 and 4554, also ran 302: 302 → 378 13:06, 16:02, 17:02, 18:02, 19:02 → :14, '
         '378 → 302 twice; both lines change on 4 January, and the card shows 378’s new timetable); '
         '328, 357 and 385 with <a href="#l363">363</a> at Opatov and Čestlice (6 of the eleven 363 buses also ran 357, 6 ran 328 and 4 ran 385, 2–3 changes '
         'a pair in 13:00–19:00, the partners changing every round: no two of these lines share all their buses).</li>'
         '<li><b>With Praha-západ, typed apart:</b> <a href="#l318">318</a> and the other lines of its operator’s courses at Smíchovské nádraží '
         '(318 → 314 14:08 → 14:50, 16:10 → 16:50, 17:32 → 17:50; 318 → 317 13:08 → 13:30, 14:38 → 15:30, 18:10 → 18:30; 320 → 318 twice): waits of 18–52 min.</li>'
         '<li><b>Seen, not one line</b> (in each, most buses run only one of the lines): 129 ⇄ 241 at Smíchovské nádraží 3 and 2 times in 13:00–19:00 '
         '(3 of the 7 129 buses, 3 of the 6 241 buses); 130 → X130 twice (130’s trips to Filmové ateliéry, which end at 16:00); IKEA → 412 twice (IKEA’s own bus 9501 runs IKEA); 112 ⇄ 234, '
         '188 → 199 and 226 ⇄ 227 once or twice in the evening, by one or two buses.</li></ul>')
through = ('<h2 id="through">Through buses</h2><p class="sub">Buses that run on as another line, on Tue 15 Dec 2026, 13:00–19:00.</p>'
           '<ul class="sub" style="padding-left:20px">'
           f'<li><b>On the cards:</b> <a href="#l174">174</a> → 352 at Luka {t("174", "352", "Luka")}, back {t("352", "174", "Luka")}; 174 → 301 at Luka '
           f'{t("174", "301", "Luka")}, back {t("301", "174", "Luka")} (Simutrans lines 352 and 301 on card 174). <a href="#l186">186</a> → 396 at Vinoř '
           f'{t("186", "396", "Vinoř")}, back {t("396", "186", "Vinoř")} (Simutrans line 186B). Lines that share their buses: 111 + 329, 161 + 312, 195 + 158, '
           '236 + 235, 364 + 366 + 229, BB1 + BB2 (each card says how).</li>'
           f'<li><b>On card <a href="#l318">318</a>:</b> 448 → 318 at Řitka, {t("448", "318", "Řitka")}: the 448 trips from Mníšek p.Brdy,náměstí '
           '(13:14, 14:14, 15:15) go on at Řitka as 318 to Smíchovské nádraží. Simutrans line 318B runs on from Řitka to Mníšek as 448 and back, '
           'with its 4 buses; 448’s own line is on Praha-západ.</li>'
           f'<li><b>Not modelled:</b> 186 → 396 at Nádraží Satalice, {t("186", "396", "Nádraží Satalice")}: already in your game.</li>'
           '<li><b>One bus in PID’s plan, typed apart:</b> 264 → <a href="#l211">211</a> at Sudějovická (12:49 → 12:49 and 13:49 → 13:49): the '
           'midday 264 bus goes on as 211, whose trips run on one circuit with 391, so a single trip cannot leave it; <a href="#l318">318</a> → 449 at '
           'Jíloviště (15:17 → 15:18, 19:16 → 19:17) and 449 → 318 (17:03 → 17:06): 318’s Jíloviště line runs every 30, so a single trip cannot leave '
           'its pattern; 449’s trips are on its own line on Praha-západ.</li></ul>' + POOLS)
# what became of the coaches of other pages (28 Dec 2026): {licence: {card: page slug#anchor, page: name} | {out: reason} | {open: true}}; a coach without an entry
# waits for its page
ST = json.load(open(os.path.join(D, 'praha-bus_coaches_status.json'), encoding='utf-8'))['status']
cz = [d for d in DEC if d['decision'] == 'card here']; out = [d for d in DEC if d['decision'] == 'left out']
other = [d for d in DEC if d['decision'] == 'other sheet' and d['lic'] not in ST]; done = [d for d in DEC if d['decision'] == 'other sheet' and d['lic'] in ST]
assert set(ST) == {d['lic'] for d in done}, 'a status for a coach that is not on another page'
coach = lambda d: f'{E(d["lic"])} {E(d["name"])}'
cards_ = [d for d in done if 'card' in ST[d['lic']]]; open_ = [d for d in done if ST[d['lic']].get('open')]
gone = {}
for d in done:
    if 'out' in ST[d['lic']]: gone.setdefault(ST[d['lic']]['out'], []).append(d)
by = {}
for d in other: by.setdefault(d['sheet'][0], []).append(d)
leftout = ('<h2 id="leftout">Coaches</h2><p class="sub">International coaches licensed in Praha. A coach is on the sheet of its end in Czechia away from Praha.</p>'
           '<ul class="sub" style="padding-left:20px">'
           + '<li><b>On this page</b> (all their stops in Czechia are in Praha; nobody may travel between those stops in real life): ' + ', '.join('<a href="#' + d['cid'] + '">' + E(d['lic']) + '</a> ' + E(d['name']) for d in cz) + '.</li>'
           + ''.join(f'<li><b>On {E(NAME.get(s, s))}, not designed yet:</b> ' + '; '.join(f'{E(d["lic"])} {E(d["name"])}: to {E(d["why"].replace("its Czech end away from Praha is ", "").replace(" (other", "; other").rstrip(")"))}' for d in v) + '.</li>'
                     for s, v in sorted(by.items(), key=lambda kv: -len(kv[1])))
           + (f'<li><b>On other pages:</b> ' + '; '.join(f'<a href="/sheet/{ST[d["lic"]]["card"]}">{E(d["lic"])}</a> {E(d["name"])} ({E(ST[d["lic"]]["page"])})' for d in cards_) + '.</li>' if cards_ else '')
           + ''.join(f'<li><b>Left out, {E(r)}:</b> ' + '; '.join(coach(d) for d in v) + '.</li>' for r, v in gone.items())
           + ('<li><b>No card yet:</b> ' + '; '.join(coach(d) for d in open_) + '.</li>' if open_ else '')
           + ''.join(f'<li><b>Left out:</b> {E(d["lic"])} {E(d["name"])}: one stop in Czechia (Praha, ÚAN Florenc; Bohumín is a customs point).</li>' for d in out)
           + '</ul>')

# the January differences of the cards on an older timetable, as the feed check found them (Tue 12 Jan 2027)
fc = {(x['card'], x['row']): x for x in FC if 'row' in x}
assert fc[('l104', 'Klukovice -> Na Hvězdárně')]['stops_new'] == ['Pod Trpcem'] and fc[('l104', 'Na Hvězdárně -> Klukovice')]['stops_new'] == ['Pod Trpcem', 'Do Chuchle']

NOTES = {
    'l104': 'On Tue 15 Dec 2026 104 also stops at Pod Trpcem both ways (next to Do Chuchle), and at Do Chuchle towards '
            'Klukovice; the stop lists above are of that day. Times and buses stay. Your game line 100104 lacks the new stops: see the box at the top. '
            'The In the game block below compares your save with the stops of 30 Sep, so it says they match; against these stops your save differs, '
            'and the box is right.',
    'l117': 'Its buses also run 203: they come in at Poliklinika Budějovická as 117 and leave as 203 about 25 min later, and back. As one line the two '
            'would need 8 buses against 7, so they are typed apart. On Tue 15 Dec 2026 117 runs the Sulická works detour (25 Nov 2026 – 30 Jun 2027) '
            'by U Labutě and Soukalova (38 min out, 41 back); the card keeps the regular route and times of Wed 30 Sep.',
    'l203': 'It runs on 117’s buses: they come in at Poliklinika Budějovická as 117 and leave as 203 about 25 min later, and back (card 117). '
            'On Tue 15 Dec 2026 203 runs the Sulická works detour by U Labutě (47 and 48 min); the card keeps the regular route and times of Wed 30 Sep.',
    'l163': 'Its buses also run 208: they come in at Depo Hostivař as 163 and leave as 208, and back. As one line the two would need 9 buses, the '
            'same as apart, so they are typed apart.',
    'l208': 'It runs on 163’s buses: they come in at Depo Hostivař as 163 and leave as 208, and back (card 163).',
    'l245': 'Its minibuses also run 248: at Nádraží Radotín they alternate a 245 circle and a 248 circle. As one line the two would need 2 buses, '
            'the same as apart, so they are typed apart.',
    'l248': 'It runs on 245’s minibuses, which alternate a 245 circle and a 248 circle at Nádraží Radotín (card 245).',
    'l246': 'Its buses also run 130 and 249 at Zličín: the 130 trips at :38 leave on 246 buses that came in at :15. As one line the three would need '
            '8 buses, the same as apart, so they are typed apart.',
    'l130': 'It runs on 246’s buses: the 130 trips from Zličín at :38 leave on 246 buses that came in at :15 (card 246).',
    'l249': 'In the afternoon peak it has a bus of its own; at other times it runs on 246 and 130 buses at Zličín (card 246).',
    'l120': 'Its buses also run 231 and 232 at Na Knížecí: a bus in from Pod Lochkovem leaves as 231 14 min later (15:08 → 15:22). As one line they '
            'would need 9 buses, the same as apart, so they are typed apart.',
    'l231': 'It runs on 120’s buses: a bus in from Pod Lochkovem leaves as 231 14 min later, for example 15:08 → 15:22 (card 120).',
    'l232': 'It runs on 120’s buses: a bus in from Pod Lochkovem leaves as 232, for example 12:00 → 12:26 (card 120).',
    'l170': 'Branická is closed from 4 January 2027 for the building of metro D (PID expects until 2032), so 170 runs by Sulická and stops at Nádraží Krč. '
            'Towards Jižní Město it also runs by Antala Staška instead of Krčská, until further notice.',
}
CHG_NOTES = {}
items = [
    '<li><a href="#l161"><b>161</b></a>, Simutrans line 312K: Every 150 does not divide a day, so the pattern restarts at midnight. The same trips on '
    'Every 480: Bořislavka Offset 359, Also at 29 (15:00, 17:30); Tuchoměřice,komerční zóna Offset 401, Also at 81 (15:42, 18:22). Still 1 bus.</li>',
    '<li><a href="#l110"><b>110</b></a>: the timetable turns at Depo Hostivař in 1 min, the game needs 2, so four departures are typed 1 min off and 5 buses '
    'are enough. On the exact minutes it needs 6. 100110A: Depo Hostivař Offset 10, Also at 40; Obchodní centrum Čakovice Offset 26, Also at 56; 3 buses. '
    '100110: Depo Hostivař → Obchodní centrum Čakovice Offset 55, Obchodní centrum Čakovice → Depo Hostivař Offset 41, the other two as on the card; 3 buses.</li>',
    '<li><a href="#l185"><b>185</b></a>: the timetable turns at Letňany in 0 min, so both ends are typed 1 min off and 3 buses are enough. On the exact minutes '
    '(Letňany Offset 1, Třeboradice Offset 12) it needs 4.</li>',
    '<li><a href="#lAE"><b>AE</b></a>: every 30 from 4 January. It ran every 20 in September and from 28 November to 3 January, so it may change again.</li>',
    '<li><a href="#l107"><b>107</b></a>, <a href="#l143"><b>143</b></a>: from 4 and 11 January they run less (about every 6 and every 15), the same trips as at the end of '
    'August, before the university term. The cards keep the term timetable.</li>',
    '<li><a href="#lBusAir"><b>BusAir</b></a>: a new timetable from 13 December. It does not run from 1 to 17 January, then three trips to the airport and four back on workdays until 7 March, '
    'and about every hour from 8 March. The card keeps the timetable of 4 November.</li>',
    '<li><a href="#l236"><b>236</b></a>: from 4 January it stops at the other platform of Sídliště Bohnice towards Podhoří (stand A). No typed value changes.</li>',
    '<li><a href="#l364"><b>364 + 366 + 229</b></a>: the circuit turns at Depo Hostivař in 3 min and needs 7 buses. As the buses ran on Tue 15 Dec 2026 '
    '(about half an hour at Depo Hostivař each time) the rows go 229 :04, back :46, 366 :49, back :12, 229 :34, back :16, 364 :19, back :41, with the '
    'same values, and need 9 buses.</li>',
    '<li><a href="#l162"><b>162 + 169</b></a>: the circuit turns at Dolní Chabry in 2 min and needs 3 buses. As the four buses ran on Tue 15 Dec 2026 '
    '(each line on two of them for an hour or more, 16 min at Kobylisy) the two lines need 2 + 2 = 4 with the same values.</li>',
    '<li><a href="#l378"><b>378</b></a> and 302 (Praha-východ): on Tue 15 Dec 2026 all four 378 buses also ran 302 at Letňany. Both lines change on 4 January; '
    'if a poll after that day shows the same, 302 + 378 become one line.</li>',
    '<li><a href="#l363"><b>363</b></a> with 357, 328 and 385 (Praha-východ): on Tue 15 Dec 2026 the 363 buses also ran these lines, a few changes a pair, '
    'partners changing every round. Typed apart; one line of all four would need a fixed order, which the buses did not keep.</li>',
]
tocheck = ('<h2 id="tocheck">To check</h2><p class="sub">Choices and checks before you build. What to type is in the next list.</p>'
           '<ul class="sub" style="padding-left:20px">' + ''.join(items) + '</ul>')

# In the game: the published sheet's change list, with this page's entry for a line that still shows as built
PIN = {
    'l104': '<ul><li>Pod Trpcem is not in your game yet: build the stop first</li>'
            '<li>100104, Klukovice → Na Hvězdárně: add Pod Trpcem after Do Chuchle</li>'
            '<li>100104, Na Hvězdárně → Klukovice: add Pod Trpcem and Do Chuchle after Pacoldova vápenka</li>'
            '<li>Times and buses stay.</li></ul>',
}
ig = b.src('prague-bus-lines-check').h2('changes')
assert ig.count('<ul class="chg">') == 1 and '<li id="chg-l110">' in ig and 'chg-l104' not in ig
lede_end = 'the others by 4 January.'
assert lede_end in ig
ig = ig.replace(lede_end, lede_end + ' 104 still shows as built, but has something to type.', 1)
# entries the owner has entered (state ingame `entered`; the cards are ticked with their present text) leave the page's list; their cards keep the hidden box, which is
# part of the card's hash
for x in json.load(open(os.path.join(os.path.dirname(HERE), 'praha-bus', 'states', '2026-12-13.json'), encoding='utf-8'))['ingame']['lines']:
    if x.get('entered'):
        _i = ig.find(f'<li id="chg-{x["id"]}">'); assert _i >= 0, x['id']; ig = ig[:_i] + ig[_i + len(b.element(ig, _i, 'li')):]
_x9 = ig.find('<li id="chg-lX9">')      # the sheet's own X9 entry (a bus note) goes: the line has ended
if _x9 >= 0: ig = ig[:_x9] + ig[_x9 + len(b.element(ig, _x9, 'li')):]
ig = ig.replace('<li id="chg-l110">', '<li id="chg-l104"><a href="#l104"><b>104</b></a> (its stops of 15 December)' + PIN['l104'] + '</li><li id="chg-l110">', 1)
ig = ig.replace('<a href="#l214"><b>214</b></a>', '<b>214</b>')      # its card is gone
ig = ig.rstrip(); assert ig.endswith('</ul>')      # X9 is gone from the save of 29 Dec 2026 (100009 is tram 9): no entry
# a coach has no card on the source sheet: its entry is this page's own
_c = json.load(open(os.path.join(D, 'praha-bus_coaches.json'), encoding='utf-8'))['000213']; assert _c['typed'] == [[339], [394]], _c['typed']
ig = ig[:-5] + ('<li id="chg-c-000213"><a href="#c-000213"><b>000213</b></a> (from 11 January)<ul><li>Praha, ÚAN Florenc → Praha, Hlavní nádraží: Offset 419 → 394</li></ul></li>') + '</ul>'
json.dump(dict(through=through, leftout=leftout, tocheck=tocheck, ingame=ig, pin=PIN, notes=NOTES, chg_notes=CHG_NOTES,
               coach_sub='International coaches whose stops in Czechia are all in Praha: the part in Czechia, every 480 at the real minutes.'),
          open(os.path.join(D, 'praha-bus_sections.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('sections: through, leftout, tocheck', len(items), 'items, in the game (+104); notes on', ', '.join(sorted(NOTES)))
