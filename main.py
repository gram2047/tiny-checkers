import json,os,sys
from urllib.request import urlopen
E=os.getenv("MAKEFUN_ENV_URL")or sys.exit(1)
N=10000
M=100000
S=[[(r+a)*4+((f+b)>>1)if 0<=r+a<8 and 0<=f+b<8 else-1 for a,b in((1,-1),(1,1),(-1,-1),(-1,1))]for q in range(32)for r,f in[(q>>2,(q&3)*2+(q>>2&1))]]
X=lambda s:(int(s[1])-1)*4+(ord(s[0])-97)//2
P=[-1,6,3,6,1,1,1,0,2,5,5,3,5,7,7,4,7,10,10,8,12,14,14,11,16,17,17,17,0,0,0,-1]
R=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
P2=P[::-1]
T=1<<16;U=T-1
TT=[None]*T
B=W=K=0;o=q=0;n=L=0;z=0
O=[None]*512
I=[0]*2048
def F(t):
 global B,W,K,o,q
 s=t.split();z=s[0]
 B=sum(1<<i for i,ch in enumerate(z)if ch in'bB')
 W=sum(1<<i for i,ch in enumerate(z)if ch in'wW')
 K=sum(1<<i for i,ch in enumerate(z)if ch.isupper())
 o=0 if s[1]=='b' else 1
 q=int(s[2])
def V():
 m=t=u=0
 for b,sg,pp in((B,1,P),(W,-1,P2)):
  while b:
   l=b&-b;s=l.bit_length()-1;b^=l;u+=1
   if(K>>s)&1:m+=sg*130;t+=sg*R[s]
   else:m+=sg*100;t+=sg*pp[s]
 s=m+t+int(m*(24-u)/96)
 return s if o==0 else-s
def jp(s,king,first,last,occ,them,taken,mv,frm):
 a=0
 for d in range(first,last+1):
  md=S[s][d]
  l=S[md][d]if md>=0 else-1
  if l<0 or(occ>>l)&1:continue
  if them>>md&1==0:continue
  a=1;t=taken|(1<<md)
  if not king and l>>2==7-7*o:mv.append((frm|(l<<5)|1024,t))
  else:jp(l,king,first,last,occ&~(1<<md),them&~(1<<md),t,mv,frm)
 if not a and taken:mv.append((frm|(s<<5),taken))
def gn():
 global B,W,K,o
 u=(B,W)[o];th=(W,B)[o];oc=B|W;mv=[];m=u;fi=2*o
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;kg=(K>>s)&1
  if kg:jp(s,1,0,3,oc&~(1<<s),th,0,mv,s)
  else:jp(s,0,fi,fi+1,oc&~(1<<s),th,0,mv,s)
 if mv:return mv
 while u:
  l=u&-u;s=l.bit_length()-1;u^=l;kg=(K>>s)&1;lo,hi=(0,3)if kg else(fi,fi+1)
  for d in range(lo,hi+1):
   t=S[s][d]
   if t>=0 and(oc>>t)&1==0:
    cr=(not kg)and t>>2==7-7*o
    mv.append((s|(t<<5)|(1024 if cr else 0),0))
 return mv
def mk(m,cp,pl):
 global B,W,K,o,q
 O[pl]=(B,W,K,o,q)
 f=m&31;t=(m>>5)&31;cr=m>>10&1;wk=(K>>f)&1
 if cp:
  if o==0:W&=~cp
  else:B&=~cp
  K&=~cp
 if o==0:B=(B&~(1<<f))|(1<<t)
 else:W=(W&~(1<<f))|(1<<t)
 if wk:K=(K&~(1<<f))|(1<<t)
 elif cr:K|=1<<t
 q=0 if cp else q+1;o^=1
def un(pl):
 global B,W,K,o,q
 B,W,K,o,q=O[pl]
def od(mv,pl,tm,tc):
 mv.sort(key=lambda mc:-(1<<30 if mc[0]==tm and mc[1]==tc else(1<<29)+100*mc[1].bit_count()+(16 if mc[0]>>10&1 else 0)if mc[1] else(1<<28 if mc[0]>>10&1 else I[o*1024+(mc[0]&1023)])))
 return mv
def sr(d,a,b,pl):
 global n,z
 n+=1
 if L and n>=L:z=1;return 0
 if q>=40:return 0
 mv=gn()
 if not mv:return-M+pl
 cp=mv[0][1]!=0
 if d<=0 and not cp:return V()
 ky=hash((B,W,K,o,q));sl=ky&U;tm=-1;tc=0
 x=TT[sl]
 if x and x[0]==ky:
  tm,tc=x[4],x[5]
  if x[1]>=d:
   s=x[2]+pl*((x[2]<-M+200)-(x[2]>M-200))
   if x[3]==1 or(x[3]==2 and s>=b)or(x[3]==3 and s<=a):return s
 mv=od(mv,pl,tm,tc);a0=a;be=-M-1;bm=0;bc=0
 for m,c in mv:
  mk(m,c,pl);sc=-sr(d-1,-b,-a,pl+1);un(pl)
  if z:return 0
  if sc>be:be=sc;bm=m;bc=c
  if sc>a:a=sc
  if a>=b:
   if not c and not(m>>10&1):I[o*1024+(m&1023)]+=d*d+1
   break
 s=be+pl*((be>M-200)-(be<-M+200))
 TT[sl]=(ky,d,s,3 if be<=a0 else(2 if be>=b else 1),bm,bc)
 return be
def rt(mv):
 global n,L,z
 n=0
 if len(mv)==1:return mv[0]
 od0=mv[:];be=mv[0]
 for dp in range(1,65):
  L=N;z=0;sc=[];al=-M-1
  for m,c in od0:
   mk(m,c,0);s=-sr(dp-1,-M-1,-al,1);un(0)
   if z:break
   sc.append((s,m,c))
   if s>al:al=s
  if z:break
  sc.sort(key=lambda t:t[0],reverse=True)
  od0=[(m,c)for _,m,c in sc];be=od0[0]
  if sc[0][0]>=M-200:break
 return be
def ch(pos,legal):
 F(pos);mv=gn();m,c=rt(mv)
 f=m&31;t=(m>>5)&31;ln=2+2*max(1,c.bit_count())
 for s in legal:
  if len(s)==ln and X(s[:2])==f and X(s[-2:])==t:return s
 return legal[0]
def post(pa,bo):
 try:
  with urlopen(E+pa,json.dumps(bo).encode())as r:return json.load(r)
 except Exception:sys.exit(pa)
while(g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
