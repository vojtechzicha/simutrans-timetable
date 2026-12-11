import json
REPO='/Users/vojtechzicha/Developer/github-vojtechzicha/simutrans-timetable/'
P=json.load(open('data/derived/plan.json'))
KN={'PHA':'Praha','STC':'Středočeský','JHC':'Jihočeský','PLK':'Plzeňský','KVK':'Karlovarský','ULK':'Ústecký','LBK':'Liberecký','HKK':'Královéhradecký','PAK':'Pardubický','VYS':'Vysočina','JMK':'Jihomoravský','OLK':'Olomoucký','ZLK':'Zlínský','MSK':'Moravskoslezský'}
with open('data/dry-run-lines.tsv','w') as f:
    f.write('kraj\tsheet\tkind\tid\tname\n')
    for i,s in P['S'].items():
        h=f"{KN[s['kraj']]}\t{s['name']}\t"
        for l in s['lines']: f.write(f"{h}line in the national timetable\t{'+'.join(l[0])}\t{l[1]}\n")
        for t in s['trains']: f.write(f"{h}train\t{t[0]}\t{t[1]} trains a workday\n")
        for c in s['cards']: f.write(f"{h}existing card{' (built)' if c[3] else ''}\t{c[0]}#{c[1]}\t{c[2]}\n")
rows=P['rows']; o=[]; w=o.append
w('''# Plan: one set of sheets per kraj

Dry run of 11 Dec 2026, waiting for the owner. Nothing is built or published from it. Every line and train with its sheet:
working folder `pipeline/cr-plan/dry-run-lines.tsv` (scripts beside it).

91 sheets, about 3,900 lines: 30 sheets are designed, one partly, 60 are new with about 2,600 lines to design.

## Rules
- **Region:** an okres or two neighbouring ones; Žďár nad Sázavou and Šumperk are split. A line goes by its licence. In kraje not
  designed yet, a line with 60 % of its stops in another okres goes there.
- **City:** own sheet from 15 lines, trams, trolleybuses and buses together. Counted: lines with 4 or more workday trips, one of them in
  the afternoon. This keeps school lines out; with them counted, Jablonec (14, or 18) and Česká Lípa (14, or 16) would be cities too.
  Praha, Brno and Ostrava have two sheets: rails, buses.
- **Regional buses on a city sheet:** only by the Prague rules (through, pooled, interleaved), decided when that sheet is designed.
- **Trains:** on the regional sheet, one card each. A local train goes where most of its stops are, a Prague S or R line to its outer end,
  a long-distance train to its end away from Praha, or to the region it mainly serves on the way (R8 Přerovsko, R9 Havlíčkobrodsko, R19 Svitavsko).
- **Coaches:** the sheet of the end away from Praha. Those that cross the border are left out (about 175) unless the owner wants them.

## The page
- One look for every sheet, the PID one: sticky line bar, one card per line, search for vehicles.
- The line bar is grouped: trams, trolleybuses, town buses, regional buses, coaches, trains.
- Every card says **built**, **changed** or **not built**, read from the register.
- A train card has two parts when the save has only some of its track: **Full line** (the real train, end to end) and **Built part**
  (the values for the track there is now). Its state is full, partly built or not built.
- The home page is a list of kraje with their sheets, and how much of each is built.

## The sheets
"Built" counts the cards ticked in the game. Train counts for new sheets are rough.
''')
for k,n in KN.items():
    R=[r for r in rows if r[0]==k]
    w(f'\n### {n}: {len(R)} sheets\n\n| Sheet | Lines | of them coaches | Trains | Cards now | Built | State |\n|---|---:|---:|---:|---:|---|---|')
    for r in R: w(f"| {r[1]} | {r[2]} | {r[3] if r[8]!='have' else '–'} | {r[4]} | {r[5]+r[6]} | {r[7] if r[5]+r[6] else '–'} | {dict(have='designed',part='partly',new='new')[r[8]]} |")
w('''
## Outside 35–60 lines
55 of the 67 regional sheets have 35–60 lines (33 have 40–50). The other twelve stay as they are for now:
- Designed already, so a new cut only moves cards: Benešovsko 63, Novojičínsko 63, Kolínsko 32, Kutnohorsko 33, Nymbursko 31.
- Large: Plzeň-sever · Rokycansko 67, Českobudějovicko 64. They shrink when Plzeň and České Budějovice take their regional lines.
- Small, with no small neighbour in the kraj: Sokolovsko 30, Velkomeziříčsko · Bystřicko 30, Zábřežsko · Mohelnicko 31, Vyškovsko 33,
  Pardubicko 34.

## What was checked
- All 1,407 existing cards have one new sheet. Of 456 built marks, only Prague bus 376 has no card, and its card was gone before.
- 8,551 of the 8,553 trains of an ordinary workday have a sheet (the other two are Praha-Radotín – Praha-Smíchov). Ten numbered regional
  lines sit in another kraj than the one that orders them; all ten cross the border.
- No licence is on two sheets.
- On the Moravian-Silesian sheets 82 timetable lines have no card. 70 are named somewhere on those sheets, mostly as not modelled (not read one by
  one); 12 are not named at all, eight of them in Ostrava. To look at when those sheets move.

## Known gaps
- About 220 lines have no timetable from 13 Dec in the national export of 9 Dec (Brno city, Jindřichův Hradec, part of Liberec). The old
  one was counted; design them from a newer export.
- Vehicles: live maps are known for PID, ODIS and Vysočina. The other kraje were not looked into yet, and the vehicle records site
  refuses scripts. New liveries need objects from the fleet desk.
- The 14–17 Dec vehicle poll and the 18 and 21 Dec changes write to the PID and Prague sheets, so those move after 21 Dec.

## Order of work
1. Three pilots for approval, one per type: **Benešovsko** (regional, mostly built: town buses, 10 trains), **Olomouc** (city),
   **Svitavsko** (new region with no vehicle source known: town buses, a coach, trains built only in part).
2. The kraj home page.
3. The designed sheets move to the new structure, built marks included.
4. New sheets, one kraj at a time: a designer, a verifier per sheet, then a cross-verifier per kraj (a line on two sheets, a stop on none,
   a bus used twice, trains at the kraj border) and one at the end for the whole country.
''')
open(REPO+'kb/plan-per-kraj.md','w').write('\n'.join(o)+'\n')
