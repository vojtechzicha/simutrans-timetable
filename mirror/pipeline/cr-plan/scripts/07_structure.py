"""The dry run: every line and train -> one sheet."""
import json,collections,datetime as dt,re,sys
REPO='/Users/vojtechzicha/Developer/github-vojtechzicha/simutrans-timetable/'
lines=json.load(open('data/derived/lines.json'))
# sheet id -> (kraj, name, okresy)
S=collections.OrderedDict()
def sh(i,k,n,ok=''): S[i]=dict(id=i,kraj=k,name=n,ok=ok.split(),lines=[],trains=[],cards=[])
sh('praha-koleje','PHA','Praha: trams, trolleybuses, metro, ferries'); sh('praha-bus','PHA','Praha: buses','AB')
for i,n,o in (('benesovsko','Benešovsko','BN'),('berounsko-rakovnicko','Berounsko · Rakovnicko','BE RA'),('kladensko','Kladensko','KD'),('kolinsko','Kolínsko','KO'),('kutnohorsko','Kutnohorsko','KH'),('melnicko','Mělnicko','ME'),('mladoboleslavsko','Mladoboleslavsko','MB'),('nymbursko','Nymbursko','NB'),('praha-vychod','Praha-východ','PH'),('praha-zapad','Praha-západ','PZ'),('pribramsko','Příbramsko','PB')): sh(i,'STC',n,o)
sh('mlada-boleslav','STC','Mladá Boleslav (city)')
for i,n,o in (('ceske-budejovice','České Budějovice (city)',''),('tabor','Tábor (city)',''),('ceskobudejovicko','Českobudějovicko','CB'),('krumlovsko','Českokrumlovsko','CK'),('jindrichohradecko','Jindřichohradecko','JH'),('pisecko','Písecko','PI'),('prachaticko','Prachaticko','PT'),('strakonicko','Strakonicko','ST'),('taborsko','Táborsko','TA')): sh(i,'JHC',n,o)
for i,n,o in (('plzen','Plzeň (city)','PM'),('plzensko-sever','Plzeň-sever · Rokycansko','PS RO'),('plzen-jih','Plzeň-jih','PJ'),('domazlicko','Domažlicko','DO'),('klatovsko','Klatovsko','KT'),('tachovsko','Tachovsko','TC')): sh(i,'PLK',n,o)
for i,n,o in (('karlovy-vary','Karlovy Vary (city)',''),('karlovarsko','Karlovarsko','KV'),('chebsko','Chebsko','CH'),('sokolovsko','Sokolovsko','SO')): sh(i,'KVK',n,o)
for i,n,o in (('usti','Ústí nad Labem (city)',''),('most-litvinov','Most · Litvínov (city)',''),('chomutov-jirkov','Chomutov · Jirkov (city)',''),('decinsko-ustecko','Děčínsko · Ústecko','DC UL'),('litomericko','Litoměřicko','LT'),('lounsko-chomutovsko','Lounsko · Chomutovsko','LN CV'),('teplicko-mostecko','Teplicko · Mostecko','TP MO')): sh(i,'ULK',n,o)
for i,n,o in (('liberec','Liberec (city)',''),('liberecko','Liberecko · Frýdlantsko','LI'),('jablonecko','Jablonecko','JN'),('ceskolipsko','Českolipsko','CL'),('semilsko','Semilsko','SM')): sh(i,'LBK',n,o)
for i,n,o in (('hradec','Hradec Králové (city)',''),('hradecko-jicinsko','Hradecko · Jičínsko','HK JC'),('nachodsko','Náchodsko','NA'),('rychnovsko','Rychnovsko','RK'),('trutnovsko','Trutnovsko','TU')): sh(i,'HKK',n,o)
for i,n,o in (('pardubice','Pardubice (city)',''),('pardubicko','Pardubicko','PA'),('chrudimsko','Chrudimsko','CR'),('svitavsko','Svitavsko','SY'),('orlickoustecko','Orlickoústecko','UO')): sh(i,'PAK',n,o)
for i,n,o in (('jihlava','Jihlava (city)',''),('jihlavsko','Jihlavsko','JI'),('havlickobrodsko','Havlíčkobrodsko','HB'),('pelhrimovsko','Pelhřimovsko','PE'),('trebicsko','Třebíčsko','TR'),('zdarsko','Žďársko',''),('velkomeziricsko','Velkomeziříčsko · Bystřicko','')): sh(i,'VYS',n,o)
for i,n,o in (('brno-koleje','Brno: trams, trolleybuses',''),('brno-bus','Brno: buses','BM'),('blanensko','Blanensko · Boskovicko','BK'),('brnensko','Brno-venkov','BO'),('breclavsko-hodoninsko','Břeclavsko · Hodonínsko','BV HO'),('vyskovsko','Vyškovsko','VY'),('znojemsko','Znojemsko','ZN')): sh(i,'JMK',n,o)
for i,n,o in (('olomouc','Olomouc (city)',''),('olomoucko','Olomoucko','OL'),('prostejovsko','Prostějovsko','PV'),('prerovsko','Přerovsko','PR'),('sumpersko-jesenicko','Šumpersko · Jesenicko','JE'),('zabrezsko','Zábřežsko · Mohelnicko','')): sh(i,'OLK',n,o)
for i,n,o in (('zlin','Zlín · Otrokovice (city)',''),('zlinsko','Zlínsko','ZL'),('kromerizsko','Kroměřížsko','KM'),('slovacko','Uherskohradišťsko','UH'),('valassko','Vsetínsko · Valašsko','VS')): sh(i,'ZLK',n,o)
for i,n,o in (('ostrava-koleje','Ostrava: trams, trolleybuses',''),('ostrava-bus','Ostrava: buses','OV'),('havirov','Havířov (city)',''),('frydek-mistek','Frýdek-Místek (city)',''),('trinec','Třinec (city)',''),('opava','Opava (city)',''),('karvinsko','Karvinsko · Orlovsko · Havířovsko','KA'),('frydecko-tesinsko','Frýdecko · Těšínsko','FM'),('novojicinsko','Novojičínsko','NJ'),('opavsko','Opavsko · Hlučínsko','OP'),('bruntalsko','Bruntálsko','BR')): sh(i,'MSK',n,o)
OK={o:i for i,s in S.items() for o in s['ok']}
CITY={'Plzeň':'plzen','Liberec':'liberec','Olomouc':'olomouc','Ústí':'usti','Hradec':'hradec','Pardubice':'pardubice','ČB':'ceske-budejovice','Zlín':'zlin','KV':'karlovy-vary','Jihlava':'jihlava','Most':'most-litvinov','Chomutov':'chomutov-jirkov','Opava':'opava','Havířov':'havirov','FM':'frydek-mistek','Třinec':'trinec','MB':'mlada-boleslav','Tábor':'tabor'}
inv=json.load(open('data/derived/inventory2.json'))
t2o=collections.defaultdict(collections.Counter)
for o in inv:
    for a_,b_,c_,okr_ in o['seq']:
        if okr_: t2o[a_][okr_]+=o['trips']
