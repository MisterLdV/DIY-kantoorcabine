from base import *
from pathlib import Path
import fitz
pdf='Projecthandleiding_Kantoorcabine_R11.pdf'
p=fitz.open((ROOT/'build' if '--build' in sys.argv else ROOT)/pdf)
assert len(p)==len(p.get_toc())==36
assert len([l for l in p[2].get_links() if l.get('uri')])==11
assert all(l['uri']==row[-1] for l,row in zip([z for z in p[2].get_links() if z.get('uri')],ordr))
for page in p:
 assert str(page.number+1).zfill(2)+'   /   36' in page.get_text()
 for link in page.get_links():
  if 'uri' not in link:assert 1<=int(link['page'])<=36
for n0 in (100,50):
 assert any(abs(hypot(*(a-b)) - n0*72/25.4)<.005 for v in p[32].get_drawings() for i in v['items']if i[0]=='l' for a,b in [i[1:3]])
assert sum(len(row[2]) for row in plan)==52 and len(plan)==21
assert all(tag in P and n==max(P[tag]['s']) for row in plan for tag,n in row[2])
assert len({tag for row in plan for tag,n in row[2]})==52
assert sum(s for _,s,ps,r in plan)==106200
assert len(holes)==1025
minhit=min(dist(h,k) for h,k in itertools.combinations(holes,2))
print('min distance',minhit);assert minhit>=12
edges=[]
for g,s,pp,q,n in holes:
 i=next(j for j in range(3) if pp[j]!=q[j]);a,b=sorted([pp[i],q[i]])
 ok=[]
 for t in P.values():
  if all(j==i or x<r<x+u for j,(r,x,u) in enumerate(zip(pp,t['p'],t['s']))):
   x=t['p'][i];u=t['s'][i]
   if min(x+u,b)>max(a,x):ok.append((t['code'],min(x+u,b)-max(a,x),max(x,a)))
 ok.sort(key=lambda t:t[2],reverse=pp[i]>q[i])
 assert sum(z[1] for z in ok)==s and (len(ok) in [2,3] or n=='koord'),(g,n,pp,q,ok)
 assert P[ok[-1][0]]['m']=='H'
 assert [o[1]for o in ok] in [[50],[9,41],[70,9,41],[44,36],[44,18,58],[70,12,38],[12,38],[18,32]],(g,n,pp,q,ok)
 for idx in [0,-1]:
  t=P[ok[idx][0]]
  e=sorted(min(r-x,x+u-r) for j,(r,x,u) in enumerate(zip(pp,t['p'],t['s'])) if j!=i)
  edges.append((e[0],e[1],t['m'],n,t['code'],pp))
  if e[0]<10 or (t['m']=='B' and e[1]<25):print('marge',e,n,t['code'],pp)
print('checked',min(edges),len(holes),'fasteners, all through correct layers')
for g,s,pp,q,n in holes:
 if g=='C' and s==50 and pp[2]==2534:
  assert q[2]==2584 and n in ("C1","C2")
assert all(v>=10 for v,*_ in edges)
for a in lines:
 for tag,t,ns,vs,dr in lines[a]:
  assert max([v-u for u,v in zip(vs,vs[1:])]+[0])<=(372 if a=='F' and t=='h' and ns in [[1175],[1225]] else 300),(a,tag,t,ns,vs)
assert len([a for a in holes if a[1]==80])==154 and len([a for a in holes if a[1]==50])==794
assert all(i[1] in p[2].get_text() for i in ordr)
print('controle gereed',p.name)

assert all('?' not in page.get_text() for page in p)
assert all(row[1] in P for row in d['boards'])
assert sum(s==120 for g,s,*_ in holes)==77
assert len(gparts('C','H'))==7 and len(gparts('C','B'))==2
assert all(t['s'][2]==9 for t in gparts('C','B'))
assert len(gparts('K','B'))==1
assert P['R-H04']['p'][2]==P['R-H07']['p'][2]==88
assert not any(t['p'][1]<1070 and sum((t['p'][1],t['s'][1]))>170 and t['p'][2]<2168 for t in P.values() if t['g']=='R')
assert all(length == rem + sum(n+4 for c,n in chunks) for name,length,chunks,rem in plan)
assert all(t['s'][1]==44 and t['s'][0]==2362 for t in gparts('C','H')[2:])
assert len({r[0] for r in d['boards']})==11 and len(d['boards'])==15
assert all(b-a==439 for a,b in zip(ys,ys[1:]))
assert 360+4+2076==2440 and 894+4+322==1220 and 88+4<=322 and 210+4<=360
assert 888+4<=1220 and 2072+4==2076
print('Zes casco-elementen, koppelplaat en deurblad gecontroleerd.')

# Dak R11. De plaatnaad en de boorpunten horen bij dezelfde middelste ligger.
assert [t['p'][1]+22 for t in gparts('C','H')[2:]] == ys
assert all(t['s']==[2440,895,9] for t in gparts('C','B'))
assert P['C-B01']['p'][1]+895==ys[2]-2 and P['C-B02']['p'][1]==ys[2]+2
assert all(line[2]==[22,2428] for line in lines['C'] if line[1]=='v')
assert sum(s==50 and g=='C' for g,s,*_ in holes)==112
assert sum(s==80 and g=='C' for g,s,*_ in holes)==20
assert sum(s==120 and g=='C' for g,s,*_ in holes)==28
assert sum(s==50 for g,s,*_ in holes)==200*ordr[6][3]-6
assert sum(length==4800 for _,length,_,_ in plan)==ordr[0][3]
assert all(row[4]==895 for row in d['boards'] if row[1].startswith('C-'))
assert sum(len(row[2]) for row in plan)==len([v for v in P.values() if v['m']=='H'])
assert all(a in p[26].get_text() for a in ('439','20 × S80','H05'))
assert all(a in p[28].get_text() for a in ('112 S50','888','912','1339','461'))
assert all(a in p[34].get_text() for a in ('1184 × 400', '1184 × 200', ', '.join(map(str,roof_y))))
print('R11 gecontroleerd. De twee platen liggen elk 20 mm op C-H05.')
