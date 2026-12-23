import csv,json,pathlib
p=pathlib.Path(__file__).parent
def read(path):return list(csv.DictReader(path.open(encoding='utf-8-sig')))
def emit(path,values):path.write_text('\n'.join('const '+k+'='+json.dumps(v,ensure_ascii=False)+';' for k,v in values.items()),encoding='utf-8')
registry=[]; pricing={}; enhancements={}
for key,name in [('adeptus_mechanicus','Adeptus Mechanicus'),('tau_empire','T’au Empire')]:
 f=p/'factions'/key; units=[u for u in read(f/'units.csv') if u['unit_id'] not in ('secutarii_hoplites','secutarii_peltasts')]; ids={u['unit_id'] for u in units}; rows=[]; seen=set(); price={}
 for r in read(f/'unit_points.csv'):
  if r['unit_id'] not in ids:raise ValueError(r)
  for k in ['models','from_unit','points']:r[k]=int(r[k])
  k=(r['unit_id'],r['models'],r['from_unit']);assert k not in seen and min(r['models'],r['from_unit'],r['points'])>0,r;seen.add(k);rows.append(r)
  entry=price.setdefault(r['unit_id'],{'tiers':[],'upgrades':[]}); tier=next((t for t in entry['tiers'] if t['from']==r['from_unit']),None)
  if tier is None:tier={'from':r['from_unit'],'sizes':{}};entry['tiers'].append(tier)
  tier['sizes'][r['models']]=r['points']
 assert set(price)==ids,(key,ids-set(price))
 for entry in price.values():
  entry['tiers'].sort(key=lambda t:t['from']);assert entry['tiers'][0]['from']==1;assert all(set(t['sizes'])==set(entry['tiers'][0]['sizes']) for t in entry['tiers'])
 for r in read(f/'weapon_upgrade_points.csv'):price[r['unit_id']]['upgrades'].append({'weapon':r['weapon'],'cost':int(r['cost'])})
 pricing[key]=price; enhancements[key]=[{**r,'cost':int(r['cost'])} for r in read(f/'enhancements.csv')] if (f/'enhancements.csv').exists() else []
 registry.append(dict(id=key,name=name,units=units,points=[r for r in rows if r['from_unit']==1],detachments=[{**r,'cost':int(r['cost'])} for r in read(f/'detachments.csv')],cards=json.loads((f/'cards.json').read_text()),battlefield=key=='adeptus_mechanicus'))
 print(key,len(ids),len(rows),'price rows validated')
result={};f=p/'factions/adeptus_mechanicus';schema=json.loads((p/'data/schema.json').read_text())
for group,tables in schema.items():
 result[group]={}
 for name,fields in tables.items():
  if name=='unit_points':result[group][name]=[{k:str(r[k]) for k in fields} for r in registry[0]['points']];continue
  rows=read(f/(name+'.csv'))
  for row in rows:
   for k,kind in fields.items():
    if kind=='int':row[k]=int(row[k])
    elif kind=='float':row[k]=float(row[k])
    elif kind=='bool':row[k]=row[k].lower()=='true'
  result[group][name]=rows
result.update(json.loads((f/'metadata.json').read_text()));emit(p/'data.js',result);emit(p/'factions.js',{'FACTIONS':registry});emit(p/'pricing-data.js',{'FACTION_PRICES':pricing,'FACTION_ENHANCEMENTS':enhancements})
