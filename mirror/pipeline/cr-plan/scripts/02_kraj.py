import json,collections,os,sys
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
inv=json.load(open(f'{BASE}/data/derived/inventory.json'))
K={'PHA':'AB','STC':'BN BE KD KO KH ME MB NB PY PZ PB RA','JHC':'CB CK JH PI PT ST TA','PLK':'DO KT PM PJ PS RO TC','KVK':'CH KV SO','ULK':'DC CV LT LN MO TP UL','LBK':'CL JN LB SM','HKK':'HK JC NA RK TU','PAK':'CR PU SY UO','VYS':'HB JI PE TR ZR','JMK':'BK BM BI BV HO VY ZN','OLK':'JE OC PV PR SU','ZLK':'KM UH VS ZL','MSK':'BR FM KI NJ OP OV'}
O2K={o:k for k,v in K.items() for o in v.split()}
for o in inv:
    c=collections.Counter()
    for ok,n in o['okres']: c[O2K.get(ok,'?'+ok)]+=n
    o['kraj_mix']=c.most_common(); o['kraj']=c.most_common(1)[0][0] if c else None
    o['ok']=o['okres'][0][0] if o['okres'] else None
run=[o for o in inv if o['trips']]
print('no-okres',sum(1 for o in run if not o['ok'] or o['kraj'].startswith('?')), collections.Counter(o['kraj'] for o in run if o['kraj'].startswith('?')))
C=collections.defaultdict(collections.Counter)
for o in run: C[o['kraj']][o['typ']+('' if o['mode']=='A' else '·'+o['mode'])]+=1
for k in list(K)+[x for x in C if x not in K]: print(k,sum(C[k].values()),dict(C[k]))
P=collections.defaultdict(collections.Counter)
for o in run: P[o['lic'][:2]][o['kraj']]+=1
for p in sorted(P): print(p,dict(P[p]))
json.dump(inv,open(f'{BASE}/data/derived/inventory2.json','w'),ensure_ascii=False)
