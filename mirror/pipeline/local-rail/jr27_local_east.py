"""JR2027 part: local trains 012, 014, 235, the Posázavský pacifik 210 / 212 and 225 Jihlava. On the Trains PID sheet.

From build_012_014_235.py (5 and 8 Oct 2026); the designs are its LINES, with the JR2027 changes (Mon–Fri
11–15 Jan 2027):
- 014: the Uhlířské Janovice leg is Os 22223 (15:33) instead of Os 22225, which moved to 17:31 and crosses an earlier
  train; 22223 runs the 2026 minutes (Ratboř :59 – :02 crossing).
- 210: two circuits through Praha hl. n., as the real units run (vagonweb 2027, read 28 and 29 Dec 2026: 9012 -> 19015, 9014 -> 19019, 9016 -> 19021, 9018 -> 19023;
  19016 -> 9017, 19018 -> 9019, 19020 -> 9021), one 847 each on the Čisovice circuit; the two trains of the Dobříš circuit have two (owner, 29 Dec 2026: second units on all Dobříš and some Čerčany trains). Three lines with shifted minutes (28 Dec) were a misreading and lived one night.
- 210 Čerčany + Čisovice: the Čerčany leg is Os 9015 (Praha 15:55) instead of Os 9017, which in JR2027 waits only
  18 min at Týnec (:15 – :33); every other Čerčany train keeps Týnec :15 – :53 and Čerčany :09. The Čisovice and
  Dobříš trains leave Praha hl. n. at :25 (were :15 with a wait at Praha-Vršovice to :30), so the Vršovice starts of
  2026 are ordinary Praha hl. n. trains now (no extra_real).
- 235, 235 short: Malešov stay 4 min (was 5) but still the hourly crossing: kept timed as a wait point.
- 212 Havlíčkův Brod: the Ledeč crossing now has the train to Zruč waiting (:18 – :26) for the train to Havlíčkův Brod
  (:23 – :24); both Ledeč entries timed.
- 225 Jihlava (new, owner 11 Dec 2026: the track Havlíčkův Brod – Jihlava město is built): the Os trains that run only
  Havlíčkův Brod – Jihlava město. Back leg Os 8376, which leaves Šlapanov at :10 (Os 8372 at :09), so it also clears the
  Sp that pass Šlapanov at :10 in odd hours. real_cat Os keeps the Sp with the same ends out of the line's trains.
check_track.py (RAIL_YEAR=2027) on these lines: no meeting outside real crossing places.
"""
import copy
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

LINES = copy.deepcopy(base.LINES)
by_id = {L['id']: L for L in LINES}

L = by_id['l014']
L['legs'] = ['22212', '22213', '22222', '22223']
L['wait_points'] = {('22213', 'Ratboř'): 'crossing with the train to Ledečko',
                    ('22223', 'Ratboř'): 'crossing with the train to Uhlířské Janovice'}

L = by_id['l210c']
L['legs'] = ['19013', '19020', '9015', '9018']
L.pop('extra_real', None)
L['wait_points'] = {('9015', 'Týnec nad Sázavou'): 'crossing with the train to Praha',
                    ('9018', 'Jílové u Prahy'): 'crossing with the train to Čerčany'}
L['also'] = [120]                          # the third hour belongs to l210e since 29 Dec 2026
by_id['l210d'].pop('extra_real', None)

# Every second Čerčany train long (owner, 29 Dec 2026): two of the six trains of the Čisovice circuit become l210e, and a second unit rides with each of them to Čerčany and back.
# The line of its own gives both the same interval, so nobody waits for a partner that is not due. "Couple with" stands on l210e, only at Praha hl. n. towards Čerčany: with it on the
# second unit's line, l210e (the primary then) would also wait at its :25 entry to Čisovice, because S8 and S88 both go on to Praha-Vršovice (fork-schedule.md, Coupling).
PH, DEPO = 'Praha hl. n.', 'Praha - odstav Depo Vršovice'      # the save's depot halt (R43 uses its track 2)
NAME_E, NAME_U = '210 Čerčany + Čisovice, coupled', '210 2nd unit'


def empty(num, a, t0, b, t1):
    return {'num': num, 'svc': None, 'all5': True, 'depot': True, 'raw': [],
            'stops': [{'name': a, 'arr': None, 'dep': t0, 'req': False}, {'name': b, 'arr': t1, 'dep': None, 'req': False}]}


_load = base.load


