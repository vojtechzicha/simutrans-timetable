"""states/2026-09-29.json -> states/2026-12-15.json: the DPMO timetable valid from 22 Nov 2026, read on Tue 15 Dec (11 Dec 2026)."""
import json
s=json.load(open('states/2026-09-29.json',encoding='utf-8'))
s['network_date']='2026-12-15'; s['gtfs'].update(raw='2026-12-11',service_date='20261215')
CG='Na Vlčinci CZECH-GEN'
out=[]
for x in s['simutrans_lines']:
    i=x['id']
    if i=='17': x['entries']=[['17',CG,'Nemilany'],['17','Nemilany',CG]]; x['name']=x['name'].replace('Farmak',CG)
    if i=='20':
        x['entries']=[['20',CG,'Chomoutov, škola'],['20','Chomoutov, škola',CG]]; x['name']=x['name'].replace('Farmak',CG)
        x['text']='Three peak trips run Chomoutov – Tržnice only (15:20, 16:00, 16:20); they are folded into the Chomoutov row, where the Simutrans line takes two of the three departures an hour.'
    if i=='18': x['entries']=[['18','Tržnice','Skrbeň'],['18','Skrbeň','Tržnice']]; x['name']='18 Tržnice – Skrbeň'
    if i=='27':
        x['entries']=[['27','Tržnice','Globus']]; x['name']='27 Tržnice – Globus – Tržnice'
        x['text']='27 runs from Tržnice to Globus and straight back, every 45 min in the afternoon, with one bus. One timed entry, at Tržnice; Globus needs no time (45 divides 1440).'
    if i=='11R':
        x['text']='Line 11 runs from Hlavní nádraží to three ends: Radíkov, Svatý Kopeček, ZOO and Lošov, Svolinského. Also at cannot change the route, so each end is its own Simutrans line. The record of 29 Sep does not say which end the logged bus ran; it is put on 11 Radíkov, a choice.'
    if i=='11L':
        out.append(dict(id='11Z',records='11',name='11 Hlavní nádraží – Svatý Kopeček, ZOO',entries=[['11','Hlavní nádraží','Svatý Kopeček, ZOO'],['11','Svatý Kopeček, ZOO','Hlavní nádraží']],chip='split, a choice',text='The trips of line 11 that end at Svatý Kopeček, ZOO as their own Simutrans line (see 11 Radíkov). Its buses are designed.'))
    out.append(x)
s['simutrans_lines']=out
s['fit']['overrides']['21|Aquapark'].update(R=[20],first=890,last=950,_why='every 30 as in the peak (14:50–15:50; 16:22 is 2 min later); the 16:52 runs to the garage (Ladova) in reality, so the Simutrans line keeps one more return trip than the timetable')
ov=s['fit']['overrides']
for x in s['simutrans_lines']:
    if x['id']=='31':
        x['entries']=[['31','Hlavní nádraží','Týneček'],['31','Týneček','Hlavní nádraží']]; x['name']='31 Hlavní nádraží – Týneček'; x['rate']=1
        x['text']='31 runs to Týneček (three trips each way in the afternoon) and to Sigma (three more). The Simutrans line goes to Týneček and calls at Sigma and AŽD on the way back, as the 15:09 does, so every stop has its bus with one bus. The trips that only go to Sigma (14:34, 15:38, 16:09) are left out.'
ov['31|Hlavní nádraží']={'I':60,'R':[55],'first':1015,'last':1015,'_why':'16:55 (14:56 is 1 min later)'}
ov['31|Týneček']={'I':60,'R':[9],'first':909,'last':1029,'_why':'15:09 and 17:09'}
ov['18|Tržnice']={'I':60,'R':[33],'first':873,'last':933,'_why':'14:33 and 15:33; the 16:38 is 5 min later'}
ov['18|Skrbeň']={'I':60,'R':[56],'first':956,'last':956,'_why':'15:56 (14:58 and 17:01 are 2 and 5 min later)'}
ov['20|'+CG]={'I':60,'R':[25,50],'first':985,'last':1010,'_why':'16:25 and 16:50; from 15:10 to 15:55 the buses run every 22 or 23 min'}
ov['20|Chomoutov, škola']={'I':60,'R':[20,40],'first':860,'last':1000,'_why':'two of the three real departures an hour (every 20 min, 14:20 to 16:40), as many as leave the other end; the 15:20, 16:00 and 16:20 really end at Tržnice'}
for x in s['simutrans_lines']:
    if x['id']=='20': x['entries'][1].append({'merge':[['20','Chomoutov, škola','Tržnice']]}); x['rate']=2
    if x['id']=='18': x['rate']=1
R=[('Timetable of Tue 29 Sep 2026; buses logged that day','Timetable of Tue 15 Dec 2026; buses logged on Tue 29 Sep 2026'),('The bus timetable of Tue 29 Sep 2026','The bus timetable of Tue 15 Dec 2026')]
def walk(v):
    if isinstance(v,str):
        for a,b in R: v=v.replace(a,b)
        return v
    if isinstance(v,list): return [walk(x) for x in v]
    if isinstance(v,dict): return {k:walk(x) for k,x in v.items()}
    return v
s['texts']=walk(s['texts'])
json.dump(s,open('states/2026-12-15.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
