"""Texts of the two pages outside the cards' notes (read by new_state.py, spec_1222.py and kraj/adapters/opavsko.py)."""
# lines the game has with times (save export of 22 Dec 2026, W/pipeline/local-rail/data/raw/save/2026-12-22): card -> what to type
GAME = {
    '075': ['Times and the 4 buses stay: every 20, Offset 11 at Hlučín, sídliště OKD and 18 at Ostrava, Poruba, Studentská.',
            'Stop out: <b>Ostrava, Poruba, U Nemocnice</b> on the way to Hlučín. The real buses stop there only towards Studentská.'],
    '290': ['Ostrava, Muglinovská (the All off entry): every 120, Offset 23, also at 48, 103, 118 → every 120, Offset 23, also at <b>53</b>, 103, 118. The bus of 15:49 from sad Boženy Němcové now leaves at 15:54.',
            'Hať, the stops and the 4 buses stay.'],
    '292': ['Ostrava, Muglinovská, the All off entry (the first one, it carries the time): <b>292S</b> every 160, Offset 12 → <b>9</b>; <b>292</b> every 160, Offset 72 → <b>69</b>. They then leave at 14:30 and 15:30, the real minutes, three minutes earlier than now. '
            'The other Muglinovská entry has no time and stays.',
            'Why: 292S takes 63 minutes to Strahovice and now reaches it at 15:36, the minute it has to leave again; with 9 it gets there at 15:33. 292 has time enough at Chuchelná, it only leaves Ostrava 3 minutes late.',
            'Chuchelná, železniční stanice (Offset 0), Strahovice, kaple (Offset 75), the intervals and the 2 buses stay.',
            '292S from Strahovice to Ostrava: stop out <b>Chuchelná, železniční stanice</b>, stop in <b>Chuchelná, LNH vodárna</b>. The real buses go to the station only on the way out.',
            'New beside them, on this card: <b>292 B</b> (every 160, 1 bus) and <b>292 Hlučín</b> (every 480, 2 buses).'],
}
# lines whose card changed after it was published (version 5, 28 Dec 2026): old -> new, for the owner who may have built them (the page is not in the register of built lines)
CHANGED = {
    '241': '<b>241 Lipina</b>, a second round with the same bus. Opava, Bílovecká TQM: every 480, Offset 327, new <b>also at 418</b>. Štáblovice, Lipina, střed: Offset 360, new <b>also at 453</b>.',
    '246': 'Stop in on the way to Opava: <b>Mladecko, točna</b>, between Jakartovice, Deštné, rozcestí and Mladecko, železniční stanice. The values stay.',
    '247': '<b>247 + 233</b>, one entry more with the same bus. After Melč, střed the bus goes empty to <b>Opava, Bílovecká TQM</b> (before: to Moravice) and leaves there every 480, <b>Offset 174</b>, for Moravice, střed, with the 21 stops between them on the card. The other values stay.',
    '281': '<b>281</b>, stops in on the way to Ostrava: <b>Rohov, restaurace – Strahovice, kaple – Rohov, restaurace</b>, between Sudice, náměstí and Rohov, křižovatka. The values stay.',
    '920': '<b>920</b>, stop in both ways: <b>Rýmařov, Jamartice, hřbitov</b>, between Malá Štáhle, restaurace and Rýmařov, závod RD. The values stay.',
}
OLD923 = '<a href="#l-923">923</a>: the game has two old lines Opava – Olomouc without times, 700923 (3 buses) and 800923 (2 buses). Build this card and the 923 of Olomoucko instead, then delete them.'
GAME_NAME = {'075': '800075 Hlučín, sídl. OKD – Ostrava, Studentská', '290': '800290 Ostrava – Hať', '292': '800292 Ostrava – Chuchelná and 800292S Ostrava – Strahovice'}
UNMODELLED = {
    '555': 'Bohumín – Ostrava, Náměstí Republiky: on the Karvinsko page, with 558.',
    '255 and 267': 'no card of their own. 255 is the 252 bus running on from Kobeřice (card 252); the afternoon trips of 267 are 247 buses coming back (card 247).',
    '140 (900140)': 'the replacement buses of S11 and S12, with the Kravaře – Kouty shuttle: among the trains (S11 NAD, S12 NAD, NAD Kouty).',
    '930 (920930)': 'Přerov – Hranice – Opava, on Přerovsko.',
    '901 (950901)': 'Jeseník – Krnov – Ostrava, on Šumpersko · Jesenicko.',
    '375 (721375)': 'Brno – Opava, one of the Brno buses.',
    '615, 620, 691, 692, 693': 'on the Novojičínsko page. The 692 of 11:45 from Bílovec (licence 902692) runs on at Těškovice as the 12:05 of 263 without a change; that trip is a departure of 263 here.',
    'Bruntál, nemocnice': 'the 920 buses that turn at Bruntál stop there; 920 runs through here, and the stop is on the lines of the Bruntálsko page.',
}
UNMODELLED_CITY = {'228 and 229': 'night lines, 23:20–3:15 only, over stops of the day lines.'}
CHECKS = ['<b>236</b>. At Vítkov, železniční stanice two real buses stop on the way to Budišov, here none does.', '<b>290</b>, paints. In your save 24-1102, 24-1104 and 24-1111 have the ČSAD white and green paints and 24-1009 the white one with the green circle. The real ones are white with the red Transdev logo and white with the red circle, as on the card.']
CHECKS_CITY = []
COVERAGE = {}; COVERAGE_CITY = {}
# buses that go on as another line: (text) for the Left out section
RUN_ON = ['<b>Buses that go on as another line with the passengers on board</b> are one Simutrans line each: 234 + 261, 236 + 237, 238 + 235, 240 + 233, 245 + 240 + 233, 245 + 262, 250 + 260 + 249, 252 + 255, '
          '257 + 285 + 270, 260 + 920 and 281 + 254. Named on the cards only, because both trips are departures of the lines as they stand: 075 → 281 at Hlučín (14:35 and 15:05), 254 → 292 at Chuchelná (15:31), 292 → 282 at Píšť (13:55), '
          '678 → 920 at Svinov (15:14) and 692 → 263 at Těškovice (12:02).',
          '<b>Buses that go on as another line after everyone gets off</b> are joined only where it saves a bus: 247 + 233, 247 + 267 (one bus instead of two or three), 248 + 249 Stěbořice and 249 + 260 školní. Apart: 236 and 237 to Staré Oldřůvky (2 buses apart, 3 joined), '
          '290 → 292 at Ostrava (buses going home, once each) and the many single changes at Opava and Vítkov.']