def load():
    by_num, workday = _load()
    by_num['empty in'] = empty('empty in', DEPO, 17 * 60 + 41, PH, 17 * 60 + 45)       # 4 min as R43; made up, the real Os 9013 comes in at 14:34 for 14:55
    by_num['empty out'] = empty('empty out', PH, 21 * 60 + 6, DEPO, 21 * 60 + 10)      # at once after the return; the trial of 29 Dec 2026 on a copy of the save: at the depot :07 to :11
    return by_num, workday


base.load = load
_i = LINES.index(by_id['l210d'])
LINES[_i:_i] = [
    {'id': 'l210e', 'name': NAME_E, 'area': 'Posázavský pacifik', 'svc': ['1008', '1088'], 'every': 240, 'step': 60,
     'legs': ['19019', '19022', '9019', '9022'], 'turns': [60, 5, 5, 5], 'terminal': [PH],
     'couple': {('9019', PH): (NAME_U, 10)},
     'wait_points': {('9019', 'Týnec nad Sázavou'): 'crossing with the train to Praha', ('9022', 'Jílové u Prahy'): 'crossing with the train to Čerčany'}},
    {'id': 'l210u', 'name': NAME_U, 'area': 'Posázavský pacifik', 'svc': ['1008'], 'every': 240, 'step': 60, 'shift': 120, 'couple_with': NAME_E,
     'legs': ['empty in', '9019', '9022', 'empty out'], 'turns': [5, 5, 2, 5], 'terminal': [],
     'wait_points': {('9019', 'Týnec nad Sázavou'): 'crossing with the train to Praha', ('9022', 'Jílové u Prahy'): 'crossing with the train to Čerčany'}},
]
by_id = {L['id']: L for L in LINES}

for i in ('l235', 'l235z'):
    by_id[i]['wait_points'] = {**by_id[i]['wait_points'], ('in', 'Malešov'): 'crossing with the train going out'}
by_id['l212h']['wait_points'] = {('out', 'Ledeč nad Sázavou'): 'timing point, crossing with the train to Zruč nad Sázavou',
                                 ('in', 'Ledeč nad Sázavou'): 'crossing with the train to Havlíčkův Brod'}

LINES.append({
    'id': 'l225', 'name': '225 Jihlava', 'area': 'Havlíčkův Brod – Jihlava', 'svc': None, 'every': 60, 'real_cat': 'Os',
    'rep_out': '8373', 'rep_in': '8376',
    'wait_points': {('out', 'Šlapanov'): 'crossing with the fast train to Havlíčkův Brod',
                    ('in', 'Dobronín'): 'crossing with the train to Jihlava město',
                    ('in', 'Šlapanov'): 'crossing with the fast train to Jihlava město'},
})

