import json, sys, collections
P='/Users/vojtechzicha/Documents/personal/transport fun/Simutrans-Timetable/pipeline/'
O=json.load(open(P+'odis-regional-opavsko/data/derived/trips.json'))
N={}
for b in ('opavsko','opava'): N.update(json.load(open(P+b+'/data/derived/trips.json')))
hm=lambda t:'%d:%02d'%(t//60%24,t%60)
def norm(t):
    s=[];tt=[]
    for x,y in zip(t['stops'],t['times']):
        if not s or s[-1]!=x: s.append(x); tt.append(y)
    return tuple(s),tuple(tt)
for L in sys.argv[1:]:
    o=[norm(t) for t in O.get(L,[])]; n=[norm(t) for t in N.get(L,[])]
    oc=collections.Counter(o); nc=collections.Counter(n)
    gone=list((oc-nc).elements()); new=list((nc-oc).elements())
    print(f'=== {L}: {len(gone)} gone, {len(new)} new')
    used=set()
    for g in sorted(gone,key=lambda x:x[1][0]):
        # best match: same ends, nearest dep
        c=[(abs(x[1][0]-g[1][0]) + (0 if x[0][0]==g[0][0] else 100) + (0 if x[0][-1]==g[0][-1] else 100), i) for i,x in enumerate(new) if i not in used]
        if c and min(c)[0]<200:
            i=min(c)[1]; used.add(i); x=new[i]
            sd=[s for s in g[0] if s not in x[0]]; sa=[s for s in x[0] if s not in g[0]]
            shift=x[1][0]-g[1][0]; dur=(x[1][-1]-x[1][0])-(g[1][-1]-g[1][0])
            print(f'  {hm(g[1][0])} {g[0][0][:28]} > {g[0][-1][:28]}  ->  {hm(x[1][0])} {x[0][0][:28]} > {x[0][-1][:28]}  shift {shift:+d} run {dur:+d}' + (f' -stops {sd}' if sd else '') + (f' +stops {sa}' if sa else ''))
        else: print(f'  - {hm(g[1][0])} {g[0][0][:30]} > {g[0][-1][:30]} {hm(g[1][-1])}')
    for i,x in enumerate(new):
        if i not in used: print(f'  + {hm(x[1][0])} {x[0][0][:30]} > {x[0][-1][:30]} {hm(x[1][-1])}')
