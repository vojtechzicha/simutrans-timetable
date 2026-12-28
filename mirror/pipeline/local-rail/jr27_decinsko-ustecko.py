"""Train cards of Děčínsko · Ústecko (23 Dec 2026): U8 Děčín – Rumburk / Varnsdorf, U28 Děčín – Rumburk with Mikulášovice and Schöna. Shared part, how to build and the checks:
jr27_litomericko.py. Notes: jr27_notes/decinsko-ustecko.md."""
import jr27_litomericko as u

DC, RU, VD, MK, SA = 'Děčín hl. n.', 'Rumburk', 'Varnsdorf', 'Mikulášovice dolní nádraží', 'Schöna'
JE, MV, SB = 'Jedlová', 'Markvartice', 'Sebnitz (Sachs)'
A_081, A_083 = 'Děčín – Česká Kamenice – Rybniště – Rumburk / Varnsdorf', 'Děčín – Bad Schandau – Sebnitz – Mikulášovice – Rumburk'
X = 'crossing with the train the other way'
PH, UL, BS, IMP, A_090 = 'Praha hl. n.', 'Ústí nad Labem hl. n.', 'Bad Schandau', 'important station', 'Praha – Ústí nad Labem – Děčín – Bad Schandau'
JIH, J_OUT, J_IN = 'Praha ONJ - skupina C', 'Vl.01435 PHAjih odj.', 'Vl.01435 PHAjih vj.'  # the depot Praha Jih, as the game names it, and its two places in JR2027 (jr27_ld_north.py)
u.base.DEPOTS.add(JIH)


def dep_out(num, loc):
    return {'raw': (num, loc, PH), 'route': ['DEPOT', PH], 'name': JIH}


def dep_in(num, loc):
    return {'raw': (num, PH, loc), 'route': [PH, 'DEPOT'], 'name': JIH}


DEPOT_TYPES = {(JIH, PH): 'all_off', (PH, JIH): 'all_off'}  # as they stand in the save
FULL_OF = {'r20f': 'r20', 'ex5f': 'ex5'}  # full lines of cards of another sheet: drawn on those cards, no cards of their own
WORKS_R = 'Works: Správa železnic plans buses Krásná Lípa – Rumburk from 11 to 20 October 2027.'
VEH = f"Vehicles: ČD 642 Desiro, one unit of two cars (2027 formation; {u.OBJ['ČD 642']})."


def _legs(by, wd):
    # the way back of U8 Varnsdorf + Rumburk, which no real train runs in the evening: the running times of Os 6651 (5:05), Rumburk 18:55 - Jedlová 19:17 and on at 19:28. So it crosses L4
    # at Rybniště at 19:07 and the 18:35 from Děčín at Jedlová at 19:24; at 19:02 or 19:05 it would meet L4 on the open line
    by['U8 18:55'] = u.joined('U8 18:55', u.part(by['6651'], RU, JE, 14 * 60 - 10), u.part(by['6651'], JE, DC, 14 * 60))


