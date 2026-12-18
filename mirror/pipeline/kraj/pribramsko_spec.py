"""sheets/pribramsko.json: the Příbramsko page (17 Dec 2026), in the form of the approved Benešovsko pilot.

Run from kraj/:  python3 pribramsko_spec.py && python3 build.py pribramsko && python3 check.py pribramsko && python3 benesovsko_check.py pribramsko
Cards (repo data/kraje.json): every card of PID Příbramsko word for word (Příbram town lines 305xxx in their own group), Trains: PID S60 and
Os Březnice – Čimelice as they are, 210 Čerčany + Dobříš by adapters/pribramsko.py with a lead naming the rest of the circuit (on Benešovsko).
Sections: those of PID Příbramsko a builder needs (Not modelled and To check with owner quotes and method names cut, 565's reason corrected),
"Trains not modelled", "Every line of the okres" (every line with a stop in okres Příbram, with its page) and through buses (PID GTFS block_id
of 15 Dec, 2 Nov live map). Text helpers: benesovsko_text.py."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
SRC = 'pid-pribramsko'
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
cards = next(s['cards'] for k in K['kraje'] for s in k['sheets'] if s['id'] == 'pribramsko')
bus = [c[1] for c in cards if c[0] == SRC]
TOWN = {'l-501', 'l-502', 'l-503', 'l-505', 'l-506', 'l-507', 'l-508'}          # MHD Příbram, licences 305xxx
rail = [c[1] for c in cards if c[0] == 'trains-pid']
import benesovsko_text as T
LEAD = {'l210d': 'Two Simutrans lines share these trains: together they leave Praha hl. n. every hour, at :25 to Čisovice or Dobříš and at :55 '
                 'to Čerčany. This line runs one hour in four; <b>210 Čerčany + Čisovice</b>, on the Benešovsko page, runs the other three.'}
lab = lambda ids: [b.text_of(b.inner('a', b.src(SRC).article(i), 'badge')) for i in ids]
rn = [b.text_of(b.inner('h3', b.src('trains-pid').section(i))).split(' · ')[0] for i in rail]
LI = T.LI
lines = ('<h2 id="lines">Every line of the okres</h2>' + LI(
    f'<b>On this page:</b> Příbram town lines {", ".join(lab([i for i in bus if i in TOWN]))}; regional {", ".join(lab([i for i in bus if i not in TOWN]))}; '
    f'trains {", ".join(rn)}.',
    '<b>Run by the buses of another line here:</b> 513 Sedlčany – Jesenice – Sedlec-Prčice (its Vrchotice trips are legs of 559), '
    '549\'s Petrovice – Kuní trip (on 450).',
    '<b>On the Benešovsko page:</b> X390 Rabyně – Slapy, 408. <b>On the Praha-západ page:</b> 446, 447, 688. <b>On the Berounsko · Rakovnicko '
    'page:</b> 531, 639, 640, 642, 643.',
    '<b>Trains elsewhere:</b> 223 Benešov – Sedlčany (Benešovsko page); the S60 trains Blatná – Strakonice beyond the end of the game\'s track '
    '(no card yet, for Strakonicko); R26 Praha – Příbram – Písek – České Budějovice (no card yet, for Písecko).',
    '<b>Left out:</b> MHD Příbram 565 (seven trips 8:05–13:05; every stop is on 500 and 501; its 13:05 is typed on card 507, Simutrans line 565 + 507); 961 (night line).'))
partners = ('<h2 id="partners">Buses that run on as another line</h2>' + LI(
    '<b>393 → 472</b> at Příbram, Jiráskovy sady (0 min): the 393 buses from Praha, Smíchovské nádraží :30 go on as 472 to Březnice (16:19, '
    '17:19; 18:19 to Blatná): one Simutrans line, 393 Březnice, card 472. The real buses stay out and come back into 393 in the morning '
    '(Školní kruhový objezd 5:44, 6:24, 6:54); in the game the bus runs back to Prague empty.',
    '<b>393 → 521</b> at Příbram, Jiráskovy sady (0 min): the 393 buses from Smíchovské nádraží :45 go on as 521 to Rožmitál (16:34, 18:34) '
    'and to Věšín (17:34): two Simutrans lines on card 521, 393 Rožmitál (even hours, with the same empty run back; morning 521 → 393 at '
    'II.poliklinika 5:22, 6:41, 7:16) and 393 Věšín (odd hours, back on 521\'s Věšín 16:55 and empty from Příbram).',
    '<b>393 ← 395</b> at Příbram, Drkolnov: the 393 buses go back to Praha as 395 trips: modelled in Simutrans line 393.',
    '<b>559 + 513</b> at Sedlec-Prčice (0 min) and <b>549 + 450</b> at Petrovice: one Simutrans line each, cards 559 and 450.',
    '<b>450 ⇄ 360 ⇄ 450</b> at Sedlčany, autobusové stanoviště (4–5 min): one bus comes from Milevsko as 450 (13:35), runs to Prague as 360 '
    '(14:20) and back (16:45), and goes on to Milevsko as 450 (18:15): one Simutrans line, 360 Milevsko, card 360.',
    '<b>360 → 450 and 549 at Sedlčany:</b> all four 360 buses from Praha 13:45–16:45 go on there as local trips: 16:45 as 450 to Milevsko '
    '(360 Milevsko, above); 13:45 as 450 15:15 via Obděnice to Petrovice (PID\'s vehicle block) and back as 450 15:50 via Skoupý to Sedlčany (live map, bus 7234); '
    '14:45 as 549 16:15 to Krásná Hora (vehicle block, bus 7222); 15:45 as 450 17:30 via Skoupý to Petrovice (live map only, bus 7503). '
    'On card 360: 360 + 450 (13:45, back from Petrovice 15:50, then the 450 17:30 to Petrovice) and 360 + 549 (14:45). The 15:45 bus stays apart (everyone gets off at Sedlčany; '
    'one line would need 5 buses, apart 5): 360 15:45 runs to Sedlčany and back empty.',
    '<b>ARRIVA buses of Příbram, Březnice, Mirovice and Rožmitál</b> (472, 478, 495, 496, 511, 521, 522, 524, 567): the buses change line between almost every trip, the same trips every day (478 ⇄ 511 at Chraštice, 478 → 495 at Mirovice, 524 → 472, 472 ⇄ 496 and 496 → 524 at Březnice, 567 → 522 and 495 → 521 at Rožmitál). '
    'A Simutrans line follows a bus where PID links the two trips, or where everyone gets off but one line saves a bus or closes a round the real bus runs; '
    'each is every 480, on the card of the line it runs most (the name lists the lines in running order). '
    'Apart, because everyone gets off and one line would not save a bus: 521 → 495 at Rožmitál 14:40 and 17:40, back as 521 at 15:38 and 18:08 (one line would need 19 buses, apart 18): '
    'the 521 trips are on 521, the 495 rounds on 495 + 521 (card 521); 495 → 472 at Březnice 16:25 (19, apart 18): the 472 trip is on 472 12:55; '
    '511 → 495 at Březnice 17:45 (18, apart 18): the 495 trip is on 478 + 495 (card 495); 567 → 522 at Rožmitál 13:05, 522 → 495 13:45 and 495 → 522 14:35 '
    '(19, apart 18): 522 is its own line, the 567 12:13 is on 567 + 472 + 522, the 495 round on 495 + 521.',
    '<b>Dobříš:</b> 420 → 450 (14:45 → 15:25, to Milevsko) and 420 → 520 (16:05 → 16:45, to Kamýk): Simutrans lines 420 + 450 (card 450) and 420 + 520 (card 520).',
    '<b>Nový Knín and Štěchovice:</b> 361 → 525 (16:58 → 17:05, 18:58 → 19:15): 361 + 525, card 361; 437 → 390 (13:42 → 13:55): 437 + 390, card 437. The 338 bus from Štěchovice (13:25 → Pikovice 13:37) goes on as 437 at 13:55 from Hradištko, zámek and runs the 437 15:05 back; '
    'apart (everyone gets off; one line would need 5 buses, apart 5): 437 is its own line on card 437, the 338 trip is off the pattern (338 and 390 are on the Praha-západ page).',
    '<b>Sedlčany:</b> 754 → 516 (15:18 → 15:25): one circuit, 754 + 516, card 516; 549 ⇄ 450 at Petrovice (bus 7505): 549 + 450, card 450; 551 ⇄ 552 at Kamýk (17:08 → 17:10, 19:23): 551 + 552 (card 552) and 552 + 551 (card 551).',
    '<b>Jablonná, Milín, Klučenice, Bratřínov:</b> 500 → 510 (12:29, 18:19): 500 + 510 and 500 + 510 17:50, card 500; 407 → 471 (15:52 → 15:55) and 471 → 549 (18:46): 407 + 471 and 471 + 549, card 471; 314 → 748 (19:37 → 19:38): 314 + 748, card 314 (748 is on the Praha-západ page).',
    '<b>Příbram town:</b> 565 → 507 at Slivických bojovníků (13:11 → 13:13; the bus then runs 507 14:18 back to Jiráskovy sady): Simutrans line 565 + 507, card 507 (565 has no card). 505 → 503 (19:33), 508 → 501 (14:00 → 14:05) and 501 → 508 (14:38): one Simutrans line each, cards 503, 501 and 508. 504 ⇄ 512 at Příbram, autobusové nádraží (504 → 512 at 13:59, 16:09 and 18:51, 512 → 504 at 15:31): apart (everyone gets off; one line would need 4 buses, apart 4): '
    '504 and 504 16:01 (card 504) and 512 (card 512). 504 12:01 → 512 12:41 at Sádek → 509 14:02 is one bus\'s afternoon and one line, 504 + 512 + 509, card 509 (apart it would need 5 buses, not 4).',
    '<b>Tábor:</b> 457 → 454 → 457 (bus 7529, 12:40 → 19:00): apart (everyone gets off at Tábor; one line would need 4 buses, apart 4): its 454 trips (Tábor 14:50, '
    'Sedlčany 16:15) are on 454, card 454; its 457 trips are off the pattern (457 is on the Benešovsko page).',
    '<b>Not one Simutrans line:</b> the 393, 395, 392 and 319 buses at Smíchovské nádraží and Drkolnov (393 → 395 after 10–45 min, 395 → 392, 392 → 393, 393 → 319, the same trips every day; 393 and its 395 return are one line already, card 393); 317 / 318 / 320 / 314 at Smíchovské nádraží (317 and 318 are on the Praha: buses page); 688 ⇄ 517 at Dobříš (688 about every 30, 517 every 60). <b>Not one Simutrans line:</b> 502 → 507 at Zdaboř, Žežická (15:53): 502\'s 15:35 from Svatá Hora is one of its five departures an hour (every 60); 507\'s 15:53 is listed.'))
fix_um = [('Jesenice, Jestřabinec and Jerusalem have no trip 13:00–19:00.', 'Jesenice, Jestřabinec and Jerusalem are on 500.')]
SEC = {'checks': T.carried(SRC, 'checks', 'To check', [('; passes Step 4 with no exact hit)', '; none on the minute)')]), 'unmodelled': T.carried(SRC, 'unmodelled', 'Not modelled', fix_um)}
src_sec = lambda i, nav: SEC.get(i) or dict(id=i, nav=nav, **{'from': SRC})
rail_nm = T.rail_notmodelled([('notmodelled-6', ['Beyond the game', 'S60:', 'Březnice – Rožmitál']), ('notmodelled-7', ['210 Dobříš:'])])
sp = dict(
    slug='pribramsko', status='active', page_title='Příbramsko', output='Příbramsko.html', title='Příbramsko',
    eyebrow='Středočeský kraj · okres Příbram · timetable of Tuesday 15 Dec 2026',
    lede='The town buses of Příbram and the regional buses and trains of okres Příbram, with Dobříš and Sedlčany; the lines of the okres that are '
         'on other pages are listed under Every line. Buses as seen on Monday 2 Nov 2026, trains of an ordinary workday in January 2027.',
    stats=T.stats_of(SRC),
    groups=[dict(id='town', label='Town', title='Příbram town buses', mode='town', cards=[[SRC, i] for i in bus if i in TOWN]),
            dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[[SRC, i] for i in bus if i not in TOWN]),
            dict(id='rail', label='Trains', title='Trains', mode='rail',
                 cards=[(['%pribramsko', i, {'lead': LEAD[i]}] if i in LEAD else ['trains-pid', i]) for i in rail])],
    sections=[src_sec('stations', 'Transfer stops'), src_sec('checks', 'To check'), src_sec('unmodelled', 'Not modelled'), rail_nm,
              dict(id='lines', nav='Every line', html=lines), dict(id='partners', nav='Through buses', html=partners),
              src_sec('coverage', 'Coverage'), src_sec('game', 'In the game'), src_sec('depots', 'Operators'), src_sec('pak', 'Pak128 objects')],
    how=T.HOW)
sp['sections'] = T.chg_sections([c for g in sp['groups'] for c in g['cards']], SRC) + sp['sections']
F = os.path.join(HERE, 'sheets', 'pribramsko.json')
json.dump(sp, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(F, {g['id']: len(g['cards']) for g in sp['groups']})
# south3 18 Dec: partners section rewritten for the joint lines
