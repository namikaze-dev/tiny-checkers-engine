import json as j,os
from urllib.request import Request as R,urlopen as U
E=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
N=[];M=[[-1]*32 for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;w=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;w.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 N.append(w)
for i in range(32):
 for d in range(4):
  a=N[i][d]
  if a>=0:
   k=N[a][d]
   if k>=0:M[i][k]=a
A=[0,2,4,7,11,16,22,30]
V=[[0]*32 for _ in range(5)]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;c=(3-abs(f-3.5))*2+3-abs(r-3.5)
 V[1][i]=100+A[r]+(6 if i<4 else 0);V[2][i]=200+c
 V[3][i]=-(100+A[7-r]+(6 if i>=28 else 0));V[4][i]=-(200+c)
T={};K={};H={};D=[0];B=24000
Z=100000
def C(b,i,s,p,o):
 q=b[i];k=q==2 or q==4;g=range(4) if k else(range(2) if s==0 else range(2,4));a=0
 for d in g:
  x=N[i][d]
  if x<0:continue
  v=b[x]
  if v and(v-1)//2!=s:
   y=N[x][d]
   if y>=0 and b[y]==0:
    a=1;b[i]=0;b[x]=0;b[y]=q
    if(q==1 and y>=28)or(q==3 and y<4):b[y]=q+1;o.append(p+[y])
    else:C(b,y,s,p+[y],o)
    b[i]=q;b[x]=v;b[y]=0
 if not a and len(p)>1:o.append(p)
def G(b,s):
 o=[]
 for i,q in enumerate(b):
  if q and(q-1)//2==s:C(b,i,s,[i],o)
 if o:return o,1
 for i,q in enumerate(b):
  if q and(q-1)//2==s:
   g=range(4) if q==2 or q==4 else(range(2) if s==0 else range(2,4))
   for d in g:
    x=N[i][d]
    if x>=0 and b[x]==0:o.append((i,x))
 return o,0
def P(b,m):
 a=m[0];o=b[a];p=o;t=[]
 for x,y in zip(m,m[1:]):
  n=M[x][y]
  if n>=0:t.append((n,b[n]));b[n]=0
 b[a]=0;z=m[-1]
 if p==1 and z>=28:p=2
 elif p==3 and z<4:p=4
 b[z]=p;return(a,z,o,t)
def O(b,m,u):
 a,z,o,t=u;b[z]=0;b[a]=o
 for n,q in t:b[n]=q
def W(b,s):
 t=0
 for i,q in enumerate(b):
  if q:t+=V[q][i]
 return t if s==0 else -t
def L(b,m):
 v=0
 for x,y in zip(m,m[1:]):
  n=M[x][y]
  if n>=0:
   q=b[n];v+=100 if q in(1,3)else 200
 return v
def Q(b,s,a,c,p):
 D[0]+=1
 if D[0]>B:raise StopIteration
 t=W(b,s)
 if t>=c:return c
 if t>a:a=t
 m,k=G(b,s)
 if not m:return-Z+p
 if not k:return a
 m.sort(key=lambda z:-L(b,z))
 for z in m:
  u=P(b,z)
  try:v=-Q(b,1-s,-c,-a,p+1)
  finally:O(b,z,u)
  if v>=c:return c
  if v>a:a=v
 return a
def S(b,s,d,a,c,p,u):
 D[0]+=1
 if D[0]>B:raise StopIteration
 if u>=40:return 0
 m,k=G(b,s)
 if not m:return-Z+p
 if d==0:return Q(b,s,a,c,p)
 y=(bytes(b),s,d);t=T.get(y)
 if t is not None:
  v,f,n=t
  if f==0:return v
  if f==1:a=max(a,v)
  else:c=min(c,v)
  if a>=c:return v
 else:n=None
 if t is not None:m.sort(key=lambda z:(0 if z==n else 1,-L(b,z)if k else 0,-H.get((z[0],z[-1]),0)))
 elif k:m.sort(key=lambda z:-L(b,z))
 else:
  l=K.get(p,());m.sort(key=lambda z:(0 if z in l else 1,-H.get((z[0],z[-1]),0)))
 e=-Z;w=m[0];r=a
 for z in m:
  u2=P(b,z)
  try:v=-S(b,1-s,d-1,-c,-r,p+1,0 if k else u+1)
  finally:O(b,z,u2)
  if v>e:e=v;w=z
  if v>r:r=v
  if r>=c:
   if not k:
    l=K.setdefault(p,[])
    if z not in l:l.insert(0,z);del l[2:]
    H[(z[0],z[-1])]=H.get((z[0],z[-1]),0)+d*d
   break
 T[y]=(e,1 if r>=c else(2 if e<=a else 0),w);return e
def X(b,s,l,p=0,q=0):
 r=[]
 for n in l:r.append(tuple((int(n[i+1])-1)*4+(ord(n[i])-97)//2 for i in range(0,len(n),2)))
 if len(r)==1:return l[0]
 global B
 o=B
 if p>120:B//=2
 if p>200:B//=2
 D[0]=0;h=r[0]
 try:
  for d in range(1,13):
   e=-Z;w=h
   for z in r:
    u=P(b,z)
    try:v=-S(b,1-s,d-1,-Z,Z,1,0 if len(z)>2 or abs(z[1]-z[0])>5 else q+1)
    finally:O(b,z,u)
    if v>e:e=v;w=z
   h=w
   if e>Z-50:break
 except StopIteration:pass
 finally:B=o
 return"".join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in h)
def Y(q,y):
 t=R(E+q,data=j.dumps(y).encode())
 try:
  with U(t) as r:return j.load(r)
 except Exception:return{"status":"error"}
while 1:
 g=Y("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b=[0]*32
  for i,ch in enumerate(g["position"].split()[0]):b[i]=".bBwW".index(ch)
  s=0 if g["position"].split()[1]=="b" else 1
  m=X(b,s,g["legal_moves"],g.get("plies",0),int(g["position"].split()[2]))
  g=Y("/move",{"game":g["game"],"move":m})
  if g.get("status")=="error":
   g=Y("/move",{"game":g["game"],"move":g["legal_moves"][0]})
