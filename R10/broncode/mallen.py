import cadquery as cq
import math,collections,struct,zipfile,json,os
from pathlib import Path
w=Path(__file__).resolve().parents[1]/'build'
root=w/'mallen'
root.mkdir(parents=True,exist_ok=True)
def box(a,b,c,x=0,y=0,z=0):return cq.Workplane("XY").box(a,b,c,centered=(False,False,False)).translate((x,y,z))
def hole(part,x,y,r=1.15):
 return part.cut(cq.Workplane("XY").center(x,y).circle(r).extrude(6).translate((0,0,-1)))
def notch(m,x,y,dx,dy):
 pts=[(x-dy*1.6,y+dx*1.6),(x+dy*1.6,y-dx*1.6),(x+dx*3.2,y+dy*3.2)]
 return m.cut(cq.Workplane("XY").polyline(pts).close().extrude(18).translate((0,0,-1)))
def guide(w,h,two=False):
 m=box(w+4,h+4 if two else h,4,-4,-4 if two else 0).union(box(4,h,12,-4,0,4))
 if two:m=m.union(box(w+4,4,12,-4,-4,4))
 return m
objs=[]
m=guide(44,40)
for x in [22,35]:
 m=hole(m,x,20);m=notch(m,x,0,0,1);m=notch(m,x,40,0,-1)
objs.append(('01_Hartlijn_22_35',m))
m=guide(70,44)
for x in [20,50]:m=hole(m,x,22)
m=notch(m,70,22,-1,0);m=m.cut(box(5,2,13,-4,21,4));m=notch(m,-4,22,1,0)
objs.append(('02_Dubbel_20_50',m))
m=guide(88,210,True)
for x in [22,66]:
 for y in [30,145,185]:m=hole(m,x,y)
objs.append(('03_Koppelplaat_88_210',m))
for n in [3,4]:
 m=box(34,24,4).union(box(30,n,8,2,12-n/2,4))
 for i in range(n):m=hole(m,17+(i-(n-1)/2)*5,5)
 objs.append(('0%d_Voeg_%dmm'%(n+1,n),m))
for idx,(nm,m) in enumerate(objs):
 a=m.val();bb=a.BoundingBox()
 assert a.isValid() and len(m.solids().vals())==1 and abs(bb.zmin)<1e-6
 for ex in ('stl','step'):
  dest=root/(nm+'.'+ex)
  cq.exporters.export(m,str(dest),tolerance=.025,angularTolerance=.15)
  if ex=='step':assert abs(cq.importers.importStep(str(dest)).val().Volume()-a.Volume())<.01
  else:
   data=dest.read_bytes()
   edges=collections.Counter()
   nv=struct.unpack_from('<I',data,80)[0]
   for i in range(nv):
    pts=[struct.unpack_from('<fff',data,84+i*50+12+j*12)for j in range(3)]
    for p,q in zip(pts,pts[1:]+pts[:1]):edges[p,q]+=1
   assert all(num==1 and edges[q,p]==1 for (p,q),num in edges.items())
 cq.exporters.export(m,str(w/(str(idx+1)+'.svg')),opt={'showAxes':False,'showHidden':False,'projectionDir':(1.05,-1.45,1.42),'width':520,'height':430,'strokeWidth':0.55})
 print(nm,bb.xlen,bb.ylen,bb.zlen,nv)
(root/'LEESMIJ.txt').write_text("""KANTOORCABINE R10   /   AFTEKENMALLEN

Elk model is beschikbaar als STL in millimeters en als bewerkbaar STEP-bestand.
Importeer per hulpmiddel één formaat. De grootste mal meet 92 × 214 mm.
Print de platte kant op het bed, op 100%, met de aanslagen omhoog.
Draai de aftekenmallen na het printen om zodat de aanslag tegen het hout ligt.
Voorgestelde startinstelling voor PLA of PETG is een laaghoogte van 0,2 mm en drie wandlijnen.
Controleer met een schuifmaat. Verwijder bramen. Test op een reststuk.
De gaten van 2,3 mm zijn voor een priem of potloodpunt. Haal de mal weg vóór je boort.
Deze modellen zijn digitaal gecontroleerd en nog niet fysiek geprint.

01   Leg de lange lip tegen een zichtbare rand van een regel. Gebruik het dichtstbijzijnde
     gaatje voor 22 op een vlak van 44, het andere voor 35 op een vlak van 70.
02   Leg de lip tegen de lange zijde van het vlak van 70. Lijn de twee inkepingen uit
     op de hartlijn van de achterliggende stijl. Prik op 20 en 50 vanaf de aanslag.
     Gebruik de uitzonderingen op de latei zoals aangegeven in de handleiding.
03   Klem de lange lip langs de zijkant van K en de korte lip tegen de onderrand.
     Markeer twee kolommen op 22 en 66. De rijen liggen 30, 145 en 185 mm boven
     de onderrand. Boor de zes gaten pas na het wegnemen van de mal.
04   Voegmaat 3. De drie gaatjes zijn een herkenningsteken. Ook bruikbaar voor het
     inspringen van de buitenstijlen van A en V.
05   Voegmaat 4. Te herkennen aan de vier gaatjes. Niet in de TG2-verbinding steken.
     Gebruik twee of meer afstandhouders per voeg en haal ze weg na het vastzetten.

Gebruik deze hulpstukken alleen om af te tekenen en tijdelijk afstand te houden.
Ze zijn niet bedoeld voor het dragen van een last, als boorgeleider of als verbinding.
""",encoding="utf-8")
with zipfile.ZipFile(w/'Aftekenmallen_R10.zip','w',zipfile.ZIP_DEFLATED)as z:
 for f in sorted(root.glob('*')):
  if f.name=='LEESMIJ.txt' or f.stem in {nm for nm,_ in objs}:z.write(f,f.name)
