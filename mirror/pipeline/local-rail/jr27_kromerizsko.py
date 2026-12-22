"""Train cards of Kroměřížsko (22 Dec 2026): S4 Kojetín – Rožnov pod Radhoštěm, S43 Kroměříž – Bystřice pod Hostýnem, S43 Zborovice (with the part
the save has now). Shared part and how to build: jr27_zlinsko.py. Notes: jr27_notes/kromerizsko.md."""
import jr27_zlinsko as z

base = z.base
KO, KM, SID, HU, HO, BY, VM, RO, ZB, BR = ('Kojetín', z.KM, z.SID, 'Hulín', 'Holešov', z.BYP, 'Valašské Meziříčí', 'Rožnov pod Radhoštěm', 'Zborovice', 'Branky na Moravě')
A_S4, A_S43 = 'Kojetín – Kroměříž – Bystřice pod Hostýnem – Rožnov pod Radhoštěm', 'Kroměříž – Bystřice pod Hostýnem / Zborovice'
LEAVE = 'Leave up to: 30 min on every timed entry.'
S43, S43Z = 'S43', 'S43 Zborovice'

LINES = [
    {
        'id': 'z-s4', 'name': 'S4', 'area': A_S4, 'svc': '7204', 'every': 60,
        'rep_out': '3927', 'rep_in': '3932', 'turns': [4, 5],  # Rožnov: in :55, out :59; Kojetín: in :54, out :03
        'terminal': [RO, KO], 'arrive': {RO: ['2'], KO: ['1j at 5195,3116', '2 at 5191,3117']},  # the save's own shunts: in on one track, out on another
        'tracks': {(HU, 'Třebětice'): '7', (RO, 'Zubří'): '1', (KO, 'Bezměrov'): '1j at 5195,3117', (KM, 'Postoupky'): '4'},
        'wait_points': {('out', BR): 'crossing with the train to Kojetín', ('in', BR): 'crossing with the train to Rožnov pod Radhoštěm',
                        ('out', HO): 'crossing with S43 to Kroměříž', ('in', HO): 'crossing with S43 to Bystřice pod Hostýnem'},
        'notes': [
            'Every hour from Kojetín at :03 and from Rožnov pod Radhoštěm at :59.',
            'Single track. The trains cross each other at Hulín (9 min both ways), Bystřice pod Hostýnem (6 and 8 min) and Branky na Moravě, and S43 at Holešov.',
            'Turns: 4 min at Rožnov pod Radhoštěm, 9 min at Kojetín (both real). At both ends the train comes in on one track and leaves from another, as your line does now: the arrival entries are All off without a timetable.',
            'Valašské Meziříčí – Rožnov pod Radhoštěm is shared with S42 (Vsetínsko · Valašsko).',
            'Tracks: Kroměříž 4 both ways, because S43 stands on 3 when S4 comes back; Hulín 7 towards Rožnov (your waypoint lies on it), 6 towards Kojetín; Valašské Meziříčí 6 towards Rožnov, 2 at 5761,2955 towards Kojetín.',
            f"Vehicles: ČD 844 RegioShark, one unit (2026 formation; {z.OBJ['844']}).", 'Leave up to: automatic.'],
        'game': {'line': 2400, 'waypoints_out': [5], 'extra': [
            'entry 21 (the waypoint at Rožnov) stays',
            'Kunovice-Loučka, Police u Valašského Meziříčí and Branky na Moravě are not in your save: build them. Branky needs two platform tracks: your passing loop at 5684,3052 is on this stretch']},
    },
    {
        'id': 'z-s43', 'name': S43, 'area': A_S43, 'svc': 'none', 'every': 120,
        'legs': ['S43 out', 'S43 back'], 'turns': [4, 10], 'A': KM, 'B': BY, 'circuit': True, 'terminal': [BY],
        'real_nums': [(KM, BY, '3941 3943 3947 3949 3953'), (BY, KM, '3946 3950 3954')],
        'wait_points': {},
        'notes': [
            f'Every 2 h from Kroměříž at S:48 and from Bystřice pod Hostýnem at L:31. {S43Z} runs the other hours and S4 every hour, so Kroměříž – Bystřice has two trains an hour each way.',
            'Turns: 4 min at Bystřice pod Hostýnem (real), 33 min at Kroměříž, most of it on the siding as in your save.',
            'It waits at Hulín, 8 min towards Bystřice and 13 min towards Kroměříž, and crosses the other S43 there.',
            'Trains 2 → 1: until now the train stood 64 min at Bystřice. The real train goes back after 4 min.',
            f"Vehicles: ČD 814 RegioNova, one unit (2026 formation), as in the save ({z.OBJ['814']}).", LEAVE],
        'stay': {(KM, f'towards {BY}'): 'from the siding, {}'},
        'game': {'line': 2623},
    },
    {
        'id': 'z-s43z', 'name': S43Z, 'area': A_S43, 'svc': 'none', 'every': 120, 'A': KM, 'B': f'{ZB} / {BY}', 'circuit': True,
        'legs': ['S43Z out', '13914', 'S43Z back'], 'turns': [3, 4, 10], 'terminal': [BY, ZB],
        'real_nums': [(KM, ZB, '13901 13905 13911 13913 13917'), (ZB, BY, '13912 13914'), (KM, BY, '3955 3957'), (BY, KM, '3942 3948 3952 3956 3958')],
        'tracks': {(KM, 'Kroměříž-Oskol'): '5'},  # your platform signs: N1A Zborovice, N2V arrivals from Zborovice and Bystřice pod Hostýnem
        'wait_points': {('13914', KM): 'reverses'},
        'notes': [
            f'Kroměříž S:43 – Zborovice – Kroměříž L:45 – Bystřice pod Hostýnem, back from Bystřice at S:31. One 4-hour round, 2 trains.',
            'The real afternoon trains to Zborovice leave Kroměříž at 12:19, 14:43 and 18:42 and come back at 13:12, 15:13 and 19:12. The game also runs the 16:43 and the 17:13.',
            'Turns: 3 min at Zborovice, 4 min at Bystřice pod Hostýnem (both real), 1 h 31 min at Kroměříž, on the siding.',
            'Kroměříž – Zborovice is not built: your track ends at 5294,3203, just outside Kroměříž. Until it is there, use the Built part.',
            'Tracks: Kroměříž 5 to Zborovice, 3 from Zborovice to Bystřice, as on your platform signs.',
            f"Vehicles: ČD 814 RegioNova, one unit (2026 formation), as in the save ({z.OBJ['814']}).", LEAVE],
        'stay': {(KM, f'towards {ZB}'): 'from the siding, {}'},
        'game': {'line': '2413 typed', 'after': 'Build the track and the seven stations Kroměříž-Oskol – Zborovice first. This list starts from the Built part.'},
    },
    {
        'id': 'z-s43z-built', 'name': f'{S43Z} (built part)', 'area': A_S43, 'svc': 'none', 'every': 120,
        'legs': ['S43Z cut', 'S43Z back'], 'turns': [4, 10], 'A': KM, 'B': BY, 'circuit': True, 'terminal': [BY],
        'real_nums': [(KM, BY, '13912 13914 3955 3957'), (BY, KM, '3942 3948 3952 3956 3958')],
        'temporary': 'built part', 'same_vehicles_as': S43Z, 'wait_points': {},
        'notes': [
            'The part your save has: Kroměříž – Bystřice pod Hostýnem every 2 h, from Kroměříž at L:45 and from Bystřice at S:31.',
            'Turns: 4 min at Bystřice pod Hostýnem (real), 33 min at Kroměříž, most of it on the siding. One train: until now two, with 64 min at Bystřice.',
            f"Vehicles: ČD 814 RegioNova, one unit (2026 formation), as in the save ({z.OBJ['814']}).", LEAVE],
        'stay': {(KM, f'towards {BY}'): 'from the siding, {}'},
        'game': {'line': 2413},
    },
]


