import json,collections,os
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
inv=json.load(open(f'{BASE}/data/derived/inventory2.json'))
PFX={'10':'PHA','11':'PHA','19':'PHA'}
for a,b in (('20 21 22 23 24 25 26 27 28 29 30 31','STC'),('32 33 34 36 37 38 39','JHC'),('40 43 44 45 46 47 49','PLK'),('41 42 48','KVK'),('51 52 55 56 57 58 59','ULK'),('50 53 54 67','LBK'),('61 63 64 66 69','HKK'),('62 65 68 70','PAK'),('35 60 76 79 84','VYS'),('71 72 73 74 75','JMK'),('78 89 92 93 95','OLK'),('77 80 82 94','ZLK'),('85 86 87 88 90 91','MSK')):
    for p in a.split(): PFX[p]=b
def lab(o):
    tot=sum(n for _,n in o['towns']); t=o['towns'][0] if o['towns'] else ('',0)
    return t[0], (t[1]/tot if tot else 0)
by=collections.defaultdict(list)
for o in inv:
    if not o['trips'] or o['mode']=='M': continue
    t,sh=lab(o); o['town'],o['share']=t,sh
    foreign=[c for c,_ in o['ctry'] if c not in('CZ','')]
    o['foreign']=foreign
    if (o['typ'] in('A',) or sh>=.8 or (o['typ']=='B' and sh>=.6)) and not foreign: by[t].append(o)
for t,L in sorted(by.items(),key=lambda x:-len(x[1])):
    if len(L)>=4: print(f"{t:28s} {len(L):3d} pm≥3:{sum(1 for o in L if o['pm']>=3):3d} typ",dict(collections.Counter(o['typ']+o['mode'] for o in L)),collections.Counter(o['op'][:28] for o in L).most_common(2),collections.Counter(o['lic'][:3] for o in L).most_common(3))
json.dump(inv,open(f'{BASE}/data/derived/inventory3.json','w'),ensure_ascii=False)
