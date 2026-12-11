import json,collections,datetime as dt
T=json.load(open('md-cr/data/derived/jr2027/trains.json'))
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
S=collections.defaultdict(list)
for t in T:
    if id(t) not in WORKDAY: continue
    L=[l for l in t['locs'] if ST&set(l['act'])]
    if len(L)<2: continue
    sv=collections.Counter(l['svc'] for l in t['locs']).most_common(1)[0][0]
    od=collections.Counter(l['order'] for l in t['locs'] if l['order']).most_common(1)
    S[sv].append((t,L,od[0][0] if od else None))
def s(x): return (len(str(x)),str(x))
out=[]
for sv in sorted(S,key=s):
    V=S[sv]; ends=collections.Counter(tuple(sorted((L[0]['name'],L[-1]['name']))) for _,L,_ in V)
    o=collections.Counter(x[2] for x in V).most_common(2)
    print(sv,len(V),'|',o,'|',[(f'{a}–{b}',n) for (a,b),n in ends.most_common(3)])