NOTES = {
    'l012': ['Every 2 h from Pečky at S:14 to Kouřim; 012 short runs the other hours to Bošice, so Pečky has a train every hour at :14.',
             'Crosses 012 short at Plaňany, where the train to Pečky waits 2 min.',
             'Vehicles: ČD 810.'],
    'l012b': ['Every 2 h from Pečky at L:14 to Bošice, between the Kouřim trains.',
              'Crosses 012 at Plaňany, where the train to Pečky waits 2 min.',
              'Vehicles: ČD 810.'],
    'l014': ['One line for both branches, as the real units run: Kolín S:47 to Ledečko, L:47 to Uhlířské Janovice. Both Kolín entries are stop type terminal.',
             'The trains cross at Ratboř every hour; the train to Kolín waits there 3 min.',
             'Waits: 1 h 04 min at Uhlířské Janovice, 15 min at Ledečko (real minutes).',
             'Vehicles: ČD 814 RegioNova.'],
    'l235': ['Every 2 h from Kutná Hora hl. n. at L:08 to Zruč nad Sázavou; 235 short runs the other hours to Zbraslavice.',
             'Single track: the train to Kutná Hora waits 20 min at Zbraslavice and 4 min at Malešov for the trains going out.',
             'Vehicles: ČD 814 / 810.'],
    'l235z': ['Every 2 h from Kutná Hora hl. n. at S:08 to Zbraslavice, so Kutná Hora – Zbraslavice has a train every hour.',
              'Crosses the 235 train to Zruč at Malešov, where the train to Kutná Hora waits 4 min.',
              'Vehicles: ČD 814 RegioNova.'],
    'l235m': ['Shuttle Kutná Hora hl. n. – Kutná Hora město every 2 h: hl. n. L:17, město S:35.',
              'Its own line: the shuttles have their own unit.',
              'Vehicles: ČD 814 RegioNova.'],
    'l210c': ['A circuit through Praha hl. n., as the real trains run: in from Čerčany at :04, out to Čisovice at :25; in from Čisovice at :34, out to Čerčany at :55. Both Praha hl. n. entries are stop type terminal.',
              'Every train is one 847, because each also goes to Čisovice.',
              'Every 240 with Also at: two hours in four. The other two belong to 210 Čerčany + Čisovice, coupled and 210 Čerčany + Dobříš.',
              'Single track to Čerčany: the train to Čerčany waits 38 min at Týnec nad Sázavou, the train to Praha 12 min at Jílové u Prahy.',
              'Waits: 1 h 16 min at Čisovice, 8 min at Čerčany (real minutes).',
              'Vehicles: ČD 847 RegioFox, one unit each.'],
    'l210d': ['The same circuit as 210 Čerčany + Čisovice in the fourth hour: Praha hl. n. :25 to Dobříš, back in at :34, out to Čerčany at :55.',
              'Both trains have two 847s, so every Dobříš train is long, and one Čerčany train in four: from Praha hl. n. at 13:55, 17:55 and 21:55, from Čerčany at 16:17 and 20:17. The units stay together. With 210 2nd unit every second Čerčany train is long.',
              'One train on the Dobříš branch.',
              'Until you do the Dobříš buses the train turns at Mníšek pod Brdy: there every 240, offset 210 (16:30), and no time at Dobříš.',
              'Vehicles: ČD 847 RegioFox, two units each.'],
    'l210e': ['The same circuit as 210 Čerčany + Čisovice in one hour of four: Praha hl. n. :25 to Čisovice, back in at :34, out to Čerčany at :55, back in at :04. Both Praha hl. n. entries are stop type terminal.',
              'To Čerčany and back it runs coupled with 210 2nd unit: from Praha hl. n. at 15:55 and 19:55, from Čerčany at 18:17 and 22:17. To Čisovice it runs alone.',
              'Coupling: only the Praha hl. n. entry towards Čerčany says "Couple with 210 2nd unit, wait up to 10 min". No other entry, and nothing on the line 210 2nd unit.',
              'Tried on a copy of your save, 16 hours: the two couple and part on time every time, and this train never waits at :25. The line also works alone: set "Couple with" when 210 2nd unit has its trains.',
              'In the game: a copy of Os210/1 with the times of this card, named Os210/3 [S8,S88] Praha hl.n. - Čerčany/Čisovice.',
              'Trains: Os 9069 from Os210/1 and one more 847, best named Os 19019 (the unit that Os 7717 gives up on S75, or a new one).',
              'Vehicles: ČD 847 RegioFox, one unit each.'],
    'l210u': ['The second 847 of every second Čerčany train: with 210 Čerčany + Dobříš, which is always long, trains with two units leave Praha hl. n. at 13:55, 15:55, 17:55, 19:55 and 21:55.',
              'It comes empty from the depot, couples at Praha hl. n. with 210 Čerčany + Čisovice, coupled, and stays with it to Čerčany and back. At Praha hl. n. everyone gets off and the two part, because one goes on to Praha-Vršovice and this one to the depot.',
              'It runs in front, and leaves for the depot as soon as it is back. No timetable at Praha hl. n. before the depot run.',
              'The stops between Praha hl. n. and Čerčany must be exactly those of 210 Čerčany + Čisovice, coupled, both ways, with the same timed entries. No "Couple with" on this line.',
              'Depot: your "Praha - odstav Depo Vršovice" (all off); R43 uses track 2 there, tracks 3, 4 and 5 are free. The depot minutes are made up. Leave up to: 30 min on every timed entry.',
              'In reality the 14:55 (two 847s) and the 15:55 (two 814s) are the long trains to Čerčany in the afternoon.',
              'In the game: a new line Os210/3a [S8] Praha hl.n. - Čerčany, with two new 847s. The easiest way is a copy of Os210/3 without the Čisovice half and with the depot in front.',
              'If the train from Čisovice is late, this unit waits up to 10 min and they leave together; after that each goes alone, and the next pair is normal again.',
              'Vehicles: ČD 847 RegioFox, one unit each.'],
    'l212': ['Every 2 h from Čerčany at L:16 to Zruč nad Sázavou; 212 Sázava runs the other hours, so Čerčany – Sázava has a train every hour.',
             'Single track: the train to Čerčany waits 6 min at Ledečko and 4 min at Samechov for the trains going out.',
             'Vehicles: ČD 814 RegioNova, some trains two units.'],
    'l212s': ['Every 2 h from Čerčany at S:16 to Sázava.',
              'Crosses the 212 train to Zruč at Samechov, where the train to Čerčany waits 4 min.',
              'Vehicles: ČD 814 RegioNova.'],
    'l212h': ['Every hour from Zruč nad Sázavou at :57 and from Havlíčkův Brod at :34.',
              'The trains cross at Ledeč nad Sázavou: the train to Zruč waits 8 min there.',
              'Turns: 5 min at Zruč, 24 min at Havlíčkův Brod (real minutes).',
              'Vehicles: ČD 841.'],
    'l225': ['Every hour from Havlíčkův Brod at :38 and from Jihlava město at :44.',
             'Single track: the two trains cross at Dobronín, where the train to Havlíčkův Brod waits 2 min. At Šlapanov each train waits 2 min for a fast train the other way (R9 Jihlava).',
             'Turns: 31 min at Jihlava město, 18 min at Havlíčkův Brod (real minutes). Jihlava město needs two tracks: R9 Jihlava stands there from S:26 to L:32. With 227 Sp (Jihlavsko) it needs three.',
             'Vehicles: ČD 650.2 RegioPanter.'],
}
for L in LINES:
    L['notes'] = NOTES[L['id']]