def prepare(x):
    z.typed(x['z-s43z-built'], 2413, '2413 typed', 'Os303/3 with the Built part typed')


LEFT_OUT = {
    'S4: short trains Kroměříž – Kojetín and back, early and late': '3980 3982 3983 3984 3986',
    'S4: early trains from Kroměříž, Osíčko and Valašské Meziříčí, and trains that end at Kroměříž or Valašské Meziříčí': '3900 3901 3902 3905 3906 3907 3911 3934 3935 3937 3938 3939',
    'S43: short trains Kroměříž – Hulín, Hulín – Bystřice, to and from Holešov, and Bystřice 11:01 – Kojetín': '3944 3945 3960 3961 3962 3964 3965 3966 3967 3968 3969 3981',
    'S43: Bystřice 7:31 – Kroměříž – Zborovice': '13907',
    'S43 Zborovice: trains Zborovice – Kroměříž and Hulín that do not go on to Bystřice': '13902 13906 13908 13918',
}
NOT_MODELLED = [
    '<b>S4 Kroměříž – Kojetín:</b> short trains, Kroměříž 4:02, 4:33, 20:42 and 22:42, Kojetín 23:24.',
    '<b>S4 early and late:</b> Kroměříž 4:13, 5:48 and 6:24, Osíčko 3:49, Valašské Meziříčí 3:51; Kojetín 8:03, 20:04, 21:03 and 22:05 only to Valašské Meziříčí; Rožnov 4:30, 18:59 and 22:21 only to Kroměříž. In the game every train runs through.',
    '<b>S43 Kroměříž – Hulín:</b> Kroměříž 0:15, 11:45 and 18:45, Hulín 0:30, 10:07, 13:04 and 20:04, Kojetín 4:20.',
    '<b>S43 other:</b> Hulín 10:04 – Bystřice, Kroměříž 19:45 – Holešov, Holešov 21:45 – Kroměříž, Bystřice 11:01 – Kojetín.',
    '<b>S43 Zborovice:</b> Zborovice 4:45 and 19:12 only to Kroměříž, 7:07 and 9:12 only to Hulín; Bystřice 7:31 – Zborovice.',
    '<b>Sp8 Brno – Kroměříž – Valašské Meziříčí – Frenštát pod Radhoštěm:</b> Saturdays only (Brno 7:38). Your Sp303 has no trains: nothing to type.',
    '<b>S1 and S11 Kroměříž / Hulín – Zlín:</b> one afternoon train, Vizovice 17:49 – Hulín 18:57 (Zlínsko).',
    '<b>Other trains at Hulín, Záhlinice and Břest:</b> S9 and Ex4 on Břeclavsko · Hodonínsko, LE Bratislava on Brno-venkov, R18 on Uherskohradišťsko, R13 Brno – Olomouc on Olomoucko.',
    '<b>Other trains at Chropyně and Kojetín:</b> M2 Vyškov (Přerov – Kojetín – Nezamyslice / Vyškov) on Přerovsko, R8 on Trains: long distance.',
]
SHARED = {
    A_S4: ['From Kroměříž towards Bystřice pod Hostýnem S4 leaves at :17 every hour, S43 at S:48, S43 Zborovice at L:45. From Bystřice towards Kroměříž S4 leaves at :01 every hour, S43 at L:31, S43 Zborovice at S:31.'],
    A_S43: ['In reality three trains run S43. Here too: one on S43, two on S43 Zborovice.'],
}
INV = {'7204', '7243'}

if __name__ == '__main__':
    import jr27_kromerizsko as me
    z.main(me, 'kromerizsko')
