"""Train cards of Havlíčkobrodsko, okres Havlíčkův Brod (22 Dec 2026): 237, 250, 250 peak. The cards R9, R9 Jihlava, R9 Havlíčkův Brod (Trains: long distance) and 212
Havlíčkův Brod (Trains: PID) stand on the page by reference; 225 is on Jihlavsko, S20 on Kutnohorsko. Shared part: jr27_vysocina.py. Notes: jr27_notes/havlickobrodsko.md."""
import jr27_vysocina as k
from jr27_vysocina import LEAVE

HB, HU, ZR, PD = 'Havlíčkův Brod', 'Humpolec', 'Žďár nad Sázavou', 'Pohledští Dvořáci'
A_237, A_250 = 'Havlíčkův Brod – Humpolec', 'Havlíčkův Brod – Žďár nad Sázavou'


def make(by, wd):
    """250: the trains of the 2-hour pattern pass Pohledští Dvořáci; only the peak trains 8759, 8760 and 8766 and five early ones stop there. No other line of the design
    does, and the save's line has the stop both ways: the pattern trains stop there too (a request stop, 0 min, at the minute they pass)."""
    by['8761+'] = k.with_stops(by['8761'], PD)
    by['8768+'] = k.with_stops(by['8768'], PD)


k.MAKE.append(make)

# the tracks of the save's line Os250/1 (1517); Pohled out and Žďár are not in it
TRACKS = {(PD, 'Pohled'): '2', ('Pohled', 'Stříbrné Hory'): '4 at 3637,2779', ('Stříbrné Hory', 'Přibyslav zastávka'): '2', ('Přibyslav zastávka', 'Přibyslav'): '1', ('Přibyslav', 'Ronov nad Sázavou'): '3',
          ('Ronov nad Sázavou', 'Nížkov'): '2', ('Nížkov', 'Sázava u Žďáru'): '1', ('Sázava u Žďáru', 'Hamry nad Sázavou'): '3 at 3818,2840', ('Hamry nad Sázavou', ZR): '2',
          (ZR, 'Hamry nad Sázavou'): '4', ('Hamry nad Sázavou', 'Sázava u Žďáru'): '1', ('Sázava u Žďáru', 'Nížkov'): '4', ('Nížkov', 'Ronov nad Sázavou'): '2', ('Ronov nad Sázavou', 'Přibyslav'): '1',
          ('Přibyslav', 'Přibyslav zastávka'): '4', ('Přibyslav zastávka', 'Stříbrné Hory'): '2', ('Stříbrné Hory', 'Pohled'): '1', ('Pohled', PD): '4 at 3636,2776', (PD, HB): '1'}