LISTED = base.LISTED | {
    ('Havlíčkův Brod', 'Jihlava město'), ('Jihlava město', 'Havlíčkův Brod'), ('Dobronín', 'Jihlava město'),
    ('Jihlava město', 'Dobronín'), ('Jihlava', 'Jihlava město'), ('Jihlava město', 'Jihlava')}
NOT_MODELLED = [
    '<b>012:</b> the short trains Pečky – Plaňany / Plaňany zastávka; the line slots cover them.',
    '<b>014:</b> the early through trains between Kolín and Sázava (line 212), and the Uhlířské Janovice train at 17:31, which crosses at another hour.',
    '<b>235 město:</b> the extra shuttles at other minutes and the Kutná Hora město – Kolín through trains.',
    '<b>235:</b> Os 19215 Kolín – Kutná Hora hl. n. – Zbraslavice (one train), and the runs on to Zruč nad Sázavou zastávka.',
    '<b>210:</b> the short trains to Davle, Jílové u Prahy and Týnec nad Sázavou, and Os 9017 Praha 16:55, which waits at Týnec only 18 min while a Čerčany – Týnec shuttle runs.',
    '<b>210 Dobříš:</b> in the afternoon the real trains leave Praha at 14:25 and 17:25, the game\'s at 14:25 and 18:25.',
    '<b>210, trains with two units:</b> the 14:55 to Čerčany (two 847s; one goes back on the 17:17, the other stays overnight and helps the 3:53 to Týnec nad Sázavou or the 5:17 to Praha), the 15:55 to Čerčany (two 814s, which stay there too), the 21:55 to Dobříš and the 6:06 back, and the 0:30, which parts at Vrané nad Vltavou for Dobříš and Čerčany.',
    '<b>212:</b> the once-a-day moves of the 814s around 14:00 (Kácov, Ledečko), the early and late Čerčany – Ledečko trains, and the Zruč – Zruč zastávka shuttles.',
    '<b>212 Havlíčkův Brod:</b> the short trains to and from Ledeč nad Sázavou and Světlá nad Sázavou.',
    '<b>225 Jihlava:</b> the Sp Havlíčkův Brod – Jihlava – Telč, Dačice and Slavonice (two pairs a day end at Jihlava město), and the early Os Čáslav – Jihlava město.',
    '<b>On the 225 track:</b> R9 Jihlava (long-distance sheet); R11, the Os to Tábor, Horní Cerekev and Pelhřimov, and the single trains to and from Dobronín.',
    '<b>Shared stretches only:</b> the main-line trains on Praha hl. n. – Praha-Vršovice and Světlá nad Sázavou – Havlíčkův Brod.',
]
SHARED = {
    'Kolín area': ['012 and 012 short alternate hours from Pečky (:14); 014 starts at Kolín.'],
    'Kutná Hora area': ['From Kutná Hora hl. n.: L:08 235 to Zruč, S:08 235 short to Zbraslavice, L:17 235 město.'],
    'Posázavský pacifik': [
        'The 210 lines are circuits through Praha hl. n.: in from Čerčany :04, out to Čisovice or Dobříš :25; in from there :34, out to Čerčany :55.',
        '212 and 212 Sázava alternate hours from Čerčany (:16). At Zruč nad Sázavou 212, 212 Havlíčkův Brod and 235 meet; none runs through.',
    ],
    'Havlíčkův Brod – Jihlava': [
        'R9 Jihlava (long-distance sheet) uses the same track: from Havlíčkův Brod at S:01, from Jihlava město at L:32.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)
