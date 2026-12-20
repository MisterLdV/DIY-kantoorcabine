from base import *
import illustrate
illustrate.items=list(P.values())
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as hc
from reportlab.lib.pagesizes import A4,landscape
from textwrap import wrap
W,H=landscape(A4)
import os
FONT_DIR=Path(os.environ.get("INTER_DIR",DATA / "fonts"))
for f,fn in [("r","400Regular"),("b","700Bold")]:
 font=FONT_DIR/("Inter_"+fn+".ttf")
 if not font.exists():
  font=FONT_DIR/("Inter-"+fn[3:]+".ttf")
 if not font.is_file():
  raise FileNotFoundError("Zet INTER_DIR op de map met Inter-Regular.ttf en Inter-Bold.ttf.")
 fm.registerFont(TTFont(f,str(font)))
BUILD=ROOT/"build"
BUILD.mkdir(exist_ok=True)
C=Canvas(str(BUILD/"Projecthandleiding_Kantoorcabine_R9.pdf"),pagesize=(W,H))
C.setTitle('Kantoorcabine   /   Projecthandleiding R9');C.setAuthor('DIY kantoorcabine')
ink='#152F3B'; muted='#405D68'; teal='#006963'; sky='#EAF4F2'; pale='#F2F5F5'; rail='#BED2D2';red='#BC4423';peach='#FCEDE4';wood='#F1C387';oak='#9A602F';dark='#664527';blue='#145F9A';paper='#FFFFFF';wool='#D5E6BE';olive='#557144'; lilac='#D4DAF4'
colors=dict(F='#FADEAD',A='#ACE0DA',V='#C8EAD8',L='#C8DFF6',R='#FAC8B3',C=lilac,D='#EED3DD')
pn=0;chs=[];headings=[];marks=[]
def T(x,y,s,sz=10,b=False,col=ink,a='l',mw=None):
 s=str(s);font='b' if b else 'r'
 if mw:sz=min(sz,sz*mw/max(fm.stringWidth(s,font,sz),1))
 if sz<7:print('SMALL',pn,round(sz,1),s[:40])
 C.setFont(font,sz);C.setFillColor(hc(col));{'l':C.drawString,'c':C.drawCentredString,'r':C.drawRightString}[a](x,H-y,s)
def R(x,y,w,h,fill=None,edge=None,lw=.6,rad=0):
 C.setLineWidth(lw)
 if fill:C.setFillColor(hc(fill))
 if edge:C.setStrokeColor(hc(edge))
 if rad:C.roundRect(x,H-y-h,w,h,rad,fill=bool(fill),stroke=bool(edge))
 else:C.rect(x,H-y-h,w,h,fill=bool(fill),stroke=bool(edge))
def L(x,y,u,v,col=rail,lw=.7,dash=0):
 C.setStrokeColor(hc(col));C.setLineWidth(lw);C.setDash([dash,dash*.8] if dash else []);C.line(x,H-y,u,H-v);C.setDash([])
def dot(x,y,r=2,col=red,edge=None):
 C.setFillColor(hc(col))
 if edge:C.setLineWidth(.55);C.setStrokeColor(hc(edge))
 C.circle(x,H-y,r,fill=1,stroke=int(bool(edge)))
def arrow(x,y,u,v,col=red,lw=1.35):
 L(x,y,u,v,col,lw);a=math.atan2(v-y,u-x)
 for q in [-.45,.45]:L(u,v,u-5*math.cos(a+q),v-5*math.sin(a+q),col,lw)
def screw(x,y,u,v,col=red):
 a=math.atan2(v-y,u-x);dx=math.cos(a);dy=math.sin(a);L(x,y,u,v,col,1.8);L(x-4*dy,y+4*dx,x+4*dy,y-4*dx,col,2.4)
 for t in range(4,int(hypot(v-y,u-x)*.49),4):
  m=u-t*dx;n=v-t*dy;L(m-2*dy,n+2*dx,m+2*dy-1.6*dx,n-2*dx-1.6*dy,col,1)
def dim(x,y,u,v,s,col=teal):
 L(x,y,u,v,col,.7)
 if y==v:
  for a in [x,u]:L(a,y-3,a,y+3,col)
  T((x+u)/2,y-4,s,9,1,col,'c')
 else:
  for a in [y,v]:L(x-3,a,x+3,a,col)
  C.saveState();C.translate(x-4,H-(y+v)/2);C.rotate(90);C.setFont('b',9);C.setFillColor(hc(col));C.drawCentredString(0,0,str(s));C.restoreState()
def flow(x,y,w,s,size=10,ld=14,col=muted,b=False):
 line=''
 for wd in s.split():
  ss=(line+' '+wd).strip()
  if fm.stringWidth(ss,'b' if b else 'r',size)>w:
   T(x,y,line,size,b,col);line=wd;y+=ld
  else:line=ss
 T(x,y,line,size,b,col);return y
def url(x,y,w,h,link):
 if type(link)==int:C.linkRect('',f'p{link}',(x,H-y-h,x+w,H-y),relative=0,thickness=0)
 else:C.linkURL(link,(x,H-y-h,x+w,H-y),relative=0,thickness=0)
def tab(x,y,widths,titles,rows,ht=22,size=9.6,links=None,align=[]):
 for i,rec in enumerate([titles]+rows):
  a=x;yy=y+ht*i
  R(x,yy,sum(widths),ht,ink if not i else pale if i%2 else paper)
  for j,(s,w) in enumerate(zip(rec,widths)):
   T(a+(w-6 if j in align else 6),yy+ht*.5+size*.33,s,size if i else min(9,size),not i or not j,paper if not i else teal if not j else ink,'r' if j in align else 'l',w-12);a+=w
  if i and links:url(x,yy,sum(widths),ht,links[i-1])
 L(x,yy+ht,a,yy+ht)
def page(group,title,sub,tag=None):
 global pn
 if pn:C.showPage()
 pn+=1;headings.append(title);C.bookmarkPage('p'+str(pn));C.addOutlineEntry(str(pn).zfill(2)+'    '+title,'p'+str(pn))
 R(0,0,842,5,teal);T(32,27,'KANTOORCABINE     /     R9',9,1,teal);T(809,27,group.upper(),9,1,teal,'r')
 if tag:
  R(32,42,37,29,colors[tag],None,rad=4);T(50.5,63,tag,17,1,ink,'c')
 T(81 if tag else 32,65,title,22,1,ink,'l',722 if tag else 776)
 T(32,89,sub,10.4,False,muted,'l',775)
 L(32,557,809,557);T(32,576,'R9     /     16 DEC 2026     /     VOORONTWERP     /     MATEN IN MM     /     '+('SCHAAL 1 OP 1 BIJ 100%' if pn==33 else 'MATEN ZIJN LEIDEND'),8.1,1,muted)
 T(712,576,'Naar inhoud',8.8,1,teal,'r');url(643,562,75,22,2);T(809,576,str(pn).zfill(2)+'   /   36',9.4,1,ink,'r')
def step(x,y,w,k,title,s,sz=10):
 dot(x+10,y-4,10,teal);T(x+10,y-.5,k,10,1,paper,'c');T(x+29,y,title,11,1,ink,'l',w-29)
 return flow(x+29,y+17,w-29,s,sz,13.2)
def S(seq,x=449,y=126,w=360,dy=78,sz=10):
 for j,(a,b) in enumerate(seq):
  end=step(x,y+j*dy,w,j+1,a,b,sz)
  if end-y-j*dy>dy-12:print('STEP',pn,j,end-y-j*dy)
def band(title,s,y=475,h=66,warn=False):
 R(32,y,777,h,peach if warn else sky,None,rad=4);T(44,y+18,title,10.4,1,red if warn else teal)
 en=flow(44,y+35,750,s,9.9,13,ink)
 if en>y+h-5:print('BAND',pn,en-(y+h))
def checks(*aa,y=506):
 w=777/len(aa);R(32,y,777,36,sky,None,rad=4)
 for j,s in enumerate(aa):
  x=44+w*j;R(x,y+12,11,11,paper,teal,1);T(x+18,y+21,s,9.35,1,teal,'l',w-31)
def tip(x,y,w,title,body,h=79,warn=False):
 R(x,y,w,h,peach if warn else sky,None,rad=4);T(x+12,y+19,title,10.85,1,red if warn else teal,'l',w-24)
 if flow(x+12,y+36,w-24,body,9.8,13,ink)>y+h-6:print('TIP',pn,title)
def fig(mode,x,y,w,h):iso(C,mode,x,H-y-h,w,h,.47)
def cap(x,y,txt,w):T(x+w/2,y,txt,9,1,muted,'c',w)
def plaque(x,y,s,col=ink):
 w=fm.stringWidth(s,'b',9)+14;R(x-w/2,y-10,w,18,col,None,rad=3);T(x,y+2,s,9,1,paper,'c')
def inline(a):return '  ·  '.join(map(str,a))
def para(x,y,title,s,w=364):T(x,y,title,11,1,teal);return flow(x,y+17,w,s,10)
widths={'F':2450,'C':2450,'V':2450,'A':2450,'L':1636,'R':1636,'D':888}
def plot(g,x,y,w,h,mode='wood',lab=True,highlight=(),points=True):
 wide=widths[g];high=1800 if g in 'FC' else 2072 if g=='D' else 2446
 scale=min(w/wide,h/high);ox=x+(w-scale*wide)/2;oy=y+(h-scale*high)/2;bottom=oy+high*scale
 a,b=(0,1) if g in 'FC' else (0,2) if g in 'AV' else (1,2)
 xx=82 if g in 'LR' else 176 if g=='D' else 0;yy=0 if g in 'FC' else 93 if g=='D' else 88
 def coord(u,v):return ox+(u-xx)*scale,bottom-(v-yy)*scale
 def box(p):
  m,n=coord(p['p'][a],p['p'][b]+p['s'][b])
  return m,n,p['s'][a]*scale,p['s'][b]*scale
 R(ox,oy,wide*scale,high*scale,'#F9FAF8',rail)
 if mode=='wool':R(ox,oy,wide*scale,high*scale,wool)
 if mode=='board':
  for j,p in enumerate(gparts(g,'B')):
   u,v,aa,bb=box(p);R(u,v,aa,bb,[sky,'#F9E6C9',lilac][j],teal,.8)
 for p in gparts(g,'H'):
  u,v,aa,bb=box(p);id0=p['code'].split('-')[1]
  if mode=='board':continue
  R(u,v,aa,bb,red if id0 in highlight else ('#83B6A9' if id0[0]=='K' else wood),teal if id0[0]=='K' else oak,.5)
  if lab and id0[0]!='K' and max(aa,bb)>30:
   u+=aa/2;v+=bb/2
   if aa<bb:
    C.saveState();C.translate(u,H-v);C.rotate(90);C.setFillColor(hc(ink));C.setFont('b',7.4);C.drawCentredString(0,-2.5,id0);C.restoreState()
   elif bb>=6:T(u,v+2.35,id0,7.3,1,ink,'c')
 if mode=='board':
  for i,(tag,ty,fixed,vals,descr) in enumerate(lines[g]):
   for f in fixed:
    def at(k):
     u,v=(f,k) if ty=='v' else (k,f)
     return coord(u+(176 if g=='D' else 0),v+yy)
    first=at(vals[0]);last=at(vals[-1]);L(*first,*last,muted,.55,2)
    for k in vals:dot(*at(k),1.6,blue if descr=='boven' else red)
  for p in gparts(g,'B'):
   u,v,aa,bb=box(p)
   if g=='R' and p['code']=='R-B01':
    T(u+aa/2,oy-5,'R1',8.4,1,red,'c')
   if min(aa,bb)>22:plaque(u+aa*.37,v+bb*.39,p['code'].replace('-B0',''))
 elif points:
  for t,l,p,q,name in holes:
   if t!=g or l!=80:continue
   u,v=coord(p[a],p[b]);i,j=coord(q[a],q[b])
   if g not in 'FC':arrow(u-(i-u)*1.3,v-(j-v)*1.3,i,j,red,.9)
 if g=='R':
  x1,z1=coord(170,88);x2,z2=coord(1070,2168);R(x1,z2,x2-x1,z1-z2,paper)
  dim(x1,z1-13,x2,z1-13,'900');dim(x1+16,z1,x1+16,z2,'2080')
  T((x1+x2)/2+5,(z1+z2)/2,'INGANG',8.3,1,teal,'c')
 dim(ox,oy-18,ox+scale*wide,oy-18,str(wide));dim(ox-18,oy,ox-18,bottom,str(high))
 return coord
