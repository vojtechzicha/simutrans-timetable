"""Train cards of Prostějovsko, okres Prostějov (22 Dec 2026): M44, M10 Prostějov. Shared part: jr27_olk.py. Notes: jr27_notes/prostejovsko.md."""
import jr27_olk as k
from jr27_olk import AUTO, LEAVE

PV, KS, PT, KO, DZ, OL = 'Prostějov hl. n.', 'Kostelec na Hané', 'Ptení', 'Konice', 'Dzbel', 'Olomouc hl. n.'
A_M44 = 'Prostějov – Konice – Dzbel'
A_M10 = 'Olomouc – Prostějov'

LINES = [
    {
        'id': 'lm44', 'name': 'M44', 'area': A_M44, 'svc': '7144', 'every': 60, 'terminal': [PV, DZ],
        'rep_out': '24716', 'rep_in': '24719', 'tracks': {(PV, 'Prostějov místní nádraží'): '2', (KS, 'Lutotín'): '2 at 4977,2923', (KS, 'Prostějov místní nádraží'): '2 at 4977,2923'},
        'wait_points': {('out', PT): 'crossing with the train to Prostějov', ('in', PT): 'crossing with the train to Dzbel'},
        'notes': ['Every hour from Prostějov at :05 and from Dzbel at :05, as in reality in the afternoon (Prostějov 13:05 – 17:05, Dzbel 14:05 – 18:05).',
                  'Single track: the trains cross at Ptení every hour (:28 – :31).',
                  'Turns: 11 min at Dzbel, 12 min at Prostějov.',
                  'To build: Kostelec na Hané – Dzbel (Lutotín, Zdětín u Prostějova, Ptení, Stražisko, Čunín, Křemenec, Konice, Jesenec, Dzbel), with two tracks at Ptení.',
                  'No built part: a train that turns at Kostelec na Hané would stand there while M41 crosses and waits.',
                  'Tracks: Prostějov hl. n. 2, because M41 stands on 1s; Kostelec na Hané 2 (at 4977,2923), because M41 waits on 3.',
                  'Vehicles: ČD 814 RegioNova, two cars: 814 + 914 (2026 formation).', AUTO],
        'game': {'new': 'your Os306 [M44] Prostějov hl.n. - Dzbel is a placeholder without times or trains: use it when the track reaches Dzbel.'},
    },
    {
        'id': 'lm10p', 'name': 'M10 Prostějov', 'area': A_M10, 'svc': '7110', 'every': 120, 'cat': 'Sp', 'min_turn': 5, 'terminal': [OL, PV],
        'rep_out': '2453', 'rep_in': '2454', 'wait_points': {}, 'tracks': {(OL, PV): '5', (PV, OL): '3'},
        'notes': ['Sp every 2 h from Olomouc at S:06 and from Prostějov at L:36, non-stop.',
                  'In reality in the afternoon only: Prostějov 13:36, 15:36 and 17:36, Olomouc 14:06 and 16:06 (on Fridays also 18:06).',
                  'From 11 August to 30 November 2027 Olomouc – Blatec is closed and buses replace the trains there; the card keeps the regular timetable.',
                  'Turns: 1 h 12 min at Prostějov, 13 min at Olomouc. One train.',
                  'Tracks: Olomouc 5 (R12 from Brno comes in there at S:53), Prostějov 3.',
                  'Vehicles: ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2, as in the save.', LEAVE],
        'game': {'line': 1480},
    },
]
LEFT_OUT = {'M10: Sp Nezamyslice 7:12 – Olomouc (one train a day)': '2450'}
NOT_MODELLED = [
    '<b>M10:</b> Sp Nezamyslice 7:12 – Olomouc, one train a day.',
    '<b>Dzbel – Chornice – Česká Třebová:</b> trains only at weekends.',
    '<b>M44:</b> the early and late trains (Prostějov 4:35, 5:30, 6:33, 22:30; Dzbel 4:35, 5:30, 6:30, 12:39) run in the slots of the line.',
]
SHARED = {
    A_M44: ['M44 shares Prostějov – Kostelec na Hané with M41 (Olomoucko). From Prostějov: M44 at :05, M41 at S:26. From Kostelec to Prostějov: M44 at :43, M41 at L:53.'],
    A_M10: ['Olomouc – Prostějov also has M1 every hour (Šumpersko · Jesenicko) and R12 every 2 h (Zábřežsko · Mohelnicko).'],
}
INV = {'7144', '7110'}
GONE = {'lm44-built': 'no built part: a train that turns at Kostelec na Hané would be in the way of M41'}

WORKS = ('<b>Works in 2027.</b> Olomouc – Blatec is closed from 11 August to 30 November: buses for M1, M10 Prostějov and R12. Ptení – Dzbel is closed from 1 to 29 October: buses for M44. The cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_prostejovsko as me
    k.main(me, 'prostejovsko')
