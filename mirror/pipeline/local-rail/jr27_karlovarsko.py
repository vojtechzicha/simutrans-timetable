"""Train cards of Karlovarsko (28 Dec 2026): U2 Cheb (Klášterec nad Ohří – Karlovy Vary – Cheb with the short trains Karlovy Vary – Klášterec), 142 Johanngeorgenstadt + Nové Hamry,
149 Mariánské Lázně + Bečov, 141 Merklín, S57 Bečov nad Teplou and S57 Žlutice (together the full line of S57), R15 (full line).
Shared part: jr27_kvk.py. Notes: jr27_notes/karlovarsko.md."""
import jr27_kvk as k
from jr27_kvk import JIH, LEAVE, MORE

KV, KD, CH, KL, SO = 'Karlovy Vary', 'Karlovy Vary dolní nádraží', 'Cheb', 'Klášterec nad Ohří', 'Sokolov'
JO, NH, NR, NE, PK = 'Johanngeorgenstadt', 'Nové Hamry', 'Nová Role', 'Nejdek', 'Pernink'
ML, BE, ME, DA = 'Mariánské Lázně', 'Bečov nad Teplou', 'Merklín', 'Dalovice'
RA, BL, ZL, OR, CY = 'Rakovník', 'Blatno u Jesenice', 'Žlutice', 'Oráčov', 'Chyše'
PH, UL, CV = 'Praha hl. n.', 'Ústí nad Labem hl. n.', 'Chomutov'
A_U2, A_JO, A_ML, A_ME = 'Klášterec nad Ohří – Karlovy Vary – Cheb', 'Karlovy Vary – Nejdek – Johanngeorgenstadt', 'Karlovy Vary – Bečov nad Teplou – Mariánské Lázně', 'Karlovy Vary – Merklín'
A_S57, A_R15 = 'Rakovník – Žlutice – Bečov nad Teplou', 'Praha – Ústí nad Labem – Karlovy Vary – Cheb'
KP = 'Kadaň-Prunéřov'
IMP, TR = 'important station', 'transfers to U2, P1Z and R15'


def make(by, wd):
    """S57: as far as Blatno the minutes of the owner's line (Rakovník :48, Blatno :53, Oráčov :14). Out from Blatno with the minutes of Os 16720 (it lets the other train in at Chyše), from
    Žlutice with those of Os 16716. Back: from Bečov Os 16721, from Žlutice Os 16723 (crossing at Chyše), from Blatno Os 16773, each moved by whole hours."""
    by['S57 out'] = k.joined('16716', k.part(by['16716'], RA, BL), k.part(by['16720'], BL, ZL, -120), k.part(by['16716'], ZL, BE))
    by['S57 back'] = k.joined('16721', k.part(by['16721'], BE, ZL), k.part(by['16723'], ZL, BL, -60), k.part(by['16773'], BL, RA, 60))
    by['S57 Žlutice out'] = k.joined('16720', k.part(by['16716'], RA, BL, 60), k.part(by['16720'], BL, ZL, -60))
    by['S57 Žlutice back'] = k.joined('16723', k.part(by['16723'], ZL, BL), k.part(by['16773'], BL, RA, 120))


k.MAKE.append(make)
k.p.SAME['Švihov u Jesenice'] = 'Švihov'  # the save's name