def mat(g,extra=''):
 by=collections.defaultdict(list)
 for a in gparts(g,'H'):by[max(a['s'])].append(a)
 return '    •    '.join([str(len(ps))+' × '+str(n) for n,ps in by.items()])+('    /    '+extra if extra else '')
def quant(g):return '   •   '.join(f'{sum(t==g and s==n for t,s,*_ in holes if _[-1]!='koord')} × S{n}' for n in [50,80,120] if any(t==g and s==n for t,s,*_ in holes))
# 1–4
page('01    /    Overzicht','Je eigen geïsoleerde werkplek','Een vaste cabine in een droge hal. Eén laag OSB aan de binnenzijde, een open houten buitenkant en een los deurblad rechts.')
R(32,109,365,333,'#FAF6EE');R(411,109,398,333,sky)
fig('frame',72,132,283,265);fig('inside',467,132,280,265)

cap(37,424,'BUITEN     2450 breed  ×  1800 diep  ×  2616 hoog',355)
cap(417,424,'BINNEN     2286 breed  ×  1636 diep  ×  2446 hoog',387)
T(44,125,'01    Raamwerk vanaf rechtsvoor',9,1,oak);T(423,125,'02    Opengewerkt met zicht op de werkplek',9,1,teal)
band('Vóór aankoop   /   controleer de vrije TG2-naad op blad 13 en de montagemethode op blad 35','De hoogte bestaat uit 88 vloer + 2446 vrije ruimte + 82 plafond. Houd ruimte vrij voor gereedschap boven en rondom de cabine. Het boorplan is op passing gecontroleerd. Laat draagkracht, stabiliteit en bevestigingen vóór uitvoering beoordelen.',458,83,True)
page('01    /    Indeling','Bureau aan de achterwand, ingang rechts','Kijk vanaf de gesloten voorwand naar het bureau. In alle plattegronden loopt X naar rechts en Y naar achteren.')
x=60;y=145;k=.158
def pb(u,v,w,h,fc,edge=None):R(x+u*k,y+(1800-v-h)*k,w*k,h*k,fc,edge)
pb(0,0,2450,1800,pale,rail)
for r in [(0,0,2450,82),(0,1718,2450,82),(0,82,82,1636),(2368,82,82,88),(2368,1070,82,648)]:pb(*r,wood,oak)
pb(1430,170,1020,728,'#CAE7DF');pb(120,898,1800,800,'#DBEBFA',blue)
dim(x,y-15,x+2450*k,y-15,'2450');dim(x-13,y,x-13,y+1800*k,'1800');dim(x+2450*k+13,y+730*k,x+2450*k+13,y+1630*k,'900')
T(221,184,'BUREAU   1800 × 800',11,1,blue,'c');R(188,196,65,21,paper,blue,1,2);R(199,226,43,12,paper,blue);R(253,227,8,10,paper,blue,1,3)
cx=x+1020*k;cy=y+1300*k;dot(cx,cy,300*k,paper,teal)
for j in range(5):
 a=j*2*math.pi/5;u=cx+math.sin(a)*39;v=cy-math.cos(a)*39;L(cx,cy,u,v,muted,2);dot(u,v,3,muted)
R(cx-24,cy-26,48,50,'#90C6B9',teal,1,8);R(cx-30,cy+21,60,8,teal,None,rad=4);T(cx,cy+3,'Ø 600',9,1,ink,'c')
arrow(446,357,309,357,teal,2);T(371,346,'728 vrij',10,1,teal,'c');dim(125,145+902*k,125,145+1718*k,'816')
dim(x+1920*k,231,x+2368*k,231,'448')
for u,v,lab in [(1240,1759,'A'),(1240,41,'V'),(41,1040,'L'),(2409,1370,'R')]:
 dot(x+k*u,y+k*(1800-v),8.4,ink);T(x+k*u,y+k*(1800-v)+3.3,lab,9.3,1,paper,'c')
T(x,447,'0,0   /   LINKSVOOR',8.5,1,red);dot(x,y+1800*k,3,red);T(445,447,'VOORWAND',8.5,1,muted,'r')
nav=[(3,'Inkopen en controleren'),(5,'Balken zagen'),(7,'OSB en steenwol verdelen'),(10,'Voorboren en lijnen uitzetten'),(12,'Vloer'),(16,'Voor- en achterwand'),(19,'Linkerwand en hoekverbindingen'),(22,'Rechterwand en deurvoet'),(27,'Plafond'),(30,'Los deurblad'),(33,'Papieren mallen op ware grootte'),(34,'3D-printbare aftekenmallen'),(35,'Plafond in delen of als geheel'),(36,'Eindcontrole en bronnen')]
tab(494,112,[45,270],['Blad','Klik om naar het hoofdstuk te gaan'],[[str(n).zfill(2),s] for n,s in nav],21.5,9.45,[n for n,s in nav])
band('Proefopstelling op de vloer','Teken het bureau vanaf X 120 en Y 898. Er blijft links 38 en achter 20 vrij. Van de deuropening van 900 ligt 172 naast het blad. Test stoel, instap, het hele bereik van een zit-stabureau en de draaicirkel van de deur. Meubels vallen buiten de stuklijst.')
page('02    /    Inkopen','Boodschappenlijst bij Bouwcenter Meijer','Klik op een regel voor het artikel. Aantallen zijn inclusief het deurblad, de hulpklossen en de reserve uit H21.')
names=[r[2] for r in ordr]
use=[r[5] for r in ordr]
tab(32,111,[54,92,245,102,284],['Code','Artikel','Product','Bestel','Bestemming'],[[r[0],r[1],names[j],str(r[3])+' '+('doos' if j==6 else r[4]),use[j]]for j,r in enumerate(ordr)],25.4,9.5,[r[-1] for r in ordr])
tip(32,405,380,'Reserve op de laatste balk van 4800','In deze zaaglijst zitten 13 lange en 8 korte balken. Uit H21 komen zeven hulpklossen van 120. Bewaar de resterende 3932 heel. Daaruit kun je ieder afzonderlijk onderdeel nog één keer zagen.',129)
tip(426,405,383,'Bestel de vloer pas na bevestiging','Vraag of de twee lange TG2-kanten zonder klossen mogen aansluiten bij maximaal 372 mm hartafstand en de geplande belasting. Vraag het legvoorschrift. Bij twijfel eerst het vloerplan aanpassen. Zie blad 13.',129,True)
page('02    /    Inkopen','Controleer de partij voordat je koopt','R9 heeft een nieuwe balkverdeling. Gebruik de lijst vanaf blad 5. Heb je al hout gekocht, vergelijk eerst de werkelijke lengtes met deze lijst.')
S([('Vuren meten','Vraag naar voorraad. Netto 44 × 70, recht en droog. Controleer op scheuren. Vraag om aangetoonde sterkteklasse volgens de constructietoets. De letter C alleen bewijst geen C18.'),
('Profiel passen','Vraag twee keer 3961872260. Koppel de lange kanten droog. Controleer 2440 nuttige lengte en voldoende dekking aan beide zijden van de voeg. Geen mix met 3961812265 of TG4.'),
('Negen rechte platen','Controleer de vier randen, de haaksheid en de volle maat. Bevestig de randafstanden van de schroeven op gedeelde regels van 44 mm. Controleer de plaatrichting en acclimatiseer volgens het etiket.'),
('Isolatie en schroeven','Controleer 70 mm wol en acht stuks per pak. S50 is nu 4,5 mm. Vraag de boormaat, toegestane randafstanden en geschiktheid voor de getekende verbindingen, ook bij kopshout.')],32,123,378,87,9.45)
R(438,110,371,343,pale)
T(453,134,'Leg klaar voor de bouw',13,1,teal)
for j,(a,b) in enumerate([('Meten','Rolmaat, lange rei, winkelhaak, potlood, smetlijn, waterpas en afstandhouders van 3 en 4.'),('Zagen','Geleiderail, zaag met gemeten snijbreedte van 4, werkbokken en isolatiemes.'),('Boren','Schroefmachine, T20, bithouder, klemmen, houtboren, verzinkboor, diepteaanslag en schuifmaat.'),('Ondersteunen','Helpers, tijdelijke schoren, stempels, platenlift en een stabiel werkplatform.'),('Beschermen','Afzuiging, bril, gehoorbescherming en stofbescherming volgens productblad. Draag lange mouwen bij steenwol.')]):
 yy=158+j*58;T(453,yy,a,10.5,1);flow(453,yy+15,339,b,9.4,12.5)
band('Bepaal vóór de bouw of deze opstelling geschikt is','Het plan gaat uit van een droge hal met een vlakke, volledig dragende ondervloer. Laat de ondergrond, verankering, brandveiligheid, ventilatie en het gebruik van een open isolatieschil controleren. Beslag, installaties en tijdelijke hulpmiddelen zijn niet begroot.',466,75,True)
restgrey='#A4AEB6';saw='#B62717'
for j,pp in enumerate([plan[:13],plan[13:]]):
 page('03    /    Balken zagen','13 balken van 5400' if not j else '8 balken van 4800, inclusief de reserve','Alle balken op blad 5 en 6 hebben dezelfde schaal. Lees van links naar rechts. De getallen geven de lengte van elk stuk in millimeters.')
 for i,(tag,name) in enumerate(d['labels'].items()):
  xx=32+i*83;R(xx,107,9,10,colors[tag]);T(xx+12,116,tag+'  '+name,8.0,1,ink,'l',70)
 R(617,107,12,10,saw);T(634,116,'4 per snede',8.25,1)
 R(706,107,12,10,restgrey);T(723,116,'Resthout',8.25,1)
 k=675/5400
 for n0 in range(0,(5400 if not j else 4800)+1,600):
  u=78+n0*k;T(u,139,n0,8.4,1,muted,'c');L(u,142,u,147,muted)
 T(807,139,'Rest',9,1,muted,'r')
 for ii,(name,l,ps,rest) in enumerate(pp):
  yy=150+ii*(26.35 if not j else 32)
  T(32,yy+11,name,10,1,ink)
  R(78,yy,k*l,15,restgrey)
  xx=78
  for ix,(code,measure) in enumerate(ps):
   ww=k*measure
   R(xx,yy,ww,15,colors[code[0]])
   st=code+'   '+str(measure) if ww>=67 else str(measure) if measure!=88 else ''
   if measure>120:T(xx+ww/2,yy+10.5,st,8.7,1,ink,'c',ww-2)
   xx+=ww
   R(xx,yy,4*k,15,saw);xx+=4*k
  assert abs(xx+k*rest-78-k*l)<1e-5
  if rest>500:T(xx+k*rest/2,yy+10.6,str(rest)+'   •   BEWAREN',9.35,1,ink,'c')
  T(806,yy+11,rest,9.35,1,ink,'r')
  if j==0:
   txt='     '.join([code+' = '+str(v) for code,v in ps if v*k<67])
   if txt:T(78,yy+23,txt,7.8,1,muted)
  elif name=='H21':T(78,yy+26,'7 × 120   /   C-K01 t/m C-K07',8.6,1,teal)
 if not j:
  T(33,507,'De kortste stukken staan met code onder de balk. Het laatste stukje van H01 is R-H02 van 88.',9.4,1,teal)
  T(33,527,'Zaag aan de afvalkant van de lijn. Meet iedere lengte vanaf het nieuwe uiteinde. De kleinste marge is 26 mm op H05.',9.5)
 else:
  T(32,432,'Controle over alle 21 balken',11.4,1,teal)
  T(32,454,'108.600 inkoop   =   103.102 onderdelen   +   272 zaagverlies   +   5226 resthout',11,1)
  T(32,478,'Van het grijze hout blijft 3932 aaneen over op H21. De overige 1294 is verdeeld over de andere balken.',10)
  checks('68 delen gelabeld','4 mm per snede','Koppen gecontroleerd','Reserve apart')

