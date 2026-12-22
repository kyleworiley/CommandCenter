import csv,json,re,sys, pathlib
from bs4 import BeautifulSoup
root=pathlib.Path(__file__).parent
source=pathlib.Path(sys.argv[1])
registry=[]
for key,name in [('adeptus_mechanicus','Adeptus Mechanicus'),('tau_empire','T’au Empire')]:
 p=root/'factions'/key;p.mkdir(parents=True,exist_ok=True)
 ds=BeautifulSoup(next(source.glob(name+' — Datasheets*')).read_text(),'html.parser'); rules=BeautifulSoup(next(source.glob(name+' [W]*.html'),source/(name+' [Warhammer 40,000 11th edition].html')).read_text(),'html.parser')
 units=[];points=[];cards={};dets=[]
 for d in ds.select('.datasheet'):
  title=d.select_one('.dsH2Header > div').get_text(' ',strip=True)
  if 'sLegendary' in d.get('class',[]) and not (key=='adeptus_mechanicus' and title in ['X-101','Terrax-pattern Termite']):continue
  uid=re.sub(r'[^a-z0-9]+','_',title.lower()).strip('_');units.append(dict(unit_id=uid,name=title));cards[uid]=d.get_text(' ',strip=True).split('STRATAGEMS')[0]
  for h in d.select('.dsUnitCostHeader'):
   for tr in h.parent.parent.select('tr'):
    tag=tr.select_one('.PriceTag');cells=tr.select('td')
    if tag and len(cells)==2:
     m=re.fullmatch(r'(\d+) models?',cells[0].get_text(strip=True));v=tag.get_text(strip=True)
     if m and v.isdigit():points.append(dict(unit_id=uid,models=int(m[1]),points=int(v)))
 for h in rules.select('h2.outline_header'):
  m=re.fullmatch(r'(.+?)\s*(\d+)DP',h.get_text(' ',strip=True))
  if m:dets.append(dict(name=m[1].strip(),cost=int(m[2])))
 for filename,rows,fields in [('units',units,['unit_id','name']),('unit_points',points,['unit_id','models','points']),('detachments',dets,['name','cost'])]:
  with (p/(filename+'.csv')).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
 (p/'cards.json').write_text(json.dumps(cards,ensure_ascii=False))
 registry.append(dict(id=key,name=name,units=units,points=points,detachments=dets,cards=cards,battlefield=key=='adeptus_mechanicus'))
 print(name,len(units),len(points),len(dets))
(root/'factions.js').write_text('const FACTIONS='+json.dumps(registry,ensure_ascii=False)+';')
