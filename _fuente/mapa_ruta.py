import json,math
T=json.load(open('wa/package/countries-110m.json'))
sc,tr=T['transform']['scale'],T['transform']['translate']
arcs=[]
for a in T['arcs']:
    x=y=0;pts=[]
    for dx,dy in a: x+=dx;y+=dy;pts.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    arcs.append(pts)
def arc(i): return arcs[i] if i>=0 else arcs[~i][::-1]
LON0,LON1,LAT0,LAT1=-120,-30,-57,34
W=600
def merc(lat): return math.log(math.tan(math.pi/4+math.radians(lat)/2))
Y0,Y1=merc(LAT1),merc(LAT0)
H=W*(Y1-Y0)/math.radians(LON1-LON0)*-1
def P(lon,lat): return ((lon-LON0)/(LON1-LON0)*W,(merc(lat)-Y0)/(Y1-Y0)*H)
def ring(r):
    pts=[]
    for i in r:
        a=arc(i); pts+= a if not pts else a[1:]
    if not any(LON0-5<x<LON1+5 and LAT0-5<y<LAT1+5 for x,y in pts): return ''
    out=[];last=None
    for x,y in pts:
        q=P(max(min(x,LON1+8),LON0-8),max(min(y,LAT1+8),LAT0-8));q=(round(q[0]),round(q[1]))
        if q!=last: out.append(q);last=q
    if len(out)<3: return ''
    return 'M'+'L'.join(f'{a:g},{b:g}' for a,b in out)+'Z'
HL={'Cuba':'cu','Guyana':'gy','Uruguay':'uy','Mexico':'mx'}
paths={}
for g in T['objects']['countries']['geometries']:
    n=g['properties']['name'];t=g['type']
    polys=[g['arcs']] if t=='Polygon' else g['arcs'] if t=='MultiPolygon' else []
    d=''.join(ring(r) for p in polys for r in p)
    if d: paths[n]=d
base=''.join(v for k,v in paths.items() if k not in HL)
hl={HL[k]:paths[k] for k in HL}
pts={k:P(*v) for k,v in {'cu':(-79.5,21.9),'gy':(-58.9,5.4),'uy':(-56.2,-34.9),'mx':(-99.1,19.4)}.items()}
json.dump({'W':W,'H':round(H),'base':base,'hl':hl,'pts':pts},open('sitio/mapa_ruta.json','w'))
print(W,round(H),len(base),{k:len(v) for k,v in hl.items()},pts)
