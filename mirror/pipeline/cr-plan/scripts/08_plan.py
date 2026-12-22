import json,collections,re
REPO='/Users/vojtechzicha/Developer/github-vojtechzicha/simutrans-timetable/'
D=json.load(open('data/derived/structure.json')); S=D['sheets']
OV={'5231':'nachodsko','8017':'bruntalsko','1001':'kolinsko','1003':'melnicko','1004':'melnicko','1006':'berounsko-rakovnicko','1007':'berounsko-rakovnicko','1008':'benesovsko','1009':'benesovsko','1061':'praha-vychod','1049':'praha-zapad','1065':'praha-zapad','1144':'kladensko','1145':'kladensko','1088':'pribramsko','8006':'ostrava-koleje','8001':'ostrava-koleje','1098':'benesovsko'}
for s in list(S.values()):
    for t in list(s['trains']):
        if False and t['key'] in OV and OV[t['key']]!=s['id']: s['trains'].remove(t); S[OV[t['key']]]['trains'].append(t)
sheets={x['slug']:x for x in json.load(open(REPO+'data/sheets.json'))['sheets']}
built=json.load(open(REPO+'data/built.json'))['sheets']
import os
# a sheet that has left the site (catalog "retired", 18 Dec 2026 on) is no longer in sheets.json: its cards keep the page the last plan gave them
_old=json.load(open('data/derived/plan.json'))['S'] if os.path.exists('data/derived/plan.json') else {}
def put(slug,f):
    if slug not in sheets:
        for i,s in _old.items():
            for c in s['cards']:
                if c[0]==slug: S[i]['cards'].append(tuple(c))
        return
    for l in sheets[slug]['lines']:
        t=f(l); assert t in S,(slug,l['label'],t); S[t]['cards'].append((slug,l['id'],l['label'],l['id'] in (built.get(slug,{}).get('lines') or {})))
for a in 'benesovsko kladensko kolinsko kutnohorsko melnicko mladoboleslavsko nymbursko praha-vychod praha-zapad pribramsko'.split(): put('pid-'+a,lambda l,a=a:a)
put('pid-berounsko',lambda l:'berounsko-rakovnicko');put('pid-rakovnicko',lambda l:'berounsko-rakovnicko')
put('prague-bus-lines-check',lambda l:'praha-bus');put('prague-tram-peak-fleet',lambda l:'praha-koleje');put('prague-trolleybus-peak-fleet',lambda l:'praha-koleje')
put('brno-tram-fleet-from-29-sep',lambda l:'brno-koleje');put('brno-trolleybus-peak-fleet',lambda l:'brno-koleje');put('brno-bus-peak-fleet',lambda l:'brno-bus')
put('ostrava-tram-vypravenost',lambda l:'ostrava-koleje');put('ostrava-trolleybus-vypravenost',lambda l:'ostrava-koleje');put('ostrava-bus-vypravenost',lambda l:'ostrava-bus')
for m in('bus','tram','trolleybus'): put(f'plzen-{m}-peak-fleet',lambda l:'plzen')
put('olomouc-bus-peak-fleet',lambda l:'olomouc');put('olomouc-tram-peak-fleet',lambda l:'olomouc');put('pardubice-mhd-peak-sheet',lambda l:'pardubice')
put('most-litvinov-bus-vypravenost',lambda l:'most-litvinov');put('most-litvinov-tram-vypravenost',lambda l:'most-litvinov');put('mhd-pelhrimov',lambda l:'pelhrimovsko')
n=lambda l:int(re.sub(r'\D','',l['label']) or 0)
put('odis-tesinsko-trinecko-frydecko',lambda l:'frydek-mistek' if 301<=n(l)<=319 else 'trinec' if 701<=n(l)<=716 else 'frydecko-tesinsko')
put('odis-opavsko-vitkovsko-hlucinsko',lambda l:'opava' if 201<=n(l)<=223 else 'opavsko')
put('havirov-karvina-orlova-bus-vypravenost',lambda l:'havirov' if n(l)<500 else 'karvinsko')
put('odis-regional-havirovsko-karvinsko-orlovsko',lambda l:'karvinsko');put('odis-novojicinsko-bilovecko',lambda l:'novojicinsko');put('odis-bruntalsko-krnovsko-rymarovsko',lambda l:'bruntalsko')
R={}
for a,b in {'R17 Ex7':'ceskobudejovicko','R20 Ex5':'decinsko-ustecko','R15':'karlovarsko','R23':'litomericko','R16':'klatovsko','Ex6 Cheb':'chebsko','Ex36 München':'domazlicko','R26':'pisecko','R24':'berounsko-rakovnicko','R18|R18 Luhačovice':'slovacko','R9|R9 Jihlava|R9 Havlíčkův Brod':'havlickobrodsko','R19':'svitavsko','Ex3 Budapest|Ex3 Wien|RJ Budapest|RJ Bratislava|LE':'brnensko','Ex1 Čadca|Ex1 Warszawa|R Ostrava – Čadca|SC|RJ Havířov|RJ Čadca|LE Warszawa|LE Bohumín|LE Čadca':'karvinsko','R8':'prerovsko','Ex2|Ex2 until 8 April':'valassko','Ex4 Kraków|Ex4 Warszawa':'breclavsko-hodoninsko','RJ Opava':'opavsko',
 'S2|S7|S9':'x'}.items():
    for x in (a.split('|') if '|' in a else a.split(' ') if a in('R17 Ex7','R20 Ex5') else [a]): R[x]=b
