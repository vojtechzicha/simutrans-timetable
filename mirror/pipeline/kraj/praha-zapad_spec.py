"""sheets/praha-zapad.json: the Praha-západ page (17 Dec 2026), in the form of the approved Benešovsko pilot.

Run from kraj/:  python3 praha-zapad_spec.py && python3 build.py praha-zapad && python3 check.py praha-zapad && python3 benesovsko_check.py praha-zapad
Cards (repo data/kraje.json): every card of PID Praha-západ word for word; Trains: PID S54, S65 Hostivice, S65, S49 as they are. The 210 trains
(S8 / S88) run mostly in this okres, but the plan puts them on Benešovsko and Příbramsko: the train group says so.
Sections: those of PID Praha-západ a builder needs (with "On the Prague bus sheet", renamed "On the Praha: buses page"; Not modelled and To check with owner quotes and method
names cut, 362's reason corrected), "Trains not modelled", "Every line of the okres" (every line with a stop in okres Praha-západ, with its page),
through buses (PID GTFS block_id of 15 Dec, 2 Nov live map). Text helpers: benesovsko_text.py."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
SRC = 'pid-praha-zapad'
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
cards = next(s['cards'] for k in K['kraje'] for s in k['sheets'] if s['id'] == 'praha-zapad')
bus = [c[1] for c in cards if c[0] == SRC]
rail = [c[1] for c in cards if c[0] == 'trains-pid']
import benesovsko_text as T
lab = lambda ids: [b.text_of(b.inner('a', b.src(SRC).article(i), 'badge')) for i in ids]
rn = [b.text_of(b.inner('h3', b.src('trains-pid').section(i))).split(' · ')[0] for i in rail]
LI = T.LI
lines = ('<h2 id="lines">Every line of the okres</h2>' + LI(
    f'<b>On this page:</b> {", ".join(lab(bus))}; trains {", ".join(rn)}.',
    '<b>On the Praha: buses page</b> (with the city lines they run with): 301 and 352 (card 174), 312 (card 161), 318, 333, 363.',
    '<b>On the Benešovsko page:</b> 332, 337, 339, 488, 752, 753, X390. <b>On the Příbramsko page:</b> 314, 317, 319, 360, 361, 437.',
    '<b>On the Kladensko page:</b> 306, 307, 322, 342, 350, 365, 386, 414, 429, 622, 858. <b>On the Mělnicko page:</b> 316, 857. '
    '<b>On the Praha-východ page:</b> 335, 357, 385, 765. <b>On the Berounsko · Rakovnicko page:</b> 380, 637.',
    '<b>Trains elsewhere:</b> 210 Čerčany + Čisovice (Benešovsko) and 210 Čerčany + Dobříš (Příbramsko), through Vrané nad Vltavou, Davle, '
    'Jílové u Prahy, Čisovice and Mníšek pod Brdy; S7, S7 Řevnice, S6 and R24 (Berounsko · Rakovnicko); S5 + S45 and R45 (Kladensko, '
    'through Hostivice); S4 and S4 Ústí (Mělnicko).',
    '<b>Left out:</b> 751 Řevnice – Mořina (one trip, 7:08; its stops are on 311 and 672); 308 (its afternoon trips run over stops of other '
    'lines, see Not modelled); night lines 951, 954, 956, 957, 960, 962. 362: its afternoon trips are on card 332 (Benešovsko page), Simutrans line 332 Neveklov.'))
partners = ('<h2 id="partners">Buses that run on as another line</h2>' + LI(
    '<b>340 ⇄ 359</b> at Roztoky, nádraží (0 min; every 340 trip there goes on as the 359 round to Levý Hradec): Simutrans lines 340 Masarykova and '
    '340 Masarykova back, card 340.',
    '<b>390 ⇄ 440</b> at Štěchovice (2–3 min): every 390 short trip from Smíchovské nádraží (15:35, 16:35, 17:35) goes on as 440 to Masečín '
    '(16:12, 17:12, 18:12), and the 390 short trips back to Prague (15:35, 17:35) are the buses of the 440 round before them: Simutrans lines '
    '390 Štěchovice and 390 Masečín, card 390 (card 440 says so). In the morning too: 390 7:35 → Štěchovice 8:10 goes on as 437 to Nový Knín '
    '(8:15). Not 440 buses: Smíchovské nádraží 13:55 → Štěchovice and Štěchovice 14:35 → Smíchovské nádraží (one bus), and Štěchovice 13:55 → '
    'Smíchovské nádraží, a 437 bus from Nový Knín (13:42 → 13:55, its only trip on as 390).',
    '<b>448 → 318</b> at Řitka: the three 448 short trips Mníšek pod Brdy, náměstí → Řitka (13:14, 14:14, 15:15) run on as 318: one Simutrans '
    'line on the Praha: buses page (card 318, line 318B); card 448 here types Mníšek ⇄ Lety. In the morning the 448 Dobřichovice 7:47 → Řitka '
    '8:02 goes on as 449.',
    '<b>362 ⇄ 332 Neveklov</b> at Jílové u Prahy, náměstí: one Simutrans line, 332 Neveklov, on the Benešovsko page (card 332); 362 has no card.',
    '<b>336 ⇄ 347</b> at Praha, Zličín (5–6 min): the 347 Chýně short trips (Zličín :03, Chýně :32, 15:03–18:32) are run by 336 buses from '
    'Jeneč, which go back to Jeneč as 336 at :53 (live map of 15 Dec, 1442 and 8808), everyone getting off: named on cards 336 and 347, '
    'not one Simutrans line (one line would need 8 buses, apart 8). The short trips are 347 Chýně (card 347); 336 runs every 20 on its own.',
    '<b>335 ⇄ 444</b> at Kamenice, kulturní dům: the 335 buses from Budějovická by Hlubočinka (:05) go on at once as 444 at :59 (15 Dec: '
    '14:05 → 14:59 to Davle; 15:05 → 15:59, 16:06 → 16:59, 17:05 → 17:59 to Kamenice, Těptín) and come back from Těptín empty to leave '
    'Kamenice as 335, everyone getting off at Kamenice: named, not one Simutrans line (one line would need 4 buses, apart 4); the Těptín '
    'trips are off the pattern on card 444. The :29 trips to Davle are mostly 335 '
    'buses too, from Budějovická by Radějovice (live map of 15 Dec: 14:23 → 14:29, 15:29 → 15:29, 16:20 → 16:29, 18:39 → 18:44), and 444 '
    'buses go on as 335 (14:21 → 14:28, 14:55 → 14:57, 16:05 → 16:06, 19:31 → 19:32; the buses in at 16:05 and 19:31 go on again as '
    '339 at Sulice, Želivec, at 16:16 and 19:41); those 335 trips leave Budějovická at no repeating minute (13:34, 14:40, 15:31), so 444 is '
    'typed apart on card 444 here (not one Simutrans line): 444 runs every 60 both ways, and the 335 side is on the Praha-východ page.',
    '<b>174 ⇄ 352</b> and <b>174 ⇄ 301</b> at Praha, Luka: on the Praha: buses page.',
    '<b>447 ⇄ 449</b> at Mníšek pod Brdy, náměstí (449 → 447 13:56 → 14:11, 14:57 → 15:11, 18:27 → 18:30; 447 → 449 13:25 → 14:11, 16:50 → 17:35; every day): 447 + 449 (card 447) and 449 + 447 (card 449) are one Simutrans line each: the bus runs straight on, or turns once to close its round. The 16:46 bus (447 → 449 16:50 → 17:35, 449 → 447 18:27 → 18:30, then 449 to Řitka) changes line with everyone getting off: named on card 449, not one Simutrans line (one line would need 1 bus, apart 0).',
    '<b>419 → 664</b> at Černošice (12:16 → 12:18, 15:02 → 15:18, every day): the 664 bus runs 419 too, everyone getting off: named on cards 664 and 419, not one Simutrans line (one line would need 3 buses, apart 2). <b>419 → 309</b> (Černošice 16:02 → empty to Radotín → 309 16:13, 18:02 → 18:13, every day): named on cards 309 and 419, not one Simutrans line (one line would need 4 buses, apart 2).',
    '<b>446 → 688</b> at Mníšek pod Brdy (18:35 → 18:45): 446 + 688, card 688.',
    '<b>326 / 327 / 331</b> at Praha, Opatov: the buses come in as one line and leave as another, everyone getting off (326 → 327 at 13:46, 14:45, 15:48 every day): 326 and 331 are one Simutrans line, 326 + 331, card 326 (5 buses, apart 6); 327 is on its own line, named on card 327, not in that line (with it the circuit would need 8 buses, against 7).',
    '<b>347 ⇄ 358</b> at Praha, Zličín (358 → 347 and 347 → 358): one Simutrans line, 347 + 358, card 347 (3 buses, apart 4). <b>347 → 336</b> (:07 → :13, 15:07, 16:07, 17:07 every day) and <b>336 → 358</b>: everyone gets off; named on cards 347 and 336, not one Simutrans line (with 336 in the circuit the lines need 8 buses, apart 8).',
    '<b>338 → 437</b> at Hradištko (13:37 → 13:55, every day): named, not one Simutrans line; 437 is its own line and 338\'s 13:25 is off the pattern (Příbramsko page, card 437). <b>314 → 748</b> at Bratřínov: 314 + 748, on the Příbramsko page (card 314).',
    '<b>Not one Simutrans line:</b> 409 → 622 at Velké Přílepy (19:18 → 19:20): 409\'s 19:05 is one of the shuttle\'s every-30 slots; 622 is on the Kladensko page.',
    '<b>Not one Simutrans line:</b> 318 ⇄ 449 at Jíloviště (318 → 449 at 15:17 → 15:18, 19:16 → 19:17; 449 → 318 at 17:06 → 17:07; 318 is typed on the Praha: buses page); 338 → 440 (18:48 → 18:49, every day; 338\'s 17:55 is one of its hourly slots); 309 → 313 at Radotín and 308 / 310 / 311 at Zličín and Nučice; 317 / 318 / 320 / 314 at Smíchovské nádraží (317 and 318 on the Praha: buses page); 688 ⇄ 517 at Dobříš.'))
PRAGUE = ['301', '312', '318', '333', '352']   # the old Prague bus sheet's artifact link -> the line's card on the Praha: buses page
SEC = {'checks': T.carried(SRC, 'checks', 'To check'), 'unmodelled': T.carried(SRC, 'unmodelled', 'Not modelled', [('380 (Berounsko sheet, every 30 all day)', '380 (Berounsko · Rakovnicko page, every 30 all day)')]),
       'prague': T.carried(SRC, 'prague', 'On the Praha: buses page', [('>On the Prague bus sheet</h2>', '>On the Praha: buses page</h2>'), ('<p class="sub">regional companions of the city lines (through, pooled or interleaved), modelled on the Prague bus sheet with their buses', '<p class="sub">Regional companions of the city lines (through, pooled or interleaved), modelled on the Praha: buses page with their buses')] + [(f'href="https://claude.ai/artifact/BvCHHf2Wb56SsjMuQgA9ZF">{n}</a>', f'href="/sheet/praha-buses#l{n}">{n}</a>') for n in PRAGUE])}
src_sec = lambda i, nav: SEC.get(i) or dict(id=i, nav=nav, **{'from': SRC})
rail_nm = T.rail_notmodelled([('notmodelled-3', ['Praha times below', 'S54 outside', 'S65 and S54 off']), ('notmodelled-6', ['S65:']),
                              ('notmodelled-8', ['S49 short trains'])])
how = T.HOW
sp = dict(
    slug='praha-zapad', status='active', page_title='Praha-západ', output='Praha-západ.html', title='Praha-západ',
    eyebrow='Středočeský kraj · okres Praha-západ · timetable of Tuesday 15 Dec 2026',
    lede='The regional buses of okres Praha-západ and the trains S49, S54 and S65; the other lines and trains of the okres are on other pages, '
         'listed under Every line. Most of the buses are Prague lines; their Prague stops are on the Praha: buses page. Buses as seen on Monday '
         '2 Nov 2026, trains of an ordinary workday in January 2027.',
    stats=T.stats_of(SRC),
    groups=[dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[[SRC, i] for i in bus]),
            dict(id='rail', label='Trains', title='Trains', mode='rail', cards=[['trains-pid', i] for i in rail],
                 sub='The 210 trains through Vrané nad Vltavou, Davle, Jílové u Prahy, Čisovice and Mníšek pod Brdy are on the Benešovsko page '
                     '(210 Čerčany + Čisovice) and the Příbramsko page (210 Čerčany + Dobříš); S7, S6 and R24 on Berounsko · Rakovnicko, '
                     'S5 and R45 on Kladensko, S4 on Mělnicko.')],
    sections=[src_sec('stations', 'Transfer stops'), src_sec('checks', 'To check'), src_sec('prague', 'On the Praha: buses page'),
              src_sec('unmodelled', 'Not modelled'), rail_nm, dict(id='lines', nav='Every line', html=lines),
              dict(id='partners', nav='Through buses', html=partners), src_sec('coverage', 'Coverage'),
              src_sec('game', 'In the game'), src_sec('depots', 'Operators'), src_sec('pak', 'Pak128 objects')],
    how=how)
sp['sections'] = T.chg_sections([c for g in sp['groups'] for c in g['cards']], SRC) + sp['sections']
F = os.path.join(HERE, 'sheets', 'praha-zapad.json')
json.dump(sp, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(F, {g['id']: len(g['cards']) for g in sp['groups']})
# south3 18 Dec: partners section rewritten for the joint lines
