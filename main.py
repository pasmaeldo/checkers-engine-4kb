import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("!")
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(e)
S1=[-1]*128;J1=[-1]*128;MD=[0]*1024
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  a=1 if d<2 else -1;b=1 if d%2==0 else -1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S1[s*4+d]=x*4+y//2
   x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8:J1[s*4+d]=x2*4+y2//2;MD[s*32+x2*4+y2//2]=S1[s*4+d]
BM=[0]*32;BK=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 c=3 if 2<=r<=5 and 2<=f<=5 else -1 if f in(0,7)else 0
 BM[i]=(0,0,2,4,7,11,16,0)[r]+c+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0)
 BK[i]=3*(min(f,7-f)+min(r,7-r))-6
WR=BM[::-1]
def L(x,T):
 s=0
 while x:
  y=x&-x;s+=T[y.bit_length()-1];x^=y
 return s
def E(B,W,K):
 a=B&~K;b=B&K;c=W&~K;d=W&K
 m=100*(a.bit_count()-c.bit_count())+130*(b.bit_count()-d.bit_count())
 return m+L(a,BM)-L(c,WR)+L(b,BK)-L(d,BK)+m*(24-(B|W).bit_count())//96
def G(B,W,K,t):
 us=B if t==0 else W;th=W if t==0 else B;oc=B|W
 cr=15<<28 if t==0 else 15;mf=0 if t==0 else 2;out=[]
 def J(s,p,k,a,b,o,h,tk):
  an=0
  for d in range(a,b+1):
   l=J1[p*4+d]
   if l<0 or o>>l&1:continue
   m=S1[p*4+d]
   if not h>>m&1:continue
   an=1;v=tk|1<<m
   if not k and cr>>l&1:out.append((s|(l<<5)|1024,v))
   else:J(s,l,k,a,b,o&~(1<<m),h&~(1<<m),v)
  if not an and tk:out.append((s|(p<<5),tk))
 v=us
 while v:
  x=v&-v;p=x.bit_length()-1;v^=x;k=K>>p&1
  J(p,p,k,0 if k else mf,3 if k else mf+1,oc&~(1<<p),th,0)
 if out:return out,1
 v=us
 while v:
  x=v&-v;p=x.bit_length()-1;v^=x;k=K>>p&1
  for d in range(0 if k else mf,4 if k else mf+2):
   q=S1[p*4+d]
   if q>=0 and not oc>>q&1:out.append((p|(q<<5)|(1024 if not k and cr>>q&1 else 0),0))
 return out,0
def Y(B,W,K,t,m,tk):
 f=m&31;q=(m>>5)&31
 if t==0:B=B&~(1<<f)|(1<<q);W&=~tk
 else:W=W&~(1<<f)|(1<<q);B&=~tk
 k=K>>f&1;K=K&~(1<<f)&~tk
 if k or m>>10:K|=1<<q
 return B,W,K
N=0;NB=3000;TT={};HS=[[0]*1024,[0]*1024]
class Z(Exception):pass
def S(B,W,K,t,q,d,a,b,p):
 global N;N+=1
 if N>NB:raise Z
 if q>=40:return 0
 e=(B,W,K,t,q);h=TT.get(e)
 if h and h[0]>=d and(h[1]==0 or h[1]==1 and h[2]>=b or h[1]==2 and h[2]<=a):return h[2]
 mv,cp=G(B,W,K,t)
 if not mv:return -100000+p
 bm=h[3]if h else 0
 if d<=0:
  s=E(B,W,K)
  if t==1:s=-s
  if not cp:return s
  if s>=b:return s
  if s>a:a=s
  mv.sort(key=lambda x:-x[1].bit_count())
  for m,tk in mv:
   B2,W2,K2=Y(B,W,K,t,m,tk)
   v=-S(B2,W2,K2,1-t,0,0,-b,-a,p+1)
   if v>=b:return v
   if v>a:a=v
  return a
 if cp:mv.sort(key=lambda x:(-(x[0]==bm),-x[1].bit_count()))
 else:mv.sort(key=lambda x:(-(x[0]==bm),-HS[t][x[0]&1023]))
 o=a;bv=-100000
 for m,tk in mv:
  B2,W2,K2=Y(B,W,K,t,m,tk)
  v=-S(B2,W2,K2,1-t,0 if tk else q+1,d-1,-b,-a,p+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:
   if not tk:HS[t][m&1023]+=d*d
   break
 TT[e]=(d,2 if bv<=o else 1 if bv>=b else 0,bv,bm)
 return bv
def C(pos,legal,rt):
 global N,NB
 p=pos.split();s=p[0];t=0 if p[1]=="b"else 1;q=int(p[2])
 B=W=K=0
 for i,ch in enumerate(s):
  if ch in"bB":B|=1<<i
  if ch in"wW":W|=1<<i
  if ch.isupper():K|=1<<i
 NB=6250+rt*10;best=legal[0];N=0
 for d in range(2,13):
  try:
   cur=None;bv=-100000;ms=[]
   for mv in legal:
    sq=[(int(r)-1)*4+(ord(f)-97)//2 for f,r in zip(mv[0::2],mv[1::2])]
    tk=0
    for j in range(len(sq)-1):tk|=1<<MD[sq[j]*32+sq[j+1]]
    ms.append((sq,tk,mv))
   ms.sort(key=lambda x:-x[1].bit_count())
   for sq,tk,mv in ms:
    m=sq[0]|(sq[-1]<<5)
    if not K>>sq[0]&1 and (sq[-1]>=28 if t==0 else sq[-1]<4):m|=1024
    B2,W2,K2=Y(B,W,K,t,m,tk)
    v=-S(B2,W2,K2,1-t,0 if tk else q+1,d-1,-100000,100000,1)
    if v>bv:bv=v;cur=mv
   best=cur
  except Z:break
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],g["opponent_rating"])})
 print(g["game"],g["outcome"],file=sys.stderr)
