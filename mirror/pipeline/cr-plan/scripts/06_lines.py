"""Licences -> real lines (one public line can hold several licences), each with kraj + okres."""
import json,collections
inv=json.load(open('data/derived/assigned2.json'))
KR={'PHA':'AB','JHC':'CB CK JH PI PT ST TA','PLK':'DO KT PM PJ PS RO TC','KVK':'CH KV SO','ULK':'DC CV LT LN MO TP UL','LBK':'CL JN LI SM','HKK':'HK JC NA RK TU','PAK':'CR PA SY UO','VYS':'HB JI PE TR ZR','OLK':'JE OL PV PR SU','ZLK':'KM UH VS ZL','MSK':'BR FM KA NJ OP OV','STC':'BN BE KD KO KH ME MB NB PH PZ PB RA','JMK':'BK BM BO BV HO VY ZN'}
K={x:k for k,v in KR.items() for x in v.split()}
CK={'Plzeň':'PLK','Liberec':'LBK','Olomouc':'OLK','Ústí':'ULK','Hradec':'HKK','Pardubice':'PAK','ČB':'JHC','Zlín':'ZLK','KV':'KVK','Jihlava':'VYS','Most':'ULK','Chomutov':'ULK','Opava':'MSK','Havířov':'MSK','FM':'MSK','Třinec':'MSK','MB':'STC','Tábor':'JHC','Brno':'JMK','Ostrava':'MSK','Praha':'PHA'}
def kraj(o):
    if o['city']: return CK[o['city']]
    if o['lic'][:2] in('71','72','73','74','75'): return 'JMK'
    return K.get(o['okr'])
g=collections.defaultdict(list)
for o in inv: o['kraj']=kraj(o); g[(o['kraj'],o['city'],o['lic'][-3:])].append(o)
lines=[]
for (k,c,n),L in g.items():
    groups=[]
    for o in L:
        s={tuple(x[:3]) for x in o['seq']}
        if o['typ'] in 'VZ' and not c:
            for G in groups:
                if G['typ'] in 'VZ' and len(G['s']&s)>=.4*min(len(G['s']),len(s)): G['m'].append(o); G['s']|=s; break
            else: groups.append(dict(m=[o],s=s,typ=o['typ']))
        else: groups.append(dict(m=[o],s=s,typ=o['typ']))
    for G in groups:
        m=sorted(G['m'],key=lambda o:-o['trips']); ok=collections.Counter()
        for o in m:
            for x,cn in o['okres']: ok[x]+=cn
        okr=m[0]['okr']
        if len(m)>1 or k=='JMK':
            own=[(x,cn) for x,cn in ok.most_common() if K.get(x)==k]
            okr=own[0][0] if own else okr
        tw=collections.Counter()
        for o in m:
            for x in o['seq']: tw[x[0]]+=1
        lines.append(dict(no=m[0]['lic'][-3:],lic=[o['lic'] for o in m],name=m[0]['name'],kraj=k,okr=okr,city=c,cls=m[0]['cls'],mode=m[0]['mode'],trips=sum(o['trips'] for o in m),pm=sum(o['pm'] for o in m),km=max(o['km'] for o in m),day=m[0]['day'],towns=tw.most_common(40),op=m[0]['op'],typ=m[0]['typ'],okmix=ok.most_common(4)))
json.dump(lines,open('data/derived/lines.json','w'),ensure_ascii=False)
print(len(inv),'licences ->',len(lines),'lines')
T=collections.defaultdict(collections.Counter)
for l in lines:
    if not l['city']: T[(l['kraj'],l['okr'])][l['cls']]+=1
for k in sorted(T,key=str): print(k,dict(T[k]))
for c in CK:
    L=[l for l in lines if l['city']==c]; print(c,len(L),'reg',sum(1 for l in L if l['trips']>=4 and l['pm']>=1))
