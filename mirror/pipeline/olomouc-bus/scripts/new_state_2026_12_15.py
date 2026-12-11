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
s['fit']['overrides']['21|Aquapark'].update(R=[22],first=982,last=1012,_why='16:22 and 16:52, when a bus that left at :12 or :42 is there (14:50, 15:20 and 15:50 are 2 min earlier); the 16:52 really runs to the garage (Ladova)')
ov=s['fit']['overrides']
for x in s['simutrans_lines']:
    if x['id']=='31':
        x['entries']=[['31','Hlavní nádraží','Sigma'],['31','Hlavní nádraží','Týneček']]; x['name']='31 Hlavní nádraží – Sigma / Týneček'; x['rate']=1; x['need']=[1,60]
        x['text']='31 has two ends, Sigma and Týneček, three trips each way to both in the afternoon, and one bus that runs them in turn (14:34 Sigma, 14:56 Týneček). The Simutrans line does the same: Hlavní nádraží – Sigma – Hlavní nádraží – Týneček – Hlavní nádraží, every hour. Only the two departures from Hlavní nádraží are timed; the bus turns straight back at Sigma and Týneček (no timetable there).'
    if x['id']=='25':
        x['entries']=[['25','Kaufland','Nový Dvůr'],['25','Nový Dvůr','Kaufland']]; x['name']='25 Kaufland – Nový Dvůr'; x['need']=[2,120]
        x['text']='25 is an hourly, irregular line: Kaufland – Hlavní nádraží – Hamerská – Nový Dvůr. Most buses in the afternoon start and end at Kaufland, two stops before Hlavní nádraží, which no other line serves. The short trips (to Hamerská, Holice and Kaufland, sklad) are left out. The real buses turn in no time at both ends; the Simutrans line has 2 buses, so each can wait.'
s['simutrans_lines'].append(dict(id='42',records='42',name='42 Nová Ulice – Fakultní nemocnice – Nová Ulice',entries=[['42','Nová Ulice','Nová Ulice']],chip='circular',need=[1,36],text='The hospital shuttle: a loop from Nová Ulice round Fakultní nemocnice, about every 35 min until 15:44 (every 36 here, which divides the day). Four stops are only on it.'))
s['lines']=s['lines']; s['not_peak'].pop('42',None)
s['alias']['25']={'Hlavní nádraží':'Kaufland'}
s['turn']=s.get('turn',[])+['31|Hlavní nádraží']
ov['31|Hlavní nádraží|Sigma']={'I':60,'R':[34],'first':874,'last':874,'_why':'14:34 (15:38 is 4 min later)'}
ov['31|Hlavní nádraží|Týneček']={'I':60,'R':[55],'first':1015,'last':1015,'_why':'16:55 (14:56 is 1 min later)'}
ov['25|Kaufland']={'I':60,'R':[22],'first':982,'last':982,'_why':'16:22 (15:20 is 2 min earlier)'}
ov['25|Nový Dvůr']={'I':60,'R':[50],'first':950,'last':1010,'_why':'15:50 and 16:50 (14:51 is 1 min later)'}
ov['42|Nová Ulice']={'I':36,'R':[9],'first':874,'last':944,'_why':'14:34, 15:09 and 15:44 within 1 min'}
ov['18|Tržnice']={'I':60,'R':[33],'first':873,'last':933,'_why':'14:33 and 15:33; the 16:38 is 5 min later'}
ov['18|Skrbeň']={'I':60,'R':[56],'first':956,'last':956,'_why':'15:56 (14:58 and 17:01 are 2 and 5 min later)'}
ov['20|'+CG]={'I':60,'R':[25,50],'first':985,'last':1010,'_why':'16:25 and 16:50; from 15:10 to 15:55 the buses run every 22 or 23 min'}
ov['20|Chomoutov, škola']={'I':60,'R':[0,40],'first':900,'last':1000,'_why':'two of the three real departures an hour (every 20 min, 14:20 to 16:40), as many as leave the other end: the ones that really run on past Tržnice at :40, and at :00 (15:00; the 16:00 ends at Tržnice)'}
ov['15|Hlavní nádraží']={'I':30,'R':[19],'first':890,'last':979,'_why':'14:50, 15:19, 15:49 and 16:19 within 1 min (the 14:24 and 15:19 come through from Černovír)'}
for x in s['simutrans_lines']:
    if x['id']=='15': x['text']='Two or three trips in the early afternoon come from Černovír or run on there; that is too few for a branch.'
    if x['id']=='21': x['text']='21 runs Hlavní nádraží – Aquapark every 30 min until 16:12; after that some trips turn at Tabulový vrch or run to the garage. Those are folded into the rows.'
    if x['id']=='20': x['entries'][1].append({'merge':[['20','Chomoutov, škola','Tržnice']]}); x['rate']=2
    if x['id']=='18': x['rate']=1
# 12 and 19 hand their buses to each other all afternoon: out to Průmyslová as 19, back as 12 (owner, 11 Dec 2026: "arrive by 19, leave as 12
# is just the fun thing I'd love the sheets to consider"). One circuit, 9 buses, as many as the two lines apart (5 + 4).
new=[]
for x in s['simutrans_lines']:
    if x['id']=='19': continue
    if x['id']=='12':
        x=dict(id='12+19',records='12',pool=['19'],name='12+19 Řepčín – Holice – Tabulový vrch – Průmyslová – Řepčín',rate=3,need=[9,180],chip='one circuit',
               entries=[['12','Řepčín, železárny','Holice',{'merge':[['12','Řepčín, železárny','Průmyslová']]}],['19','Holice','Tabulový vrch'],['19','Tabulový vrch','Průmyslová',{'merge':[['19','Tabulový vrch','Holice']]}],['12','Průmyslová','Řepčín, železárny']],
               text='12 and 19 are one line in the game, as the real buses run them: a bus comes to Holice as 12 and leaves as 19, comes to Průmyslová as 19 and leaves as 12. Every stop of both lines is on it, at the real minutes, with 9 buses, as many as the two lines apart.')
    new.append(x)
s['simutrans_lines']=new
for k in ('12|Řepčín, železárny','12|Holice'): ov.pop(k,None)
s['alias'].pop('12',None); s['alias'].pop('19',None)
s['turn']+=['12+19|'+z for z in ('Řepčín, železárny','Holice','Tabulový vrch','Průmyslová')]
ov['12+19|Řepčín, železárny']={'I':20,'R':[7],'first':827,'last':987,'_why':'every 20 from 13:47 to 16:27'}
ov['12+19|Holice']={'I':20,'R':[17],'first':877,'last':1037,'_why':'every 20 from 14:37 to 17:17'}
ov['12+19|Tabulový vrch']={'I':20,'R':[0],'first':780,'last':1020,'_why':'every 20 from 13:00 to 17:00; half of them end at Holice'}
ov['12+19|Průmyslová']={'I':20,'R':[3],'first':863,'last':983,'_why':'14:23, 14:43, 15:03, 16:03 and 16:23; the others start at Holice, at the same minutes there'}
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