RUN_ON_CITY = ['<b>Buses that change line:</b> a few trolleybuses go on as another line at Praskova, Divadlo or Holasická (203 → 201 at 18:19, 18:35 and 19:11, 202 → 204 at 18:17 and 18:30, 201 → 203 at 12:40). The lines run every 12 minutes, so they stay apart.']
NETWORK = ['Březová, střed has no bus until 28 Feb 2027 (works: 234, 242 and 261 run their diversions, which are modelled). 241, 243 and 262 no longer stop at Opava, Psychiatrická léčebna; 202, 204, 217 and 246 still do.']
NETWORK_CITY = ['Line 204 runs as the regular trolleybus line; its trolleybuses have a traction battery or a diesel generator for the two stretches without wire.']
# the same lines with every real trip of 12:00-20:00 at its exact minute (every 480): Simutrans lines, buses (worked out on 22 Dec 2026, method-check-2026-12-22.md)
EXACT = {'235': (1, 1), '236': (3, 5), '238': (3, 5), '240': (4, 7), '241': (3, 6), '242': (2, 6), '246': (4, 6), '248': (2, 3), '249': (4, 6), '251': (1, 2), '252': (4, 9), '253': (2, 6), '254': (3, 4), '260': (6, 7), '261': (4, 7),
         '262': (4, 6), '263': (3, 4), '270': (1, 3), '678': (4, 8), '920': (6, 11), '281': (5, 11), '275': (1, 3), '282': (4, 6), '284': (1, 2), '285': (3, 5), '293': (3, 4),
         '211': (2, 4), '212': (2, 4), '215': (2, 4), '217': (3, 3)}
