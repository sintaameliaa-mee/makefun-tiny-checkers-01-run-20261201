import os,json,urllib.request as u
TP=(7,0)
A=(0,2,5,9,14,20,28,0)
V=[0]*64;C=[0]*64
for q in range(64):
 r,f=q>>3,q&7;v=A[r]+(3 if 2<=r<6 and 2<=f<6 else 0)-(2 if f%7==0 else 0)
 if r==0:v+=(0,0,6,0,3,0,6,0)[f]
 V[q]=v;C[q]=2*(min(f,7-f)+min(r,7-r))-4
D4=((7,-1,1),(9,1,1),(-9,-1,-1),(-7,1,-1));DS=(D4[:2],D4[2:],D4)
J=tuple(tuple(tuple((q+x,q+2*x if 0<=q%8+2*y<8 and 0<=q//8+2*z<8 else -1)for x,y,z in DS[k] if 0<=q%8+y<8 and 0<=q//8+z<8)for q in range(64))for k in range(3))
B=W=G=0;s=z=g=0;D={};L=[None]*256;H=[0]*8192;N=Y=0;STK=[]
class E(Exception):pass
def jp(f,q,k,o,t,a,p,x,j):
 if not k and(q>>3)==TP[s]:x.append((p,a,1));return
 y=0
 for m,l in j[q]:
  if l<0 or(o>>l)&1 or not(t>>m)&1:continue
  y=1;jp(f,l,k,o&~(1<<m)&~(1<<l),t&~(1<<m),a|(1<<m),p+(l,),x,j)
 if not y and a:x.append((p,a,0))
def gn():
 global B,W,G,s,z
 us=B if s==0 else W;t=W if s==0 else B;o=B|W;k=G;x=[];y=[];p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l
  kg=(k>>q)&1;kd=2 if kg else s;j=J[kd]
  for m,n in j[q]:
   if n>=0 and not(o>>n)&1 and(t>>m)&1:jp(q,q,kg,o&~(1<<q),t,0,(q,),x,j);break
   if not(o>>m)&1:y.append(((q,m),0,1 if not kg and(m>>3)==TP[s] else 0))
 return x or y
def mk(v):
 global B,W,G,s,z
 p,a,c=v;f,t=p[0],p[-1];STK.append((B,W,G,z));w=(G>>f)&1
 if s==0:B,W=B&~(1<<f)|(1<<t),W&~a
 else:W,B=W&~(1<<f)|(1<<t),B&~a
 G=G&~a&~(1<<f)
 if w or c:G|=1<<t
 z=0 if a else z+1;s^=1
def um():
 global B,W,G,s,z;B,W,G,z=STK.pop();s^=1
def ev():
 v=0;m=B|W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=(G>>q)&1
  if(B>>q)&1:
   if kg:v+=165+C[q]
   else:v+=100+V[q]
  else:
   q=63-q
   if kg:v-=165+C[q]
   else:v-=100+V[q]
 return v if s==0 else -v
def od(v,p,tm):
 if len(v)==1:return v
 def ky(m):
  a,b,c=m;f,t=a[0],a[-1];k=0
  if tm is not None and f==tm[0][0] and t==tm[0][-1] and b==tm[1]:k+=6000000
  if b:k+=100000*(b.bit_count()*4+(b&G).bit_count())+(50000 if c else 0)
  elif c:k+=40000
  elif L[p*2] and f==L[p*2][0] and t==L[p*2][1]:k+=30001
  elif L[p*2+1] and f==L[p*2+1][0] and t==L[p*2+1][1]:k+=30000
  else:k+=H[s*4096+f*64+t]
  return k
 return sorted(v,key=ky,reverse=True)
def sc(d,a,b,p):
 global N
 N+=1
 if Y and N>=Y:raise E
 if z>=40 or g+p>=400:return 0
 v=gn()
 if not v:return -100000+p
 if d<=0 and not v[0][1]:return ev()
 ky=(B,W,G,s,z);e=D.get(ky);tm=e[3] if e else None
 if e and e[0]>=d:
  q,fl=e[1],e[2]
  if fl==0:return q
  if fl==1 and q>=b:return q
  if fl==2 and q<=a:return q
 v=od(v,p,tm);a0=a;be=-100001;bm=v[0]
 for m in v:
  mk(m);q=-sc(d-1,-b,-a,p+1);um()
  if q>be:be=q;bm=m
  if q>a:a=q
  if a>=b:
   if not m[1] and not m[2]:
    kk=(m[0][0],m[0][-1])
    if L[p*2]!=kk:L[p*2+1]=L[p*2];L[p*2]=kk
    H[s*4096+m[0][0]*64+m[0][-1]]+=d*d+1
   break
 if len(D)>200000:D.clear()
 D[ky]=(d,be,2*(be<=a0)+(be>=b),bm)
 return be
def rt(bd):
 global N,Y
 v=gn()
 if len(v)==1:return v[0]
 o=v;be=v[0];d=1
 while d<=64:
  N=0;Y=0 if d==1 else bd
  try:
   a=-1000000;sc2=[]
   for m in o:
    mk(m);q=-sc(d-1,-1000000,-a,1);um();sc2.append((q,m))
    if q>a:a=q
   sc2.sort(key=lambda x:-x[0]);o=[m for _,m in sc2];be=o[0]
   if sc2[0][0]>=99900:break
  except E:break
  d+=1
 return be
def sp(t):
 global B,W,G,s,z
 q,sd,z=t.split();z=int(z);B=W=G=0
 for i,ch in enumerate(q):
  if ch=='.':continue
  r=i>>2;b=1<<(r*8+(i&3)*2+(r&1))
  if ch in 'bB':B|=b
  else:W|=b
  if ch.isupper():G|=b
 s=0 if sd=='b' else 1
def mn():
 global g,D,L,H
 o=u.build_opener(u.ProxyHandler({}))
 def po(p,d):
  r=u.Request(os.getenv("MAKEFUN_ENV_URL","http://127.0.0.1:18080")+p,data=json.dumps(d).encode())
  with o.open(r,timeout=30) as x:return json.load(x)
 h=po("/game",{})
 while h.get("status")!="done":
  n=h["game"];D={};L=[None]*256;H=[0]*8192;STK.clear()
  while h.get("status")=="your_move":
   sp(h["position"]);g=h["plies"];v=rt(int(os.getenv("CHECKERS_NODES","10000")))
   t="".join("abcdefgh"[q&7]+str((q>>3)+1)for q in v[0])
   try:h=po("/move",{"game":n,"move":t})
   except Exception:
    lm=h.get("legal_moves")
    if not lm:return
    h=po("/move",{"game":n,"move":lm[0]})
  h=po("/game",{})
if __name__=="__main__":mn()