page('03    /    Plaatmateriaal','Van 11 platen naar 14 onderdelen','Elke koopplaat is 2440 × 1220. De twee vloerregels in de tabel geven de dekmaat. Vol betekent dat je de plaat heel laat.')
rows=[]
for j,(stock,code,t,l,b,desc) in enumerate(d['boards']):
 rows.append([stock,code,t,str(l)+' × '+str(b),['TG2  •  voor, vanaf de zichtvoeg','TG2  •  achter, vanaf de zichtvoeg','Vol  •  achter links','Vol  •  achter rechts','Vol  •  voor links','Vol  •  voor rechts','Vol  •  linkerwand voor','B08  •  eerste strook, links achter','B08  •  tweede strook, smalle deurzijde','B08  •  derde strook, rechts achter','Vol  •  voorste plafondplaat','B10  •  eerst de lange strook','B10  •  uit de resterende strook van 646','B11  •  pas na controle van de deuropening'][j]])
tab(32,108,[74,97,62,143,401],['Koopplaat','Deel','Dikte','Lengte × breedte','Bewerking en plaats'],rows,22.7,9.7,align=[2])
band('Schrijf de onderdeelcode op schilderstape op de zichtzijde','Zet ook een pijl naar de voorkant of bovenkant. Zes platen blijven helemaal heel. Twaalf delen houden hun volle lengte. Zaag het bovenstuk R-B03 en deurblad D-B01 pas na nameten van de constructie.',464,77)
page('03    /    Plaatmateriaal','Alle elf platen in dezelfde verhouding','Elke grote rechthoek is een plaat van 2440 × 1220. Gekleurd hout gebruik je in de cabine. Grijs blijft over. De rode snede is 4 mm breed.')
def cutting(x,y,title,blocks,lines0=[],sub=None):
 T(x,y,title,10.05,1,teal,'l',231);k=229/2440
 R(x,y+9,2440*k,1220*k,restgrey)
 for u,v,w,h,name,co in blocks:
  l=x+u*k;t=y+9+v*k;R(l,t,w*k,h*k,co)
  T(l+w*k/2,t+h*k/2+2.55,name,7.3 if h<=100 else 9.15,1,ink,'c',w*k-3)
 for u,v,w,h in lines0:R(x+u*k,y+9+v*k,w*k,h*k,saw)
 R(x,y+9,2440*k,1220*k,None,muted,.55)
 T(x,y+139,sub,8.25,False,muted,'l',233)
cutting(33,120,'B01    /    vloer voor',[(0,23,2440,1197,'F1   •   2440 × 1197',colors['F'])],[(0,19,2440,4)],'Behoud de onderrand in dit aanzicht.')
cutting(306,120,'B02    /    vloer achter',[(0,0,2440,597,'F2   •   2440 × 597',colors['F'])],[(0,597,2440,4)],'Behoud de bovenrand in dit aanzicht.')
cutting(579,120,'B03–07 en B09    /    zes keer heel',[(0,0,2440,1220,'2440 × 1220    •    6 platen',colors['A'])],[],'A1, A2, V1, V2, L1 en C1.')
cutting(33,292,'B08    /    drie stroken',[(0,0,2440,407,'L2   •   407',colors['L']),(0,411,2440,85,'R1   •   85',colors['R']),(0,500,2440,645,'R2   •   645',colors['R'])],[(0,v,2440,4)for v in [407,496,1145]],'407 + 85 + 645 + 12 zaagverlies + 71 rest.')
cutting(306,292,'B10    /    plafond en boven de deur',[(0,0,2440,570,'C2   •   2440 × 570',lilac),(0,574,894,360,'R3   894 × 360',colors['R'])],[(0,570,2440,4),(894,574,4,646),(0,934,894,4)],'Eerst 570, dan 894 × 360 uit de rest van 646.')
cutting(579,292,'B11    /    deur',[(0,0,2072,888,'D1   •   2072 × 888',colors['D'])],[(2072,0,4,1220),(0,888,2072,4)],'Meet de vrije opening vóór je de plaat zaagt.')
band('De twee vloerplaten staan hier los. Pas ze eerst met de lange fabriekskanten tegen elkaar.','De kleuren tonen de vereiste dekking op de zichtzijde. Het profiel is buiten beschouwing gelaten. Meet vanaf de gekoppelde zichtvoeg 1197 naar voren en 597 naar achteren. Kort alleen de vrije buitenzijden in. De werkelijke rest hangt af van de veer en groef.',454,87)

page('03    /    Steenwol','Nummer de platen steenwol van 01 tot 40','Gebruik een isolatiemes langs een rechte lat. De snijmaten zijn per plaat, met circa 5 mm overmaat per vak. Test de eerste strook.')
wlist=[['01–16',16,'V + A','1182 × 561','Per wand 4 vakken, 2 stukken boven elkaar.'],['17–20',4,'L voor','1182 × 562','De eerste twee vakken van de linkerwand.'],['21–22',2,'L achter + D','1182 × 351 en 1190 × 200','Bewaar beide smalle stroken voor het deurblad.'],['23–24',2,'R achter','1182 × 521','Boven elkaar in het vak van 516.'],['25',1,'D','1190 × 405','Tussen de stroken uit 21 en 22.'],['26–27',2,'D + R','805 × 400, 409 × 283 en 29 × 283','Draai de twee kleine delen in het reststuk.'],['28–30',3,'F voor','2 × (1178 × 300)','Zes hele stroken zonder uitsparingen.'],['31–33',3,'F achter + C voor','2 × (539 × 300 en 653 × 300)','Per strook 8 mm over in de lengte.'],['34–36',3,'C voor + achter','2 × (555 × 300 en 558 × 300)','Deel van 555 krijgt de uitsparing voor K.'],['37',1,'F midden','1178 × 333','Voorzijde, zonder uitsparing.'],['38',1,'F + C midden','539 × 333 en 653 × 333','Vloer achter en plafond voor.'],['39',1,'C midden','555 × 333 en 558 × 333','Voor met uitsparing, achter zonder.'],['40',1,'Reserve','1200 × 600','Pas aansnijden als het nodig is.']]
tab(32,109,[56,47,114,221,339],['Nrs.','Stuks','Plaats','Per plaat van 1200 × 600 × 70','Verdeling'],wlist,21.4,9.4)
R(44,430,210,105,restgrey,rail)
for a,b,w,h,s,col in [(0,0,805,400,'D   805 × 400',colors['D']),(805,0,283,409,'R',colors['R']),(805,409,283,29,'',wood)]:
 R(44+a*.175,430+b*.175,w*.175,h*.175,col,muted);T(44+(a+w/2)*.175,433+(b+h/2)*.175,s,8.7,1,ink,'c')
tip(278,425,531,'Platen 26 en 27 delen de deur en de rechterwand','Het stuk van 805 × 400 laat aan het uiteinde 395 × 600 over. Leg 283 in de richting van 395. Snijd over de breedte van 600 eerst 409 en daarna 29. Label de vier kleine stukken R. Bewaar de twee grote stukken voor D.',112)
page('04    /    Voorboren','Waar moet de schroefdraad grip krijgen?','In het tweede stuk hout. Een te groot gat daar vermindert de grip. Een passend klein geleidegat laat hout over waarin de draad kan snijden.')
for j in range(3):
 x=32+j*264;y=112
 R(x,y,248,145,pale)
 T(x+11,y+18,['1    Bovenste deel','2    Ontvangend hout','3    Te ruim geboord'][j],10.75,1,ink)
 k=2.51;xx=x+14;hy=y+78
 R(xx,hy-13*k,44*k,26*k,'#F9D7AC',oak)
 R(xx+44*k,hy-13*k,44*k,26*k,wood,oak)
 R(xx,hy-2.5*k,44*k,5*k,paper,blue)
 if j:
  size=3 if j==1 else 5
  c0=teal if j==1 else red
  R(xx+44*k,hy-size*k/2,36*k,size*k,paper,c0)
  L(xx+44*k,hy-14*k,xx+44*k,hy+14*k,ink,.5,2)
  def screwpoly(pts):
   path=C.beginPath()
   for idx0,(u,v) in enumerate(pts):
    (path.moveTo if idx0==0 else path.lineTo)(xx+u*k,H-hy-v*k)
   path.close();C.setFillColor(hc(c0));C.drawPath(path,stroke=0,fill=1)
  screwpoly([(0,5),(0,-5),(3.5,-1.45),(76.5,-1.45),(80,0),(76.5,1.45),(3.5,1.45)])
  for t0 in range(31,77,3):
   for j0 in [-1,1]:screwpoly([(t0,1.3*j0),(t0+.6,2.5*j0),(t0+1.9,1.3*j0)])
  arrow(xx+68*k,hy-21,xx+62*k,hy-6,c0,1)
  T(xx+64*k,hy-24,'Draad in hout' if j==1 else 'Geen grip',8.4,1,ink,'c')
 else:
  dim(xx,hy-17,xx+44*k,hy-17,'44')
  arrow(xx-6,hy,xx+43*k,hy,blue)
  T(xx+66*k,hy+3,'Tweede deel',8.8,1,ink,'c')
 T(x+124,y+137,['S80   /   alleen 44 diep vrij boren','Klein gat   /   hout blijft rond de kern','Fout   /   volle Ø in beide delen'][j],9,1,red if j==2 else teal,'c')

tab(32,278,[61,221,116,112,118,149],['Code','Route','Doorvoer Ø','Diepte vrij','In volgend hout','Totale lengte'],[
 ['S50','OSB 12 naar vuren','4,5','12','38','50'],['S50','OSB 18 naar vloerrib','4,5','18','32','50'],['S80','Regel 44 naar stijl of klos','5','44','36','80'],['S120','Voet 44 + dek 18 naar rib','5','62','58','120'],['S120','Hout 70 + OSB 12 naar hout','5','82','38','120']],23,9.65,align=[2,3,4,5])
