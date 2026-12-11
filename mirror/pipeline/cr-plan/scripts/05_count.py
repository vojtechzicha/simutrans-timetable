import json,collections
inv=json.load(open('data/derived/assigned.json'))
# drop renumbered old-timetable twins: same prefix, same name head, old day
new={(o['lic'][:3],o['name'][:40]) for o in inv if o['day'].endswith('15')}
inv=[o for o in inv if not(o['day'].endswith('10') and (o['lic'][:3],o['name'][:40]) in new)]
OWN={'445':'Plzeň','446':'Plzeň','545':'Liberec','895':'Olomouc','595':'Ústí','615':'Hradec','655':'Pardubice','325':'ČB','825':'Zlín','826':'Zlín','425':'KV','765':'Jihlava','575':'Most','576':'Most','525':'Chomutov','905':'Opava','876':'Havířov','865':'FM','866':'Třinec','265':'MB','395':'Tábor','727':None,'737':'Brno','738':'Brno','915':'Ostrava','100':'Praha','199':'Praha'}
for o in inv:
    p=o['lic'][:3]; o['city']=None
    if p in OWN and OWN[p] and o['typ'] in 'AB': o['city']=OWN[p]
    if o['lic'][:2]=='72' and o['lic'][:3] in('727','728','729'): pass
json.dump(inv,open('data/derived/assigned2.json','w'),ensure_ascii=False)
reg=lambda o:o['trips']>=2
for city in sorted({o['city'] for o in inv if o['city']}):
    L=[o for o in inv if o['city']==city]; r=[o for o in L if o['trips']>=4 and o['pm']>=1]
    print(city,len(L),'regular',len(r),dict(collections.Counter(o['mode'] for o in r)))
T=collections.defaultdict(collections.Counter)
P3=collections.defaultdict(collections.Counter)
for o in inv:
    if o['city'] or o['cls'] in('intl','praha','pid-reg'): continue
    k='JM:'+(o['maj'] or '?') if o['lic'][:2] in('71','72','73','74','75') else o['okr']
    T[k][o['cls']]+=1; P3[k][o['lic'][:3]]+=1
for k in sorted(T,key=str): print(k,sum(T[k].values()),dict(T[k]),dict(P3[k].most_common(9)))
