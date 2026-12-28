"""Train cards of Žďársko, the whole okres Žďár nad Sázavou (22 Dec 2026): 257 with its built part Žďár – Křižanov, 257 Studenec. 256 Žďár – Nové Město na Moravě is part of S31
(Brno-venkov, l31), whose train runs it; 250 and R9 are on Havlíčkobrodsko, S3 on Brno-venkov. Shared part: jr27_vysocina.py. Notes: jr27_notes/zdarsko.md."""
import jr27_vysocina as k
from jr27_vysocina import AUTO, LEAVE

ZR, KR, VM, VZ, ST = 'Žďár nad Sázavou', 'Křižanov', 'Velké Meziříčí', 'Velké Meziříčí zastávka', 'Studenec'
A_257 = 'Žďár nad Sázavou – Křižanov – Velké Meziříčí – Studenec'
L257, L257S = '257', '257 Studenec'
V8412 = 'ČD 841.2 RegioSpider'

LINES = [
    {
        'id': 'l257', 'name': L257, 'area': A_257, 'svc': None, 'every': 60, 'terminal': [ZR, VZ],
        'rep_out': '24927', 'rep_in': '24930',  # Velké Meziříčí zastávka: in :15 or :22, out :41; Žďár: in :20, out :38
        'real_nums': [(ZR, VZ, '24901 24903 24905 24907 24909 24913 24915 24919 24921 24927 24929 24935 24939'), (VZ, ZR, '24902 24906 24912 24914 24916 24918 24920 24924 24926 24930 24932 24940')],
        'wait_points': {('out', KR): 'crossing with the train to Žďár nad Sázavou', ('in', KR): 'crossing with the train to Velké Meziříčí'},
        'entry_every': {(VM, f'towards {VZ}'): (120, 13, [80], 'L:13, S:20')},
        'stay': {(VM, f'towards {VZ}'): f'arrives :12; in even hours it waits 8 min for {L257S} to come in', (VZ, f'towards {ZR}'): 'terminus, stop type terminal (everyone gets off), 26 or 19 min'},
        'tracks': {(ZR, 'Ostrov nad Oslavou'): '3', (KR, 'Martinice u Velkého Meziříčí'): '5', (KR, 'Sklené nad Oslavou'): '6'},
        'notes': ['Every hour from Žďár nad Sázavou at :38 and from Velké Meziříčí zastávka at :41, as in reality from 13:38 to 17:41 (there is no 18:38 and 18:41).',
                  f'One entry is every 120: Velké Meziříčí towards the halt, offset 13, also at 80. In even hours the train waits there until {L257S} has come in, because Velké Meziříčí – Velké Meziříčí zastávka is one track. The others are every 60.',
                  'The trains cross at Křižanov every hour; the one to Žďár waits 6 min, the other 4 min.',
                  f'Turns: 26 or 19 min at Velké Meziříčí zastávka, 18 min at Žďár nad Sázavou: 2 trains. The halt is on the line to Studenec: {L257S} passes at S:16 and S:50, before and after the stand.',
                  f'In reality the trains also go through to Studenec (Žďár nad Sázavou 12:39) and from there (Velké Meziříčí zastávka 7:41 and 14:41); here passengers change at Velké Meziříčí. At Žďár nad Sázavou single trains go on to 250.',
                  'To build: Křižanov – Velké Meziříčí – Velké Meziříčí zastávka (Martinice u Velkého Meziříčí on the way), with two tracks at Velké Meziříčí.',
                  f'Vehicles: one {V8412} per train.', f'Leave up to: 30 min at {VM} towards the halt, automatic elsewhere.'],
    },
    {
        'id': 'l257-built', 'name': f'{L257} (built part)', 'area': A_257, 'svc': 'none', 'every': 60, 'terminal': [ZR, KR],
        'legs': [{'cut': ('24927', ZR, KR)}, {'cut': ('24930', KR, ZR)}], 'cut_at': [KR], 'min_turn': 2, 'real_nums': [],
        'temporary': 'built part', 'same_vehicles_as': L257, 'wait_points': {},
        'tracks': {(ZR, 'Ostrov nad Oslavou'): '3', (KR, 'Sklené nad Oslavou'): '5'},
        'notes': ['The part you have: Žďár nad Sázavou – Křižanov every hour, on the minutes of the full line: from Žďár at :38, from Křižanov at :00.',
                  'It turns in 2 min at Křižanov (in :58, out :00), so one train is enough. S3 to Tišnov and Brno (Brno-venkov) comes in and leaves at the same minutes, on track 1.',
                  'Tracks: Žďár nad Sázavou 3, Křižanov 5; nobody else uses them. R9 to Brno leaves Žďár 5 min before it (:33), R9 to Praha comes in 3 min after it (:23).',
                  f'Vehicles: one {V8412}.', AUTO],
        'game': {'line': 1903, 'trains': 'trains 0 → 1: one new 841.2'},
    },
    {
        'id': 'l257s', 'name': L257S, 'area': A_257, 'svc': None, 'every': 120, 'terminal': [VM, ST],
        'rep_out': '24965', 'rep_in': '24964',  # Studenec: in :25, out :39; Velké Meziříčí: in :18, out :48
        'wait_points': {},
        'notes': ['Every 2 h from Velké Meziříčí at S:48 and from Studenec at L:39, as in reality at 14:48, 15:39, 16:48 and 17:39.',
                  'Turns: 14 min at Studenec, 30 min at Velké Meziříčí. One train.',
                  'At Studenec it stands from :25 to :39, between the 240 trains (:55 – :01, both ways); R54 from Brno stops there at L:36.',
                  'To build: Velké Meziříčí zastávka – Studenec, with a track of its own at Studenec beside the two of 240 (Třebíčsko).',
                  'Your empty line Os257/2 can carry it.',
                  f'Vehicles: one {V8412}.', LEAVE],
    },
]
LEFT_OUT = {
    '257: Žďár nad Sázavou 22:49 – Velké Meziříčí zastávka and back at 4:41 and 22:41': '24941 24900 24942',
    '257 Studenec: Budišov u Třebíče 4:45 – Velké Meziříčí': '24950',
}
NOT_MODELLED = [
    '<b>257:</b> the last train from Žďár nad Sázavou (22:49) and the first and last ones from Velké Meziříčí zastávka (4:41, 22:41); Budišov u Třebíče 4:45 – Velké Meziříčí.',
    '<b>256 Žďár nad Sázavou – Nové Město na Moravě:</b> on the card of S31 (Brno-venkov). It is the same train: in from Tišnov at L:21, to Nové Město na Moravě at L:38 and back at S:02, out to Tišnov at S:38. With the S31 trains to and from Tišnov there is a train every hour both ways. '
    'From 1 March to 31 August 2027 buses run Tišnov – Bystřice nad Pernštejnem (Nedvědice – Rožná until 1 November); Žďár nad Sázavou – Nové Město na Moravě – Bystřice nad Pernštejnem stays open.',
    '<b>On other pages:</b> 250 and R9 (Havlíčkobrodsko); S3 Křižanov – Brno (Brno-venkov).',
]
SHARED = {
    A_257: [f'{L257} every hour to Velké Meziříčí zastávka; at Velké Meziříčí {L257S} starts every 2 h at S:48. Žďár nad Sázavou – Křižanov is the main line, with R9.'],
}
INV = {None}
GONE = {'l256': 'part of S31 on Brno-venkov (l31)'}
DELETE = {1515: 'Os257/1 Křižanov - Velké Meziříčí zast. has no train, and 257 is one line from Žďár nad Sázavou (Os250/2): delete it.'}
TO_CHECK = []
WORKS = '<b>Works in 2027.</b> 257: nothing. S31 (Brno-venkov): buses Tišnov – Bystřice nad Pernštejnem 1 March – 31 August, and Nedvědice – Rožná until 1 November; Bystřice nad Pernštejnem – Nové Město na Moravě – Žďár nad Sázavou stays open.'

if __name__ == '__main__':
    import jr27_zdarsko as me
    k.main(me, 'zdarsko')