band('De getallen 4,5 en 5 gelden alleen voor het eerste deel en eventuele tussenlagen.','Klem beide delen. Prik het punt, boor een klein geleidegat volgens het schroefvoorschrift en verruim met een dieptestop tot de diepte in de tabel. Woodies vereist in veel houtsoorten geen geleidegat. Wil je toch alles voorboren, vraag de toegestane maat voor de geleverde schroef en test op afvalhout. Bij doldraaien of splijten stoppen. De tekeningen tonen een uitsnede. De vorm van de draad en het kleine gat zijn schematisch.',429,110,True)
page('04    /    Uitzetten','Zo vind je de stijl terug onder de OSB','Voorbeeld van de linkerplaat van de voorwand. Je tekent alleen een potloodlijn op de plaat, precies boven het midden van de stijl.')
for j in range(3):
 x=76+j*258;y=139;sc=.112
 T(x+68,y-18,['1   Meet op de kale wand','2   Neem de maat over','3   Verbind de twee tekens'][j],10.25,1,teal,'c',226)
 for p in gparts('V','H'):
  a,b,z=p['p'];u,v,h=p['s']
  if a>=1223:continue
  R(x+a*sc,y+(2534-z-h)*sc,min(u,1225-a)*sc,h*sc,wood,oak,.45)
 if j:R(x+3*sc,y+3*sc,1220*sc,2440*sc,'#FAE6C8',oak,.6)
 xx=x+625*sc
 if j==0:
  L(xx,y,xx,y+2446*sc,teal,1,3)
  dim(x,y+70,xx,y+70,'625')
 else:
  for tt in [y+3*sc,y+2443*sc]:
   L(xx,tt-5,xx,tt+5,red,1.3)
  if j==1:dim(x+3*sc,y+62,xx,y+62,'622')
  else:
   L(xx,y+3*sc,xx,y+2443*sc,teal,.95)
   for v in lines['V'][2][3]:dot(xx,y+(2446-v)*sc,2,red)
 flow(x-34,436,222,['Meet links vanaf het frame. De stijl loopt van X 603 tot 647. Het midden ligt op X 625.','De plaat begint 3 mm verder. Meet vanaf haar linkerrand dus 625 − 3 = 622, boven én onder.','Trek met een lange rechte lat de lijn. Zet daarop de hoogtes van blad 17. Het eerste gat ligt 190 boven de voet van de wand.'][j],9.5,12.4)
R(32,491,777,52,sky);flow(44,510,752,'Meet je vanaf de onderrand van deze plaat, trek dan ook 3 van H af. Het eerste punt wordt 622 vanaf links en 187 vanaf onder. Bij een gedeelde naad zijn er twee schroeflijnen. Gebruik daarvoor de maten van het boorplan.',9.55,13.2,teal,True)

def drillmap(g,title,desc,footer):
 page('05    /    Plaat en boorpunten',title,desc,g)
 xy='X' if g in 'FCVA' else 'Y' if g in 'LR' else 'B'; yz='Y' if g in 'FC' else 'H'
 horiz=g in 'FC'
 left=339 if horiz else 306;ww=809-left
 cp=plot(g,57,152,left-78,292 if horiz else 294,'board',False)
 cap(35,478,'Voorzijde onderaan' if horiz else 'Voorzijde links' if g in 'LR' else 'Buitenmaat als referentie' if g!='D' else 'Vanaf onderkant deurblad',left-43)
 if g=='C':
  dot(57,147,3,blue);T(66,150,'van boven',9.4,1,blue);dot(156,147,3,red);T(165,150,'van onder',9.4,1,red)
 R(left,110,ww,24,ink);T(left+7,126,'Deel',9,1,paper);T(left+51,126,'Teken de lijn op',9,1,paper);T(left+194,126,'Boor op elke genoemde maat langs die lijn',9,1,paper)
 rows=lines[g];ht=min(56,345/len(rows))
 for j,(tag,ty,fixed,vals,descr) in enumerate(rows):
  y=134+j*ht;ac=blue if descr=='boven' else red
  R(left,y,ww,ht,pale if j%2==0 else paper);T(left+7,y+16,tag,9.3,1,ac)
  u,v=(xy,yz) if ty=='v' else (yz,xy)
  a1=flow(left+51,y+16,135,u+'  '+inline(fixed),9.2,11.9,teal,True)
  a2=flow(left+194,y+16,ww-199,v+'  '+', '.join(map(str,vals)),9.45,12.25,ink)
  if max(a1,a2)>y+ht-2:print('LINE',pn,j,max(a1,a2)-y-ht)
  L(left,y+ht,809,y+ht)
 if g=='D':
  T(314,277,'Volgorde bij het vastzetten',11.8,1,teal)
  for j in range(3):
   a=340+j*162;yy=298;ss=142/2072;ww0=ss*888;R(a,yy,ww0,142,'#F9E4C8',oak)
   if j>=1:
    L(a+1.5,yy+5,a+ww0-1.5,yy+137,teal,.8,3);L(a+1.5,yy+137,a+ww0-1.5,yy+5,teal,.8,3)
   dots=[(22,1992),(866,80),(22,80),(866,1992)]
   if j==2:dots=[(p[1]-176,p[2]-93) for g,s0,p,q,nn in holes if g=='D' and s0==50]
   for u,v in dots[:[2,4,40][j]]:dot(a+u*ss,yy+(2072-v)*ss,1.7)
   if j<2:arrow(a+97,yy+70,a+135,yy+70,teal,1.6)
   cap(a-34,462,['1   Twee hoeken','2   Haaks controleren','3   Rest van de omtrek'][j],145)
 if g=='V':
  T(left+5,493,'Leesvoorbeeld    V1 op H 22 én H 2424 krijgt op elk van die lijnen dezelfde negen X-punten.',9,1,teal,'l',ww-6)
 R(32,495,777,48,sky,None,rad=4);flow(43,514,752,footer,9.5,13,teal,True)
def stockline(g):
 return mat(g)+'    |    '+quant(g)
def figtag(g):
 return {'F':'vloer','V':'voorwand','A':'achterwand','L':'linkerwand','R':'rechterwand','C':'plafond','D':'deur'}[g]
def frametitle(g,t,sub=None):
 page('05    /    '+figtag(g),t,sub or stockline(g),g)
def notched(x,y,title,dim1,dim2):
 R(x,y,116,176,wool,olive);R(x,y,22,32,paper,olive)
 L(x,y+32,x+22,y+32,red,1.3);L(x+22,y,x+22,y+32,red,1.3)
 T(x+61,y+17,'44 × 120',8.4,1,red,'c');arrow(x+39,y+20,x+24,y+25)
 T(x+58,y+93,dim1,10,1,olive,'c');T(x+58,y+109,dim2,9,1,olive,'c');cap(x-10,y+198,title,136)
def vertfill(x,y,w,h,panes,txts):
 top=0
 for i,blocks in enumerate(panes):
  height=h*blocks[0];le=0
  for j,r in enumerate(blocks[1:]):
   R(x+le,y+top,w*r,height,wool if (j+i)%2==0 else '#E8EFD8',olive)
   T(x+le+w*r/2,y+top+height/2+3,txts[i][j],9,1,olive,'c',w*r-5);le+=w*r
  top+=height
def joinpic(x,y):
 R(x,y,170,140,pale);R(x+39,y+35,95,89,wood,oak);R(x+39,y+10,95,25,'#FBDEAD',oak)
 for xx in [x+66,x+107]:screw(xx,y+10,xx,y+77)
 dim(x+39,y+133,x+134,y+133,'70');T(x+40,y+95,'20',9,1,teal);T(x+81,y+95,'30',9,1,teal);T(x+118,y+95,'20',9,1,teal)
def stamp(x,y,w,s):R(x,y,w,26,sky);T(x+8,y+17,s,9.7,1,teal,'l',w-16)
# 12
frametitle('F','Bouw de vloer met de ribben op de kant')
plot('F',56,153,357,280)
cap(47,453,'VOOR   /   Y = 0     •     X = 0 links',376)
S([('Leg de twee randregels uit','F-H01 ligt voor en F-H02 achter. Beide zijn 2450 lang en 70 hoog. Gebruik de linker buitenkant als X = 0. Zet de acht harten op beide regels.'),('Zet de twee buitenribben ertussen','Ribben F-H03 t/m H10 zijn 1712 lang. Schroef vanaf buiten door 44 hout. Per uiteinde 2 × S80, op 20 en 50 boven de onderkant. Begin met H03 en H10.'),('Controleer en vul het raamwerk','Zet beide diagonalen gelijk. Monteer H04 t/m H09 op de andere harten. Houd het middenvak van 328 tussen H06 en H07. Controleer de voorwaarden voor de TG2-naad op blad 13.')],439,129,370,96)
stamp(438,420,371,'X   22  /  361  /  700  /  1039  /  1411  /  1750  /  2089  /  2428')
T(439,468,'Vloerplaten B01 en B02   •   Steenwol 28–33 en 37–38',9.7,1,teal)
checks('2450 × 1800','Diagonalen circa 3040','6 vakken 295 + 1 vak 328','Alle ribben ondersteund')
# 13
page('05    /    Plaatrichting','Wat verandert er als je de liggers draait?','Beide plattegronden hebben dezelfde schaal en plaatrichting. De groene pijl is de sterke richting van de vloerplaat. De stippellijn is de voeg.')
for j in range(2):
 x=52+j*397;y=140;k=.132
 T(x,y-20,['R9    /    korte liggers','Kwartslag gedraaid    /    alleen ter vergelijking'][j],10.6,1,teal if not j else red)
 R(x,y,2450*k,1800*k,pale,rail)
 if not j:
  for p in gparts('F','H'):
   a,b,z=p['p'];u,v,_=p['s'];R(x+a*k,y+(1800-b-v)*k,u*k,v*k,wood,oak)
 else:
  for v in [22,317,612,906,1200,1489,1778]:R(x,y+(1800-v-22)*k,2450*k,44*k,wood,oak)
  for a in [0,2406]:R(x+a*k,y,44*k,1800*k,wood,oak)
 L(x+5*k,y+600*k,x+2445*k,y+600*k,red,1.35,3)
 arrow(x+230*k,y+1185*k,x+2180*k,y+1185*k,teal,2.2)
 plaque(x+1225*k,y+1090*k,'2440 • sterke richting',teal)
 cap(x,397,['Lange plaatkant haaks op de ribben','Lange plaatkant evenwijdig aan de ribben'][j],2450*k)
 flow(x,417,331,['Vloer met TG2. De twee onbeschadigde fabriekskanten kunnen elkaar ondersteunen als de leverancier deze toepassing vrijgeeft. De gezaagde buitenkanten rusten op de randregels.','Een doorlopende ligger past onder de voeg. De plaat moet dan tussen de liggers over haar zwakkere richting dragen. Bij het plafond groeit bovendien de vrije breedte van 1636 naar 2286.'][j],9.2,12.6)
band('Keuze voor R9   /   vloer zonder klossen onder voorwaarde, plafond met klossen','Laat de TG2-naad voor de vloer bevestigen bij 372 mm maximale hartafstand en jouw belasting. Zonder bevestiging dit vloerdetail niet uitvoeren. De rechte plafondplaten krijgen doorlopende ondersteuning langs de naad. Zie blad 27.',475,69,True)
frametitle('F','Snijd zeven banen wol en pas het dek','Steenwol 70 mm. De vrije vaklengte is 1712. De twee stukken per baan zijn samen 1717. De kleine overmaat zorgt dat ze aansluiten.')
x=59;y=156;k=.143
for p in gparts('F','H'):
 a,b,z=p['p'];u,v,_=p['s'];R(x+a*k,y+(1800-b-v)*k,u*k,v*k,wood,oak)
