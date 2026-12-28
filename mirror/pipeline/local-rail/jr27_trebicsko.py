"""Train cards of Třebíčsko, okres Třebíč (22 Dec 2026): 240 Jihlava – Třebíč, 240 Zastávka (Jihlava – Třebíč – Zastávka u Brna), R54. R11 is on Jihlavsko, S81 on Znojemsko,
257 Studenec on Žďársko. Shared part: jr27_vysocina.py. Notes: jr27_notes/trebicsko.md."""
import jr27_vysocina as k
from jr27_vysocina import LEAVE

BR, BO, ZA, NA, ST, TR, OK, JI = 'Brno hl. n.', 'Brno odstavné nádraží', 'Zastávka u Brna', 'Náměšť nad Oslavou', 'Studenec', 'Třebíč', 'Okříšky', 'Jihlava'
RA, BZ, KH, LU, VL = 'Rapotice', 'Bransouze', 'Krahulov', 'Luka nad Jihlavou', 'Vladislav zastávka'
A_240, A_R54 = 'Jihlava – Třebíč – Zastávka u Brna', 'Brno – Třebíč'
SET843 = '843 + 043 + 843'
ZAS = '240 Zastávka'


def make(by, wd):
    """R54 back to Brno: the real trains leave Třebíč at 5:08 and 6:04 only. In the 2-hour pattern L:08 is R11's own minute and at S:04 the Os from Zastávka u Brna is on the single
    track (in at S:15), so the way back is made up from the 6:04 (Sp 1927): out at S:17, 5 min at Studenec for R11 to Jihlava, the real 5 min at Náměšť nad Oslavou; the real running
    times between the stations. It meets R54 from Brno at Zastávka u Brna."""
    r = by['1927']
    names = [q['name'] for q in r['stops']]
    assert names == [TR, VL, ST, NA, BR], names
    add = {TR: (None, 13), VL: (13, 13), ST: (13, 17), NA: (17, 17), BR: (17, None)}
    st = [dict(q, arr=None if q['arr'] is None else q['arr'] + add[q['name']][0], dep=None if q['dep'] is None else q['dep'] + add[q['name']][1]) for q in r['stops']]
    raw, sh = [], 13
    for l in r['raw']:
        l, n = dict(l), k.base.full(l['name'])
        a, d = add.get(n, (sh, sh))
        if l.get('arr') is not None:
            l['arr'] += sh if a is None else a
        sh = sh if d is None else d
        if l.get('dep') is not None:
            l['dep'] += sh
        raw.append(l)
    by['R54 back'] = dict(r, num='R54 back', stops=st, raw=raw)
    r = by['22829']  # 240 Zastávka turns at Třebíč before this run: only this entry is stop type Terminal, the one at L:44 is a stop on the way from Jihlava
    by['22829 T'] = dict(r, stops=[dict(r['stops'][0], type='terminal')] + r['stops'][1:])
    k.depot(by, 'R54 Brno out', BO, BR, t_b=k.at(by, '1926', BR))
    k.depot(by, 'R54 Brno in', BR, BO, t_a=k.at(by, 'R54 back', BR, 'arr'))


k.MAKE.append(make)
_b, _w = k._load()


def _runs(a, b, *more):
    """the Os between two stations of the line, by their real ends"""
    e = [(a, b), *more]
    return ' '.join(r['num'] for r in _w if (r['stops'][0]['name'], r['stops'][-1]['name']) in e and k.base.cat_of(r, {}) == 'Os')