def tok(t):
    t=re.split(r'[,(]',t)[0].strip()
    return t2o[t].most_common(1)[0][0] if t in t2o else None
def home(l):
    p=[x.strip() for x in re.split(r'\s*[-–]\s*',l['name'])]; e=[tok(x) for x in (p[-1],p[0])]
    e=[x for x in e if x and x not in('AB',)]
    return l['okr'] if l['okr'] in e or not e else e[0]
drop=collections.Counter(); dropped=[]
CZ={o for s_ in S.values() for o in s_['ok']}|{'ZR','SU','AB'}
CZT={t for t,c in t2o.items() if c.most_common(1)[0][0] in CZ}
SEQ={o['lic']:o['seq'] for o in json.load(open('data/derived/assigned2.json'))}
def czstops(l):
    return sorted({(x[0],x[1],x[2]) for lic in l['lic'] for x in SEQ.get(lic,[]) if ((x[3] in CZ) or (not x[3] and x[0] in CZT)) and 'CLO' not in (x[1]+' '+x[2])})
def hub(l,A,B):
    a=sum(n for t,n in l['towns'] if any(t.startswith(x) for x in A)); b=sum(n for t,n in l['towns'] if any(t.startswith(x) for x in B)); return a,b
for l in lines:
    c=l['city']
    l['cz']=czstops(l) if l['cls']=='intl' else []
    if l['cls']=='intl' and len(l['cz'])>=2:
        l['cls']='long'; l['xborder']=True
    if l['cls']=='intl': l['sheet']=None; l['why']='international, one Czech stop'
    elif l['kraj'] is None: l['sheet']=None; l['why']='no Czech kraj'
    elif c=='Praha' or l['cls'] in('praha','pid-reg'): l['sheet']='PID'
    elif c=='Brno': l['sheet']='brno-bus' if l['mode']=='A' else 'brno-koleje'
    elif c=='Ostrava': l['mode']='E' if int(l['no'])<20 else 'T' if 101<=int(l['no'])<=114 else 'A'; l['sheet']='ostrava-bus' if l['mode']=='A' else 'ostrava-koleje'
    elif c: l['sheet']=CITY[c]
    elif l['okr']=='ZR':
        l['sheet']='velkomeziricsko' if l['lic'][0][:3] in('841','846') else 'zdarsko'
    elif l['okr']=='SU':
        a,b=hub(l,('Zábřeh','Mohelnice','Štíty','Loštice','Úsov','Postřelmov','Hoštejn'),('Šumperk','Hanušovice','Jeseník','Staré Město','Velké Losiny','Loučná','Rapotín')); l['sheet']='zabrezsko' if a>b else 'sumpersko-jesenicko'
    elif l['okr']=='KA' and l['lic'][0][:3] in('871','875'): l['sheet']='frydecko-tesinsko'
    elif l['okr']=='OV' and l['cls']=='reg': l['sheet']='karvinsko'
    elif l['kraj']=='JMK' and l['okr'] not in OK: l['sheet']='brno-bus' if l['cls']=='long' else 'brnensko'
    else:
        o=home(l) if l['cls']=='long' else l['okr']
        l['sheet']=OK.get(o) or ('zdarsko' if o=='ZR' else 'sumpersko-jesenicko' if o=='SU' else OK.get(l['okr']))
        if l['cls']=='long': l['sheet']={'ostrava-bus':'karvinsko'}.get(l['sheet'],l['sheet'])
    if l['sheet'] in('plzen','brno-bus') and not c and l['cls']=='reg':
        l['sheet']=next((OK[o] for o,_ in l['okmix'] if o in OK and o not in('PM','BM') and S[OK[o]]['kraj']==l['kraj']),'plzensko-sever' if l['kraj']=='PLK' else 'brnensko')
    # new kraje only: a line with 60 % of its stops in another okres of its kraj goes there
    if l['sheet'] and l['sheet'] in S and not c and l['cls']!='long' and S[l['sheet']]['kraj'] not in('STC','MSK','PHA') and l['okmix']:
        t=sum(n for _,n in l['okmix']); o,n=l['okmix'][0]; x=OK.get(o)
        if t and n/t>=.6 and x and S[x]['kraj'] not in('STC','MSK','PHA') and x not in('brno-bus','plzen') : l['sheet']=x   # another kraj too (plan-per-kraj.md; 842141)
    if l['sheet'] and l['sheet']!='PID': S[l['sheet']]['lines'].append(l)
