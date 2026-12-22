"""The coaches the national plan left out of the Královéhradecký pages -> data/hradecko-jicinsko_coaches.json and data/trutnovsko_coaches.json
{cards: {card id: card}, left, point}, in the form of data/karvinsko_coaches.json; adapters/coaches.py draws them (["%coaches", "c-000115", {"data": "hradecko-jicinsko_coaches"}]).
python3 -I kraj/hkk_coaches.py, then python3 -I kraj/coach_check.py   (22 Dec 2026; reader, rules and card of karvinsko_coaches.py, see NEW there)
data/coach_records.txt takes a coach out here too (see "Records" there); this file always holds the new state, so join it to a page only when the script says that none is left to read.
Labels are whole licences, as those pages name their coaches (169223, 610001). 000115, 000123: the coordinator's list. 000190, 000464: Praha: buses sends them to Hradecko · Jičínsko. 169221 and 790803 run at weekends and on Friday: read on Sunday, the one day with as many coaches out as back."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import karvinsko_coaches as K
NONE = K.SUSPENDED
PAGES = {
    'hradecko-jicinsko': dict(cards=[
        dict(lic='000115', label='000115', a='Hradec Králové', z='Olomouc', A=['10:30'], Z=['2:40'], op='ITC Univers Trans', route='Hradec Králové – Praha – Lvov – Turka', ride=K.NORIDE),
        dict(lic='000123', label='000123', a='Hradec Králové', z='Ostrava', A=['11:00'], Z=['12:10'], op='FORTUNA TOUR', route='Hradec Králové – Praha – Lvov – Dolina', ride=K.NORIDE),
        dict(lic='000190', label='000190', a='Hradec Králové', z='Praha', A=['12:05'], Z=['10:00'], op='Vilartrans', route='Praha – Hradec Králové – Cherson', ride=K.NORIDE),
        dict(lic='000464', label='000464', a='Hradec Králové', z='Praha', A=['21:10'], Z=['15:40'], op='Fox Trans Lys', route='Praha – Hradec Králové – Lvov – Ivano-Frankovsk', ride=K.NORIDE)],
        left={'000245': ('Praha – Hradec Králové – Wrocław – Cherson', NONE), '000478': ('Praha – Hradec Králové – Charkov', NONE)}),
    'trutnovsko': dict(cards=[
        dict(lic='169221', label='169221', a='Špindlerův Mlýn', z='Praha', A=['13:30', '16:35'], Z=['10:35', '14:45'], op='Michal Pelc', route='Praha – Mladá Boleslav – Jičín – Vrchlabí – Špindlerův Mlýn', whole=True, day=6,
             days='Sundays; on Fridays one from Praha, at 16:30 to Vrchlabí, and none back', known={'A': {6: ['13:30', '17:00']}, 'Z': {4: ['16:30'], 6: ['10:35', '14:45']}},
             tail='The real 14:45 from Praha ends at Vrchlabí and the 17:00 to Praha starts there; here both run to and from Špindlerův Mlýn.'),
        dict(lic='790803', label='790803', a='Malá Úpa', z='Praha', A=['13:00', '16:25'], Z=['8:00', '13:00'], op='H.F. TOUR', route='Praha – Trutnov – Pec pod Sněžkou – Malá Úpa', whole=True, day=6,
             days='Sundays, and Fridays and Saturdays at other times', known={'A': {4: ['16:00'], 5: ['10:30', '16:00', '16:20'], 6: ['13:00', '17:00']}, 'Z': {4: ['12:25', '16:45'], 5: ['10:30', '8:00'], 6: ['13:00', '8:00']}},
             tail='The real 13:00 from Praha ends at Pec pod Sněžkou and the 17:00 to Praha starts there; here both run to and from Malá Úpa. The real 8:00 does not stop at Hradec Králové and Dvůr Králové.')],
        left={'690110': ('Praha – Jičín – Vrchlabí – Špindlerův Mlýn', 'it runs on Saturdays only'), '690531': ('Pardubice – Hradec Králové – Nová Paka – Vrchlabí – Špindlerův Mlýn', 'it runs on Sundays only')}),
}
K.PICK2.update({'000115': (K.LIONS, K.WHITE), '000123': (K.TOURISMO, K.WHITE), '000190': (K.TOURLINER, K.WHITE), '000464': (K.SETRA, K.SILVER), '169221': (K.TOURISMO, K.WHITE), '790803': (K.LIONS, K.WHITE)})
if __name__ == '__main__':
    L = {c['lic'] for p in PAGES.values() for c in p['cards']}; K.load(L, K.NEWX)
    for l in L: K.newline(l)
    for name, p in PAGES.items():
        for c in p['cards']: c['new'] = True
        C, lf, unread = K.state(p['cards'], p['left']); K.write(name + '_coaches', C, lf, {}); K.show(C)
        print(name, len(C), 'cards; left out for want of a record:', [k for k in lf if K.gone(k)] or 'none', '| not read yet (data/coach_records.txt), so not for the page:', ' '.join(unread) or 'none')
