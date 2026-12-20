from base import *
from pathlib import Path
import fitz
pdf='Projecthandleiding_Kantoorcabine_R9.pdf'
p=fitz.open((ROOT/'build' if '--build' in sys.argv else ROOT)/pdf)
assert len(p)==len(p.get_toc())==36
assert len([l for l in p[2].get_links() if l.get('uri')])==10
assert all(l['uri']==row[-1] for l,row in zip([z for z in p[2].get_links() if z.get('uri')],ordr))
for page in p:
 assert str(page.number+1).zfill(2)+'   /   36' in page.get_text()
 for link in page.get_links():
  if 'uri' not in link:assert 1<=int(link['page'])<=36
for n0 in (100,50):
 assert any(abs(hypot(*(a-b)) - n0*72/25.4)<.005 for v in p[32].get_drawings() for i in v['items']if i[0]=='l' for a,b in [i[1:3]])
assert sum(len(row[2]) for row in plan)==68 and len(plan)==21
assert all(tag in P and n==max(P[tag]['s']) for row in plan for tag,n in row[2])
assert len({tag for row in plan for tag,n in row[2]})==68
assert sum(s for _,s,ps,r in plan)==108600
assert len(holes)==1082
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
 assert [o[1]for o in ok] in [[50],[44,36],[44,18,58],[70,12,38],[12,38],[18,32]],(g,n,pp,q,ok)
 for idx in [0,-1]:
  t=P[ok[idx][0]]
  e=sorted(min(r-x,x+u-r) for j,(r,x,u) in enumerate(zip(pp,t['p'],t['s'])) if j!=i)
  edges.append((e[0],e[1],t['m'],n,t['code'],pp))
  if e[0]<10 or (t['m']=='B' and e[1]<25):print('marge',e,n,t['code'],pp)
print('checked',min(edges),len(holes),'fasteners, all through correct layers')
for g,s,pp,q,n in holes:
 if g=='C' and s==50 and pp[2]==2534:
  assert (prefab and pp[0] in (22,2428)) or (112<=pp[0]<=2338 and 112<=pp[1]<=1688)
assert all(v>=10 for v,*_ in edges)
for a in lines:
 for tag,t,ns,vs,dr in lines[a]:
  assert max([v-u for u,v in zip(vs,vs[1:])]+[0])<=(372 if a=='F' and t=='h' and ns in [[1175],[1225]] else 300),(a,tag,t,ns,vs)
assert len([a for a in holes if a[1]==80])==176 and len([a for a in holes if a[1]==50])==828
assert all(i[1] in p[2].get_text() for i in ordr)
print('controle gereed',p.name)