noh=[l for l in lines if not l['sheet'] and l.get('why')!='international']
# ---- trains
import unicodedata
T=json.load(open('../md-cr/data/derived/jr2027/trains.json'))
inv=json.load(open('data/derived/inventory2.json'))
t2o=collections.defaultdict(collections.Counter)
for o in inv:
    if o['src']!='bus': continue
    for a,b,c,okr in o['seq']:
        if okr: t2o[a][okr]+=o['trips']
alias={'Ústí n. L. hl. n.':'UL','Lysá nad Labem':'NB','Benešov u Prahy':'BN','Zábřeh na Moravě':'SU','Hranice na Moravě':'PR','Teplice v Čechách':'TP','Roztoky u Prahy':'PZ','Ústí nad Orlicí':'UO','Suchdol nad Odrou':'NJ','Veselí nad Lužnicí':'TA','Řetenice':'TP','Skalice n. Svit.':'BK','Týniště nad Orlicí':'RK','Frýdlant nad Ostravicí':'FM','Mstětice':'PH','P.-Hor. Počernice':'AB','Veselí nad Moravou':'HO','Roudnice nad Labem':'LT','Chlumec nad Cidlinou':'HK','Zastávka u Brna':'BO','Bílovice nad Svitavou':'BO','Klášterec nad Ohří':'CV','Světlá n.S.':'HB','Třebovice v Čechách':'UO','Vyškov na Moravě':'VY','Kunčice nad Labem':'TU','Teplice nad Metují':'NA','Frýdlant v Č.':'LI','Doudleby nad Orlicí':'RK','Hrádek nad Nisou':'LI','Újezdec u Luhačovic':'UH','Frenštát p.R.':'NJ','Albrechtice u Českého Těšína':'KA','St. Město u U.H.':'UH','Ž. Ruda-Alžbětín':'KT','Žďár n.S.':'ZR','Zruč n.S.':'KH','Kralupy n.V.':'ME','Hradec Král. hl. n.':'HK','Planá u M.L.':'TC','Rychnov nad Kněž.':'RK'}
def st_ok(n):
    if n in alias: return alias[n]
    n0=re.sub(r' (hl\.|město|předm|západ|východ|sever|zastávka|hor\.n|dol\.|střed|Masaryk|centrum|obec|ve Sl).*','',n)
    for cand in (n,n0,n0.split('-')[0],n0.replace(' n.S.',' nad Sázavou').replace(' n. L.',' nad Labem')):
        if cand in t2o: return t2o[cand].most_common(1)[0][0]
    for k in t2o:
        if k.startswith(n0.split('-')[0]+' ') : return t2o[k].most_common(1)[0][0]
    return None