LINES = [
    {
        'id': 'l240', 'name': '240', 'area': A_240, 'svc': [None, '6042'], 'every': 120, 'terminal': [JI, TR],
        # out on the minutes of the 15:55: at L:42 it would meet the train of 240 Zastávka to Jihlava (in at S:20) on the single track; the real one leaves later for the same reason
        'rep_out': '14829', 'rep_in': '14828',  # Třebíč: in :49, out :17 (1 h 28); Jihlava: in :12, out :55
        'real_nums': [(JI, TR, '14803 14807 14813 14815 14819 14829 14839 14841 14845'), (TR, JI, '14800 14802 14812 14818 14824 14828 14834')],
        'wait_points': {('out', LU): f'crossing with {ZAS} to Jihlava', ('out', OK): 'crossing with the train to Jihlava', ('in', OK): 'crossing with the train to Třebíč',
                        ('in', BZ): 'R11 to Brno passes', ('in', LU): f'crossing with {ZAS} to Třebíč'},
        'notes': ['Every 2 h from Jihlava at L:55 and from Třebíč at S:17, all stops. With 240 Zastávka there is a train every hour Jihlava – Třebíč.',
                  'The real trains leave Jihlava at 13:42, 15:55, 17:53 (only to Okříšky) and 19:43. In the game all leave at :55, so that they cross the through train of 240 Zastávka at Luka nad Jihlavou, as the real 15:55 does.',
                  'It crosses 240 Zastávka at Luka nad Jihlavou, the other 240 train at Okříšky and R11 at Bransouze.',
                  'Turns: 1 h 28 min at Třebíč, 43 min at Jihlava, as the real trains do: 2 trains.',
                  'To build: Jihlava – Okříšky – Třebíč, with two tracks at Luka nad Jihlavou, Bransouze and Krahulov, three at Okříšky (S81 to Znojmo ends there) and at least three at Třebíč, where 240, R54 and 240 Zastávka stand at once.',
                  'Vehicles: ČD 814 RegioNova, two cars: 914 + 814 (your 814 in the Vysočina paint fits).', LEAVE],
    },
    {
        'id': 'l240z', 'name': ZAS, 'area': A_240, 'svc': [None, '6042'], 'every': 120, 'circuit': True, 'terminal': [ZA, JI],
        'legs': ['22822', '14825', '22833', '22820', '22829 T'],
        'turns': [5, 2, 10, 10, 10],  # Jihlava 16:20 → 16:43; Třebíč :42 → :44 (runs on); Zastávka 18:38 → 19:16; Třebíč 20:15 → 20:36; Zastávka 21:38 → 22:17
        'real_nums': [(ZA, JI, '22808 22818 22822 22834'), (JI, ZA, '22817'), (JI, TR, '14825 14831'), (TR, ZA, '22801 22805 22819 22823 22825 22827 22829 22833 22835 22837 14833 22839 22843'),
                      (ZA, TR, '22802 22810 22816 22820 22826 22828 22830 22832 22838 22840 22842')],
        'stay': {(TR, f'towards {ZA}', 1): 'runs on from Jihlava (stop type regular), arrives :42, 2 min', (TR, f'towards {ZA}', 2): 'terminus, stop type terminal (everyone gets off), 21 min'},
        'wait_points': {('22822', RA): f'crossing with the train to {ZA}', ('22822', ST): f'crossing with the train to {ZA}', ('22822', KH): 'crossing with the train to Třebíč',
                        ('22822', LU): 'crossing with 240 to Třebíč', ('14825', LU): 'crossing with 240 to Jihlava', ('14825', BZ): 'R11 to Jihlava passes', ('14825', KH): 'crossing with the train to Jihlava',
                        ('22833', ST): 'crossing with the train to Třebíč', ('22833', RA): 'crossing with the train to Třebíč', ('22820', RA): f'crossing with the train to {ZA}',
                        ('22820', ST): f'crossing with the train to {ZA}', ('22829', ST): 'crossing with the train to Jihlava', ('22829', RA): 'crossing with the train to Jihlava'},
        'stations': f'{ZA} – Vysoké Popovice – Rapotice – Kralice nad Oslavou – {NA} – {ST} – {VL} – {TR} – Třebíč - Borovina – Krahulov – {OK} – Číchov – Bransouze – Dolní Smrčné – Přímělkov – Bítovčice – '
                    f'Luka nad Jihlavou – Malý Beranov – {JI} and back; then {ZA} – Vysoké Popovice – Rapotice – Kralice nad Oslavou – {NA} – {ST} – {VL} – {TR} and back; and again.',
        'notes': ['One line of two rounds: Zastávka u Brna – Třebíč – Jihlava and back, then Zastávka u Brna – Třebíč and back. Every hour from Zastávka u Brna (S:17 through to Jihlava, L:16 to Třebíč) and from Třebíč (S:36 and L:44, the L:44 coming from Jihlava at S:43).',
                  'So the real through trains run: the 14:17 from Zastávka u Brna to Jihlava, and the 14:43 from Jihlava, which goes on at Třebíč after 2 min under another number.',
                  'Real trains that differ: Zastávka u Brna 15:16 and 17:16 end at Náměšť nad Oslavou, 16:17 and 18:17 at Třebíč; Jihlava 16:43 ends at Okříšky. In the game they run on. From 12:00 to 20:00 Jihlava – Okříšky has 8 trains each way with 240, in reality 6 from Jihlava and 5 back.',
                  'Single track: the trains cross at Rapotice and Studenec every hour and at Krahulov every 2 h. They cross 240 at Luka nad Jihlavou, R11 at Bransouze, Vladislav and Kralice nad Oslavou.',
                  'Turns: 23 min at Jihlava, 38 and 39 min at Zastávka u Brna, 21 min at Třebíč, as the real trains do. One round takes 8 h: 4 trains.',
                  'First start: at Zastávka u Brna, one train after another, each only when the one before has left: the first at S:17 on entry 1, the second at L:16 on entry 37, the third at the next S:17 on entry 1, the fourth at the next L:16 on entry 37.',
                  'To build: with 240, and Třebíč – Zastávka u Brna: two tracks at Náměšť nad Oslavou, Kralice nad Oslavou, Rapotice and at Vladislav (a passing place between Třebíč and Vladislav zastávka, where no train stops), and three at Studenec (257 Studenec ends there). Zastávka u Brna, the end of S4 (Brno-venkov), needs four: at L:06 the two R54 trains meet there beside an S4 train and one of these.',
                  f'Vehicles: diesel railcars ČD 843 with one coach, three cars: {SET843} (some real trains have only one 843).', LEAVE],
    },
    {
        'id': 'lr54', 'name': 'R54', 'area': A_R54, 'svc': '6054', 'every': 120, 'cat': 'Sp', 'terminal': [TR],
        'legs': ['R54 Brno out', '1926', 'R54 back', 'R54 Brno in'], 'turns': [0, 10, 0, 10],
        'real_nums': [(BR, TR, '1926 1928'), (TR, BR, '1925 1927')],
        'wait_points': {},
        'notes': ['Sp every 2 h from Brno hl. n. at S:44, between the R11 trains; from Třebíč back at S:17. It stops at Náměšť nad Oslavou, Studenec and Vladislav zastávka, and passes the other R54 at Zastávka u Brna.',
                  'In reality two trains a day each way: Brno hl. n. 14:44 and 16:44, and Třebíč 5:08 and 6:04. In the afternoon nothing runs back to Brno as an Sp; the way back here is made up, on the running times of the 6:04. '
                  'It waits 5 min at Studenec until R11 to Jihlava has passed.',
                  'Turns: 21 min at Třebíč; in Brno it stands at Brno odstavné nádraží, 15 min from the main station. 2 trains.',
                  'In reality the 14:44 goes on from Třebíč as an Os to Zastávka u Brna (16:36). Here 240 Zastávka has that train.',
                  'To build with 240 Zastávka. Your empty line Sp240 [R54] can carry it.',
                  f'Vehicles: diesel railcars ČD 843 with one coach, three cars: {SET843}.', LEAVE],
    },
]
LEFT_OUT = {
    '240: early and late short trains': '22807 22811 22813 22841 22806 14801 14804 22804',
    'S81: short trains Moravské Budějovice – Okříšky (one a day each way)': '24804 24825',
}
NOT_MODELLED = [
    '<b>240:</b> the early and late short trains Náměšť nad Oslavou – Zastávka u Brna and – Třebíč, Okříšky – Třebíč, Okříšky 6:33 – Jihlava, Zastávka u Brna 4:44 – Okříšky; the part Okříšky 18:02 – Třebíč of the train that goes on to Náměšť nad Oslavou at 18:36 (240 Zastávka has that departure).',
    '<b>S81 (Znojemsko):</b> Moravské Budějovice 8:22 – Okříšky and Okříšky 19:12 – Moravské Budějovice.',
    '<b>On other pages:</b> R11 (Jihlavsko), 257 Studenec (Žďársko), S81 Okříšky – Znojmo (Znojemsko), S4 Brno – Zastávka u Brna (Brno-venkov). The Sp Jihlava – Znojmo, once a day, is under Trains to check on Jihlavsko.',
]
SHARED = {
    A_240: ['Jihlava – Třebíč: 240 in the odd hours (Jihlava L:55), 240 Zastávka in the even hours (S:43); back from Třebíč at S:17 and L:22. Třebíč – Zastávka u Brna: 240 Zastávka every hour.',
            'R11 (Jihlavsko) runs there every 2 h and stops at Jihlava, Okříšky, Třebíč and Náměšť nad Oslavou.'],
    A_R54: ['With R11 there is a fast train every hour from Brno to Třebíč: R11 at L:44, R54 at S:44.'],
}
INV = {None, '6042', '6054'}
GONE = {}
DELETE = {}
TO_CHECK = [
    '<b>R54:</b> in reality it runs to Třebíč only in the afternoon (14:44, 16:44) and to Brno only in the morning (5:08, 6:04). Here it runs both ways every 2 h with 2 trains, so Třebíč – Náměšť nad Oslavou has 12 trains each way from 12:00 to 20:00, in reality 7. '
    'Every 4 h needs one train and leaves the 16:44 out.',
    '<b>240 Jihlava – Třebíč every hour:</b> 8 trains each way from 12:00 to 20:00, in reality 6 from Jihlava (two of them only to Okříšky) and 5 back. Only every 2 h would be 4, with one train less.',
]
WORKS = '<b>Works in 2027.</b> 240 and R54: no long closure. The cards show the regular timetable.'

if __name__ == '__main__':
    import jr27_trebicsko as me
    k.main(me, 'trebicsko')
