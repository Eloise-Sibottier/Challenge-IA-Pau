from pathlib import Path
import csv, json, math, sys

def valeur(s):
    if s in ('', 'nan', 'NaN'): return None
    if s.lower() in ('true','false'): return s.lower() == 'true'
    try:
        x=float(s)
        return x if math.isfinite(x) else None
    except ValueError: return s

base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with (base/'troncons.csv').open(encoding='utf-8-sig',newline='') as f:
    rows={r['troncon_id']:{k:valeur(v) for k,v in r.items()} for r in csv.DictReader(f)}
data=json.loads((base/'troncons.geojson').read_text(encoding='utf-8'))
ids=[f['properties']['troncon_id'] for f in data['features']]
if len(ids)!=len(set(ids)) or set(ids)!=set(rows): raise ValueError('Identifiants CSV et GeoJSON incohérents')
for f in data['features']:
    f['properties']=rows[f['properties']['troncon_id']]
template=Path(__file__).with_name('modele_site.html').read_text(encoding='utf-8')
out=base.parent/'Analyse_vibratoire.html'
out.write_text(template.replace('__METROVIB_DATA__',json.dumps(data,ensure_ascii=False,allow_nan=False).replace('</','<\\/')),encoding='utf-8')
print(out)
