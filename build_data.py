import csv,json,pathlib
p=pathlib.Path(__file__).parent
schema=json.loads((p/'data/schema.json').read_text())
result={}
for group,tables in schema.items():
 result[group]={}
 for name,fields in tables.items():
  with (p/'data'/ (name+'.csv')).open(newline='',encoding='utf-8-sig') as f:
   rows=list(csv.DictReader(f))
  if not rows or set(rows[0])!=set(fields): raise ValueError(name+' invalid columns or empty table')
  for row in rows:
   for key,kind in fields.items():
    if kind=='int': row[key]=int(row[key])
    elif kind=='float': row[key]=float(row[key])
    elif kind=='bool': row[key]=row[key].lower()=='true'
  result[group][name]=rows
result.update(json.loads((p/'data/metadata.json').read_text()))
(p/'data.js').write_text('\n'.join('const '+k+'='+json.dumps(v)+';' for k,v in result.items()),encoding='utf-8')
