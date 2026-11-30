"""ICOM's long-distance line 350410 Počátky – Pelhřimov – Praha on the Pelhřimov sheet (owner, 30 Nov 2026: "add to the sheet").
Writes its own area (config.areas 'icom'), reads the licence into it (config.jdf.extra_lics) under its full licence number
(config.jdf.line_numbers), and, once data/derived/reading.json has it, the line design and card note. The page texts naming it are
in set_texts.py. Run after set_texts.py: python -X utf8 authoring/set_longdistance.py, then scripts/run.py (the first time:
02_timetable and 03_read, this again, then the rest).
Reading (JDF version of 1 Jul 2026; IDOS boards of Mon 30 Nov and Sun 6 Dec): on workdays all four trips start and end at Pelhřimov
(stand 16); Počátky is served on Sundays only (trips 11, 14, 17, 18)."""
import json, os
HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(HOME, 'config.json')
c = json.load(open(P, encoding='utf-8'))
LIC = '350410'
area = dict(id='icom', name='ICOM long-distance line', prefix='NONE', kind='regional', ic='46346040', operator='ICOM transport',
            operator_short='ICOM', branch='ICOM transport, provozovna Pelhřimov', depot='provozovna Pelhřimov', fleet=[],
            licences='Licence 350410')
c['areas'] = [a for a in c['areas'] if a['id'] != 'icom'] + [area]
c['jdf']['extra_lics'][LIC] = 'icom'
c['jdf']['line_numbers'][LIC] = LIC
c['jdf']['why'] = c['jdf']['why'].replace(
    'Not here: 358401 (PID 401, on the PID Benešovsko sheet) and the long-distance lines to Praha 350410 and 350804.',
    'ICOM\'s long-distance line 350410 (Počátky – Pelhřimov – Praha) is its own area, numbered 350410 (owner, 30 Nov 2026). Not here: 358401 '
    '(PID 401, on the PID Benešovsko sheet) and the other long-distance line to Praha, 350804.')

RP = os.path.join(HOME, 'data', 'derived', 'reading.json')
R = json.load(open(RP, encoding='utf-8')) if os.path.exists(RP) else {}
if LIC in R:
    AN, ROZ, HUM = 'Pelhřimov, autobusové nádraží', 'Praha, Roztyly', 'Humpolec, autobusové nádraží'
    stops = {s for r in R[LIC]['rows'] for s in r['stops']}
    assert {AN, ROZ, HUM} <= stops, stops
    # one bus, two round trips a day (5:55 / 8:15 and 13:05 / 16:10 on the vehicle day): every 480 at the afternoon pair; the window
    # holds both afternoon trips, which are 3 h apart
    c['lines'][LIC] = dict(core=[AN, HUM, ROZ], anchor='15:00', sim=[dict(name=LIC, every=480, window=['13:00', '18:00'], legs=[
        dict(fr=AN, to=ROZ, at=['13:05']), dict(fr=ROZ, to=AN, at=['16:10'])])],
      note=("ICOM transport's long-distance line Pelhřimov – Humpolec – motorway D1 – Praha, Roztyly (licence 350410, Počátky – Pelhřimov – Praha; "
            "on workdays all four trips start and end at Pelhřimov, Počátky is served on Sundays only). Pelhřimov → Praha 5:55 and 13:05, Praha → "
            "Pelhřimov 8:15 and 16:10, 90 min, one bus doing both round trips (on the VDV live map 3-4717 ran all four on Tue 24 Nov, 5:31–18:04). "
            "Every 480 at the afternoon pair (13:05 out, 16:10 back, both exact); the morning pair is 50 and 5 min off its repeat (5:05 / 8:10). "
            "Stops as the trips run: hotel REKREA and Pražská in Pelhřimov, Humpolec Poliklinika and bus station, Loket u Čechtic motorest. "
            "Real stand 16 at the Pelhřimov bus station, which has no stand in the game plan. Bus: Setra S 415 LE business in ICOM white-blue "
            "(32 of ICOM's Pelhřimov coaches are this type; the live map gives 3-4717 no plate), pak object "
            "VZ-VDV-Setra_S_415_LE_business-icom-Setra_S_415_LE_business (VZ-VDV-bus, shown as ICOM, bílo-modrá)."))
json.dump(c, open(P, 'w', encoding='utf-8', newline='\r\n'), ensure_ascii=False, indent=1)   # config.json is CRLF (written on Windows)
print('350410 area written;', 'line set' if LIC in R else 'not read yet: run 02_timetable and 03_read, then this again')