put('trains-long-distance',lambda l:R[l['label']])
O={}
for a,b in {'S2|S21|S9|S4 Mošnov|Bohumín – Chałupki':'karvinsko','S7|S5|S6 Frenštát|S6 Valašské Meziříčí':'frydecko-tesinsko','S1|S6':'frydecko-tesinsko','R61|S11|S12|S11 NAD|S12 NAD|S13':'opavsko','S10|S19|S17':'bruntalsko','S3/S4 Hranice|S3|S8|S31|S32|S34|S33 Budišov|S33 Vítkov':'novojicinsko'}.items():
    for x in a.split('|'): O[x]=b
O['S2']='frydecko-tesinsko'
put('trains-odis',lambda l:O[l['label']])
P={}
for a,b in {'S9 Milovice|S9 Strančice|R49 Tábor|R49 Olbramovice|223 Sedlčany|222 Vlašim|220 Os|212|212 Sázava|210 Čerčany + Čisovice':'benesovsko','S2 Kolín|S1 Český Brod|S1 Poříčany|R41 Kolín|R42|012|012 short|014':'kolinsko','R41 Kutná Hora|S20|S20 Čáslav|235|235 short|235 město':'kutnohorsko','S2 Nymburk':'nymbursko','S61':'praha-vychod','S23':'praha-vychod','S5 + S45|S45 Kladno-Ostrovec|R45|S40|S40 Louny':'kladensko','S50|S57|S75|S7|S7 Řevnice|S76 Liteňka|S6|S70|Os Hořovice – Rokycany':'berounsko-rakovnicko','S54|S65|S65 Hostivice|S49':'praha-zapad','U12|Os Lužná – Jirkov|U13|U1':'lounsko-chomutovsko','S4|S4 Ústí|S4 Ústí 2nd unit|S43|S44|Os Vraňany – Straškov':'melnicko','Os Roudnice – Bříza|S32|U32 Štětí':'litomericko','S60|Os Březnice – Čimelice|210 Čerčany + Dobříš':'pribramsko','212 Havlíčkův Brod|225 Jihlava':'havlickobrodsko','062|064|064N':'mladoboleslavsko','010S|260 Os|260 Sp':'svitavsko','010':'pardubicko'}.items():
    for x in a.split('|'): P[x]=b
