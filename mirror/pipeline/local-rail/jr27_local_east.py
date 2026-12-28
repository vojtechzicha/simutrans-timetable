"""JR2027 part: local trains 012, 014, 235, the Posázavský pacifik 210 / 212 and 225 Jihlava. On the Trains PID sheet.

From build_012_014_235.py (5 and 8 Oct 2026); the designs are its LINES, with the JR2027 changes (Mon–Fri
11–15 Jan 2027):
- 014: the Uhlířské Janovice leg is Os 22223 (15:33) instead of Os 22225, which moved to 17:31 and crosses an earlier
  train; 22223 runs the 2026 minutes (Ratboř :59 – :02 crossing).
- 210 since 28 Dec 2026: three lines, see the comment above retimed(). Before that two circuits through Praha hl. n.: the Čerčany leg was Os 9015 (Praha 15:55) instead of Os 9017, which in JR2027 waits only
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

# 210 as three lines (owner, 28 Dec 2026: no long and short trains on both branches, no long stand at Praha hl. n., no depot run, Dobříš every 4 h).
# The two branches change the slot they come back in: S8 in at :34 and out at :55, S88 in at :04 and out at :25, so each stands 21 min at Praha hl. n.
# Between Praha and Skochovice the four trains an hour keep the real minutes; Os 19014 (S88) and Os 9002 (S8) are real trains in these slots.
# Beyond Davle S8 crosses itself at Davle, Jílové and Týnec instead of Jílové and Týnec only. Hourly S8 needs 5 trains whatever the crossings:
# out and back between Vrané and Jílové fill the hour. Checked on 28 Dec: no two trains against each other on single track.
def retimed(base_num, num, moves):
    """a real train with other minutes from some stations on: moves = {station: (minutes added to its arrival, to its departure and everything after it)}"""
    t = copy.deepcopy(BY_NUM[base_num])
    for part in (t['stops'], t['raw']):      # raw = with the passing points, for check_track.py
        add = 0
        for s_ in part:
            da, dd = moves.get(s_['name'], (add, add))
            for k, x in (('arr', da), ('dep', dd)):
                if s_.get(k) is not None:
                    s_[k] += x
            add = dd
    return dict(t, num=num, all5=True)


_load = base.load


def load():
    global BY_NUM
    by_num, workday = _load()
    BY_NUM = by_num
    made = [retimed('9017', 'S8 out', {'Davle': (0, 11), 'Jílové u Prahy': (11, 35), 'Týnec nad Sázavou': (35, 20)}),
            retimed('9018', 'S8 in', {'Čerčany': (0, 20), 'Týnec nad Sázavou': (20, 41), 'Jílové u Prahy': (41, 30)}),
            retimed('19018', 'S88 Dobříš in', {'Dobříš': (0, 10), 'Měchenice': (10, 30)})]
    by_num.update({t['num']: t for t in made})
    return by_num, workday


base.load = load
VR, DA, JI, TY, ME = 'Vrané nad Vltavou', 'Davle', 'Jílové u Prahy', 'Týnec nad Sázavou', 'Měchenice'
i210 = LINES.index(by_id['l210c'])
LINES[i210:i210 + 2] = [
    {'id': 'l210c', 'name': '210 Čerčany', 'area': 'Posázavský pacifik', 'svc': '1008', 'every': 60, 'min_turn': 8,
     'rep_out': 'S8 out', 'rep_in': 'S8 in',
     'wait_points': {('out', DA): 'crossing with the train to Praha', ('out', JI): 'crossing with the train to Praha', ('out', TY): 'crossing with the train to Praha',
                     ('in', TY): 'crossing with the train to Čerčany'}},
    {'id': 'l210z', 'name': '210 Čisovice', 'area': 'Posázavský pacifik', 'svc': '1088', 'every': 240, 'step': 60, 'also': [120, 180],
     'legs': ['19013', '19014'], 'turns': [60, 10], 'wait_points': {('19014', ME): 'crossing with the train from Praha'}},
    {'id': 'l210d', 'name': '210 Dobříš', 'area': 'Posázavský pacifik', 'svc': '1088', 'every': 240, 'step': 60,
     'legs': ['19015', 'S88 Dobříš in'], 'turns': [10, 10], 'wait_points': {('S88 Dobříš in', ME): 'crossing with the train from Praha'}},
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
    'l210c': ['Every hour from Praha hl. n. at :55 and from Čerčany at :37.',
              'Single track beyond Vrané nad Vltavou: the train to Čerčany waits 11 min at Davle, 25 min at Jílové u Prahy and 3 min at Týnec nad Sázavou, the train to Praha 22 min at Týnec nad Sázavou.',
              'Turns: 21 min at Praha hl. n., 28 min at Čerčany.',
              'Real minutes from Praha hl. n. to Davle, from Týnec nad Sázavou to Čerčany, and from Jílové u Prahy to Praha hl. n. (as the 4:47 from Čerčany). The real trains stand 51 min at Praha hl. n. or go on to the other branch.',
              'Vehicles: ČD 847 RegioFox.'],
    'l210z': ['Three hours in four from Praha hl. n. at :25 and from Čisovice at :47; the fourth belongs to 210 Dobříš, so Čisovice has a train every hour.',
              'Single track: the train to Praha waits 21 min at Měchenice for the train from Praha. It needs the second track there.',
              'Turns: 21 min at Praha hl. n., 1 h 26 min at Čisovice.',
              'Real minutes both ways (the 13:25 from Praha hl. n. and the 13:47 from Čisovice).',
              'Vehicles: ČD 847 RegioFox, one unit each.'],
    'l210d': ['Every 4 h from Praha hl. n. at 14:25 and 18:25. One train.',
              'Until you do the Dobříš buses the train turns at Mníšek pod Brdy: there every 240, offset 220 (16:40), and no time at Dobříš.',
              'Single track: the train to Praha waits 21 min at Měchenice for the train from Praha. It needs the second track there.',
              'Turns: 21 min at Praha hl. n., 23 min at Dobříš. The train leaves Dobříš 10 min later than the real 16:06, to reach the :04 at Praha hl. n.',
              'Vehicles: ČD 847 RegioFox, one unit.'],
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
    '<b>210:</b> the short trains to Davle, Jílové u Prahy and Týnec nad Sázavou.',
    '<b>210 Dobříš:</b> in the afternoon the real trains leave Praha at 14:25 and 17:25, the game\'s at 14:25 and 18:25.',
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
        'From Praha hl. n.: :25 to Čisovice or Dobříš, :55 to Čerčany. In: :04 from Čisovice or Dobříš, :34 from Čerčany. One track is enough for both at Praha hl. n.',
        '212 and 212 Sázava alternate hours from Čerčany (:16). At Zruč nad Sázavou 212, 212 Havlíčkův Brod and 235 meet; none runs through.',
    ],
    'Havlíčkův Brod – Jihlava': [
        'R9 Jihlava (long-distance sheet) uses the same track: from Havlíčkův Brod at S:01, from Jihlava město at L:32.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)
