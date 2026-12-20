"""R9. Alle lengtes in mm. Oorsprong = linker voorhoek onder de vloer."""
from pathlib import Path
from math import hypot
import collections, itertools, json, math, sys
from illustrate import iso

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'broncode' / 'data'
d = json.loads((DATA / 'cabine.json').read_text(encoding="utf-8"))
P = {p["code"]: p for p in d["items"]}
ordr, plan = d["order"], d["plan"]
xs = [22,361,700,1039,1411,1750,2089,2428]
assert len(plan)==21 and sum(row[3] for row in plan)==5226 and plan[-1][3]==3932
for a,b in itertools.combinations(P.values(),2):
 assert min(min(x+u,y+v)-max(x,y) for x,u,y,v in zip(a['p'],a['s'],b['p'],b['s']))<=0
def gparts(g,m):return [a for a in P.values() if a['g']==g and a['m']==m]
holes=[]
def put(g,typ,x,y,z,vec,name):
 i='xyz'.index(vec[-1]);p=[x,y,z];q=p[:];q[i]+=typ*(1 if vec[0]=='+' else -1)
 holes.append((g,typ,p,q,name))
def twin(g,xx,yy,zz,vec,j,desc):
 for u in [20,50]:
  p=[xx,yy,zz];p[j]+=u;put(g,80,*p,vec,desc)
for x in xs:
 for y,v in [(0,'+y'),(1800,'-y')]:twin('F',x,y,0,v,2,'rand')
for g,ky,z in [('C',1203,2546)]:
 for x,y in zip(xs,xs[1:]):
  for a in (90,52):put(g,80,x+66,ky-a,z+(20 if g=='F' else 50),'-x','hulp')
  twin(g,x+44,ky+44,z,'-y',2,'klosL')
  twin(g,y+22,ky+22,z,'-x',2,'klosR')
for g,a in [('V',0),('A',1730)]:
 for x in [25,625,1225,1825,2425]:
  for z,v in [(88,'+z'),(2534,'-z')]:twin(g,x,a,z,v,1,'stijl')
 for x in [155,470,800,1080,1370,1660,1980,2290]:
  put(g,120,x,22 if g=='V' else 1778,132,'-z','voet')
for g,x in [('L',0),('R',2380)]:
 for y in ([104,705,1306,1696] if g=='L' else [104,1136,1696,172,620,1068]):
  twin(g,x,y,2534,'-z',0,'kop')
 for y in ([104,705,1306,1696] if g=='L' else [1092,1136,1696]):twin(g,x,y,88,'+z',0,'voetstijl')
 for y in ([245,535,870,1160,1450,1595] if g=='L' else [126,1260,1520,1610]):put(g,120,(22 if g=='L' else 2428),y,132,'-z','voet')
 for y,v in [(0,'+y'),(1800,'-y')]:
  for z in [170,655,1160,1660,2160,2310]:put(g,120,(25 if g=='L' else 2425),y,z+88,v,'hoek')
for y in [177,620,1063]:twin('R',2380,y,2168,'+z',0,'korte stijl')
for y,v in [(82,'+y'),(1158,'-y')]:twin('R',2380,y,2190,v,0,'latei')
for z in [255,670,1085,1500,1915]:
 for y,v in [(170,'-y'),(1070,'+y')]:put('R',80,2415,y,z+88,v,'dubbel')
for y,v in [(176,'+y'),(1064,'-y')]:
 for z in [115,2143]:twin('D',2380,y,z,v,0,'blad')
for x in xs:
 for y in [35,1765]:put('C',120,x,y,2616,'-z','dak')
for x in (22,2428):
 for y in [300,600,925,1080,1390,1600]:put('C',120,x,y,2616,'-z','dakzij')
# boards. Dimensions from the outside corner, heights from the finished deck.
lines=collections.defaultdict(list)
def line(g,code,ty,fixed,vals,descr=''):
 for v in fixed:
  for k in vals:
   a,b=(v,k) if ty=='v' else (k,v)
   pt,vec={'F':((a,b,88),'-z'),'A':((a,1718,88+b),'+y'),'V':((a,82,88+b),'-y'),'L':((82,a,88+b),'-x'),'R':((2368,a,88+b),'+x'),'D':((2368,176+a,93+b),'+x'),'C':((a,b,2546 if descr=='boven' else 2534),'-z' if descr=='boven' else '+z')}[g]
   put(g,50,*pt,vec,code)
 lines[g].append([code,ty,fixed,vals,descr])
# Blad 29 bevat de prefabvariant. Op blad 35 staan de alternatieve randen.
prefab = '--plaats' not in sys.argv
for group, rows in d["lines"].items():
 for tag, direction, fixed, points, side in rows:
  if not prefab and group == 'C' and direction == 'v' and fixed == [22,2428]:
   fixed, side = [35,2415], 'boven'
  line(group,tag,direction,fixed,points,side)

def dist(a,b):return math.sqrt(sum(max(0,max(min(x,y),min(u,v))-min(max(x,y),max(u,v)))**2 for x,y,u,v in zip(a[2],a[3],b[2],b[3])))
levels=[280,730,1225,1715,2240]
for h in levels:
 for x in [25,2425]:
  put('A',50,x,1800,h+88,'-y','koord')
  put('V',50,x,0,h+88,'+y','koord')
 for y in [104,1696]:put('L',50,0,y,h+88,'+x','koord')
 for y in [104 if h>2124 else 1136,1696]:put('R',50,2450,y,h+88,'-x','koord')
