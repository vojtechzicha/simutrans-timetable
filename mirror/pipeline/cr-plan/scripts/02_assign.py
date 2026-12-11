"""Each running line -> class (mhd / regional / long / intl) and okres."""
import json,collections
inv=[o for o in json.load(open('data/derived/inventory.json')) if o['trips']]
KR={'PHA':'AB','STC':'BN BE KD KO KH ME MB NB PH PZ PB RA','JHC':'CB CK JH PI PT ST TA','PLK':'DO KT PM PJ PS RO TC','KVK':'CH KV SO','ULK':'DC CV LT LN MO TP UL','LBK':'CL JN LI SM','HKK':'HK JC NA RK TU','PAK':'CR PA SY UO','VYS':'HB JI PE TR ZR','JMK':'BK BM BO BV HO VY ZN','OLK':'JE OL PV PR SU','ZLK':'KM UH VS ZL','MSK':'BR FM KA NJ OP OV'}
O2K={o:k for k,v in KR.items() for o in v.split()}
PF=dict(zip('20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 76 77 78 79 80 82 84 85 86 87 88 89 90 91 92 93 94 95'.split(),
 'BN BE KD KO KH ME MB NB PH PZ PB RA CB CK JH PE PI PT ST TA DO CH KV KT PM PJ PS RO SO TC CL DC CV JN LI LT LN MO TP UL HB HK CR JC NA PA RK SM SY TU UO JI KM PV TR UH ZL ZR BR FM KA NJ OL OP OV PR SU VS JE'.split()))
for o in inv:
    cz=[(k,n) for k,n in o['okres'] if k in O2K]; tot=sum(n for _,n in o['okres']) or 1
    o['maj']=cz[0][0] if cz else None
    o['pok']=PF.get(o['lic'][:2])
    foreign=any(c not in('CZ','') for c,_ in o['ctry'])
    kr=len({O2K[k] for k,n in cz})
    if foreign or o['typ'] in 'N': o['cls']='intl'
    elif o['typ'] in 'D' : o['cls']='long'
    elif o['typ']=='Z' and o['km']>=80 and kr>=2: o['cls']='long'
    elif o['lic'][:3] in('100','199') : o['cls']='praha'
    elif o['lic'][:2] in('10','11') : o['cls']='pid-reg'
    elif o['typ']=='P': o['cls']='intl'
    elif o['typ'] in 'AB': o['cls']='mhd'
    else: o['cls']='reg'
    o['okr']=o['maj'] if (o['pok'] is None) else o['pok']
json.dump(inv,open('data/derived/assigned.json','w'),ensure_ascii=False)
T=collections.defaultdict(collections.Counter)
for o in inv: T[o['okr']][o['cls']]+=1
for k,v in KR.items():
    print('==',k,{c:sum(T[x][c] for x in v.split()) for c in ('reg','mhd','long','intl','pid-reg','praha')})
    print('  ','  '.join(f"{x}:{T[x]['reg']}+{T[x]['mhd']}m+{T[x]['long']}L" for x in v.split()))
print('none',T[None]); print(collections.Counter(o['cls'] for o in inv))
print('typ km', {t:sorted(int(o['km']) for o in inv if o['typ']==t)[::max(1,sum(1 for o in inv if o['typ']==t)//6)] for t in 'ABDNPVZ'})