for j,(aa,bb) in enumerate(zip(xs,xs[1:])):
 a=aa+22;w0=bb-aa-44
 for c,h0,co,ss in [(44,1175,wool,'1178'),(1219,537,'#EDF2D7','539')]:
  R(x+a*k,y+(1800-c-h0)*k,w0*k,h0*k,co,olive,.3)
  T(x+(a+w0/2)*k,y+(1800-c-h0/2)*k,ss,8.35,1,olive,'c')
dim(x,y-15,x+2450*k,y-15,'2450');dim(x-13,y,x-13,y+1800*k,'1800')
cap(39,437,'VOOR   /   de maten in het groen zijn de snijlengtes',394)
S([('Snijd de wol voor de zes smalle vakken','Uit 28–30 komen zes stukken van 1178 × 300. Leg voor elk daarvan een stuk van 539 × 300 uit 31–33 klaar. Bewaar de stukken van 653 voor het plafond.'),('Vul het middelste vak','Snijd uit 37 en 38 één stuk van 1178 × 333 en één van 539 × 333. Druk de naden aan. Nergens hoeft een hoek uit de vloerwol.'),('Koppel de twee lange kanten droog','Meet vanaf de zichtvoeg. Zaag de twee vrije randen volgens blad 8. Controleer 2440 × 1794 en ondersteuning langs alle gezaagde kanten. Werk de TG2-naad af volgens het legvoorschrift.')],447,137,360,107,9.7)
checks('7 banen wol','Wol onder het dek','Voeg op Y 1200','Korte randen ondersteund')
drillmap('F','Vloerdek vastschroeven met 130 × S50','X vanaf links, Y vanaf voor. Leg F1 op X 5 en Y 3. F2 begint op de zichtvoeg Y 1200. Beide eindigen rechts op X 2445.','F1 = F-B01 en F2 = F-B02. Bij de voeg boor je uitsluitend op de acht ribben, op Y 1175 en 1225. Er zit geen klos tussen de ribben. Controleer vrije maat en legvoorschrift vóór montage. Werk van de tussenribben naar de randen.')

# 16
page('05    /    Twee lange wanden','Bouw V en A op dezelfde mal','Per wand    2 × 2450    •    5 × 2358    •    2 hele platen    •    8 wolplaten    /    '+quant('V'),'V')
plot('V',53,153,333,295)
cap(36,476,'V en A • op elke kop en voet dezelfde vijf hartlijnen',370)
S([('Eerst de buitenstijlen','De regels boven en onder zijn 2450 lang. Zet de linker stijl met zijn linkerrand op X 3. Rechts eindigt de laatste stijl op X 2447. Beide regels steken dus 3 mm voorbij de stijlen.'),('Zet de vijf harten uit','Meet vanaf het linker uiteinde van de regel. Teken op 25, 625, 1225, 1825 en 2425. Boor per hart twee S80 op 20 en 50 over het vlak van 70. Monteer na de buitenstijlen de drie tussenstijlen.')],410,119,399,86,9.55)
x=432;y=403;k=1.77
R(x,y,112*k,44*k,wood,oak);R(x+3*k,y-60*k,44*k,60*k,'#E6B170',oak)
L(x,y-61*k,x,y,red,.9,2);L(x+25*k,y-60*k,x+25*k,y+44*k,teal,1,3)
screw(x+25*k,y+44*k,x+25*k,y-36*k)
dim(x+3*k,y-66*k,x+47*k,y-66*k,'44')
arrow(x+89*k,y-24*k,x+4*k,y-5*k,red);T(x+89*k,y-28*k,'3 mm',10.4,1,red,'c')
T(648,306,'Linker onderhoek',11,1,teal)
flow(648,330,160,'De stippellijn links is de rand van de regel. Het midden van de stijl ligt op 3 + 22 = 25. De andere kant is gespiegeld.',9.65,13.3)
flow(648,422,161,'De stijl staat rechtstreeks op de voetregel. Laat er geen spleet onder.',9.65,13.3,ink,True)
checks('2450 × 2446','Diagonalen circa 3462','4 vakken van 556','3 mm aan beide uiteinden')

drillmap('V','Twee hele platen per lange wand','V1 en V2 gelden ook voor A1 en A2. X vanaf de linker buitenkant van de cabine. H vanaf onderkant wand. Markeer X 0 met tape vóór het omdraaien.','Gebruik B03 en B04 voor A, B05 en B06 voor V. Leg beide platen vanaf H 3, de eerste op X 3 en de tweede op X 1227. Schroef eerst op een tussenstijl, daarna langs de randen. Controleer 4 mm voeg en 3 mm rondom. Per wand 126 × S50.')
# 18
page('05    /    Twee lange wanden','Zet de wanden rechtop en controleer met de waterpas','Monteer eerst A en daarna V. Plaats de OSB naar binnen. Ondersteun met tijdelijke schuine schoren zodat een wand niet kan omvallen.','A')
x=53;y=132;k=.137
R(x,y,2450*k,1800*k,pale,rail)
for y0,my in [(0,22),(1730,1778)]:
 R(x,y+(1800-y0-70)*k,2450*k,70*k,wood,oak)
 R(x,y+(1800-(82 if not y0 else 1730))*k,2450*k,12*k,teal)
 for xx in [155,470,800,1080,1370,1660,1980,2290]:dot(x+xx*k,y+(1800-my)*k,2.35)
 T(x+1225*k,y+(219 if y0 else 1634)*k,'A   /   Y 1778' if y0 else 'V   /   Y 22',9.4,1,teal,'c')
dim(x-9,y+82*k,x-9,y+1718*k,'1636')
for j in [0,1]:
 xx=x+64+j*172;yy=188
 R(xx,yy,12,120,wood,oak);R(xx+12,yy+11,13,98,'#D6E4EC',ink)
 dot(xx+18.5,yy+60,4,teal)
 R(xx+36,yy+45,58,25,paper,teal,1,6)
 for u in [xx+54,xx+76]:L(u,yy+46,u,yy+69,muted,1)
 dot(xx+(65 if j==0 else 84),yy+57,7,sky if not j else peach,teal if not j else red)
 T(xx+44,yy+139,'Goed' if not j else 'Bijstellen',9.6,1,teal if not j else red,'c')
T(35,406,'8 × S120 per wand   /   vanaf boven door voet en dek',10.4,1,teal)
flow(35,426,372,'X   155, 470, 800, 1080, 1370, 1660, 1980 en 2290. Vanaf de bovenkant van de voetregel 44 + 18 vrij boren. De volgende 58 ligt in de vloerrand.',9.8,13.6)
S([('Plaats en schoor','A ligt op Y 1730–1800 en V op Y 0–70. Lijn de buitenkanten uit op het vloerframe. Zet de wand tijdelijk in twee richtingen vast.'),('Controleer of de wand verticaal staat','Dit heet ook wel “in het lood”. Leg de waterpas rechtop tegen het vlak van een stijl. Lees het belletje voor verticaal meten af. Houd hem ook op de smalle kant. De bel moet beide keren tussen de streepjes staan.'),('Stel bij, schroef en meet opnieuw','Verstel de schoor en zet eerst de twee buitenste voetpunten vast. Controleer opnieuw, plaats de overige zes. Controleer de boven- en ondermaat tussen de wanden.'),('Vul na de hoekverbindingen','01–08 voor V, 09–16 voor A. Twee stukken 1182 × 561 boven elkaar per vak. Het koord komt pas na de wol, zie blad 26.')],422,124,386,94,9.4)
checks('OSB naar binnen','8 punten per voet','1636 tussen de platen','Schoren blijven staan')

# 19
frametitle('L','Maak de linkerwand tussen de lange wanden','2 × 1636   •   4 × 2358   •   B07 en strook uit B08   •   wol 17–22    /    '+quant('L'))
plot('L',75,150,275,291);cap(42,471,'VOOR links   /   Y loopt naar rechts',330)
S([('Leg de regels boven en onder','H01 is de voet en H02 de kop. Leg de vier stijlen H03–H06 ertussen. De buitenstijlen sluiten vlak aan. Laat de h.o.h.-afstand van 601 voor de eerste twee vakken bevestigen.'),('Werk vanaf de voorkant','Op het losse frame meet je de stijlcentra op 22, 623, 1224 en 1614. In de cabine zijn dit Y 104, 705, 1306 en 1696. Het frame begint op Y 82.'),('Schroef eerst de buitenstijlen','Gebruik per pijl twee S80 op 20 en 50 over de 70 mm. Controleer de diagonalen. Monteer de twee tussenstijlen. Teken het midden van alle stijlen boven en onder af.'),('Pas het frame tussen A en V','De buitenkant ligt op X 0. De plaat komt aan de binnenzijde op X 70–82. Vul de vakken nadat de voet en beide hoeken vastzitten.')],395,125,414,91)
checks('1636 × 2446','Diagonalen circa 2943','Vakken 557 / 557 / 346','Front gemarkeerd')
drillmap('L','Bekleed de linkerwand met 105 × S50','Y is steeds gemeten vanaf de buitenzijde van V. Trek 82 van elke Y af als je vanaf het losse frame meet. H is de hoogte vanaf de vloerplaat.','Begin op H 3. L1 = L-B01 van 1220 breed begint op Y 85. L2 = L-B02 van 407 breed begint op Y 1308. Controleer de voeg van 3 mm boven de stijl. Zet eerst de brede plaat op de middenlijn Y 705 vast, daarna de randen en de smalle plaat.')
page('05    /    Hoekverbindingen','Schroef de zijwanden via de buitenhoeken vast','Maak nu de twee hoeken links. Herhaal deze verbindingen rechts na blad 24. Boor van buiten door de lange wand en haar OSB in de eindstijl.')
for i in [0,1]:
 x=34+i*206;y=114;R(x,y,191,174,pale)
 ox=x+19;oy=y+151;sc=1.02
 def cor(u,v,w,h,col=wood):
  R(ox+(150-u-w if i else u)*sc,oy-(v+h)*sc,w*sc,h*sc,col,oak)
 cor(3,0,44,70);cor(3,70,147,12,'#D6B38F');cor(0,82,70,44);cor(70,82,12,44,'#D6B38F')
 xx=ox+(125 if i else 25)*sc;screw(xx,oy,xx,oy-120*sc)
 T(x+95,y+15,['L  /  X = 25','R  /  X = 2425'][i],9.1,1,teal,'c')
 T(x+95,y+168,'V    /    boor vanaf voor',8.55,1,muted,'c')

