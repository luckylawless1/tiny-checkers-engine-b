import json,os,urllib.request as u
N=[-1]*128;J=[-1]*128;PM=[0]*32;PK=[0]*32;MI=[0]*32
for i in range(32):
 r=i//4;f=i%4*2+r%2
 PM[i]=100+6*r+(4 if 2<=f<=5 else 0)+(6 if r==0 else 0)
 PK[i]=178+(4 if 2<=f<=5 else 0)
 MI[i]=(7-r)*4+i%4
 for d in range(4):
  a=1 if d<2 else -1;c=-1 if d%2==0 else 1
  x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8:N[i*4+d]=x*4+y//2
  x,y=r+2*a,f+2*c
  if 0<=x<8 and 0<=y<8:J[i*4+d]=x*4+y//2
DL=[(0,1,2,3),(2,3),(),(0,1),(0,1,2,3)]
def E(b,s):
 e=0
 for i,p in enumerate(b):
  if p==1:e+=PM[i]
  elif p==2:e+=PK[i]
  elif p==-1:e-=PM[MI[i]]
  elif p==-2:e-=PK[MI[i]]
 return e*s
def C(b,s,i,p,t,h,o):
 v=0
 for d in DL[p+2]:
  m=N[i*4+d]
  if m<0 or b[m]*s>=0:continue
  w=J[i*4+d]
  if w<0 or b[w]:continue
  v=1;c=b[m];b[m]=0;b[w]=p;b[i]=0
  if(p==1 and w>=28)or(p==-1 and w<4):
   b[w]=2 if p==1 else -2;o.append((t+(w,),h+(m,)));b[w]=0
  else:C(b,s,w,p,t+(w,),h+(m,),o)
  b[i]=p;b[w]=0;b[m]=c
 if not v and len(t)>1:o.append((t,h))
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:C(b,s,i,p,(i,),(),c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in DL[p+2]:
    t=N[i*4+d]
    if t>=0 and not b[t]:o.append(((i,t),()))
 return o
def D(b,m):
 t,h=m;p=b[t[0]];k=[b[c] for c in h]
 for c in h:b[c]=0
 b[t[0]]=0;w=(p==1 and t[-1]>=28)or(p==-1 and t[-1]<4)
 b[t[-1]]=(2 if p==1 else -2)if w else p
 return p,k
def U(b,m,z):
 t,h=m;p,k=z;b[t[-1]]=0;b[t[0]]=p
 for c,v in zip(h,k):b[c]=v
class A(Exception):pass
ND=[0];LM=[35000];TT={};MT=100000
def S(b,s,d,a,be,nc,pl):
 ND[0]+=1
 if ND[0]>LM[0]:raise A()
 if nc>=40:return 0
 if d<=0:return Q(b,s,a,be,nc,pl)
 k=(bytes([x+2 for x in b]),s,d);e=TT.get(k);t=None
 if e:
  t=e[3]
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]<=a:return e[1]
   if e[2]==2 and e[1]>=be:return e[1]
 m=G(b,s)
 if not m:return -MT+pl
 if t:m.sort(key=lambda x:0 if x==t else 1)
 else:m.sort(key=lambda x:-len(x[1]))
 bs=-MT;bm=m[0];x=a
 for mv in m:
  z=D(b,mv)
  try:v=-S(b,-s,d-1,-be,-x,0 if mv[1] else nc+1,pl+1)
  finally:U(b,mv,z)
  if v>bs:bs=v;bm=mv
  if v>x:
   x=v
   if x>=be:break
 TT[k]=(d,bs,1 if bs<=a else 2 if bs>=be else 0,bm)
 return bs
def Q(b,s,a,be,nc,pl):
 ND[0]+=1
 if ND[0]>LM[0]:raise A()
 if nc>=40:return 0
 m=G(b,s)
 if not m:return -MT+pl
 if not m[0][1]:return E(b,s)
 x=a;bs=-MT
 m.sort(key=lambda z:-len(z[1]))
 for mv in m:
  z=D(b,mv)
  try:v=-Q(b,-s,-be,-x,0,pl+1)
  finally:U(b,mv,z)
  if v>bs:bs=v
  if v>x:
   x=v
   if x>=be:break
 return bs
def H(b,s,nc):
 m=G(b,s)
 if len(m)==1:return m[0]
 ND[0]=0;TT.clear();bs=-MT;bm=m[0];dn=0
 for d in range(2,12):
  try:
   a=-MT;bb=-MT;cu=None
   for mv in sorted(m,key=lambda z:-len(z[1])):
    z=D(b,mv)
    try:v=-S(b,-s,d-1,-MT,-a,0 if mv[1] else nc+1,1)
    finally:U(b,mv,z)
    if v>bb:bb=v;cu=mv
    if v>a:a=v
   bm,bs,dn=cu,bb,d
  except A:break
 return bm
def P(p):
 f=p.split();M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return [M[c] for c in f[0]],1 if f[1]=='b' else -1,int(f[2])
def SN(i):
 r=i//4;f=i%4*2+r%2
 return 'abcdefgh'[f]+str(r+1)
def MS(m):return ''.join(SN(i) for i in m[0])
V=os.environ['MAKEFUN_ENV_URL']
def PO(p,y):
 q=u.Request(V+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 with u.urlopen(q)as r:return json.load(r)
while True:
 g=PO('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,s,nc=P(g['position']);ms=MS(H(b,s,nc))
  if ms not in g['legal_moves']:ms=g['legal_moves'][0]
  g=PO('/move',{'game':g['game'],'move':ms})