LINES = [
    {
        'id': 'u2-cheb', 'name': 'U2 Cheb', 'area': A_U2, 'svc': [None, '4002'], 'inv_svcs': {'4002'}, 'every': 120, 'terminal': [CH, KL, KV], 'circuit': True, 'B': KL, 'min_turn': 5,
        'legs': ['7009', '7062', '7061', '7010'],
        'wait_points': {('7009', KV): IMP, ('7010', KV): IMP},  # Klášterec and Karlovy Vary of the short train are ends of the round
        'real_nums': [(CH, KL, '7001 7003 7005 7007 7009 7031 7309'), (KL, KV, '7052 7060 7062'), (KV, KL, '7049 7059 7061 7011'), (KL, CH, '7000 7002 7004 7006 7008 7010 7014')],
        'notes': ['Every 2 h from Cheb at L:35 to Klášterec nad Ohří and back at S:40, and in the other hours a short train between Karlovy Vary (L:45) and Klášterec (L:28). With P1Z (Tachovsko), Karlovy Vary – Sokolov – Cheb has a train every hour.',
                  'One line for both: at Klášterec the train from Cheb goes back as the short train, and the short train goes on to Cheb. That needs 4 trains; two lines would need 5.',
                  'Real: from Cheb 13:35 and 15:35; the 17:35 and the 19:35 end at Karlovy Vary, another train leaves there for Klášterec at 18:32; from Klášterec to Cheb 12:40, 14:40, 16:40 and 19:24. The short trains: from Karlovy Vary 13:45 and 15:45, from Klášterec 15:28 and 17:28.',
                  'The real 12:35 to Cheb starts at Kadaň-Prunéřov, and the 11:35 from Cheb runs on there. Here every train turns at Klášterec, where the U2 shuttle to Kadaň-Prunéřov comes in at :53 and leaves at :04.',
                  'Turns: 10 and 9 min at Klášterec, 1 h 31 min at Karlovy Vary, 1 h 11 min at Cheb. A round takes 8 h.',
                  'Start: one train at Cheb for each of four L:35 departures in a row; the first is back for the fifth.',
                  'To build: Klášterec nad Ohří – Karlovy Vary – Sokolov – Cheb, two tracks. Karlovy Vary needs four platform tracks for all its trains, as many as the real station has. Your empty line Os140/1 [U2] can carry it.',
                  f"Vehicles: one ČD 844 RegioShark per train, two cars ({k.OBJ['844']}).", LEAVE],
    },
    {
        'id': 'os-johann', 'name': '142 Johanngeorgenstadt + Nové Hamry', 'area': A_JO, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [KD, JO, NH], 'circuit': True, 'B': JO, 'min_turn': 5,
        'legs': ['19814', '19815', '19838', '19839'],
        'wait_points': {('19814', NR): 'crossing with the train to Karlovy Vary', ('19815', NR): 'crossing with the train to Johanngeorgenstadt', ('19838', NR): 'crossing with the train to Karlovy Vary',
                        ('19839', NR): 'crossing with the train to Nové Hamry', ('19814', KV): TR, ('19815', KV): TR, ('19838', KV): TR, ('19839', KV): TR},
        'real_nums': [(KD, JO, '19802 19804 19806 19808 19810 19814'), (JO, KD, '19803 19805 19807 19811 19813 19815'), (KD, NH, '19834 19836 19838 19842'), (NH, KD, '19831 19833 19837 19839 19841')],
        'works': 'Works in 2027: Nejdek – Potůčky is closed 30 March – 26 June, with buses. The card has the regular timetable.',
        'notes': ['Every hour from Karlovy Vary dolní nádraží: at L:04 to Johanngeorgenstadt, at S:10 to Nové Hamry. Back from Johanngeorgenstadt at S:27 and from Nové Hamry at S:08.',
                  'One round for both, with 3 trains. Two lines would need 4.',
                  'Real: to Johanngeorgenstadt 13:04, 14:04 and 17:04, back 12:27, 14:45 and 16:27. The short trains: 16:10 to Nové Hamry, 15:01 and 19:07 one stop further to Nejdek-Tisová; back 12:09 and 18:08 from Nové Hamry, 16:04 from Nejdek-Tisová, 14:13 from Nejdek.',
                  'Here the 14:04 ends at Nové Hamry and the 15:01 and the 19:07 run on to Johanngeorgenstadt. Nejdek-Tisová has five real trains towards Johanngeorgenstadt between 12:00 and 20:00, four here.',
                  'Turns: 8 min at Johanngeorgenstadt, 26 and 13 min at Karlovy Vary dolní nádraží, 1 h 15 min at Nové Hamry (a real train stands there from 16:53 to 18:08). A round takes 6 h.',
                  'Start: one train at Karlovy Vary dolní nádraží for each of three L:04 departures in a row; the first is back for the fourth.',
                  'To build: Karlovy Vary dolní nádraží – Karlovy Vary – Nejdek – Potůčky – Johanngeorgenstadt. Single track: the trains cross at Nová Role every hour, which needs three tracks with 144 Nová Role (Sokolovsko). Nové Hamry needs two: the short train stands there while the others pass.',
                  f"Vehicles: one ČD 844 RegioShark per train, two cars ({k.OBJ['844']}).", LEAVE],
    },
    {
        'id': 'os-ml', 'name': '149 Mariánské Lázně + Bečov', 'area': A_ML, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [KD, ML, BE], 'circuit': True, 'B': ML, 'min_turn': 2,
        'legs': ['7109', '7110', '7127', '7128'],
        'wait_points': {('7109', BE): 'crossing with the train to Karlovy Vary', ('7110', BE): 'crossing with the train to Mariánské Lázně'},
        'real_nums': [(KD, ML, '7101 7103 7105 7107 7109 7111 7113 7115'), (ML, KD, '7100 7102 7104 7106 7108 7110 7112 7114'), (KD, BE, '7123 7125 7127 7129'), (BE, KD, '7124 7126 7128 7130')],
        'works': 'Works in 2027: Mariánské Lázně – Bečov nad Teplou is closed in parts 21 September – 30 October, with buses. The card has the regular timetable.',
        'notes': ['Every hour from Karlovy Vary dolní nádraží to Bečov nad Teplou: at S:58 on to Mariánské Lázně, at L:57 only to Bečov. Back from Mariánské Lázně at S:40 and from Bečov at L:27 and S:27.',
                  'One round for both, with 2 trains: the train from Mariánské Lázně goes out to Bečov after 2 min, and the one from Bečov to Mariánské Lázně after 3.',
                  'Real: to Mariánské Lázně 12:56, 14:58, 16:58 and 19:28, back 12:38, 14:40, 16:40 and 19:10; to Bečov 13:57, 15:57 and 17:59, back 14:27, 16:27 and 18:31.',
                  'Turns: 2 and 3 min at Karlovy Vary dolní nádraží and 3 min at Bečov; the real trains come in and go out at these minutes. A late train makes it up at Mariánské Lázně, where it stands 29 min.',
                  'To build: Karlovy Vary dolní nádraží – Bečov nad Teplou – Mariánské Lázně. Single track: the trains cross at Bečov, which needs three tracks with S57. Karlovy Vary dolní nádraží needs two for all its trains.',
                  f"Vehicles: one GW Train Regio 818 RegioSprinter per train, one car in three sections ({k.OBJ['818.2']}).", LEAVE],
    },
    {
        'id': 'os-merklin', 'name': '141 Merklín', 'area': A_ME, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [KV, ME], 'min_turn': 5,
        'legs': ['27008', '27009'],
        'wait_points': {('27009', DA): 'the train to Klášterec nad Ohří passes'},
        'real_nums': [(KV, ME, '27002 27004 27006 27008 27012 27010'), (ME, KV, '27003 27005 27007 27009 27013 27011')],
        'works': 'Works in 2027: the line is closed 6 – 24 September, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Karlovy Vary at L:40 and from Merklín at S:11.',
                  'Real: from Karlovy Vary 13:40, 15:40, 17:40 and 19:40, from Merklín 14:11, 16:11, 18:11 and 20:11, which runs on to Karlovy Vary dolní nádraží.',
                  'Towards Karlovy Vary it waits 3 min at Dalovice, until the U2 train to Klášterec has left the station.',
                  'Turns: 5 min at Merklín, 1 h 01 min at Karlovy Vary. One train.',
                  'To build: Dalovice – Hroznětín – Merklín. One train, so one track is enough. Dalovice needs a track of its own for it: U2 stops there while it waits.',
                  f"Vehicles: one ČD 844 RegioShark, two cars ({k.OBJ['844']}).", LEAVE],
    },
    {
        'id': 's57-becov', 'name': 'S57 Bečov nad Teplou', 'area': A_S57, 'svc': '1057', 'inv_svcs': {'1057'}, 'every': 120, 'terminal': [RA, BE], 'min_turn': 5,
        'legs': ['S57 out', 'S57 back'],
        'wait_points': {('16721', OR): 'crossing with the train to Žlutice or Bečov', ('16721', CY): 'crossing with S57 to Žlutice', ('16716', CY): 'crossing with S57 to Rakovník'},
        'real_nums': [(RA, BE, '16700 16702 16708 1590 16716'), (BE, RA, '16707 16709 16717 16721 16725')],
        'works': 'Works in 2027: Štědrá – Bečov nad Teplou is closed 11 September – 30 October and Blatno u Jesenice – Protivec 1 – 30 October, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Rakovník at S:48 and from Bečov nad Teplou at L:29, where it meets the trains to Karlovy Vary and Mariánské Lázně.',
                  'S57 Bečov nad Teplou and S57 Žlutice together are the full line of your S57 (Berounsko · Rakovnicko), for when the track goes on beyond Blatno u Jesenice. Rakovník – Blatno keeps a train every hour at your minutes; 2 trains → 5.',
                  'Real: from Rakovník 14:48, and an Sp from Praha Masarykovo nádraží (11:00) that reaches Bečov at 15:07; from Bečov 13:29, 15:29 and 17:29.',
                  'Towards Rakovník it waits 19 min at Žlutice, because the trains cross at Chyše, and 28 min at Blatno, until your :53. The real train is through in 2 h 28 min, this one in 3 h 11 min.',
                  'Turns: 9 min at Bečov, 8 min at Rakovník. A round takes 6 h, so 3 trains.',
                  'Start: one train at Rakovník for each of three S:48 departures in a row; the first is back for the fourth.',
                  'To build: Blatno u Jesenice – Žlutice – Toužim – Bečov nad Teplou. Single track with two tracks at Chyše and Žlutice. At Blatno two trains stand at the same time every hour: the trains towards Žlutice take track 2, those towards Rakovník stay on 3.',
                  f"Vehicles: one ČD 814 RegioNova per train, two cars ({k.OBJ['814']}).", LEAVE],
    },
    {
        'id': 's57-zlutice', 'later': 2188, 'later_when': 'goes on beyond Blatno u Jesenice', 'name': 'S57 Žlutice', 'area': A_S57, 'svc': '1057', 'inv_svcs': {'1057'}, 'every': 120,
        'terminal': [RA, ZL], 'min_turn': 5, 'tracks': {(BL, 'Malměřice'): '2'},
        'legs': ['S57 Žlutice out', 'S57 Žlutice back'],
        'wait_points': {('16723', OR): 'crossing with the train to Žlutice or Bečov', ('16723', CY): 'crossing with S57 to Bečov', ('16720', CY): 'crossing with S57 to Rakovník'},
        'real_nums': [(RA, ZL, '16704 16714 16718 16720 16724'), (ZL, RA, '16711 16719 16723 16727')],
        'works': 'Works in 2027: Blatno u Jesenice – Protivec is closed 1 – 30 October, with buses. The card has the regular timetable.',
        'notes': ['The other hours of S57: every 2 h from Rakovník at L:48 and from Žlutice at L:42. With S57 Bečov nad Teplou, Rakovník – Žlutice has a train every hour.',
                  'Real: from Rakovník 13:59, 16:01, 16:47 and 18:32, from Žlutice 12:03, 15:40, 17:42 and 20:03.',
                  'Towards Rakovník it waits 28 min at Blatno u Jesenice, until your :53.',
                  'Turns: 26 min at Žlutice, 8 min at Rakovník. 2 trains, the two of your S57.',
                  'To build with S57 Bečov nad Teplou: Blatno u Jesenice – Žlutice.',
                  f"Vehicles: one ČD 814 RegioNova per train, two cars ({k.OBJ['814']}).", MORE],
    },
    {
        'id': 'r15-cheb', 'later': 109, 'later_when': 'is there all the way to Cheb', 'name': 'R15', 'area': A_R15, 'svc': '15', 'inv_svcs': {'15'}, 'every': 120, 'cat': 'R', 'min_turn': 5,
        'legs': [{'raw': ('606', 'Vl.01435 PHAjih vj.', PH), 'route': ['DEPOT', PH], 'name': JIH}, '610', '613', {'raw': ('613', PH, 'Vl.01435 PHAjih vj.'), 'route': [PH, 'DEPOT'], 'name': JIH}],
        'terminal': [CH], 'tracks': {('Most', 'Jirkov zastávka'): '2', ('Most', 'Bílina'): '1', (CV, KP): '3'}, 'types': {(JIH, PH): 'all off', (PH, JIH): 'all off'},
        'wait_points': {('610', CV): 'crossing with R15 to Praha', ('613', CV): 'crossing with R15 to Cheb', ('610', KV): IMP, ('613', KV): IMP, ('610', KP): 'crossing with U1 to Děčín', ('613', KP): 'crossing with U1 to Kadaň'},
        'real_nums': [(PH, CH, '616 614 612 610 608 606'), (CH, PH, '605 607 609 611 613 615 617 619')],
        'notes': ['Every 2 h from Praha hl. n. at L:31 and from Cheb at S:06. The real 19:31 from Praha ends at Chomutov; here it runs to Cheb.',
                  'This is the full line of R15 (Trains: long distance, your R15/1). Praha and Ústí nad Labem keep their times; 2 trains → 5.',
                  'Your track goes on from Ústí to Chomutov, but Ústí nad Labem západ – Most is single with one loop and full with U1 and U51 (Teplicko · Mostecko). Leave R15 at Ústí until the second track is there.',
                  'Between Chomutov and Kadaň-Prunéřov there is one track until 28 May 2027 and again from October to December, between Kyjice and Chomutov from 18 March to the end of the year. The timetable allows for it: the two R15 cross at Chomutov every 2 h, and R15 crosses U1 at Kadaň-Prunéřov.',
                  'Turns: 13 min at Cheb, 30 min in the depot. A round takes 10 h.',
                  'Start: the three new trains in the depot, for the three departures after those of your two trains.',
                  'To build: the stations Teplice v Čechách and Bílina, and Chomutov – Klášterec nad Ohří – Karlovy Vary – Cheb with U2.',
                  'Vehicles: as in your game, a ČD 193 with the five InterJet coaches 896, 895, 895, 897, 894.', MORE],
    },
]
LEFT_OUT = {
    'U2: early and late trains': '7070 7073 7063 7065 7066 7023 7040 7301 7302 7308 7310 7311 1662',
    'U2: the 18:32 from Karlovy Vary to Cheb, which P1Z runs at 18:23': '7306',
    'Karlovy Vary – Nejdek – Johanngeorgenstadt: early and late trains': '19800 19801 19817 19824 19832 19852 19854 19857 19858 19861 19883',
    'Nejdek 14:13 – Karlovy Vary dolní nádraží': '19835',
    'Karlovy Vary – Mariánské Lázně: early and late trains': '7116 7119 7120 7121 7122 7131',
    'S57: early and late trains': '16701 16703 16726 16740 19703',
    'R15: early trains': '603 618 620',
}
NOT_MODELLED = [
    '<b>U2:</b> the early and late trains, among them Cheb 6:59 and 10:43 – Karlovy Vary, Karlovy Vary 7:10 – Sokolov and 8:35 – Cheb, and the evening trains to and from Chomutov (Karlovy Vary 20:32 and 22:47, Chomutov 22:09). Chomutov 3:39 – Klášterec nad Ohří and Klášterec 0:01 – Chomutov run once a day.',
    '<b>U2, Karlovy Vary 18:32 – Cheb:</b> P1Z leaves at 18:23 here.',
    '<b>Karlovy Vary – Nejdek:</b> the 14:13 from Nejdek (142 Johanngeorgenstadt + Nové Hamry stops there at S:19 and L:12), and the early and late trains, among them Karlovy Vary 4:46 – Potůčky and Johanngeorgenstadt 20:49 – Nejdek.',
    '<b>Karlovy Vary – Mariánské Lázně:</b> the early trains from Bečov nad Teplou (4:21, 4:25, 5:35) and Karlovy Vary dolní nádraží 5:02, and the late ones to Bečov (22:34, Mariánské Lázně 23:05).',
    '<b>S57:</b> the early trains Lubenec 4:40, Žlutice 5:18 (to Kladno) and Toužim 5:36 – Rakovník and Žlutice 5:03 – Toužim, and the late Rakovník 22:34 – Žlutice.',
    '<b>R15 at other minutes:</b> Praha 5:22, Ústí nad Labem 4:48 – Cheb and Klášterec nad Ohří 4:37 – Praha.',
    '<b>Protivec – Bochov:</b> only at weekends and on holidays, 5 June – 28 September (from Rakovník 8:31, Chyše 12:08 and Protivec 16:10; from Bochov 11:15, 15:16 and 17:06).',
    '<b>Trains on other pages:</b> P1Z Plzeň – Cheb – Karlovy Vary on Tachovsko; the U2 shuttle Klášterec nad Ohří – Kadaň-Prunéřov on Lounsko · Chomutovsko; U51 Ústí nad Labem – Klášterec nad Ohří on Teplicko · Mostecko; the built part of S57 on Berounsko · Rakovnicko, that of R15 on Trains: long distance.',
]
SHARED = {
    A_U2: ['Karlovy Vary – Klášterec nad Ohří: from Karlovy Vary U2 at S:32 and L:45 and R15 at S:57; from Klášterec U2 at S:40 and L:28 and R15 at S:23.',
           'Karlovy Vary – Cheb: from Karlovy Vary U2 at L:28, P1Z (Tachovsko) at S:23 and R15 at L:03; from Cheb U2 at L:35, P1Z at S:43 and R15 at S:06.',
           'At Klášterec the train from Cheb (in L:18) meets R15 to Praha (L:37), and R15 from Praha (in S:20) the train to Cheb (S:40). U51 comes in at L:20 and leaves at S:37.'],
    A_JO: ['Karlovy Vary has two stations: Karlovy Vary (the upper one, with U2, P1Z, R15 and 141 Merklín) and Karlovy Vary dolní nádraží. These trains join them: every hour in 4 min, up at :04 or :10 and down at :40 or :47. At L:40 the trains to dolní nádraží and to Merklín leave together, on different tracks, as in reality.',
           'At Karlovy Vary dolní nádraží they meet the trains to Bečov nad Teplou and Mariánské Lázně.'],
    A_ML: ['At Bečov nad Teplou both trains stand at L:25 – L:27 and S57 to Rakovník leaves at L:29.'],
    A_ME: ['Karlovy Vary – Dalovice also has U2 and R15.'],
    A_S57: ['Rakovník – Blatno u Jesenice: S57 at :48, back from Blatno at :53, every hour as today. Blatno – Žlutice: every hour both ways. Žlutice – Bečov nad Teplou: every 2 h.'],
    A_R15: ['Ústí nad Labem – Klášterec nad Ohří: R15 runs in the hours between U51 (Teplicko · Mostecko). Klášterec – Karlovy Vary – Cheb: with U2.'],
}
DELETE = {
    2504: 'Os140/1 [U2] Klášterec n/O - Cheb is empty: use it for U2 Cheb.',
    2505: 'Os140/2 [U2] Klášterec n/O - Karlovy Vary is empty: U2 Cheb has these trains too, so it can go.',
    2507: 'Os140/4 [U2] Chomutov - Klášterec n/O is empty: one real train a day each way, at night, so it can go.',
    110: 'R15/2 Praha hl.n. - Chomutov is empty. Leave it until Ústí nad Labem západ – Most has a second track; then R15/1 becomes the whole line (card R15), and R15/2 can go.',
}
TO_CHECK = [
    '<b>S57 Bečov nad Teplou and S57 Žlutice:</b> they keep the minutes of your S57 between Rakovník and Blatno u Jesenice; for that the trains to Rakovník wait up to 47 min on the way. The other way: real minutes the whole way, also with 5 trains. S57 Bečov nad Teplou then leaves Bečov at L:29 and Blatno at L:12 and is at Rakovník at L:57; '
    'S57 Žlutice leaves Rakovník at S:01, Žlutice at L:42 and Blatno at S:26. Rakovník – Blatno would then have trains 47 and 73 min apart instead of every hour.',
    '<b>U2 Cheb, 142 Johanngeorgenstadt + Nové Hamry, 149 Mariánské Lázně + Bečov:</b> each is one round for a long and a short train, which saves a train each. The long and the short trains have the same types, and the minutes fit; which unit goes on to which train is not published. The other way: two lines each, with 5, 4 and 3 trains instead of 4, 3 and 2.',
    '<b>149 Mariánské Lázně + Bečov:</b> turns of 2 – 3 min at Karlovy Vary dolní nádraží and Bečov nad Teplou. If they are too short in the game, a third train or two lines.',
]
WORKS = ('<b>Works in 2027.</b> Buses run instead of the trains; the cards show the regular timetable. 142: Nejdek – Potůčky 30 March – 26 June. 149: Mariánské Lázně – Bečov nad Teplou 21 September – 30 October, in parts. '
         '141: Dalovice – Merklín 6 – 24 September. S57: Štědrá – Toužim – Bečov nad Teplou 11 September – 30 October, Blatno u Jesenice – Protivec 1 – 30 October. '
         'U2 and R15 run all year; one track at a time is closed Chomutov – Kadaň-Prunéřov until 28 May and October – December, Kyjice – Chomutov (R15) from 18 March to the end of the year, Stráž nad Ohří – Ostrov nad Ohří – Hájek 17 May – 29 August.')
INV = {'4002', '1057', '15'}
GONE = {}

if __name__ == '__main__':
    import jr27_karlovarsko as me
    k.main(me, 'karlovarsko')