T(39,308,'Bovenaanzicht   •   Aan A boor je vanaf achteren.',10,1,teal)
tab(34,325,[119,276],['Verbinding','S120 • maat vanaf cabinehoek of dek'],[['L op de vloer','X 22   /   Y 245, 535, 870, 1160, 1450, 1595'],['Hoeken links','X 25   /   van Y 0 of Y 1800 naar binnen'],['Hoeken rechts','X 2425   /   van Y 0 of Y 1800 naar binnen'],['Hoogtes H','170, 655, 1160, 1660, 2160 en 2310']],26,9.5)
S([('Zet L loodrecht en schoor','Zet eerst de voet vast met zes S120 door 44 + 18 in de buitenste vloerrib. Werk vanaf de halzijde in de open vakken. Draai vlak aan.'),('Klem de hoeken tegen elkaar','Gebruik zes S120 per hoek. Boor het geleidegat tot 120 en maak alleen de eerste 82 vrij. De punt komt 38 in de 44 brede eindstijl. Boor haaks met dieptestop.'),('Isoleer nu links','Plaats 17–20 als twee keer 1182 × 562 per voorvak. Achter komen 21 en 22 als twee keer 1182 × 351. Bewaar twee stroken van 1190 × 200 voor de deur. Span koord volgens blad 26.')],452,131,356,116,9.8)
checks('6 voetpunten links','6 schroeven per hoek','Geen uitstekende punten','2 deurstroken bewaard')
# 22
frametitle('R','Zet het voetstuk van 88 vast vóór de stijlen','R-H02 is 88 × 70 × 44. De twee stijlen van 44 bedekken straks samen de hele bovenkant. De boormal op blad 33 is op ware grootte.')
R(32,109,365,286,pale)
T(46,129,'BOVENAANZICHT   /   rechter voorhoek',9.4,1,teal)
x=60;y=353;sc=1.07
def foot(x1,y1,w,h,co,ed):R(x+(x1-2220)*sc,y-(y1+h)*sc,w*sc,h*sc,co,ed)
foot(2220,0,230,184,'#E7D7BE',oak);foot(2406,44,44,140,'#DEC298',oak)
foot(2220,0,230,70,wood,oak);foot(2220,70,230,12,'#DDBB97',oak);foot(2380,82,70,88,'#ABD6C9',teal)
xx=x+208*sc;yy=y-126*sc
L(xx,146,xx,367,teal,.7,3);dot(xx,yy,4,red);L(xx-8,yy,xx+8,yy,red,1);L(xx,yy-8,xx,yy+8,red,1)
dim(x+230*sc+18,y-82*sc,x+230*sc+18,y-170*sc,'88');dim(xx,151,x+230*sc,151,'22')
T(72,311,'V   /   voorwand',10,1,ink);T(72,233,'R-H02',11,1,teal);T(72,252,'X 2428   /   Y 126',10.3,1,red);arrow(163,231,xx-9,yy,red)
T(60,377,'Y = 0 aan deze kant',9.35,1,teal)
S([('Leg de losse voet op het dek','Plaats hem op X 2380–2450 en Y 82–170. De voorste kop ligt tegen de binnenplaat van V. Klem hem op zijn plaats en controleer de positie van de vloerrib.'),('Boor vóór de stijlen erop staan','Meet 22 vanaf de rechter buitenkant van het vloerframe en 44 vanaf de voorkant van de voet. Boor op X 2428, Y 126. De rib ligt van X 2406 tot 2450.'),('Plaats één S120 als positionering','Boor 62 vrij door voet en dek. De resterende 58 gaat in de rib. Verzink vlak. Deze ene schroef houdt de stijlen niet zelfstandig op hun plaats.'),('Maak de verbinding af','Zet H04 en H07 op de voet. Koppel H04 aan V volgens blad 21. De strook R1 verbindt de stijlen en de voet met S50 op H 29. Zie blad 25.')],418,126,391,85,9.55)
R(32,406,365,67,sky);T(44,426,'Van boven naar beneden',10.3,1,teal);T(44,447,'44 voet   +   18 plaat   +   58 in de rib   =   120',10,1)
checks('Voet 88, kop vlak','Hart van de rib geraakt','Hoek via V gekoppeld','Deurbelasting laten toetsen')
# 23
frametitle('R','Maak de rechterwand zonder het losse voetstuk','Leg de delen plat op een mal. Lokaal vanaf het begin van R. Nodig voor heel R zijn B08, B10, wol 23/24 en resten 26/27, 109 × S50, 38 × S80 en 16 × S120.')
plot('R',57,154,298,305,'wood',True,('H02',),False)
cap(35,486,'R-H02 in rood zit al op de vloer.',326)
trows=[]
for p in gparts('R','H'):
 a,b,z=p['p'];w,u,v=p['s'];trows.append([p['code'],p['role'],b-82,b,z-88,str(u)+' × '+str(v)])
tab(365,110,[66,94,59,53,51,121],['Deel','Functie','Lokaal','Y','H','Breed × hoog'],trows,22.4,9.2,align=[2,3,4,5])
T(367,425,'Lokaal en Y geven de beginrand. H begint op de vloerplaat.',9.45,1,teal)
flow(367,445,437,'H10 en H12 staan onder de twee verticale plaatnaden boven de opening. Hun plek is in R9 aangepast. Gebruik hiervoor deze tabel. De latei steunt 44 op elke draagstijl.',9.7)
checks('H02 blijft op het dek','Buitenmaat 1636 × 2446','Opening 900 × 2080','38 × S80 voor dit frame')
# 24
frametitle('R','Schroef de latei en de dubbele stijlen in volgorde','Twee S80 per eindverbinding op 20 en 50 over de diepte van 70. Gebruik een tijdelijke rechte lat of klemmen om de opening haaks te houden.')
def lintel(x,y,j):
 k=.18
 R(x,y,232,144,pale)
 def q(a,b,c,h,co=wood):R(x+18+(a-82)*k,y+12+b*k,c*k,h*k,co,oak)
 q(126,322,988,44)
 for pos in [150,598,1046]:q(pos,44,44,278)
 if j:
  for pos in [82,1114]:q(pos,44,44,660)
  for pos in [126,1070]:q(pos,366,44,338,'#E9A465')
 if j==2:q(82,0,1076,44)
 if not j:
  for pos in [177,620,1063]:
   u=x+18+(pos-82)*k;arrow(u,y+100,u,y+64)
 if j==1:
  for u,n in [(x+18,1),(x+18+1076*k,-1)]:
   arrow(u-n*9,y+74,u+n*14,y+74)
   arrow(u+n*33,y+103,u+n*2,y+103)
 if j==2:
  for pos in [104,172,620,1068,1136]:
   u=x+18+(pos-82)*k;arrow(u,y+2,u,y+30)

for j in range(3):lintel(32+265*j,107,j)
for j,(hh,bb) in enumerate([('Latei H09 aan H10–12','Schroef vanaf onder door de latei op Y 177, 620 en 1063. De buitenste punten liggen 5 mm naar het midden om de volgende schroeven vrij te houden.'),('Stijlen en oplegging','Schroef door H04 en H05 van buiten de opening in beide uiteinden van H09 op H 2102. Klem H07 en H08 onder H09. Zet per dubbele stijl vijf S80 vanuit de opening op X 2415, dus midden op 70.'),('Kop en achtervoet','Schroef omlaag door H01 op Y 104, 172, 620, 1068, 1136 en 1696. Schroef omhoog door H03 op Y 1092, 1136 en 1696. Schuif de wand vanaf rechts op de voet.')]):
 step(32+265*j,271,242,j+1,hh,bb,9.45)
tab(32,389,[190,180,407],['Verbinding','Schroef en richting','Boorpunten'],[['Dubbele stijlen','S80 • naar buiten toe','H 255, 670, 1085, 1500 en 1915 op beide dagkanten'],['Achtervoet H03 naar rib','S120 • omlaag','X 2428  /  Y 1260, 1520, 1610. Tussen de stijlen boren.'],['Beide hoeken','S120 • vanaf V en A','X 2425 op de zes hoogtes van blad 21. Eerst schoren en klemmen.']],23.3,9.3)
checks('Latei ligt op H07 en H08','Schoren stevig','Diagonalen opening circa 2266','16 × S120 inclusief voet')
drillmap('R','Verbind de smalle OSB-strook met de voet','Meet Y vanaf de buitenzijde van V en H vanaf het dek. R1 is de strook van 85. R2 is 645 breed. R3 boven de deur is 894 × 360. Samen 109 × S50.','Begin met R1 op Y 85. Plaats R2 op Y 1070. Beide vanaf H 3. De eerste twee gaten van R1 op H 29 grijpen in de voet. De bovenste rij wijkt uit voor de kopverbinding. R3 op Y 173 en H 2083. Controleer of alle randen hout raken. Gebruik een lange bithouder.')
frametitle('R','Vul de vakken boven en naast de deur','Gebruik wolplaten 23 en 24 en de kleine stukken uit 26 en 27. Sluit de wol aan zonder de opening te verkleinen.')
R(33,112,388,175,pale)
for u,v,cl in [(126,44,wood),(170,900,wood)]:
 pass
for u,v in [(82,44),(150,44),(598,44),(1046,44),(1114,44)]:
 R(56+(u-82)*.31,150,v*.31,86,wood,oak)
for i,(u,v,n) in enumerate([(126,24,'24'),(194,404,'404'),(642,404,'404'),(1090,24,'24')]):
 xx=56+(u-82)*.31;R(xx,150,v*.31,86,wool,olive)
 if v>50:T(xx+v*.155,196,n,11,1,olive,'c')
 else:T(xx+v*.155,139,n,9.5,1,olive,'c');L(xx+v*.155,142,xx+v*.155,158,olive)
R(56,236,1076*.31,14,wood,oak);cap(43,270,'Netto vakhoogte 278   /   onderste balk is de latei',367)
S([('Vul de vier vakken van de latei','Links en rechts 29 × 283, midden twee keer 409 × 283. De stukken zijn gedraaid uit het uiteinde van 26 en 27 gesneden.'),('Vul het grote vak achter de opening','Plaats twee keer 1182 × 521 in het vak van 516 × 2358. Plaats de kleine stukken pas als alle hoekverbindingen zijn gecontroleerd.')],441,131,368,93,9.8)
R(33,292,387,199,pale);T(46,312,'A en V van buiten   /   vijf lijnen over de wol',10,1,teal)
k=.063;xx=52;yy=483
for n0 in [3,603,1203,1803,2403]:R(xx+n0*k,yy-2402*k,44*k,2358*k,wood,oak)
for n0 in [47,647,1247,1847]:R(xx+n0*k,yy-2402*k,556*k,2358*k,wool)
for h0 in levels:
 py=yy-h0*k;L(xx+25*k,py,xx+2425*k,py,teal,1.3)
 for xx0 in [25,2425]:dot(xx+xx0*k,py,2.1,red)
 T(215,py+3,h0,8.5,1,teal)
R(279,334,110,132,wood,oak)
dot(334,395,14,'#B6BCBF',ink)
L(326,395,342,395,ink,1.2)
C.setStrokeColor(hc(teal));C.setLineWidth(2);C.circle(334,H-395,17,stroke=1,fill=0)
L(334,378,408,378,teal,2);L(334,412,385,412,teal,2)
for u in [366,372]:L(u,406,u+4,418,teal,2)
T(334,451,'Knoop bij de kop',8.8,1,teal,'c')
T(440,306,'Het koord houdt de wol in de open wand',10.6,1,teal)
flow(440,323,364,'Plaats eerst de wol. Zet per lijn twee S50 in de stijlen aan de halzijde. Boor hier alleen een klein geleidegat als dat mag. Laat de koppen iets uitsteken. Knoop het koord onder beide koppen. Trek het vlak over de wol. Draai aan zonder het koord door te snijden.',9.35,12.4)
tab(440,394,[67,301],['Wand','Horizontaal tussen deze twee punten'],[['V en A','X 25 en 2425 op alle vijf hoogtes'],['L','Y 104 en 1696 op alle vijf hoogtes'],['R','Y 1136 en 1696 voor de vier onderste lijnen'],['R boven','Y 104 en 1696 op H 2240, boven de opening']],18.8,8.85)
checks('H vanaf bovenkant dek','40 extra S50 inbegrepen','Ingang blijft vrij','Wol blijft op zijn plek')

