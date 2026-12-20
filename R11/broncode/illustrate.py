"""Projecties van het casco op basis van de R11-onderdelen."""
from reportlab.lib.colors import HexColor
from functools import lru_cache

items=[]
offset=dict(K=(750,0,0),F=(0,0,-500),C=(0,0,650),A=(0,750,0),V=(0,-800,0),L=(-750,0,0),R=(750,0,0),D=(1500,-1200,0))
@lru_cache(None)
def polygons(mode):
 def project(pt):
  x,y,z=pt
  return (.66*x+.81*y,.373*x-.306*y-.96*z)
 objs=[]
 for p in items:
  g=p['g'];m=p['m']
  if mode=='segments' and g in 'DK':continue
  if mode=='inside' and g=='K':continue
  if g=='D' and mode not in ('split','door'):continue
  if mode=='door' and g!='D':continue
  if mode=='frame' and not (m=='H' or (m=='B' and g=='F')):continue
  if mode=='inside' and g in 'VRC':continue
  if mode=='shell' and m=='I' and g in "R":continue
  if mode=='split' and m=='I' and g in 'CRV':continue
  delta=offset[g] if mode in ('split','segments') else [0]*3
  pos=[a+b for a,b in zip(p['p'],delta)]
  x,y,z=pos;u,v,w=p['s']
  a=tuple(project((x+i*u,y+j*v,z+k*w)) for k in (0,1) for j in (0,1) for i in (0,1))
  objs.append((m,((x,x+u),(-y-v,-y),(z,z+w)),a,g))
 def behind(a,b):
  v=list(zip(a[1],b[1]))
  return any(i[1]<=j[0] for i,j in v) and not any(j[1]<=i[0] for i,j in v)
 # Draw only faces that can be seen in a front/right view.
 deps={i:set(j for j,q in enumerate(objs) if behind(q,p)) for i,p in enumerate(objs)}
 order=[]
 while deps:
  front=[i for i,a in deps.items() if not a]
  if not front:front=[min(deps,key=lambda k:len(deps[k]))]
  for i in front:
   order.append(objs[i]);del deps[i]
  for a in deps.values():a.difference_update(front)
 result=[]
 for m,bb,a,g in order:
  colors=dict(H=['#B77D49','#E3B77E','#F7DDB0'],B=['#9B7959','#DFC298','#F2D9B6'],I=['#93AD9F','#B7CBB8','#C9DECC'])[m]
  for j,face in enumerate([[1,3,7,5],[0,1,5,4],[4,5,7,6]]):
   result.append(([a[i] for i in face],colors[j],'#534232' if m!='I' else '#5B7768'))
 return result
def iso(c,mode,x,y,w,h,lw=.5):
 ps=polygons(mode)
 xs=[u for pts,_,_ in ps for u,v in pts];ys=[v for pts,_,_ in ps for u,v in pts]
 dx=max(xs)-min(xs);dy=max(ys)-min(ys)
 k=min(w/dx,h/dy)
 a=x+w/2-(max(xs)+min(xs))*k/2;b=y+h/2+(max(ys)+min(ys))*k/2
 c.saveState();c.setLineJoin(1)
 for pts,cl,sc in ps:
  path=c.beginPath()
  for j,(u,v) in enumerate(pts):(path.lineTo if j else path.moveTo)(a+u*k,b-v*k)
  path.close();c.setFillColor(HexColor(cl));c.setStrokeColor(HexColor(sc));c.setLineWidth(lw);c.drawPath(path,stroke=1,fill=1)
 c.restoreState()
