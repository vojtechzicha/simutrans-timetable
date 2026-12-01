"""Writes config.json -> stand_tables: the real lines by stand at Pelhřimov and Pacov bus stations, as tables only (no layout).
Edit here and rerun: python -X utf8 authoring/set_stand_tables.py

Owner, 1 Dec 2026: "can you get the table (only the table) of pelhřimov AN to Pelhřimov sheet and also prepare the same for Pacov?
No need for layout".
- Pelhřimov: the "Lines by stand" table of the bus station plan page (29 Nov 2026, from the IDOS boards in data/raw/idos/2026-11-29/),
  copied as it is.
- Pacov, aut. nádr.: the IDOS board of Mon 7, Sat 5 and Sun 6 Dec 2026 (scripts/01d_idos.py → data/raw/idos/2026-12-01/pacov_*.json).
  The 'Towards' texts are written by hand from each line's destinations and via stops; the departure counts are counted here from
  the raw boards, and every departure must fall in a row (the script stops otherwise).
"""
import collections
import json
import os

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(HOME, 'config.json')
c = json.load(open(P, encoding='utf-8'))

PELHRIMOV = [  # stand, line, towards, departures Mon / Sat / Sun (the plan page's table, 29 Nov 2026)
    ('1', '300', 'Jihlava', '19 / 7 / 7'),
    ('2', '258', 'Svépravice – Želiv', '6 / – / –'),
    ('2', '302', 'Krasíkovice loop', '1 / – / –'),
    ('3', '320', 'Rohozná', '6 / – / –'),
    ('3', '321', 'Vyskytná – Nový Rychnov', '5 / – / –'),
    ('4', '250', 'Humpolec – Havlíčkův Brod', '23 / 6 / 7'),
    ('4', '259', 'Zachotín – Humpolec', '5 / – / –'),
    ('5', '300', 'Kaufland – Pacov', '14 / 7 / 7'),
    ('6', '301', 'Hořepník – Lukavec', '6 / – / –'),
    ('6, 7', '324', 'Pavlov – Horní Cerekev', '1 + 3 / – / –'),
    ('7', '325', 'Horní Cerekev – Horní Ves', '8 / – / –'),
    ('8', '290', 'Častrov – Žirovnice – Počátky', '7 / – / –'),
    ('9', '280', 'Nová Cerekev – Černovice', '10 / – / –'),
    ('10', '281', 'Božejov – Kamenice n. L.', '8 / – / –'),
    ('11', '326', 'Střítež – Žirov', '3 / – / –'),
    ('12', '925', 'Počátky – Žirovnice – Stojčín', '13 / 4 / 4'),
    ('14', '905', 'Kamenice n. L. – Jindřichův Hradec', '13 / 8 / 8'),
    ('15', '401', 'Čechtice – Praha Roztyly', '14 / 7 / 7'),
    ('16', 'ICOM 350410', 'Praha Roztyly', '2 / – / 2'),
    ('16', 'Trado-Bus 760999', 'Jihlava / České Budějovice', '2 / – / 2'),
    ('17', 'MHD 1', 'silo / Starý Pelhřimov', '30 / – / –'),
    ('17', 'MHD 3', 'loop back to the station', '21 / – / –'),
    ('18', 'MHD 2', 'silo / Táborská', '14 / – / –'),
    ('18', 'MHD 4', 'silo / Osvobození', '5 / – / –'),
    ('V', '—', 'set-down only', ''),
]

# Pacov: (IDOS stand or None, licence) -> (stand shown, line shown, towards)
PACOV = {
    ('1', '358300'): ('1', '300', 'Pelhřimov – Jihlava (2 end at Pelhřimov)'),
    ('1', '358304'): ('1', '304', 'Cetoraz – Černovice'),
    ('2', '357270'): ('2', '270', 'Humpolec – Světlá n. Sáz. (5 end at Humpolec)'),
    ('3', '357922'): ('3', '922', 'Tábor'),
    ('3', '358923'): ('3', '923', 'Pojbuky – Rodná'),
    ('4', '100406'): ('4', 'ČSAD Benešov 406', 'Vlašim – Praha Roztyly'),
    ('4', '357305'): ('4', '305', 'Litohošť – Nová Cerekev'),
    ('4', '357865'): ('4', '865', 'Jetřichovská; some on to Lukavec – Čechtice'),
    ('5', '357865'): ('5', '865', 'Pacov railway station'),
    ('5', '100406'): ('5', 'ČSAD Benešov 406', 'Pacov railway station (the end of the trips from Praha)'),
    ('5', '358920'): ('5', '920', 'Černovice – Jindřichův Hradec'),
    ('5', '358304'): ('5', '304', 'Pacov, strojírny (one trip)'),
    ('8', '358920'): ('8', '920', 'Pacov, strojírny / škola (morning trips)'),
    (None, '390904'): ('–', 'BusLine 904', 'Smilovy Hory – Mladá Vožice (no stand on IDOS)'),
    (None, '358300'): ('–', '300', 'Pacov, škola Za branou (one trip, no stand on IDOS)'),
}
RAW = os.path.join(HOME, 'data', 'raw', 'idos', '2026-12-01')
cnt = collections.defaultdict(collections.Counter)
for day in ('mon', 'sat', 'sun'):
    for r in json.load(open(os.path.join(RAW, f'pacov_{day}.json'), encoding='utf-8')):
        key = (r['stand'], r['line'])
        assert key in PACOV, ('Pacov departure in no row', key, r['dt'], r['dest'])
        cnt[key][day] += 1
assert set(cnt) == set(PACOV), ('Pacov row without departures', set(PACOV) - set(cnt))
fmt = lambda n: str(n) if n else '–'
pacov_rows = [(st, ln, tw, ' / '.join(fmt(cnt[k][d]) for d in ('mon', 'sat', 'sun'))) for k, (st, ln, tw) in PACOV.items()]

c['stand_tables'] = [
    dict(id='stands-pelhrimov', stop='Pelhřimov, autobusové nádraží',
         source='IDOS departure boards, Mon 30 Nov, Sat 5 Dec and Sun 6 Dec 2026 (the bus station plan, 29 Nov 2026)',
         rows=[list(r) for r in PELHRIMOV],
         note='VDV line numbers are shortened (300 is 358300). On the one stand 12 Sunday trip, ICOM 350410 runs to Počátky. '
              'One 07:50 MHD 2 trip leaves from stand 1. Stand 13 has no departures.'),
    dict(id='stands-pacov', stop='Pacov, autobusové nádraží',
         source='IDOS departure boards, Mon 7 Dec, Sat 5 Dec and Sun 6 Dec 2026, read on 1 Dec 2026',
         rows=[list(r) for r in pacov_rows],
         note='VDV line numbers are shortened (300 is 358300, 865 is 357865). ČSAD Benešov 406 is licence 100406, BusLine 904 is 390904. '
              'Stands 1–5 and 8 are used; IDOS names no stands 6 and 7. 865 is the Pacov town shuttle between the railway station and '
              'Jetřichovská street (stand 5 towards the station, stand 4 the other way). Of these lines only 300 is on this sheet.'),
]
json.dump(c, open(P, 'w', encoding='utf-8', newline='\r\n'), ensure_ascii=False, indent=1)   # config.json is CRLF (written on Windows)
print('stand_tables written: Pelhřimov', len(PELHRIMOV), 'rows; Pacov', len(pacov_rows), 'rows')
for r in pacov_rows:
    print('  ', r)