# 27
frametitle('C','Maak het raamwerk van het plafond','8 × 1800   •   6 × 295   •   1 × 328   •   7 × 120   •   B09 en B10    /    42 × S80, 152 × S50 en 28 × S120. Kies eerst de werkwijze op blad 35.')
plot('C',52,147,324,240);cap(30,409,'VOOR   /   Y = 0     •     X = 0 links',371)
T(32,439,'Balkharten X   /   H01 tot H08',10,1,teal)
T(32,458,'22, 361, 700, 1039, 1411, 1750, 2089 en 2428',9.8,1)
T(32,476,'Naad op Y 1225    •    werk per vak van links naar rechts.',9.35)
x=424;y=115;sc=.64
R(410,105,399,186,pale)
for xx in [0,339]:R(x+xx*sc,y,44*sc,257*sc,wood,oak)
R(x+44*sc,y+53*sc,295*sc,44*sc,wood,oak)
R(x+44*sc,y+97*sc,44*sc,120*sc,'#91BEB8',teal)
for pos in [149,187]:screw(x+88*sc,y+pos*sc,x+8*sc,y+pos*sc)
screw(x+66*sc,y+53*sc,x+66*sc,y+133*sc)
screw(x+383*sc,y+75*sc,x+303*sc,y+75*sc)
dim(x+44*sc,y+32*sc,x+339*sc,y+32*sc,'295');dim(x+108*sc,y+97*sc,x+108*sc,y+217*sc,'120')
T(551,220,'K linksvoor',9.4,1,teal);T(551,238,'Y 1083–1203',9.4)
T(689,132,'Naadklos',10.3,1,teal);flow(689,150,108,'Y 1203–1247. C-H09 t/m H15. Alleen H12 in het midden is 328 lang.',9.2,12.8)
T(689,237,'6 × S80',10.1,1,red);flow(689,254,109,'per vak van 70 hoog.',9,12.5)
S([('K tegen de linker balk','Boor van rechts naar links door K op 30 en 68 vanaf de voorkant van K. Beide op 50 boven de onderkant van de balk.'),('Naadklos naar K','Boor vanaf de achterkant door de naadklos in K, op 22 vanaf links. Twee S80 op 20 en 50 boven de onderkant van het hout.'),('Via de nog vrije rechterzijde','Boor door de rechter balk naar de naadklos op Y 1225. Twee S80 op hoogte 20 en 50. Begin dan aan het volgende vak.')],417,316,392,61,9.3)
checks('2450 × 1800','Diagonalen circa 3040','Alle klossen vast','Balken lopen evenwijdig')
frametitle('C','Het plafond als één geheel voorbereiden','Alleen met geschikt hef- en keermaterieel. Bouw anders in delen volgens blad 35. De definitieve oriëntatie is altijd met de OSB omlaag.')
for j in range(3):
 x=33+j*264;y=112;R(x,y,245,156,pale)
 # local sections parallel to X through outside beam, edge of short wall, and between joists over front wall
 ss=1.04;xx=x+61;yy=y+99
 if j==0:
  R(xx,yy-70*ss,44*ss,70*ss,wood,oak);R(xx+5*ss,yy,160*ss,12*ss,'#CCAD84',oak)
  screw(xx+22*ss,yy+12*ss,xx+22*ss,yy-38*ss)
  arrow(xx+22*ss,yy+40*ss,xx+22*ss,yy+15*ss)
  T(xx+58,yy-30,'Buitenbalk',9,1,teal)
 else:
  R(xx,yy+12*ss,70*ss,44*ss,wood,oak);R(xx+(5 if j==1 else 3)*ss,yy,150*ss,12*ss,'#CCAD84',oak)
  if j==1:
   R(xx,yy-70*ss,44*ss,70*ss,wood,oak);screw(xx+22*ss,yy-70*ss,xx+22*ss,yy+50*ss)
   T(xx+55,yy-35,'70 + 12 + 38',9,1,teal)
  else:
   screw(xx+35*ss,yy,xx+35*ss,yy+50*ss,blue);arrow(xx+35*ss,yy-32,xx+35*ss,yy-5,blue)
   T(xx+52,yy-30,'12 + 38',9,1,teal)
 T(x+11,y+145,['S50','S120','S50'][j],10,1,blue if j==2 else red)
for j,(hh,bb) in enumerate([('Platen aan het raamwerk','Werk op een vlakke montagetafel. Zet de haakse balken tijdelijk vast. Breng beide platen aan op de rode punten van blad 29. Controleer X en Y na het keren. Laat de wol nog weg.'),('Plaatsen en vastzetten','Plaats de complete module volgens het gecontroleerde hefplan. Ondersteun stabiel en borg tegen schuiven. Boor de 28 S120 van boven door de balken en OSB in de wandkoppen.'),('Plaat vast op de wandkop','Boor in de vrije ruimte tussen de balken op de blauwe punten van blad 29. Schroef omlaag door 12 in het hout. Controleer alle bevestigingen. Vul als laatste de wol van bovenaf.')]):
 step(32+265*j,289,245,j+1,hh,bb,9.35)
tab(32,415,[153,195,429],['Van boven','Schroef door balkhart','Positie vanaf buitenzijde'],[['16 × S120','Alle 8 balken','Y 35 en 1765 op de acht X-harten van blad 27'],['12 × S120','Alleen de buitenbalken','X 22 en 2428 op Y 300, 600, 925, 1080, 1390, 1600']],23,9.45)
checks('Schoren blijven staan','Geen losse platen','28 koppelingen','Plafond nooit belopen')
drillmap('C','Schroeflijnen voor het vooraf gebouwde plafond','Uiteindelijke bovenaanzicht. Markeer links en voor op het hout. C1 begint op X 5 en Y 3, C2 op X 5 en Y 1227. De naad is 4 breed.','Rood = 110 × S50 door de plaat in het raamwerk vóór het optillen. Blauw = 42 × S50 van boven door de plaat in A en V na plaatsing. Meet altijd vanaf dezelfde gemarkeerde hoek, ook als het raamwerk omgekeerd ligt. Voor montage in delen geldt blad 35.')

# 30–32
frametitle('D','Meet de opening en maak het losse blad','Voorlopig 888 breed × 2072 hoog × 82 dik. Eén OSB-plaat, twee randstijlen, twee dwarsregels en steenwol. Geen beslag.')
plot('D',55,142,243,302);cap(32,475,'Buitenmaat van het blad',263)
tab(320,110,[88,164,237],['Deel','Bij dit voorbeeld','Als de bladmaat verandert'],[['D-H01/02','2 stijlen van 2072','Nieuwe bladhoogte'],['D-H03/04','2 regels van 800','Nieuwe bladbreedte min 88'],['D-B01','1 plaat van 888 × 2072','Nieuwe bladbreedte × hoogte'],['D-I01','Vak van 800 × 1984','Beide bladmaten min 88']],24,9.6)
S([('Meet op drie hoogtes en drie breedtes','Gebruik de kleinste vrije maat. Controleer met je eigen ophanging de draaicirkel van het dikke blad. Hier is gerekend met 6 vrije ruimte per zijkant, 5 onder en 3 boven.'),('Leg de regels tussen de stijlen','Klem haaks. Boor vanaf de buitenzijde van beide stijlen door 44 hout op H 22 en 2050 vanaf de onderkant van het blad. Twee S80 per verbinding op diepte 20 en 50. Meet beide diagonalen.'),('Controleer vóór het zagen van B11','Wijkt de maat af, pas ook de plaat, isolatie en boorpunten aan. Het gewicht is circa 26 kg zonder beslag. Het blad kan bij eenzijdige beplating kromtrekken.')],320,260,489,76,9.5)
checks('Opening driemaal gemeten','8 × S80','Diagonalen circa 2254','Draaicirkel gecontroleerd')
drillmap('D','Schroef de deurplaat op de vier randregels','Alle maten op dit blad zijn lokaal. B vanaf de linker bladrand, H vanaf de onderrand. Controleer eerst of de buitenmaat 888 × 2072 is.','Leg D-B01 gelijk met de vier buitenranden. Klem vlak, schroef eerst twee tegenoverliggende hoeken en controleer haaksheid. Werk de vier lijnen af met 40 × S50. Houd ruimte voor je toekomstige beslag en controleer de achterkant op uitstekende punten.')
frametitle('D','Snijd de wol voor het open deurblad','Het vak is 800 × 1984 × 70. Gebruik de bewaarde stroken van 21–22, de middenstrook van 25 en de twee grotere stukken van 26–27.')
ds=355/2072;R(66,128,888*ds,355,wood,oak)
vertfill(66+44*ds,128+44*ds,800*ds,1984*ds,[(1190/1990,200/805,405/805,200/805),(400/1990,1),(400/1990,1)],[['200','405','200'],['805 × 400'],['805 × 400']])
dim(66+44*ds,118,66+844*ds,118,'800');dim(53,128+44*ds,53,128+2028*ds,'1984')
fig('door',275,143,128,307);cap(265,478,'Halzijde blijft open',148)
S([('Bovenste deel','Leg de twee stroken van 1190 × 200 aan de buitenzijden. Plaats 1190 × 405 ertussen. Houd de naden gesloten.'),('Twee rijen eronder','Plaats twee keer 805 × 400. De kleine overmaat verdeel je gelijkmatig. Controleer of de plaat vlak blijft en de wol nergens bol staat.'),('Test vóór ingebruikname','Controleer de klemming bij bewegen. Komt de wol los, gebruik het blad dan pas nadat de isolatie is geborgd. Er zit geen extra bekleding of koord op dit deurblad.'),('Laat de ophanging beoordelen','Laat de verbinding van de deurzijde, de scharnierbelasting en de vrije vluchtweg toetsen met het werkelijke beslag. Een los blad altijd ondersteunen en tegen omvallen borgen.')],436,130,373,90,9.8)
checks('Wol ligt vlak','Geen losrakende stukken','Blad blijft haaks','Uitgang vrij')
page('06    /    Hulpmiddel','Boormallen op ware grootte','Druk alleen dit blad af op A4 liggend, op 100% of ware grootte. Zet aanpassen aan papier uit. Meet beide controlelijnen vóór je knipt.')
mm=72/25.4
def cross(x,y):
 C.setLineWidth(.9);C.setStrokeColor(hc(red));C.circle(x,H-y,4.0,stroke=1,fill=0)
 L(x-10,y,x+10,y,red,.7);L(x,y-10,x,y+10,red,.7)
