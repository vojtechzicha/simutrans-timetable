"""Dry run: every public line in CIS JR (bus + city export) on one workday, with its okres mix. Run with python3 -I."""
import zipfile, io, csv, json, sys, datetime as dt, collections, os
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
DAY=dt.date(*map(int,sys.argv[1].split('-')))
TAG=sys.argv[2]
def rows(b):
    t=b.decode('cp1250','replace').replace(';\r\n','\n').replace(';\n','\n')
    return list(csv.reader(io.StringIO(t)))
def d(s):
    try: return dt.date(int(s[4:8]),int(s[2:4]),int(s[:2]))
    except Exception: return None
cands={}
for src,fn in (('bus','JDF_bus.zip'),('city','JDF_mestske.zip')):
    z=zipfile.ZipFile(f'{BASE}/data/raw/jdf/2026-12-11/{fn}')
    for n in z.namelist():
        if not n.lower().endswith('.zip'): continue
        try: i=zipfile.ZipFile(io.BytesIO(z.read(n)))
        except Exception as e: print('bad',n,e,file=sys.stderr); continue
        F={x.lower():x for x in i.namelist()}
        g=lambda k:rows(i.read(F[k])) if k in F else []
        ver=(g('verzejdf.txt') or [['']])[0][0]
        for L in g('linky.txt'):
            ds=[x for x in (d(c) for c in L[5:] if len(c)==8 and c.isdigit()) if x and 2000<x.year<2100]
            if len(ds)<2: continue
            vf,vt=ds[-2],ds[-1]
            if not(vf<=DAY<=vt): continue
            key=(src,L[0]); c=(vf,-(vt-vf).days,n)
            if key not in cands or c>cands[key][0]: cands[key]=(c,n,L,ver)
print('lines valid',len(cands),file=sys.stderr)
out=[]
Z={'bus':zipfile.ZipFile(f'{BASE}/data/raw/jdf/2026-12-11/JDF_bus.zip'),'city':zipfile.ZipFile(f'{BASE}/data/raw/jdf/2026-12-11/JDF_mestske.zip')}
for (src,lic),(c,n,L,ver) in sorted(cands.items()):
    i=zipfile.ZipFile(io.BytesIO(Z[src].read(n))); F={x.lower():x for x in i.namelist()}
    g=lambda k:rows(i.read(F[k])) if k in F else []
    dis=L[16] if len(L)>16 else None
    pk={r[0]:r[1] for r in g('pevnykod.txt') if len(r)>1}
    st={r[0]:(r[1],r[2],r[3],r[4],r[5] if len(r)>5 else '') for r in g('zastavky.txt') if len(r)>4}
    dop={r[0]:r[2] for r in g('dopravci.txt') if len(r)>2}
    ck=collections.defaultdict(list)
    for r in g('caskody.txt'):
        if len(r)>6 and r[0]==lic: ck[r[1]].append((r[4],d(r[5]),d(r[6]) or d(r[5])))
    def runs(sp):
        codes=[pk.get(x,'') for x in sp[2:12] if x]
        days=[x for x in codes if x in('X','+')or x in('1','2','3','4','5','6','7')]
        ok=(not days) or ('X' in days) or (str(DAY.isoweekday()) in days)
        T=ck.get(sp[1],[])
        only=[t for t in T if t[0]=='3']; rng=[t for t in T if t[0]=='1']; neg=[t for t in T if t[0]=='4']; also=[t for t in T if t[0]=='2']
        inr=lambda t:t[1] and t[2] and t[1]<=DAY<=t[2]
        if only: return any(inr(t) for t in only)
        if any(inr(t) for t in also): return True
        if rng and not any(inr(t) for t in rng): return False
        if any(inr(t) for t in neg): return False
        return ok
    trips={sp[1] for sp in g('spoje.txt') if len(sp)>2 and sp[0]==lic and runs(sp)}
    allt=sum(1 for sp in g('spoje.txt') if len(sp)>2 and sp[0]==lic)
    calls=collections.Counter(); t13=0; km=0; tt={}
    for r in g('zasspoje.txt'):
        if len(r)<9 or r[0]!=lic or r[1] not in trips: continue
        tx=[x for x in r[5:14] if len(x)==4 and x.isdigit()]
        if not tx: continue
        tm=tx[-1]
        calls[r[3]]+=1
        m=int(tm[:2])*60+int(tm[2:]); tt.setdefault(r[1],[]).append(m)
        ix=next(j for j in range(5,min(14,len(r))) if len(r[j])==4 and r[j].isdigit())
        for j in (ix-1,ix-2):
            x=r[j].replace(',','.')
            if j>4 and x and x.replace('.','').isdigit() and float(x)<1500: km=max(km,float(x)); break
    pm=sum(1 for v in tt.values() if 13*60<=min(v)<19*60)
    okc=collections.Counter(); towns=collections.Counter(); ctry=collections.Counter()
    for s,k in calls.items():
        if s in st: okc[st[s][3]]+=k; towns[st[s][0]]+=k; ctry[st[s][4]]+=k
    out.append(dict(src=src,lic=lic,name=L[1],ico=L[2],op=dop.get(L[2],''),typ=L[3],mode=L[4] or 'A',vf=str(c[0]),trips=len(tt),allt=allt,pm=pm,km=km,stops=len(calls),okres=okc.most_common(),towns=towns.most_common(12),ntowns=len(towns),ctry=ctry.most_common(),ver=ver,
      seq=[list(st[s][:4]) for s in calls if s in st]))
os.makedirs(f'{BASE}/data/derived',exist_ok=True)
json.dump(out,open(f'{BASE}/data/derived/inventory_{TAG}.json','w'),ensure_ascii=False)
C=collections.Counter((o['src'],o['typ'],o['mode'],o['trips']>0) for o in out)
for k,v in sorted(C.items()): print(k,v)
