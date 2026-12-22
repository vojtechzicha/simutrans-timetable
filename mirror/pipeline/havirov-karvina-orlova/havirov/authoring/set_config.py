"""Havířov town lines on the per-kraj page "Havířov" (22 Dec 2026): every line by the regional method, written to ../config.json and ../scope.json.
Real interval, two rows and one pair of ends per Simutrans line; shift, school and one-off trips on lines of their own every 480. 401 and 406
are one ring of four rows (the same buses run it, and it saves one); none of the town timetable's run-ons in the afternoon is marked "bez přestupu".
python3 authoring/set_config.py, then from ../../odis-regional-hko/scripts: 02_timetable.py, 05_schedule.py, each with --base havirov-karvina-orlova/havirov"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(R)), 'karvinsko', 'authoring'))
from hko_lines import *
SU2 = 'Havířov, Šumbark, točna 2. etapa'; LID = 'Havířov, Šumbark, točna Lidická'; PET = 'Havířov, Šumbark, točna Petřvaldská'
AN = 'Havířov, Podlesí, autobusové nádraží'; TES = 'Havířov, Podlesí, Těšínská'; LES = 'Havířov, Podlesí, lesopark'
PRS = 'Havířov, Prostřední Suchá, železniční stanice'; PAS = 'Horní Suchá, Pašůvka'; ALB = 'Albrechtice, železniční stanice'; STO = 'Stonava, sídliště Nový svět'
BRE = 'Petřvald, Březiny'; DAT = 'Havířov, Dolní Datyně, točna Josefa Kotase'; POS = 'Havířov, Bludovice, pošta'; ADA = 'Horní Bludovice, Adámek'; LAP = 'Šenov, Lapačka'
KON = 'Horní Suchá, konečná'; TER = 'Těrlicko, obecní úřad'; HRA = 'Těrlicko, Hradiště, U Stonávky'; ZM = 'Těrlicko, Zelené Město U Goduly'
MZS = 'Havířov, Město, železniční stanice'; BYT = 'Šenov, bytovky'; DTT = 'Havířov, Bludovice, točna Datyňská'; SNA = 'Šenov, náměstí'
ODU = 'Havířov, Město, obchodní dům'; GLO = 'Havířov, Prostřední Suchá, GLOBUS'

line('401', 'Lines 401 and 406 as one ring, every 30 minutes, as the real buses do: Podlesí – Horní Suchá, Pašůvka as 406, Pašůvka – Šumbark as 401, Šumbark – Prostřední Suchá as 401, and back to Podlesí as 406. '
     'Four more 401 in eight hours run between Šumbark and Prostřední Suchá in the early afternoon. Simplified: a few real 401 also start at Prostřední Suchá and a few 406 end there, two minutes from Pašůvka.',
     sim('401 + 406', 30, row(AN, PAS, [12], line='406', core_to=PRS), row(PAS, SU2, [11], line='401'), row(SU2, PRS, [29], line='401'), row(PRS, AN, [28], line='406'), window=['12:00', '18:30'],
         why='One line saves a bus. Everyone gets off at each end.'),
     sim('401 B', 480, row(SU2, PRS, ['13:14', '14:14', '15:14', '16:14']), row(PRS, SU2, ['13:58', '14:58', '15:58', '16:58'], starts=True), why='The extra buses between Šumbark and Prostřední Suchá.'),
     badge='401+406', title='Šumbark – Prostřední Suchá – Horní Suchá and Podlesí – Prostřední Suchá – Horní Suchá', **{'with': ['406']})
line('402', 'Šumbark – Město – Podlesí – Albrechtice every 30 minutes, and three buses in eight hours that go on to Stonava. Simplified: the real 16:37 from Albrechtice goes to the garage.',
     sim('402', 30, row(LID, ALB, [23]), row(ALB, LID, [7])),
     sim('402 Stonava', 480, row(LID, STO, ['11:23', '12:23', '12:53']), row(STO, LID, ['12:05', '13:05', '13:35']),
         why='The buses that go on to Stonava, sídliště Nový svět. They leave Šumbark together with a bus of 402.'))
line('403', 'Petřvald, Březiny – Šumbark – Město – Podlesí every 30 minutes. 409 between Podlesí and Šumbark, točna Petřvaldská is on this line: its buses (16:46, 17:46 and 18:46 from Podlesí, 17:52 and 18:52 back) are the ones between the hourly 403 of the evening. '
     'Simplified: here they go on to and come from Petřvald, Březiny.',
     sim('403', 30, row(BRE, AN, [9]), row(AN, BRE, [16])))
line('404', 'Podlesí – Město – Šumbark every 15 minutes. Simplified: from 17:35 the real line runs every 30 minutes.',
     sim('404', 15, row(AN, LID, [12]), row(LID, AN, [0])))
line('405', 'Podlesí, lesopark – Prostřední Suchá – Šumbark every hour, and the evening buses that turn at the bus station. Simplified: the real 18:36 from Šumbark to the bus station is the 18:44 to lesopark.',
     sim('405', 60, row(LES, SU2, [22]), row(SU2, LES, [44])),
     sim('405 Podlesí', 480, row(AN, SU2, ['18:59', '19:59']), row(SU2, AN, ['19:07', '20:05']), why='The evening buses to and from the bus station.'))
line('410', 'Šumbark – Město – Podlesí – Dolní Datyně every hour, short buses between Podlesí and Dolní Datyně, and one bus in eight hours by Bludovice, pošta. '
     'Simplified: the short buses run every hour at the minutes most real ones keep, and stand for the two buses of 414 (Dolní Datyně 12:40 and 14:40 to Podlesí) too.',
     sim('410', 60, row(DAT, LID, [5], notvia=[POS]), row(LID, DAT, [9], notvia=[POS])),
     sim('410 Podlesí', 60, row(TES, DAT, [12], starts=True), row(DAT, AN, [38]), window=['12:00', '16:00'], why='The short buses between Podlesí and Dolní Datyně.'),
     sim('410 pošta', 480, row(LID, DAT, ['14:12'], via=[POS]), row(DAT, LID, ['15:06'], via=[POS]),
         why='The only service of Havířov, Bludovice, pošta. The way back is the school bus of 7:00, six minutes later so that one bus is enough.'))
line('411', 'Podlesí – Horní Bludovice, Adámek at the real minutes, and the evening bus to Šenov, Lapačka. The 12:21 from Adámek is the real 20:21 and the 12:16.',
     sim('411', 480, row(TES, ADA, ['14:09', '15:05', '16:50', '19:50'], notvia=[LAP]), row(ADA, AN, ['12:21', '14:38', '15:33', '17:21'], starts=True)),
     sim('411 Lapačka', 480, row(TES, LAP, ['18:25']), row(LAP, AN, ['19:05']), why='The evening bus on to Šenov, Lapačka.'))
line('412', 'Podlesí – Město, nemocnice – Šumbark every 30 minutes.',
     sim('412', 30, row(AN, LID, [1]), row(LID, AN, [5])))
line('413', 'Šumbark – Město – Podlesí – Horní Suchá every 30 minutes. Simplified: after 17:42 the real line runs hourly.',
     sim('413', 30, row(PET, KON, [10]), row(KON, PET, [21])))
line('415', 'Podlesí – Město – Šumbark every hour.', sim('415', 60, row(AN, PET, [8]), row(PET, AN, [32])))
line('416', 'Podlesí – Město – Šumbark every 15 minutes. Simplified: from 17:50 the real line runs every 30 minutes.',
     sim('416', 15, row(AN, SU2, [5]), row(SU2, AN, [6])))
line('417', 'Šumbark – Město – Podlesí – Těrlicko every hour, the short buses Podlesí – Těrlicko, and two evening buses on to Hradiště. Simplified: the real buses to Šumbark end at 16:37.',
     sim('417', 60, row(TER, PET, [37]), row(PET, TER, [1]), window=['12:30', '16:45']),
     sim('417 Podlesí', 480, row(TES, TER, ['14:50', '15:50', '19:30'], starts=True), row(TER, AN, ['15:00', '16:00', '19:48']), why='The short buses between Podlesí and Těrlicko.'),
     sim('417 Hradiště', 480, row(PET, HRA, ['17:03', '18:03']), row(HRA, AN, ['17:43', '18:43']), empty(AN, PET, 24),
         why='The only service of Zelené Město – Hradiště on this line. The way back ends at Podlesí.'))
line('418', 'Havířov, Město – Šenov, bytovky – Podlesí every 90 minutes. Simplified: the real bus has a different run almost every time (from Město or Podlesí to bytovky, to Bludovice, or the whole way); they are all parts of this road.',
     sim('418', 90, row(MZS, AN, [15], core_to=BYT, stops_of=[('418', '13:30')], rt=36), row(AN, MZS, [55], core_to=BYT, stops_of=[('418', '14:18')], rt=38), window=['12:00', '19:45']))
line('419', 'Město – Dolní Suchá – Šumbark every hour. Simplified: the real line has seven buses one way and six the other between 12:00 and 20:00, at no fixed minute.',
     sim('419', 60, row(SU2, ODU, [15]), row(ODU, SU2, [50]), window=['12:00', '17:15']))
line('420', 'Podlesí – Těrlicko, Zelené Město three times in the afternoon. Simplified: the real 17:30 turns at Těrlicko, obecní úřad (back at 18:00); here it runs on to Zelené Město.',
     sim('420', 480, row(TES, ZM, ['12:30', '15:10', '17:30'], core_to=TER), row(ZM, AN, ['13:03', '15:38', '17:57'])))
line('421', 'School line Podlesí – Město, Jitřenka – Prostřední Suchá: three rounds an hour apart, 13:41 to 15:59.',
     sim('421', 480, row(AN, PRS, ['13:41', '14:41', '15:41']), row(PRS, AN, ['13:42', '14:42', '15:42'])))
line('434', 'Podlesí – Město – Prostřední Suchá, GLOBUS every hour.', sim('434', 60, row(AN, GLO, [50]), row(GLO, AN, [10])))

c = base(R, title='Havířov', output_html='Havířov.html', jdf=dict(base(R)['jdf']),
         areas=[dict(id='havirov', name='Havířov', prefix='876', kind='mhd', branch='Transdev Slezsko pr. Havířov', depot='provozovna Havířov', fleet=['40', '41', '42'], town=None)],
         regular_not_diversion={'876420': 'the diversion of 13–21 Dec 2026 is over; the regular timetable is modelled'},
         unmodelled={'407': 'night line, 23:45, 3:40 and 3:42.', '408': 'night line, 23:20, 0:15, 1:30 and 2:30.',
                     '409': 'no line of its own: it runs between Podlesí and Šumbark, točna Petřvaldská at the minutes of 403 and is on card 403.',
                     '414': 'no line of its own: three buses on the day. The 12:40 and 14:40 from Dolní Datyně to Podlesí run on 410 Podlesí (12:38 and 14:38), the third is a school bus at 6:57.'})
write(R, c)
