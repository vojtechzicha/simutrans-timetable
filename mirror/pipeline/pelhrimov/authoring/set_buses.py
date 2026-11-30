"""The buses of the Pelhřimov sheet (version 7, 30 Nov 2026; owner: "just do your work properly"): types for the buses the VDV live
map shows without a number plate (config.vdv_types, read by scripts/01c_fleet.py), and the owner checks for those choices.
Run after set_texts.py and set_longdistance.py: python -X utf8 authoring/set_buses.py, then scripts/run.py.

The map names every bus by its VDV vehicle number; a ČSAD bus usually also shows a second row with its plate, which 01_live.py pairs.
On Tue 24 Nov 60 of 91 buses were paired with a register entry. The rest are typed here from what is known about them, each with
its reason on the card. Facts used (register of 23 Nov, data/raw/register/2026-11-23/browser_read.json):
- ICOM's Pelhřimov depot has exactly four MHD Pelhřimov buses, all Isuzu Novociti Life in the MHD blue (7J0 8265, 7J0 8266,
  7J8 3720, 1AM U521); the map showed exactly four VDV numbers on MHD lines 1-4 (3-4395, 3-4500, 3-4515, 3-4525).
- 32 of ICOM's Pelhřimov coaches are Setra S 415 LE business in the white-blue paint.
- Every ČSAD AUTOBUSY ČB bus of the Pelhřimov and Humpolec depots (60 paired) is an Iveco Crossway LE LINE in VDV paint, 10,8M, 12M
  or 14,5M. The 181xx numbers follow the type (18101-18106 10,8M, 18123-18124 12M, 18151-18152 14,5M); the 100xx ones do not.
- The 905 buses (5-digit numbers 12xxx) are from ČSAD AUTOBUSY ČB's Jindřichův Hradec depot (brand Busem), not in the register read."""
import json, os
HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(HOME, 'config.json')
c = json.load(open(P, encoding='utf-8'))
MHD_PAINT = 'ICOM, modrá s bílým přechodem (MHD Pelhřimov)'
VDV_PAINT = 'bílá & polep VDV, zelené šipky'
T = {}
for n in ('3-4395', '3-4500', '3-4515', '3-4525'):
    T[n] = dict(type='Isuzu NOVO Citi Life', paint=MHD_PAINT, operator='ICOM transport', depot='Pelhřimov',
                full='Isuzu NOVO Citi Life (by deduction: the map gives no plate)',
                why=('One of the four buses the map showed on MHD 1-4; ICOM has exactly four MHD Pelhřimov buses, all Novociti Life '
                     '(7J0 8265, 7J0 8266, 7J8 3720, 1AM U521). Which VDV number is which plate is not known.'))
for n in ('3-4717', '3-4562'):
    T[n] = dict(type='Setra S 415 LE business', paint='ICOM, bílo-modrá', operator='ICOM transport', depot='Pelhřimov',
                full='Setra S 415 LE business (by deduction: the map gives no plate)',
                why='Ran 350410; 32 of ICOM\'s Pelhřimov coaches are Setra S 415 LE business in white-blue, the type and paint taken.')
T['64-18121'] = dict(type='Iveco Crossway LE LINE 12M', paint=VDV_PAINT, operator='ČSAD AUTOBUSY České Budějovice',
                     full='Iveco Crossway LE LINE 12M (by deduction: the map gives no plate)',
                     why='ČSAD ČB numbers its 181xx buses by type: 18123 and 18124 are 12M, so 18121 is taken as 12M.')
for n in ('64-10002', '64-10006', '64-10007', '64-10009', '64-10022', '64-10023', '64-10024', '64-10045', '64-10050', '64-10069',
          '64-18154', '64-18155', '64-18156', '64-3000', '64-52703', '64-9005'):   # every ČSAD ČB number the map gave no plate for
    T[n] = dict(type='Iveco Crossway LE LINE 12M', paint=VDV_PAINT, operator='ČSAD AUTOBUSY České Budějovice',
                full='Iveco Crossway LE LINE, length not known (12M taken; the map gives no plate)',
                why=('Every ČSAD ČB bus of the Pelhřimov and Humpolec depots is a Crossway LE LINE in VDV paint; its length is not '
                     'known (30 of the 60 paired are 12M, 27 10,8M), so the 12M is taken.'))
for n in ('12057', '12067', '12068', '12089', '12090', '12102', '12104', '12112'):   # every 905 bus seen
    T[n] = dict(type='Iveco Crossway LINE 10,8M', paint='bílá, busem', operator='ČSAD AUTOBUSY České Budějovice', depot='Jindřichův Hradec',
                full='type not known: a Jindřichův Hradec (Busem) bus (Crossway LINE 10,8M in Busem white taken)',
                why=('Ran 905; ČSAD ČB\'s Jindřichův Hradec depot (brand Busem) is not in the register read, so its type is not known. '
                     'The pak\'s ČSAD ČB Busem bus (Crossway LINE 10,8M, white) is taken.'))
c['vdv_types'] = T
c['vdv_types_why'] = ('Buses the VDV live map shows without a plate, typed by deduction (authoring/set_buses.py); the reason is on each bus. '
                      'config.vdv_numbers {VDV number: plate} wins once a plate is known.')
c['owner_checks'] = [
    ['1', 'the four MHD buses seen (3-4395, 3-4500, 3-4515, 3-4525) are taken as the Novociti Life: ICOM has exactly four MHD Pelhřimov '
          'buses, all of that type.', 'none needed unless a plate shows one is another type.'],
    ['4', 'line 4 has no real bus of its own: 3-4500 runs its 14:31 run between trips of 3 via nádraží, so a fifth Novociti Life (ICOM '
          'has four) is needed for it.', 'give 4 no bus and run its circuit with the bus of 3 via nádraží (one line with both).'],
    ['905', 'the Jindřichův Hradec buses on 905 and 905 Nová Včelnice are of unknown type; the Busem Crossway LINE 10,8M is taken.',
            'read the ČSAD ČB Jindřichův Hradec register in your browser for their real types.'],
    ['324', 'the ČSAD ČB buses the map gives no plate for (on this sheet 64-10022 on 324 and 64-10023 on 321 Jankov) '
            'are taken as the Crossway LE LINE 12M.', 'the 10,8M (same paint, shorter).'],
]
json.dump(c, open(P, 'w', encoding='utf-8', newline='\r\n'), ensure_ascii=False, indent=1)   # config.json is CRLF (written on Windows)
print('vdv_types:', len(T), 'buses; owner checks:', len(c['owner_checks']))
