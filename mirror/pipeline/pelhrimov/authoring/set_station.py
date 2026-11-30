"""Writes config.json -> bus_station: the Simutrans build of Pelhřimov, autobusové nádraží (stand bays, fork feature) and the
stand of every Simutrans line there. Edit here and rerun: python -X utf8 authoring/set_station.py

Owner, 29 Nov 2026: "research Pelhřimov autobusové nádraží - what is the platform layout and which line departs from which?", then
"have the non-prague asset session draw the assets ... as compact as possible", "make sure it looks like the pelhřimov autobusove
nadrazi", "you are free to design fork changes ... design for the best", waiting bays "2 is a must", and option C ("if bus is in
stand, it waits and other go around it").
Stands per real line: IDOS departure boards of Mon 30 Nov, Sat 5 Dec, Sun 6 Dec 2026 (data/raw/idos/2026-11-29/). The bays are laid
out by the side each line comes from (a stand bay takes a bus arriving in its own direction), so a real stand number can sit on
another place than in the real station; the numbers are typed in the game. Checked in the engine session's harness with the real
lines, sides and minutes (variant K)."""
import json, os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'config.json')
c = json.load(open(P, encoding='utf-8'))

# rows north -> south; lane A two-way (west kerb southbound, east kerb northbound); lane B one-way southbound
# (west kerb stands, east kerb waiting bays)
LANE_A_WEST = ['18a', '18', '17a', '17', '5', '6', '3']
LANE_A_EAST = ['3', '6', '7', '8', '10', '12', '14']
LANE_B_WEST = ['15', '4a', '11', '1', '4', '2', '9']

def where(stand, side):
    if side == 'A-west': return f'lane A west kerb, tile {LANE_A_WEST.index(stand) + 1} from the north (southbound)'
    if side == 'A-east': return f'lane A east kerb, tile {LANE_A_EAST.index(stand) + 1} from the north (northbound)'
    return f'lane B, tile {LANE_B_WEST.index(stand) + 1} from the north (southbound)'

# Simutrans line -> (stand label, bay side, waits in a lane B waiting bay first)
SIM = {
    '250': ('4', 'B', True), '250 Humpolec': ('4', 'B', True), '259': ('4a', 'B', False),
    '258': ('2', 'B', True), '302': ('2', 'B', True),
    '280 Černovice': ('9', 'B', True), '280 Nová Cerekev': ('9', 'B', True),
    '281 Kamenice': ('10', 'A-east', True), '281 Libkova Voda': ('10', 'A-east', True),
    '290': ('8', 'A-east', False), '300 Jihlava': ('1', 'B', False), '300 Pacov': ('5', 'A-west', False),
    '301': ('6', 'A-west', False), '320': ('3', 'A-west', False), '321': ('3', 'A-east', False),
    '324': ('6', 'A-east', False), '325': ('7', 'A-east', False), '326': ('11', 'B', False),
    '925': ('12', 'A-east', False), '905': ('14', 'A-east', False),
    '1': ('17', 'A-west', False), '2': ('18', 'A-west', False), '3 via nádraží': ('17a', 'A-west', False),
    '3 via Pod Floriánem': ('17a', 'A-west', False), '4': ('18a', 'A-west', False),
}
c['bus_station'] = dict(
    stop='Pelhřimov, autobusové nádraží',
    lane_a_west=LANE_A_WEST, lane_a_east=LANE_A_EAST, lane_b_west=LANE_B_WEST,
    sim={k: dict(stand=v[0], bay=where(v[0], v[1]), hold=v[2]) for k, v in SIM.items()},
    hold_before=10,
    town_lines=['1', '2', '3 via nádraží', '3 via Pod Floriánem', '4'],
    objects=dict(lane_a='VZ-BusStations-ICOM1-Stands', lane_b='VZ-BusStations-ICOM1-StandWait (layout with the stand on the west kerb)',
                 building='VZ-BusStations-ICOM1-Building', island='VZ-BusStations-ICOM1-Island (optional, not used: least space)',
                 package='VZ-BusStations-road'),
    engine='fork e68afcf or later (stand bays, waiting bays, pull-out past a standing bus)',
    real_stands_source='IDOS departure boards, Mon 30 Nov, Sat 5 Dec and Sun 6 Dec 2026',
    unused={'15': 'PID 401 (Praha), on the PID Benešovsko sheet', '16': 'long-distance ICOM 350410 (on this sheet since v5, no stand in the plan) and Trado-Bus 760999 (not on this sheet)',
            '13': 'no departures'},
)
json.dump(c, open(P, 'w', encoding='utf-8', newline='\r\n'), ensure_ascii=False, indent=1)   # config.json is CRLF (written on Windows)
print('bus_station written:', len(SIM), 'Simutrans lines')
