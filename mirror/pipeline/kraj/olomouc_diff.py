import json,stops as st,build as b,re,collections
old=st.load('../olomouc/data/raw/gtfs/2026-09-17/gtfs.zip','2026-09-29',{str(i) for i in range(1,60)})
new=st.load('data/dpmo/gtfs_2026-12-11.zip','2026-12-15',{str(i) for i in range(1,60)})
new16=st.load('data/dpmo/gtfs_2026-12-11.zip','2026-12-16',{str(i) for i in range(1,60)})
print('trips old/new/new16',sum(map(len,old.values())),sum(map(len,new.values())),sum(map(len,new16.values())))
hm=lambda m:'%d:%02d'%(m//60,m%60)
for L in sorted(set(old)|set(new),key=int):
    A,B=old.get(L,[]),new.get(L,[])
    ka=sorted((t[0][1],t[0][0],t[-1][0],len(t)) for t in A); kb=sorted((t[0][1],t[0][0],t[-1][0],len(t)) for t in B)
    sa=collections.Counter(tuple(n for n,_ in t) for t in A); sb=collections.Counter(tuple(n for n,_ in t) for t in B)
    pa=[x for x in ka if 14*60<=x[0]<18*60]; pb=[x for x in kb if 14*60<=x[0]<18*60]
    d=sum((collections.Counter(pa)-collections.Counter(pb)).values()); e=sum((collections.Counter(pb)-collections.Counter(pa)).values())
    ds={n for t in sa for n in t}^{n for t in sb for n in t}
    print(L,'trips',len(A),len(B),'| 14-18h',len(pa),len(pb),'gone',d,'new',e,'| stops changed',sorted(ds)[:8])
