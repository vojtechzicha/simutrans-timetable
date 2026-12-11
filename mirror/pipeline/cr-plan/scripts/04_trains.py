import json,collections,datetime as dt
T=json.load(open('md-cr/data/derived/jr2027/trains.json'))
def runs(t,day):
    i=(day-dt.date.fromisoformat(t['start'])).days
    return 0<=i<len(t['bitmap']) and t['bitmap'][i]=='1'
D=[dt.date(2027,1,11)+dt.timedelta(i) for i in range(5)]
ST={'0001','0028','0029','0030'}
S=collections.defaultdict(list)
for t in T:
    if not all(runs(t,d) for d in D): continue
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