def runs(t,day):
    i=(day-dt.date.fromisoformat(t['start'])).days
    return 0<=i<len(t['bitmap']) and t['bitmap'][i]=='1'
D=[dt.date(2027,1,11)+dt.timedelta(i) for i in range(5)]
ST={'0001','0028','0029','0030'}
# one workday train can be several records, Mon-Thu and Fri (see local-rail/build_012_014_235.py merge_variants): the record of
# four or more of the five days stands for it
WORKDAY=set(); _v=collections.defaultdict(list)
for t in T:
    n=next((l['num'] for l in t['locs'] if ST&set(l['act'])),None); d={x for x in D if runs(t,x)}
    if len(d)==5: WORKDAY.add(id(t)); _v[n].append((d,t))
    elif d and n: _v[n].append((d,t))
for n,vs in _v.items():
    if any(len(d)==5 for d,_ in vs) or set().union(*(d for d,_ in vs))!=set(D): continue
    _b=collections.defaultdict(list)
    for d,t in vs: _b[tuple((l['name'],l.get('arr'),l.get('dep')) for l in t['locs'] if ST&set(l['act']))].append((d,t))
    g=max(_b.values(),key=lambda g:len(set().union(*(d for d,_ in g))))
    if len(set().union(*(d for d,_ in g)))>=4: WORKDAY.add(id(max(g,key=lambda x:len(x[0]))[1]))