u.MAKE.append(_legs)
LINES = [
    {
        # Between 12:00 and 20:00 five of the seven real trains from Děčín go to Rumburk (12:35, 14:35, 16:35, 17:35, 18:35) and two to Varnsdorf (13:35, 15:35; 11:35 before them). One round of
        # both branches with 3 trains gives each branch four, so Rybniště - Rumburk had 4 trains against 5. Three lines with 4 trains (two plain lines need 4 as well) give every hour its real end
        'id': 'u8', 'name': 'U8', 'area': A_081, 'svc': '4008', 'every': 120, 'terminal': [DC, RU],
        'legs': ['6658', '6661'], 'turns': [10, 10], 'wait_points': {(n, s): X for n in ('6658', '6661') for s in (JE, MV)},
        'real_ends': {(DC, RU): [(DC, RU)], (RU, DC): [(RU, DC)]}, 'not_here': '6662',
        'notes': [
            'Every 2 h from Děčín hl. n. at S:35 and from Rumburk at S:05. The trains at L:35 are U8 Varnsdorf and U8 Varnsdorf + Rumburk, so Děčín – Rybniště has a train every hour.',
            'Single track: the trains cross at Markvartice and at Jedlová.',
            'Turns: 17 min at Rumburk, 1 h 16 min at Děčín. With the other two U8 lines, two tracks are taken at Děčín from :19 to :35 every hour.',
            VEH, u.LEAVE],
        'works': WORKS_R,
        'game': {'new': 'none of its stations is built.'},
    },
    {
        'id': 'u8v', 'name': 'U8 Varnsdorf', 'area': A_081, 'svc': '4008', 'every': 240, 'terminal': [DC, VD],
        'legs': ['26056', '26057'], 'turns': [5, 10], 'wait_points': {(n, s): X for n in ('26056', '26057') for s in (JE, MV)},
        'real_nums': [(DC, VD, '26052 26056'), (VD, DC, '26053 26057')],
        'notes': [
            'Every 4 h from Děčín hl. n. at 3:35, 7:35 and so on, and from Varnsdorf at 1:00, 5:00 and so on. One train. U8 Varnsdorf + Rumburk runs between them.',
            'The trains cross at Markvartice and at Jedlová, where they wait 4 min.',
            'Turns: 7 min at Varnsdorf (real), 1 h 16 min at Děčín.',
            VEH, u.LEAVE],
        'game': {'new': 'none of its stations is built.'},
    },
    {
        'id': 'u8x', 'name': 'U8 Varnsdorf + Rumburk', 'area': A_081, 'svc': '4008', 'every': 480, 'circuit': True, 'terminal': [DC, VD, RU],
        'legs': ['26054', '26055', '6662', 'U8 18:55'], 'turns': [5, 10, 3, 10],
        'wait_points': {(n, s): X for n in ('26054', '26055', '6662', 'U8 18:55') for s in (JE, MV)},
        'real_nums': [(DC, VD, '26050 26054'), (VD, DC, '26051 26055'), (DC, RU, '6662')],
        'notes': [
            'One train, every 8 h: Děčín 13:35 – Varnsdorf 14:53, out 15:00 – Děčín 16:19, out 17:35 – Rumburk 18:51, out 18:55 – Děčín 20:19.',
            'With U8 and U8 Varnsdorf the trains from Děčín go as the real ones do: 13:35 Varnsdorf, 14:35 Rumburk, 15:35 Varnsdorf, 16:35, 17:35 and 18:35 Rumburk.',
            'The 18:55 from Rumburk has no real train: it only brings the unit back. It waits 11 min at Jedlová, where the 18:35 from Děčín comes the other way.',
            'Turns: 7 min at Varnsdorf (real), 4 min at Rumburk, 1 h 16 min at Děčín twice.',
            VEH, u.LEAVE],
        'works': WORKS_R,
        'game': {'new': 'none of its stations is built.'},
    },
    {
        # the real minutes join all four kinds of trains: Rumburk in :27, out :31 to Mikulášovice, back :27, out :31 to Děčín; Děčín in :18, out :40 to Schöna, back :19, out :41 to Rumburk
        'id': 'u28', 'name': 'U28', 'area': A_083, 'svc': '4028', 'every': 120, 'circuit': True, 'terminal': [DC, RU, MK, SA],
        'legs': ['5449', '21042', '21043', '5450', '5266', '5267'], 'turns': [3, 3, 3, 10, 4, 10],
        'wait_points': {('5449', MK): X, ('5450', MK): X, ('5449', SB): 'important station', ('5450', SB): 'important station'},
        'real_ends': {(DC, RU): [(DC, RU)], (RU, DC): [(RU, DC)], (RU, MK): [(RU, MK)], (MK, RU): [(MK, RU)], (DC, SA): [(DC, SA)], (SA, DC): [(SA, DC)]},
        'notes': [
            'Every 2 h Děčín – Bad Schandau – Rumburk, with the short trains Rumburk – Mikulášovice dolní nádraží and Děčín – Schöna between them.',
            'One round as the real minutes join: Děčín S:41 – Rumburk S:27, out S:31 – Mikulášovice S:57, back L:01 – Rumburk L:27, out L:31 – Děčín L:18, out L:40 – Schöna L:56, back S:01 – Děčín S:19. It takes 6 h, so 3 trains.',
            'Šluknov – Rumburk and Děčín – Schöna have a train about every hour.',
            'The trains cross at Mikulášovice dolní nádraží (L:55 – S:00).',
            'Turns: 4 min at Rumburk and Mikulášovice, 5 min at Schöna (all real), 22 min at Děčín.',
            f"Vehicles: DB 642 Desiro, one unit of two cars (2027 formation; {u.OBJ['DB 642']}).", u.LEAVE],
        'works': 'Works: on Mondays until 8 November 2027 (not on 29 March and 17 May) buses run Děčín – Bad Schandau from about 10:30 to 17:00; the trains Děčín – Schöna still run. This card shows the other days.',
        'game': {'new': 'none of its stations is built.'},
    },
    # the full lines of R20 and Ex5 (cards of Trains: long distance, built as far as Ústí nad Labem hl. n.), for when the track goes on to Děčín and Bad Schandau (28 Dec 2026)
    {
        'id': 'r20f', 'name': 'R20', 'area': A_090, 'svc': '20', 'every': 60, 'terminal': [DC], 'types': DEPOT_TYPES,
        'legs': [dep_out('684', J_OUT), {'cut': ('684', PH, DC)}, {'cut': ('693', DC, PH)}, dep_in('695', J_IN)], 'turns': [5, 10, 5, 10],
        'tracks': {(UL, DC): '3/2'},  # as the owner's Ex5/3 Praha - Berlin: 3/2 to the north, 3/1 to the south
        'wait_points': {(n, s): IMP for n in (f'684 {PH} – {DC}', f'693 {DC} – {PH}') for s in ('Kralupy nad Vltavou', 'Lovosice', UL)},
        'real_ends': {(PH, DC): [(PH, DC)], (DC, PH): [(DC, PH)]},
        'notes': [
            'The whole line for when Ústí nad Labem – Děčín is built: every hour Praha – Ústí nad Labem – Děčín. Until then the built part stays.',
            'The same minutes as the built part. 6 trains instead of 5.',
            'In reality two of the eight trains between 12:00 and 20:00 end at Ústí nad Labem.',
            'Turns: 53 min at Děčín.', u.ASIS],
        'game': {'line': '112', 'first': 'Only when the track Ústí nad Labem hl. n. – Děčín is built.'},
    },
    {
        'id': 'ex5f', 'name': 'Ex5', 'area': A_090, 'svc': ['5', None], 'every': 120, 'terminal': [BS], 'types': DEPOT_TYPES,
        'legs': [dep_out('176', J_OUT), {'cut': ('176', PH, BS)}, {'cut': ('383', BS, PH)}, dep_in('173', J_OUT)], 'turns': [5, 10, 5, 10],
        'tracks': {(UL, DC): '3/2'},
        'wait_points': {(f'176 {PH} – {BS}', UL): IMP, (f'383 {BS} – {PH}', UL): IMP},
        'real_ends': {(PH, BS): [(PH, BS)], (BS, PH): [(BS, PH)]},
        'notes': [
            'The line for when Ústí nad Labem – Děčín – Bad Schandau is built: every 2 h Praha – Děčín – Bad Schandau. The real trains go on to Dresden and Berlin.',
            'The same minutes as the built part. 3 trains instead of 2.',
            'Turns: 1 h 18 min at Bad Schandau.', u.ASIS],
        'works': 'Works: on Mondays until 8 November 2027 the real trains end at Děčín.',
        'game': {'line': '47', 'first': 'Only when the track Ústí nad Labem hl. n. – Děčín – Bad Schandau is built.'},
    },
]
LEFT_OUT = {
    'EC Kúty, Břeclav – Bad Schandau: in the minutes of Ex5 at Ústí nad Labem (Trains: long distance)': '174 175 177 250 251',
    'U8: the first and the last train, only Děčín – Česká Kamenice': '6670 6671',
    '453, the night train Bruxelles – Praha: three mornings a week': '453',
    'U28: early and late trains on a part of the line': '6681 6682 6683 6684 21000 21001 5270 5271',
}
NOT_MODELLED = [
    '<b>U8 early and late:</b> Děčín 1:30 – Česká Kamenice and back 3:51.',
    '<b>Night train 453 Bruxelles – Praha:</b> Děčín hl. n. 9:38, Ústí nad Labem hl. n. 10:08, on Tuesday, Thursday and Saturday.',
    '<b>U28 early and late:</b> Dolní Poustevna 4:38 and 5:48 – Rumburk and back 20:40 and 22:27; Děčín 4:34 – Dolní Žleb and back 4:52; Děčín 22:41 – Bad Schandau and back 23:51.',
    '<b>L2 Děčín – Česká Lípa – Liberec, R14 Ústí nad Labem – Liberec, L4 Rumburk – Mladá Boleslav and R22 Kolín – Rumburk:</b> on the Českolipsko page. <b>L7 Liberec – Varnsdorf – Seifhennersdorf:</b> on Liberecko · Frýdlantsko.',
]
SHARED = {
    A_081: ['Děčín hl. n. – Benešov nad Ploučnicí also has L2 and R14: out of Děčín at :42 to :45 and in at :10 most hours. U8 is out at :35 and in at :19.',
            'Rybniště – Rumburk also has L4 and R22, each every 2 h.'],
    A_090: ['Ústí nad Labem hl. n. – Děčín hl. n. also has U1 every hour, U3 every 2 h (Teplicko · Mostecko) and R14 every 2 h (Českolipsko); Děčín – Bad Schandau has U28 every 2 h.'],
    A_083: ['Děčín hl. n. also has U1 every hour and U3 every 2 h (Teplicko · Mostecko), R20 and Ex5 (Trains: long distance).'],
}
INV = {'4008', '4028'}
# the plainer forms of U8, with the values of the lines they replace. Two lines need 2 + 2 trains (each stands 76 min at Děčín), one line for both ends 3
TO_CHECK = ['<b>U8, a plainer form:</b> two lines instead of three, every 120 each, 2 trains each. The card U8 stays as it is. U8 Varnsdorf becomes every 120: from Děčín hl. n. offset 35, Markvartice 56, Jedlová 88; '
            'from Varnsdorf offset 0, Jedlová 28, Markvartice 56. The card U8 Varnsdorf + Rumburk is dropped, and with it the train from Rumburk that no real train matches. The 17:35 from Děčín then runs to Varnsdorf, so Rumburk has one '
            'train less between 12:00 and 20:00 (4 instead of 5). Typed as one line, first to Rumburk and back, then to Varnsdorf and back, with the same values, it needs 3 trains instead of 4.']

if __name__ == '__main__':
    import importlib
    u.main(importlib.import_module('jr27_decinsko-ustecko'), 'decinsko-ustecko')