P['U1']='teplicko-mostecko'
put('trains-pid',lambda l:P[l['label']])
mapped={c[:2] for s in S.values() for c in s['cards']}
act=[(x['slug'],l['id']) for x in sheets.values() if x['status']=='active' for l in x['lines']]
print('active cards',len(act),'placed',len(mapped&set(act)),'missing',[a for a in act if a not in mapped][:10])
bm=[(s,i) for s,e in built.items() for i in (e.get('lines') or {}) if sheets[s]['status']=='active']
print('built marks',len(bm),'orphans',[b for b in bm if b not in mapped])
KN={'PHA':'Hlavní město Praha','STC':'Středočeský','JHC':'Jihočeský','PLK':'Plzeňský','KVK':'Karlovarský','ULK':'Ústecký','LBK':'Liberecký','HKK':'Královéhradecký','PAK':'Pardubický','VYS':'Vysočina','JMK':'Jihomoravský','OLK':'Olomoucký','ZLK':'Zlínský','MSK':'Moravskoslezský'}
rail={'trains-pid','trains-odis','trains-long-distance'}
USE={'praha-bus','praha-koleje','benesovsko','berounsko-rakovnicko','kladensko','kolinsko','kutnohorsko','melnicko','mladoboleslavsko','nymbursko','praha-vychod','praha-zapad','pribramsko','brno-koleje','brno-bus','ostrava-koleje','ostrava-bus','plzen','olomouc','pardubice','most-litvinov','frydek-mistek','trinec','frydecko-tesinsko','opava','opavsko','havirov','karvinsko','novojicinsko','bruntalsko'}
tot=collections.Counter(); rows=[]
for i,s in S.items():
    rc=sum(1 for c in s['cards'] if c[0] in rail); bc=len(s['cards'])-rc
    fresh=sum(1 for l in s['lines'] if not l['city'] or (l['trips']>=4 and l['pm']>=1))
    long=sum(1 for l in s['lines'] if l['cls']=='long')
    nl=(bc+ (sum(1 for l in s['lines'] if not l['city'] and l['cls']!='long' ) if i in('plzen',) else 0)+ (long if i in USE else 0)) if i in USE else fresh
    tl=max(rc,sum(1 for t in s['trains'] if t['key'].isdigit() or t['n']>=4))
    st='have' if i in USE else 'part' if bc else 'new'
    nr=sum(1 for c in s['cards'] if c[0] in('trains-odis','havirov-karvina-orlova-bus-vypravenost'))
    b=sum(1 for c in s['cards'] if c[3]); b=(str(b) if b or nr<len(s['cards']) or not nr else '')+((' + ' if b or nr<len(s['cards']) else '')+f'{nr} not recorded' if nr else '')
    b=b.replace('0 + ','')
    rows.append((s['kraj'],s['name'],nl,long,tl,bc,rc,b,st)); tot[st]+=1; tot['lines']+=nl; tot['bc']+=bc; tot['rc']+=rc; tot['tl']+=tl; tot['newlines']+=max(0,nl-bc)
out=[]
for k in KN:
    R_=[r for r in rows if r[0]==k]; print(f'\n{KN[k]}: {len(R_)} sheets, {sum(r[2] for r in R_)} lines')
    for r in R_: print('  ',*r[1:],sep=' | ')
print(len(rows),dict(tot))
json.dump(dict(rows=rows,S={i:dict(name=s['name'],kraj=s['kraj'],lines=[(l['lic'],l['name']) for l in s['lines']],trains=[(t['key'],t['n']) for t in s['trains']],cards=s['cards']) for i,s in S.items()}),open('data/derived/plan.json','w'),ensure_ascii=False,indent=0)

print('--- designed sheets: inventory lines with no card, cards with no inventory line')
for i in ('frydecko-tesinsko','novojicinsko','opavsko','bruntalsko','karvinsko','havirov','frydek-mistek','trinec','opava','ostrava-bus','ostrava-koleje','plzen','olomouc','pardubice','most-litvinov','brno-bus','brno-koleje'):
    s=S[i]; card={re.sub(r'\D','',c[2]).lstrip('0') for c in s['cards'] if c[0] not in rail}
    iv={re.sub(r'\D','',l['no']).lstrip('0'):l for l in s['lines']}
    allc={re.sub(r'\D','',c[2]).lstrip('0'):j for j,x in S.items() if x['kraj']==s['kraj'] for c in x['cards'] if c[0] not in rail}
    print(i,'cards',len(card),'| no card:',[(k+('@'+allc[k] if k in allc else '')) for k in iv if k not in card],'| no line:',sorted(card-set(iv)))

import glob
txt={x['slug']:re.sub(r'<[^>]+>',' ',open(REPO+'public/sheets/'+x['slug']+'.html').read()) for x in sheets.values() if x['status']=='active'}
miss=[];tot_=0
for i in USE-{'plzen','olomouc','pardubice','brno-bus','brno-koleje','most-litvinov'}:
    s=S[i]
    if s['kraj']!='MSK': continue
    for l in s['lines']:
        if l['cls']=='long': continue
        k=l['no'].lstrip('0'); allc={re.sub(r'\D','',c[2]).lstrip('0') for x in S.values() if x['kraj']=='MSK' for c in x['cards'] if c[0] not in rail}
        if k in allc: continue
        tot_+=1
        src={c[0] for x in S.values() if x['kraj']=='MSK' for c in x['cards']}
        if not any(re.search(r'(?<!\d)'+k+r'(?!\d)',txt[q]) for q in src if len(k)>2): miss.append((i,l['lic'][0],l['name'][:30]))
print('MSK uncarded',tot_,'not even mentioned',miss)