LINES = [
    {
        'id': 'l237', 'name': '237', 'area': A_237, 'svc': None, 'every': 120, 'terminal': [HB, HU],
        'rep_out': '15964', 'rep_in': '15965', 'min_turn': 5,  # Humpolec: in :56, out :03
        'wait_points': {}, 'tracks': {(HB, 'Dolík'): '1'},
        'notes': ['Every 2 h from Havlíčkův Brod at L:15 and from Humpolec at S:03, as in reality from 9:15 to 20:03.',
                  'Turns: 7 min at Humpolec, 31 min at Havlíčkův Brod. One train, so it meets nobody on the branch.',
                  'In reality its railcars and those of 227 Sp (Jihlavsko) change with each other at Havlíčkův Brod on some trips; here each line keeps its own.',
                  'To build: Havlíčkův Brod – Humpolec, one track is enough. Your station Slavníč stands there already, without a line to it.',
                  'Your line Os237 can carry it: remove its three entries first.',
                  'Track: Havlíčkův Brod 1. 237 stands there from S:44 to L:15, 250 from L:44 to S:13.',
                  'Vehicles: one ČD 841 RegioSpider.', LEAVE],
        'works': 'Works in 2027: buses for the whole line, 3 – 16 August.',
    },
    {
        'id': 'l250', 'name': '250', 'area': A_250, 'svc': None, 'every': 120, 'terminal': [HB, ZR],
        'legs': ['8761+', '8768+'],  # Žďár: in :51, out :07; Havlíčkův Brod: in :44, out :13
        'real_nums': [(HB, ZR, '8741 8743 8749 8751 8753 8757 8761 8765'), (ZR, HB, '8740 8746 8748 8754 8756 8758 8760 8768')],
        'wait_points': {}, 'tracks': TRACKS,
        'notes': ['Every 2 h from Havlíčkův Brod at S:13 and from Žďár nad Sázavou at L:07. 250 peak adds the 14:44 and its way back at 15:34.',
                  'From 12:00 to 20:00 the two lines have 5 trains each way; in reality 5 to Žďár (12:13, 14:19, 14:44, 16:13, 18:13) and 4 back (13:07, 14:34, 15:34, 17:07). The 15:07 back stands for the real 14:34; the 19:07 has no real train.',
                  'Pohledští Dvořáci: in reality only the peak and early trains stop there; in the game every train does.',
                  'Turns: 16 min at Žďár nad Sázavou, 29 min at Havlíčkův Brod. It runs on the main line between the R9 trains.',
                  'In reality its railcars also run on 257 and to Nové Město na Moravě, but not in a pattern.',
                  'Tracks: Havlíčkův Brod 1 (free from S:13 to L:44, when 237 needs it once it is built) and Žďár nad Sázavou 4 (250 peak is there from 15:23 to 15:34).',
                  'Vehicles: one ČD 841.2 RegioSpider.', LEAVE],
        'works': 'Works in 2027: one track Žďár nad Sázavou – Sázava u Žďáru all year. The timetable already allows for it.',
        'game': {'line': 1517, 'waypoints_out': [3, 11], 'trains': 'trains 0 → 1: one new 841.2'},
    },
    {   # a real unit round of every workday (vagonweb 2027: 8759 -> 8766); the 250 train cannot take it: it is between Havlíčkův Brod and Žďár at 14:13 - 14:51
        'id': 'l250p', 'name': '250 peak', 'area': A_250, 'svc': None, 'every': 480, 'terminal': [HB, ZR], 'min_turn': 5,
        'rep_out': '8759', 'rep_in': '8766', 'real_nums': [(HB, ZR, '8747 8759'), (ZR, HB, '8766')], 'wait_points': {}, 'tracks': {**TRACKS, (HB, PD): '2'},
        'notes': ['The afternoon train of the peak: Havlíčkův Brod 14:44, back from Žďár nad Sázavou at 15:34, every 8 h. All the stops of 250.',
                  'So it also runs at 6:44, which is a real train; the 7:34 back, the 22:44 and the 23:34 have no real train.',
                  'The 250 train cannot do it: at 14:44 it is on its way to Žďár nad Sázavou.',
                  'Turns: 11 min at Žďár nad Sázavou, 6 h 32 min at Havlíčkův Brod. One train.',
                  'Tracks: Havlíčkův Brod 2, which no other line uses, Žďár nad Sázavou 4 between two stands of 250.',
                  'Vehicles: one ČD 841.2 RegioSpider.', LEAVE],
        'game': {'new': 'a new line beside Os250/1; the track and all stations are there.', 'type_it': True, 'after': 'Trains: one new 841.2.'},
    },
]
LEFT_OUT = {
    '250: the evening trains Havlíčkův Brod – Nové Město na Moravě and back, and Bystřice nad Pernštejnem 4:16 – Havlíčkův Brod': '8742 8767 8771 8772 8774',
}
NOT_MODELLED = [
    '<b>250:</b> the trains that run on past Žďár nad Sázavou: Havlíčkův Brod 20:07 and 22:07 – Nové Město na Moravě, back 19:57 and 22:02, and Bystřice nad Pernštejnem 4:16 – Havlíčkův Brod.',
    '<b>238 Havlíčkův Brod – Hlinsko v Čechách:</b> four short trains a day each way and the morning and evening Os to Pardubice. The 238 Sp (Chrudimsko) runs every hour and stops at every station between Havlíčkův Brod and Hlinsko.',
    '<b>212:</b> the short trains to and from Ledeč nad Sázavou and Světlá nad Sázavou, and the early and late ones. <b>S20</b> Kolín – Havlíčkův Brod is on Kutnohorsko, 225 to Jihlava on Jihlavsko.',
]
SHARED = {
    A_237: ['A branch of its own. At Havlíčkův Brod it meets R9 (L:01 to Brno, S:01 to Jihlava), 212, S20, 225 and 227 Sp (Jihlavsko), 238 (Chrudimsko) and 250.'],
    A_250: ['The main line to Brno. R9 stops at Přibyslav and Žďár nad Sázavou only; 250 has the small stations between them.'],
}
INV = {None, '6031'}
GONE = {}
DELETE = {}
TO_CHECK = []
WORKS = ('<b>Works in 2027.</b> 237: buses 3 – 16 August. 250: one track Žďár nad Sázavou – Sázava u Žďáru all year, already in the timetable. 212: buses Ledeč nad Sázavou – Vlastějovice 21 – 30 April. '
         'R9 Brno – Havlíčkův Brod: no trains 26 July – 15 August. The cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_havlickobrodsko as me
    k.main(me, 'havlickobrodsko')