NAT={'1':'karvinsko','2':'valassko','3':'brnensko','4':'breclavsko-hodoninsko','5':'decinsko-ustecko','6':'chebsko','7':'ceskobudejovicko','8':'prerovsko','9':'havlickobrodsko','10':'trutnovsko','11':'jihlavsko','12':'zabrezsko','13':'olomoucko','14':'liberecko','15':'karlovarsko','16':'klatovsko','17':'ceskobudejovicko','18':'slovacko','19':'svitavsko','20':'decinsko-ustecko','21':'jablonecko','22':'ceskolipsko','23':'litomericko','24':'berounsko-rakovnicko','25':'plzensko-sever','26':'pisecko','27':'bruntalsko','31':'strakonicko','32':'orlickoustecko','33':'chebsko','36':'domazlicko','94':'ceskolipsko','3201':'plzen-jih','5231':'nachodsko','8017':'bruntalsko','1001':'kolinsko','1003':'melnicko','1004':'melnicko','1006':'berounsko-rakovnicko','1007':'berounsko-rakovnicko','1008':'benesovsko','1009':'benesovsko','1061':'praha-vychod','1049':'praha-zapad','1065':'praha-zapad','1144':'kladensko','1145':'kladensko','1088':'pribramsko','8006':'frydecko-tesinsko','8001':'frydecko-tesinsko','1098':'benesovsko','1034':'praha-koleje','8007':'frydecko-tesinsko','8002':'frydecko-tesinsko'}
KR2={'St':'STC','Ji':None}
num_=re.compile(r'^\d+$')
g=collections.defaultdict(list); unk=collections.Counter()
for t in T:
    if id(t) not in WORKDAY: continue
    L=[l for l in t['locs'] if ST&set(l['act'])]
    if len(L)<2: continue
    sv=collections.Counter(l['svc'] for l in t['locs']).most_common(1)[0][0]
    od=next((l['order'] for l in t['locs'] if l['order']),None)
    if sv: key=sv
    else:
        e=sorted((L[0]['name'],L[-1]['name'])); key='%s: %s – %s'%(od or 'private',*e)
    g[key].append(L)
for key,V in g.items():
    ok=collections.Counter(); seen=collections.Counter()
    for L in V:
        for l in L:
            if l['cc']!='CZ': continue
            o=st_ok(l['name'])
            if o: ok[o]+=1
            else: unk[l['name']]+=1
    sc=collections.Counter()
    for o,n in ok.items():
        i=OK.get(o) or ('zdarsko' if o=='ZR' else 'sumpersko-jesenicko' if o=='SU' else None)
        i={'plzen':'plzen-jih','ostrava-bus':'karvinsko','brno-bus':'brnensko','praha-bus':None}.get(i,i)
        if i: sc[i]+=n
    tgt=NAT.get(key) or (sc.most_common(1)[0][0] if sc else None)
    ends=collections.Counter(tuple(sorted((L[0]['name'],L[-1]['name']))) for L in V).most_common(2)
    rec=dict(key=key,n=len(V),sheet=tgt,ends=ends,mix=sc.most_common(3))
    if tgt: S[tgt]['trains'].append(rec)
    else: dropped.append(rec)
# decisions made when a sheet was designed (they win over the counts above; 11 Dec 2026, Pardubický kraj)
TRAIN_SHEET={'Pardubický kraj: Holice – Moravany':'pardubicko',          # a tie: Moravany and Holice were read as the places near Brno
             'Pardubický kraj: Hanušovice – Lichkov':'orlickoustecko',   # 025, designed with 024 at Lichkov
             'private: Opava východ – Praha-Zahradní Město':'opavsko',   # long distance: its end away from Praha
             'Pardubický kraj: Kolín – Svitavy':'svitavsko',             # 010S, built, on the Svitavsko page
             'Pardubický kraj: Choceň – Vysoké Mýto město':'svitavsko',  # 018 Vysoké Mýto, coupled with 018 Litomyšl
             'Pardubický kraj: Moravská Třebová – Česká Třebová':'svitavsko', 'Pardubický kraj: Moravská Třebová – Třebovice v Čechách':'svitavsko',  # 017
             'Pardubický kraj: Chrudim – Pardubice centrum':'chrudimsko', 'Pardubický kraj: Pardubice centrum – Slatiňany':'chrudimsko',
             'Pardubický kraj: Chrudim – Pardubice hl. n.':'chrudimsko'}  # short workings of 238
