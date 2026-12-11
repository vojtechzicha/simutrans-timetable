import json,collections
a=json.load(open('data/derived/inventory_new.json'));b=json.load(open('data/derived/inventory_old.json'))
A={}
for o in a:
    o['day']='2026-12-15'
    if o['lic'] not in A or o['trips']>A[o['lic']]['trips']: A[o['lic']]=o
B={}
for o in b:
    if o['lic'] not in B or o['trips']>B[o['lic']]['trips']: B[o['lic']]=o
n=0
for l,o in B.items():
    if o['trips'] and (l not in A or not A[l]['trips']): A[l]=dict(o,day='2026-12-10');n+=1
json.dump(list(A.values()),open('data/derived/inventory.json','w'),ensure_ascii=False)
print(len(A),'from 10 Dec',n,'running',sum(1 for o in A.values() if o['trips']))
allv=json.load(open('data/derived/allver.json'))
miss=[l for l in allv if l not in A]; print('not valid either day',len(miss),collections.Counter(l[:3] for l in miss).most_common(8))
for p in ('340','395','915','545','737','738','540','835','265'): print(p,sum(1 for l,o in A.items() if l[:3]==p and o['trips']),collections.Counter(o['mode']+o['typ']+o['day'][-2:] for l,o in A.items() if l[:3]==p and o['trips']))