a=54;b=160
T(35,119,'A    /    R-H02 van boven',12,1,teal)
T(350,119,'B    /    Dubbel boorpunt',12,1,teal)
R(a,b,70*mm,88*mm,'#F8F3E9',ink,.65)
R(a+26*mm,b,44*mm,88*mm,'#E5F0ED',None)
R(a,b,70*mm,88*mm,None,ink,.65)
L(a+26*mm,b,a+26*mm,b+88*mm,teal,.85,3)
cx=a+48*mm;cy=b+44*mm
dim(a,b-10,a+70*mm,b-10,'70');dim(a-10,b,a-10,b+88*mm,'88')
dim(cx,cy-26,a+70*mm,cy-26,'22');dim(a+70*mm+15,cy,a+70*mm+15,b+88*mm,'44')
cross(cx,cy)
T(cx,cy+22,'S120',9.4,1,red,'c');T(cx,b+30,'Vloerrib',9.8,1,teal,'c');T(cx,b+88*mm-16,'Naar voorwand V',9,1,ink,'c')
T(a+35*mm,b+88*mm+19,'Leg deze rand tegen de voorwand.',9.65,1,ink,'c')
T(a+70*mm+7,b+42,'Rechts',8.7,1,teal)
a2=354;b2=166
R(a2,b2,70*mm,44*mm,'#F8F3E9',ink,.65)
for z in [20,50]:cross(a2+z*mm,b2+22*mm)
for i,j in [(0,20),(20,50),(50,70)]:dim(a2+i*mm,b2-12,a2+j*mm,b2-12,j-i)
dim(a2-12,b2,a2-12,b2+44*mm,'44')
L(a2-5,b2+22*mm,a2+70*mm+5,b2+22*mm,muted,.55,3)
T(a2+35*mm,b2+36*mm,'2 × S80    /    hart van de stijl',9.7,1,ink,'c')
flow(347,319,226,'De stippellijn is het hart van de achterliggende stijl. Leg de zijde van 70 over de volle diepte van de regel. Alleen voor de standaard dubbele verbindingen op 20 en 50.',9.65,13.4)
flow(347,406,226,'De versprongen gaten van de latei staan op blad 24. Gebruik daarvoor de opgegeven Y-maten.',9.65,13.4)
R(610,130,196,302,pale)
T(624,154,'Vóór je boort',11,1,teal)
flow(624,177,154,'Knip over het midden van de zwarte omtrek. Klem de mal vlak. Markeer de kruisen met een priem en haal het papier weg.',9.7,13.3)
flow(624,269,154,'Meet de markeringen na en volg blad 10. De cirkels geven het hart aan. De diameter van de cirkel is geen boormaat.',9.7,13.3)
L(792,153,792,153+50*mm,teal,1.3)
for y in [153,153+50*mm]:L(786,y,798,y,teal,1.3)
T(782,319,'50 mm verticaal',9,1,teal,'r')
flow(624,357,164,'Wijkt de afdruk af? Neem de maten direct met winkelhaak en potlood over op het hout.',9.55,13)
L(54,492,54+100*mm,492,ink,1.5)
for u in range(11):
 xx=54+u*10*mm;L(xx,486,xx,500,ink,1);T(xx,514,u*10,8.75,1,ink,'c')
T(364,496,'De horizontale lijn moet exact 100 mm zijn.',11,1,teal)
T(364,516,'Controleer ook de verticale lijn van 50 mm.',9.65,1,muted)
page('06    /    Hulpmiddelen','Vijf kleine hulpmiddelen uit de 3D-printer','De afbeeldingen tonen de vorm van de meegeleverde modellen. Print in millimeters, op 100%, met de vlakke zijde op het bed en de lippen omhoog.')
def svgview(i,x,y,w,h):
 import re,xml.etree.ElementTree as ET
 root=ET.parse(DATA/f'{i}.svg').getroot()
 vals=[]
 for p in root.findall('.//{*}path'):
  st=p.get('d')
  ps0=re.findall('[-+0-9.eE]+,[-+0-9.eE]+',st)
  ps=[tuple(map(float,q.split(',')))for q in ps0]
  if len(ps)>1:vals.append(ps)
 xx,yy=zip(*(qq for p in vals for qq in p));ds=min(w/(max(xx)-min(xx)),h/(max(yy)-min(yy)))
 x0=x+w/2-ds*(max(xx)+min(xx))/2;y0=y+h/2+ds*(max(yy)+min(yy))/2
 C.setLineWidth(.9);C.setStrokeColor(hc(teal))
 for p in vals:
  path=C.beginPath()
  for j,(u,v) in enumerate(p):(path.lineTo if j else path.moveTo)(x0+u*ds,H-y0+v*ds)
  C.drawPath(path,stroke=1,fill=0)
for i,(name,ss) in enumerate([('01    Hartlijn van de balk','Leg de lip tegen het hout. Prik op 22 voor de smalle kant van 44 of op 35 voor de brede kant van 70. Herhaal aan het andere uiteinde.'),('02    Twee gaten tegelijk','Leg de lip tegen de lange rand van het vlak van 70. Richt de inkepingen op het hart van de stijl. Prik op 20 en 50. De latei op blad 24 wijkt af.'),('03    Korte voet bij de deur','Draai de mal om en leg de lange lip rechts en de korte lip voor. De opening markeert het punt op 22 van rechts en 44 van voor. Gebruik op het losse stuk.')]):
 x=32+264*i;R(x,109,245,143,sky)
 svgview(i+1,x+13,117,218,126)
 T(x,272,name,10.8,1,teal);flow(x,289,241,ss,9.5,12.5)
for k0 in [0,1]:
 x=32+395*k0;R(x,354,380,100,pale)
 svgview(4+k0,x+6,363,113,80)
 T(x+130,376,['04    Afstand 3 mm','05    Afstand 4 mm'][k0],10.7,1,teal)
 flow(x+130,393,239,['Drie gaatjes. Zet de buitenstijlen 3 terug of maak de voeg op de linkerwand. Gebruik de smalle vin als afstandhouder.','Vier gaatjes. Voor de middenvoeg van de lange wanden en het plafond. Haal de vin weg na het vastzetten. Gebruik hem niet bij TG2.'][k0],9.3,12.3)
band('Prik met een priem en haal de mal weg vóór je boort','De gaatjes van 2,3 zijn alleen om te markeren. Controleer de geprinte maten op een reststuk. De modellen zijn digitaal gecontroleerd en nog niet fysiek getest. Gebruik de mallen niet om te tillen of om gewicht te dragen.',467,76,True)
page('06    /    Montagekeuze','Kan het plafond vooraf in elkaar?','Ja, als je het veilig kunt keren, heffen en borgen. Kies één van de twee volgordes vóór je boort. De tekening op blad 29 hoort bij A.','C')
for i,(hd,body) in enumerate([('A    /    Als complete module','Circa 57 kg zonder wol en schroeven. De maat is 2450 × 1800 × 82. Controleer of de hijsroute, hefhoogte en ruimte boven de wand voldoende zijn.'),('B    /    In delen op de wand','Mijn voorkeur zonder geschikte hijsvoorziening voor de hele module. Ondersteun beide platen volledig met geschikte hulpmiddelen. Verander de twee buitenste schroeflijnen zoals hieronder.')]):
 x=32+i*395;R(x,111,382,98,sky if i==0 else pale)
 T(x+12,133,hd,11,1,teal);flow(x+12,151,358,body,9.8,13.3)
S([('Maak het raamwerk op een vlakke tafel','Volg blad 27. Markeer de hoek linksvoor en de OSB-zijde. Schroef de platen aan het hout op de rode punten van blad 29, ook op X 22 en 2428.'),('Keren, positioneren en koppelen','Volg blad 28. Gebruik een door een deskundige beoordeeld hefplan, een draagframe en passend hijsmaterieel. Hijs niet aan de OSB. Blijf buiten de zone onder de last.')],32,233,381,77,9.4)
S([('Eerst de platen op de wanden','Gebruik alle blauwe punten van blad 29. Vervang de twee rode randlijnen X 22 en 2428 door X 35 en 2415. Behoud hun Y-maten. Boor deze 26 schroeven nu van boven door de OSB in L en R.'),('Balken en klossen op de platen','Bouw per vak volgens blad 27. Plaats de 28 S120 van blad 28. Schroef de 84 overige rode punten van onderen in het nu vastgezette hout. Houd de stempels tot na controle.')],428,233,381,77,9.4)
R(32,390,777,97,pale);x=45;y=402;scale=299/1756
for v,u,c,n in [(0,650,wool,'653'),(650,553,'#BCD79B','555'),(1203,44,wood,''),(1247,553,wool,'558')]:
 R(x+v*scale,y,u*scale,295*scale,c,olive)
 if n:T(x+(v+u/2)*scale,y+31,n,10,1,ink,'c')
R(x+1083*scale,y,120*scale,44*scale,'#83B6A9',teal)
T(x+1143*scale,y+6.6,'K',7.1,1,ink,'c')
T(x+900*scale,471,'Linkerkant van het vak bovenaan',8.1,1,teal,'c')
T(x,471,'VOOR',8.4,1,teal);T(x+1800*scale,471,'ACHTER',8.4,1,teal,'r')
T(371,411,'Bij beide methodes de wol als laatste van bovenaf',10.6,1,teal)
flow(371,429,422,'Vóór de klossen 653 + 555, erachter 558. Snijd bij het stuk van 555 linksachter een hoek van 44 × 120 uit voor K. Zes banen van 300 breed uit 31–36. Eén middenbaan van 333 uit 38–39. Plafond met wol circa 66 kg.',9.6,12.8)
checks('Steunen gecontroleerd','Niet onder de last','Geen gewicht op plafond','Wol blijft op zijn plek')

page('06    /    Oplevering','Eindcontrole voor gebruik','Loop de controles met de feitelijke materialen en opstelling na. Pas daarna kan de werkplek in gebruik worden genomen.')
for j,(hd,body) in enumerate([
('Draagvloer en schoren','Laat de ondergrond, stabiliteit, eventuele verankering en plaatselijke belasting controleren. Reken op circa 433 kg aan hout, wol en OSB vóór meubels, gebruiker en bevestigers.'),
('Bevestigingen','De boorpunten zijn geometrisch gecontroleerd. Laat sterkte, randafstanden, kopshout, de latei en de deurhoek beoordelen. Verwijder tijdelijke steunen pas na controle.'),
('Maten en beweging','Controleer 2286 × 1636 × 2446 binnen. Beweeg bureau en stoel over hun volle bereik. De deur moet direct van binnenuit open kunnen. Houd gang en vluchtweg vrij.'),
('Luchtverversing','Arboportaal adviseert bij licht kantoorwerk minstens 30 m³ verse lucht per uur per persoon. Controleer toevoer én afvoer. Werk niet met gesloten deur zolang dit niet is geregeld.'),
('Open isolatie en koude hal','Controleer of wol vastzit en droog blijft. Inspecteer voet, hoeken en plafond op condens. Stop bij vocht of loskomende wol en verhelp de oorzaak. Geen buitenfolie opgenomen.'),
('Brand en gebruik','Laat brandveiligheid en gebruik in de hal beoordelen. De cabine heeft geen aangetoonde brandwerendheid. Gebruik het plafond nooit als opslagplaats of werkvloer.')]):
 x=32+(j%2)*395;y=108+(j//2)*103;R(x,y,382,95,pale);R(x+12,y+13,11,11,paper,teal,1);T(x+31,y+23,hd,11,1,teal)
 flow(x+12,y+42,357,body,9.5,12.4,ink)
T(32,422,'Technische bronnen   /   klik op een titel',10.7,1,teal)
rr=[('Kronospan','Kronobuild • hoofdstuk 5, plaatbevestiging en verbindingen',d['refs'][1][-1]),('ROCKWOOL','RockSono Base • technische gegevens en klemmaat',d['refs'][0][-1]),('Arboportaal','Luchtverversing op de werkplek',d['refs'][2][-1]),('WPW','Geleidegat en doorvoergat, blad 10','https://www.gama-alati.rs/pub/media/wysiwyg/WPW/katalog-wpw-glodala-2021.pdf#page=10'),('Woodies','Voorboren bij universeelschroeven','https://www.woodies-ultimate.com/nl/assortiment/universeelschroef-platverzonken/'),('HSE','Veilig plannen van hijswerk','https://www.hse.gov.uk/Construction/safetytopics/lifting-operations.htm')]
for j,(nm,what,lk) in enumerate(rr):
 y=440+15*j;T(32,y,nm,9.4,1);T(157,y,what,9.4,False,blue);url(32,y-12,755,17,lk);L(32,y+4,809,y+4)
T(32,538,'De artikelregels op blad 3 linken naar Bouwcenter Meijer. Voor productvoorwaarden geldt het voorschrift van de geleverde partij.',9,1,muted)
assert pn==36,pn
C.showPage();C.save()
