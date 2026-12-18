"""sheets/benesovsko.json: the approved pilot ("Pilot Benesovsko.html") made the real Benešovsko page (17 Dec 2026).

Run from kraj/:  python3 benesovsko_spec.py && python3 build.py benesovsko && python3 check.py benesovsko && python3 benesovsko_check.py benesovsko
Idempotent: it rewrites only what the plan or the coverage needs and keeps the rest of the approved pilot spec.
- slug / page_title / output / status of a real page;
- R17 and Ex7 (trains-long-distance, full / built parts) leave: the plan (cr-plan plan.json) gives them to Českobudějovicko;
- 210 Čerčany + Čisovice and 212 are drawn by adapters/benesovsko.py with a lead naming where the rest of the line is
  (210 Čerčany + Dobříš on Příbramsko, 212 Havlíčkův Brod on Havlíčkobrodsko);
- sections: "Every line of the okres" (every line with a stop in okres Benešov, pid-regional stop_okres / stop_lines, and the plan's trains,
  each with the page its card is on), "Buses that run on as another line" (PID GTFS block_id of 15 Dec and the 2 Nov live map) and
  "Trains not modelled" (Trains: PID); Not modelled and To check carried with owner quotes and method names cut (benesovsko_text.carried),
  To check as the source has it; header text benesovsko_text.HOW.
Text helpers: benesovsko_text.py. benesovsko_check.py is the proof for all three pages."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
F = os.path.join(HERE, 'sheets', 'benesovsko.json')
sp = json.load(open(F, encoding='utf-8'))
import benesovsko_text as T
sp.update(stats=T.stats_of('pid-benesovsko'), slug='benesovsko', status='active', page_title='Benešovsko', output='Benešovsko.html', title='Benešovsko', how=T.HOW,
          lede='The town buses of Benešov and the regional buses and trains of okres Benešov; the lines of the okres that are on other pages '
               'are listed under Every line. Buses as seen on Monday 2 Nov 2026, trains of an ordinary workday in January 2027.')
TWO = ('Two Simutrans lines share these trains: together they leave Praha hl. n. every hour, at :25 to Čisovice or Dobříš and at :55 '
       'to Čerčany.')
LEAD = {'l210c': f'{TWO} This line runs three hours in four; <b>210 Čerčany + Dobříš</b>, on the Příbramsko page, runs the fourth '
                 '(Praha hl. n. 14:25 to Dobříš, 13:55 to Čerčany).',
        'l212': 'The rest of 212, <b>212 Havlíčkův Brod</b> (Zruč nad Sázavou – Havlíčkův Brod), is on the sheet Trains: PID until the Havlíčkobrodsko page takes it.'}
for g in sp['groups']:
    if g['id'] != 'rail': continue
    g.pop('sub', None)
    out = []
    for c in g['cards']:
        cid = c[1]
        if c[0] == 'trains-long-distance' and cid in ('r17', 'ex7'): continue
        if cid in LEAD: c = ['%benesovsko', cid, {'lead': LEAD[cid]}]
        out.append(c)
    g['cards'] = out

def labels(slug, ids):
    s = b.src(slug); return [b.text_of(b.inner('a', s.article(i), 'badge')) for i in ids]
town = [c[1] for g in sp['groups'] if g['id'] == 'town' for c in g['cards']]
bus = [c[1] for g in sp['groups'] if g['id'] == 'bus' for c in g['cards']]
rail = [c[1] for g in sp['groups'] if g['id'] == 'rail' for c in g['cards']]
rn = [b.text_of(b.inner('h3', b.src('trains-pid').section(i))).split(' · ')[0] for i in rail]
LI = T.LI
lines = ('<h2 id="lines">Every line of the okres</h2>' + LI(
    f'<b>On this page:</b> town lines {", ".join(x.replace("MHD Benešov ", "") for x in labels("pid-benesovsko", town))}; '
    f'regional {", ".join(labels("pid-benesovsko", bus))}; trains {", ".join(rn)}.',
    '<b>On the Příbramsko page:</b> 454 Tábor – Sedlec-Prčice – Sedlčany, 518, 519 Sedlčany – Votice, 556 and 754 Příbram – Sedlčany – Benešov; '
    'the train 210 Čerčany + Dobříš.',
    '<b>On the Kutnohorsko page:</b> 402, 770, 771, 773, 845. <b>On the Kolínsko page:</b> 487, 821. <b>On the sheet Pelhřimov: MHD and VDV lines</b> '
    '(for Pelhřimovsko): 410 Počátky – Pelhřimov – Praha (card 350410). <b>No card yet:</b> 458 Jistebnice – Borotín (Táborsko), the coaches 804 Kamenice nad Lipou – '
    'Pelhřimov – Praha (Pelhřimovsko) and 802 Třebíč – Praha – Špindlerův Mlýn (Třebíčsko).',
    '<b>Trains elsewhere:</b> R17 and Ex7 (Trains: long distance, for Českobudějovicko), 212 Havlíčkův Brod (Trains: PID, for Havlíčkobrodsko).',
    '<b>Left out:</b> 851 Pravonín – Čechtice – Loket (school trips only, all one way; its stops are on 401, 842, 843 and 849); MHD Benešov 5 and 6 '
    '(no timetable since 13 Dec 2026: their trips are MHD Benešov 4 now); 886 and 887 (PID Haló, on demand).'))
partners = ('<h2 id="partners">Buses that run on as another line</h2>' + LI(
    '<b>MHD Benešov 2 ⇄ 4</b> at Benešov, Terminál (2 min; 12:19, 14:19, 16:19, 18:19 on as 4 to Konopiště, back 12:38, 14:38, 16:38, 18:38 on as 2): '
    'one Simutrans line, card MHD Benešov 4. The 13:19 → 13:21 and 13:38 → 13:40 are the one Křižíkova round of the day: listed (its stops are on 408, 553, 564 and 759); in the game the bus waits at Terminál then.',
    '<b>MHD Benešov 1 ⇄ 3</b> at Benešov, Terminál (1 min; 1 → 3 at 12:39, 13:39, 15:39, 16:39, 17:39, 18:39; 3 → 1 at 12:19, 15:19, 16:19): one Simutrans '
    'line with 1\'s Albert trips, card MHD Benešov 3. 3 → 2 at 19:19 → 19:21 (once, to Mariánovice): listed.',
    '<b>362 ⇄ 332 Neveklov</b> at Jílové u Prahy, náměstí: the 362 buses from Praha, Budějovická go on to Neveklov as 332 (arrive 15:28, '
    '16:28, 17:28, 18:28, leave 2 min later), and come back from Neveklov to Budějovická as 332 (15:51, 16:46, through Jílové at 16:47 and 17:47; '
    'the 15:01 as 362 from Jílové 16:00): one Simutrans line, 332 Neveklov, card 332 (362 has no card). It ends its way back at Jílové '
    '(All off) and runs empty to Budějovická: the trunk\'s :47 departures carry those passengers on.',
    '<b>337 ⇄ 651</b> at Nespeky (0 min): one bus takes turns on the two lines (337 → 651 at 12:59, 14:44, 15:48; 651 → 337 at 12:39, 15:02): '
    'one Simutrans line, 337 Nespeky, card 337.',
    '<b>452 ⇄ 459</b> at Olbramovice, železniční stanice (35–45 min): the buses change line there every afternoon, everyone getting off '
    '(live maps of 2 Nov, 3 Nov and 15 Dec: 452 → 459 at 15:10 → 15:50, 16:10 → 16:50, 19:10 → 19:50; 459 → 452 at 15:05 → 15:45, '
    '16:05 → 16:45): named on cards 459 and 452, not one Simutrans line (one line would need 5 buses, apart 5).',
    '<b>865 ⇄ 866</b> at Čechtice (13–15 min): the 865 bus from Pacov runs a round of 866 to Košetice in its wait (865 → 866 at 13:08 → 13:21, '
    '15:08 → 15:21, 17:08 → 17:23; 866 → 865 at 14:35 → 14:50, 16:35 → 16:50, 18:35 → 18:50; live map of 15 Dec), and in its wait at Pacov '
    'the same buses run the town shuttle 865 Pacov (13:50 / 13:58, 15:50 / 15:58, 17:50 / 17:58: 18101, 18104, 18106): one Simutrans line, '
    '865 + 866, card 865, 2 buses.',
    '<b>846 ⇄ 847</b> at Dolní Kralovice: the 846 bus runs the 847 circle in its 35-minute wait (arrives :42, 847 at :44, back :11, on as 846 at :17; every day): Simutrans line 846 + 847, card 846; 847 has no line of its own. The 842 buses share that wait: 842 → 847 at 14:03 → 14:44 (then on as 846 15:17) and 18:03 → 18:04, 846 → 842 at 14:42 → 14:57, 845 → 842 at 18:59 → 19:01: not one Simutrans line. Each of those trips is a slot of a built every-120 line (842, 846 + 847), and the swaps change from hour to hour.',
    '<b>844 → 846</b> at Loket, u dálnice (18:25 → 18:32): Simutrans line 844 + 846, card 844.',
    '<b>842 → 843</b> at Čechtice (15:48, 0 min, every day) and <b>843 → 851</b> there (15:23 → 15:25; the 843 bus runs 851 between its trips): Simutrans lines 842 + 843 and 843 + 851, card 843 (851 has no card). 843\'s 13:12 from Čechtice, škola is another bus: Simutrans line 843 13:12.',
    '<b>776 → 795</b> at Zruč nad Sázavou, Sázavan (15:04 → 15:10): the 795 bus from Vlašim (13:10) runs the 776 loop at 14:15 and goes back as 795: Simutrans line 795 + 776, card 795 (776 is on the Kutnohorsko page).',
    '<b>455 ⇄ 453</b> at Mladá Vožice (15:39 → 15:45, 17:15 → 18:00, every day): the 455 buses run one 453 round to Tábor in their wait, '
    'everyone getting off: named on cards 455 and 453, not one Simutrans line (one line would need 6 buses, apart 5). PID\'s 453 15:15 '
    'from Tábor goes on as 455 16:00 to Vlašim (the passengers stay on); both trips are slots of the two lines.',
    '<b>755 ⇄ 756</b> at Neveklov (14:10 → 14:12, 15:15 → 15:15): Simutrans line 756 + 755, card 756. It ends at Neveklov: the 15:15 back to Benešov is 755\'s own slot.',
    '<b>Týnec nad Sázavou, Netvořice and Rabyně:</b> the 485 trips are run by 488, 752 and 753 buses. 488 → 485 → 755 → 485 → 753 (Benešov 13:50 → Měřín → Týnec → Benešov 16:05) and 752 → 485 → 488 (Benešov 14:25 → Nová Rabyně → Benešov 16:24): card 485; 752 → 485 → 752 (Benešov 15:30, Chářovice): card 752; 488 → 485 (19:10): card 488; 753 → 752 (Týnec 13:30 → Neveklov → Týnec → Benešov 15:45; Benešov 16:35 → Netvořice → Týnec → Benešov 18:23): card 753. The 753 round Benešov 14:30 → Neveklov 15:57 → Benešov 17:25 goes on as 752 17:35 to Týnec, everyone getting off: named, not one Simutrans line (one line would need 1 bus, apart 1); 753 runs on its own line and the 17:35 is off the pattern.',
    '<b>759 → 757</b> at Maršovice (16:07 → 16:10; the bus came from Neveklov as 756 15:35): Simutrans line 756 + 759 + 757, card 757.',
    '<b>568 ⇄ 459</b> at Miličín (14:17 → 14:18, 14:40 → 14:45): Simutrans line 568 + 459, card 568.',
    '<b>335 → 339</b> at Sulice, Želivec (13:56, 16:16, 19:41, 0 min): Simutrans lines 335 + 339 and 444 + 335 + 339 (the 19:41 bus comes from Jílové as 444), card 339; 335 is on the Praha-východ page, 444 on the Praha-západ page.',
    '<b>457 ⇄ 454</b> at Tábor: one bus runs 457, 454 and 457 again (12:40 → 19:00), everyone getting off at each change: named, not one '
    'Simutrans line. 454 is its own line every 480 (bus 7529, card 454 on the Příbramsko page); the 457 trips are off the pattern, named on card 457.',
    '<b>Not one Simutrans line:</b> 426 → 842 at Vlašim, Terminál (15:25 → 15:30, 18:40 → 18:40) and 426 → 848 (14:25 → 14:48, 17:25 → 17:50): the 426 trips are slots of 426 Benešov (three an hour); the 15:30 goes on as 843 and is typed on 842 + 843 (card 843); 408 → 452 at Olbramovice, u svatých (18:33 → 18:34, once a day): 408\'s 17:30 from Roztyly is 408\'s hourly :30 slot and the 18:34 is the 18:45 slot of 452; 332 ⇄ 339 at Praha, Budějovická (waits of 20–40 min; 332 runs every 15, 339 every 60).'))
fix_checks = []   # (the 651 + 337 pooling offer left the source on 18 Dec: they are one Simutrans line, 337 Nespeky)
SEC = {'checks': T.carried('pid-benesovsko', 'checks', 'To check', fix_checks), 'unmodelled': T.carried('pid-benesovsko', 'unmodelled', 'Not modelled')}
src_sec = lambda i, nav: SEC.get(i) or dict(id=i, nav=nav, **{'from': 'pid-benesovsko'})
rail_nm = T.rail_notmodelled([('notmodelled-1', ['S9 Praha hl. n. – Benešov u Prahy', 'S9 at other minutes', 'R49 short trains', '223:', '220:', 'Other lines on this track']),
                              ('notmodelled-7', ['210:', '212:'])])
sp['sections'] = (T.chg_sections([c for g in sp['groups'] for c in g['cards']], 'pid-benesovsko')
                  + [src_sec('stations', 'Transfer stops'), src_sec('checks', 'To check'), src_sec('unmodelled', 'Not modelled'), rail_nm,
                     dict(id='lines', nav='Every line', html=lines), dict(id='partners', nav='Through buses', html=partners),
                     src_sec('coverage', 'Coverage'), src_sec('game', 'In the game'), src_sec('depots', 'Operators'), src_sec('pak', 'Pak128 objects')])
json.dump(sp, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(F, {g['id']: len(g['cards']) for g in sp['groups']}, [x['id'] for x in sp['sections']])
# south3 18 Dec: partners section rewritten for the joint lines
