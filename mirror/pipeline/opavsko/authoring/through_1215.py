"""every Navaznosti 'M' row marked (bez přestupu) of the two bases' licences whose trips both run on Tue 15 Dec 2026"""
import sys, os, json, re, csv, io, zipfile, collections
PIPE='/Users/vojtechzicha/Documents/personal/transport fun/Simutrans-Timetable/pipeline'
sys.path.insert(0, PIPE+'/odis-regional-hko/scripts'); os.environ['ODIS_BASE']=PIPE+'/opavsko'
import lib
J=PIPE+'/cr-plan/data/raw/jdf/2026-12-11/'
Z=[lib.jdf_open(J+'JDF_bus.zip'), lib.jdf_open(J+'JDF_mestske.zip')]
d=lib.day('2026-12-15')
hm=lambda t:'%d:%02d'%(t//60%24,t%60)
# all versions of every licence in both zips
vers=collections.defaultdict(list)
import datetime
for zi,outer in enumerate(Z):
    for n in outer.namelist():
        try: inner=zipfile.ZipFile(io.BytesIO(outer.read(n)))
        except zipfile.BadZipFile: continue
        ln=[x for x in inner.namelist() if x.lower().startswith('linky')]
        if not ln: continue
        for r in csv.reader(io.StringIO(inner.read(ln[0]).decode('cp1250').replace(';\r\n','\n').replace(';\n','\n'))):
            if not r: continue
            ds=[datetime.datetime.strptime(x,'%d%m%Y').date() for x in r[3:] if re.fullmatch(r'\d{8}',x)]
            vers[r[0]].append(dict(inner=n,lic=r[0],name=r[1],valid_from=ds[0].isoformat(),valid_to=ds[1].isoformat(),diversion=len(r)>5 and r[5]=='1',zip=zi))
cache={}
def trips(lic):
    if lic in cache: return cache[lic]
    v=lib.pick_version(vers.get(lic,[]),d)
    if not v: cache[lic]=({},None); return cache[lic]
    tb=lib.jdf_tables(Z[v['zip']],v['inner'])
    bad=[r for r in tb['Caskody'] if len(r)<7 or not re.fullmatch(r'\d{8}',r[5])]
    if bad: tb['Caskody']=[r for r in tb['Caskody'] if r not in bad]
    T={str(t['sp']):t for t in lib.jdf_trips(tb,d)}
    nav=[x for x in zipfile.ZipFile(io.BytesIO(Z[v['zip']].read(v['inner']))).namelist() if x.lower().startswith('navaz')]
    rows=list(csv.reader(io.StringIO(zipfile.ZipFile(io.BytesIO(Z[v['zip']].read(v['inner']))).read(nav[0]).decode('cp1250').replace(';\r\n','\n').replace(';\n','\n')))) if nav else []
    cache[lic]=(T,rows,v); return cache[lic]
mine=[]
for b in ('opavsko','opava'):
    mine+=list(json.load(open(f'{PIPE}/{b}/data/derived/versions.json'))['chosen'].keys())
out=[]
for lic in sorted(set(mine)):
    T,rows,v=trips(lic)
    for r in rows:
        if r[0]!='M' or 'bez přestupu' not in r[10]: continue
        sp=r[2]
        if sp not in T: continue
        t=T[sp]
        m=re.match(r'na spoj (\d+) navazuje v zastávce (.+?) (spoj .*)$', r[10])
        stop=m.group(2); rest=m.group(3).replace(' (bez přestupu)','')
        for sp2,lin2,dest in re.findall(r'spoj (\d+) linky (\S+) do ([^,]+)', rest):
            lic2=lin2 if len(lin2)==6 else '905'+lin2
            T2=trips(lic2)[0]
            if sp2 not in T2: continue
            t2=T2[sp2]
            # time: arrival of t at its end, departure of t2 at its start
            out.append(dict(a=lic,sp=sp,b=lic2,sp2=sp2,stop=stop,arr=t['arr'],to=t['to'],dep=t2['dep'],fr=t2['fr'],adep=t['dep'],afr=t['fr'],bto=t2['to']))
for x in sorted(out,key=lambda x:(x['a'][-3:],x['b'][-3:],x['arr'])):
    print(f"{x['a']}/{x['sp']} {x['afr'][:22]} {hm(x['adep'])} -> {x['to'][:24]} {hm(x['arr'])}  ==>  {x['b']}/{x['sp2']} {x['fr'][:24]} {hm(x['dep'])} -> {x['bto'][:24]}   wait {x['dep']-x['arr']}  [{x['stop']}]")
pass
print(len(out))