LINE_SHEET={'000174':'pardubicko','000273':'ostrava-bus','655101':'pardubicko',
            # Moravskoslezský kraj, 22 Dec 2026: by the partner lines, the buses that run them and the page their design is on
            '912365':'karvinsko','863365':'karvinsko', '883371':'novojicinsko','884371':'novojicinsko', '883662':'novojicinsko','863662':'novojicinsko',
            '883374':'novojicinsko','884374':'novojicinsko', '883379':'novojicinsko','863379':'novojicinsko', '902261':'opavsko','882261':'opavsko',
            '903678':'opavsko','884678':'opavsko', '854920':'opavsko','902920':'opavsko', '863355':'frydecko-tesinsko','883355':'frydecko-tesinsko'}
for x in list(S.values()):
    for t in list(x['trains']):
        if TRAIN_SHEET.get(t['key'],x['id'])!=x['id']: x['trains'].remove(t); t['sheet']=TRAIN_SHEET[t['key']]; S[t['sheet']]['trains'].append(t)
    for l in list(x['lines']):
        to=next((LINE_SHEET[k] for k in l['lic'] if k in LINE_SHEET),x['id'])
        if to!=x['id']: x['lines'].remove(l); l['sheet']=to; S[to]['lines'].append(l)
json.dump(dict(sheets=S,unk=unk.most_common(60),dropped=dropped),open('data/derived/structure.json','w'),ensure_ascii=False,default=list)
num=re.compile(r'^\d+$')
for i,s in S.items():
    L=s['lines']; loc=[l for l in L if l['cls']!='long']; lo=[l for l in L if l['cls']=='long']
    tn=[t for t in s['trains'] if num.match(t['key'])]; tu=[t for t in s['trains'] if not num.match(t['key'])]
    print(f"{s['kraj']} {i:24s} reg {sum(1 for l in L if l['cls']=='reg' and not l['city']):3d} mhd {sum(1 for l in L if l['cls']=='mhd' or l['city']):3d} long {len(lo):2d} | trains {len(tn)}+{len(tu)}: {','.join(t['key'] for t in tn)}")
print('unplaced',[(l['lic'],l['name'][:30],l['okr']) for l in noh if l['sheet'] is None][:20])
print('intl',sum(1 for l in lines if l['cls']=='intl'), 'dropped trains',[(d['key'],d['n']) for d in dropped][:60])
allw=sum(len(V) for V in g.values()); print('TRAINS all',allw,'placed',sum(t['n'] for x in S.values() for t in x['trains']),'not placed',sum(d['n'] for d in dropped),[(d['key'],d['n']) for d in dropped])
print('unk stations',len(unk),sum(unk.values()),unk.most_common(15))
KNR={'Středočeský kraj':'STC','Jihočeský kraj':'JHC','Plzeňský kraj':'PLK','Karlovarský kraj':'KVK','Ústecký kraj':'ULK','Liberecký kraj':'LBK','Královéhradecký kraj':'HKK','Pardubický kraj':'PAK','Kraj Vysočina':'VYS','Jihomoravský kraj':'JMK','Olomoucký kraj':'OLK','Zlínský kraj':'ZLK','Moravskoslezský kraj':'MSK'}
for key,V in g.items():
    od=collections.Counter(next((l['order'] for l in L if l['order']),None) for L in V).most_common(1)[0][0]
    tgt=next((x['id'] for x in S.values() for t in x['trains'] if t['key']==key),None)
    if num_.match(key) and int(key)>=1000 and od in KNR and tgt and S[tgt]['kraj']!=KNR[od]: print('ORDER',key,od,'->',tgt)
