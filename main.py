import json,os,sys,urllib.request as q
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
F="abcdefgh"
D=[(-1,1),(1,1),(-1,-1),(1,-1)]
DR=(range(4),range(2,4),0,range(2),range(4))
S=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2;s=[]
 for a,b in D:
  x,y=f+a,r+b;s+=[y*4+(x-y%2)//2 if 0<=x<8 and 0<=y<8 else -1]
 S+=[s]
J=[[S[t][d] if t>=0 else -1 for d,t in enumerate(r)]for r in S]
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
T={};H=[0]*2048;K=[[0,0]for _ in range(256)];C=[0];A=[30000];Z=[11]
class B(Exception):pass
def V(b):
 s=m=n=0
 for i,p in enumerate(b):
  if p:
   v=100 if abs(p)==1 else 130;u=P if abs(p)==1 else Q;g2=1 if p>0 else-1
   s+=g2*(v+u[i if p>0 else 31-i]);m+=g2*v;n+=1
 return s+int(m*(24-n)/96)
def j(b,sq,p,a,c,o,w):
 f=0
 for x in DR[p+2]:
  l=J[sq][x]
  if l<0 or b[l]:continue
  v=b[S[sq][x]]
  if not v or(v>0)==(w>0):continue
  f=1;b[S[sq][x]]=0;a+=[l];c+=[S[sq][x]]
  if abs(p)==1 and((w>0 and l>=28)or(w<0 and l<4)):o+=[(tuple(a),tuple(c))]
  else:j(b,l,p,a,c,o,w)
  c.pop();a.pop();b[S[sq][x]]=v
 if not f and c:o+=[(tuple(a),tuple(c))]
def g(b,w):
 o=[]
 for sq in range(32):
  p=b[sq]
  if p and(p>0)==(w>0):b[sq]=0;j(b,sq,p,[sq],[],o,w);b[sq]=p
 if o:return o
 for sq in range(32):
  p=b[sq]
  if p and(p>0)==(w>0):
   for x in DR[p+2]:
    t=S[sq][x]
    if t>=0 and not b[t]:o+=[((sq,t),())]
 return o
def m(b,v):
 a,c=v;p=b[a[0]];t=tuple(b[x]for x in c)
 for x in c:b[x]=0
 b[a[0]]=0;b[a[-1]]=p*2 if abs(p)==1 and((p>0 and a[-1]>=28)or(p<0 and a[-1]<4))else p
 return p,t
def W(b,v,i):
 a,c=v;p,t=i;b[a[-1]]=0;b[a[0]]=p
 for x,y in zip(c,t):b[x]=y
def o(b,v,w,y,t=None):
 def k(x):
  a,c=x
  if c:return(0,-len(c))
  z=100000 if y<256 and(a[0],a[-1])in K[y]else 0
  return(1,-z-H[(1024 if w>0 else 0)+a[0]*32+a[-1]])
 v=sorted(v,key=k)
 if t and t in v:v.remove(t);v.insert(0,t)
 return v
def s(b,w,d,a,e,q,y):
 C[0]+=1
 if C[0]>A[0]:raise B
 if q>=40 or y>=400:return 0
 if d<=0:return x(b,w,a,e,q,y,0)
 k=(tuple(b),w,q);n=T.get(k);t=None
 if n and n[0]>=d:
  _,z,f,t=n
  if f==0:return z
  if f==1 and z>a:a=z
  elif f==2 and z<e:e=z
  if a>=e:return z
 v=g(b,w)
 if not v:return-10000+y
 v=o(b,v,w,y,t);h=-10000;Bv=None;c=a
 for i,z in enumerate(v):
  i2=m(b,z);p=0 if z[1]else q+1
  if i==0:r=-s(b,-w,d-1,-e,-c,p,y+1)
  else:
   r=-s(b,-w,d-1,-c-1,-c,p,y+1)
   if c<r<e:r=-s(b,-w,d-1,-e,-c,p,y+1)
  W(b,z,i2)
  if r>h:h=r;Bv=z
  if r>c:c=r
  if c>=e:
   if not z[1]and y<256:
    f2=(z[0][0],z[0][-1]);L=K[y]
    if L[0]!=f2:L[1]=L[0];L[0]=f2
    H[(1024 if w>0 else 0)+z[0][0]*32+z[0][-1]]+=d*d
   break
 f=1 if h>=e else(2 if h<=a else 0)
 if len(T)>200000:T.clear()
 T[k]=(d,h,f,Bv)
 return h
def x(b,w,a,e,q,y,d):
 C[0]+=1
 if C[0]>A[0]:raise B
 if q>=40 or y>=400:return 0
 v=g(b,w)
 if not v:return-10000+y
 c=[z for z in v if z[1]]
 if not c:return w*V(b)
 if d>=32:return w*V(b)
 for z in sorted(c,key=lambda z:-len(z[1])):
  i2=m(b,z);r=-x(b,-w,-e,-a,0,y+1,d+1);W(b,z,i2)
  if r>=e:return e
  if r>a:a=r
 return a
def R(b,w,q,y):
 v=g(b,w)
 if len(v)==1:return v[0]
 v=o(b,v,w,0);Bv=v[0];C[0]=0
 for d in range(1,Z[0]+1):
  try:
   h=-10000;a=-10000;cur=None
   for i,z in enumerate(v):
    i2=m(b,z);p=0 if z[1]else q+1
    if i==0:r=-s(b,-w,d-1,-10000,-a,p,y+1)
    else:
     r=-s(b,-w,d-1,-a-1,-a,p,y+1)
     if a<r<10000:r=-s(b,-w,d-1,-10000,-a,p,y+1)
    W(b,z,i2)
    if r>h:h=r;cur=z
    if r>a:a=r
   if cur:Bv=cur;v.remove(cur);v.insert(0,cur)
   if h>=10000-128:break
  except B:break
 return Bv
def p(a,b):
 return json.load(q.urlopen(q.Request(E+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
while 1:
 G=p("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  z=G["position"].split();b=[0 if c=="."else(1,2,-1,-2)["bBwW".find(c)]for c in z[0]]
  w=1 if z[1]=="b"else-1
  v=R(b,w,int(z[2]),G["plies"])
  G=p("/move",{"game":G["game"],"move":"".join(F[(s%4)*2+(s//4)%2]+str(s//4+1)for s in v[0])})
