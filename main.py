import json,os
from urllib.request import Request,urlopen
U=os.environ['MAKEFUN_ENV_URL']
M=100000
N=20000
V=130
Q=[1<<i for i in range(32)]
JB=[[]for _ in range(32)];JW=[[]for _ in range(32)];JK=[[]for _ in range(32)]
SB=[[]for _ in range(32)];SW=[[]for _ in range(32)];SK=[[]for _ in range(32)]
MT=[0]*32;KT=[0]*32
def I(a,b):return a*4+((b-(a&1))>>1)
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  X=SB if dr>0 else SW;Y=JB if dr>0 else JW;a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   t=I(a,b);X[q].append(t);SK[q].append(t)
   c=r+2*dr;d=f+2*df
   if 0<=c<8 and 0<=d<8:
    x=(I(c,d),t);Y[q].append(x);JK[q].append(x)
 a=(0,0,2,4,7,11,16,0)[r]
 if 2<=r<=5 and 2<=f<=5:a+=3
 if f%7==0:a-=1
 if r==0:a+=8 if f in(2,6) else 4 if f==4 else 0
 MT[q]=a;KT[q]=3*(min(f,7-f)+min(r,7-r))-6
def J(f,s,k,T,o,t,c,v,w,y,K):
 d=0
 for l,m in T[s]:
  if not o&Q[l] and t&Q[m]:
   d=1;x=c|Q[m];z=v+(V if K&Q[m] else 100)
   if not k and l>>2==w:y.append((f,l,x,1,z))
   else:J(f,l,k,T,o&~Q[m],t&~Q[m],x,z,w,y,K)
 if not d and c:y.append((f,s,c,0,v))
def G(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;y=[];z=[];w=7-7*s;m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K&b
  if k:T=JK;S=SK[q]
  elif s==0:T=JB;S=SB[q]
  else:T=JW;S=SW[q]
  J(q,q,k,T,o&~b,t,0,0,w,y,K)
  for x in S:
   if not o&Q[x]:z.append((q,x,0,not k and x>>2==w,0))
 return y or z
def E(B,W,K,s):
 a=0;p=0
 for X,y in((B,1),(W,-1)):
  m=X
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b
   if y<0:q=31-q
   if K&b:a+=y*V;p+=y*KT[q]
   else:a+=y*100;p+=y*MT[q]
 c=(B|W).bit_count();t=int(a*(24-c)/96)
 return a+p+t if s==0 else -(a+p+t)
TT={};NN=0;AB=0;KL=[0]*256;HI=[0]*2048
def P(B,W,K,s,m):
 f,t,C,w,_=m
 if s:W=W^Q[f]|Q[t];B&=~C
 else:B=B^Q[f]|Q[t];W&=~C
 K&=~C
 if K&Q[f]:K=K^Q[f]|Q[t]
 elif w:K|=Q[t]
 return B,W,K
def A(B,W,K,s,q,g,d,al,be,p):
 global NN,AB
 NN+=1
 if NN>N:AB=1;return 0
 if q>=40:return 0
 v=G(B,W,K,s)
 if not v:return -M+p
 if g>=400:return 0
 c=v[0][2]!=0
 if p>=128 or d<=0 and not c:return E(B,W,K,s)
 if d<0:d=0
 k=(B,W,K,s,q,min(64,400-g))
 e=TT.get(k);t=None
 if e:
  t=e[3]
  if e[0]>=d:
   z=e[1];z=z-p if z>M-128 else z+p if z<-M+128 else z
   if e[2]==1 or e[2]==2 and z>=be or e[2]==3 and z<=al:return z
 h=s<<10
 w=sorted((-(m[4]*10+(30 if m[3] else 0)+(2000 if m==KL[p] else 0)+HI[h+(m[0]<<5)+m[1]]+(10**6 if m==t else 0)),m) for m in v)
 a0=al;b=-M-1;bm=v[0]
 for _,m in w:
  B2,W2,K2=P(B,W,K,s,m)
  z=-A(B2,W2,K2,s^1,0 if m[2] else q+1,g+1,d-1,-be,-al,p+1)
  if AB:return 0
  if z>b:b=z;bm=m
  if z>al:al=z
  if al>=be:
   if not m[2] and not m[3]:KL[p]=m;HI[h+(m[0]<<5)+m[1]]+=d*d+1
   break
 z=b+p if b>M-128 else b-p if b<-M+128 else b
 TT[k]=(d,z,3 if b<=a0 else 2 if b>=be else 1,bm)
 return b
def R(B,W,K,s,q,g,v):
 global NN,AB
 if len(v)==1:return v[0]
 o=list(v);c=[0]*len(o);d=0;NN=0;b=o[0]
 while d<64:
  d+=1;AB=0;al=-M-1
  for i,m in enumerate(o):
   B2,W2,K2=P(B,W,K,s,m)
   x=-A(B2,W2,K2,s^1,0 if m[2] else q+1,g+1,d-1,-M-1,-al,1)
   if AB:break
   c[i]=x
   if x>al:al=x
  if AB:break
  o=[m for _,m in sorted(zip(c,o),key=lambda x:-x[0])];b=o[0]
  if c[0]>=M-128:break
 return b
def Z(p,b):
 q=Request(U+p,data=json.dumps(b).encode())
 try:
  with urlopen(q) as r:return json.load(r)
 except:raise SystemExit
def S(n):
 f='abcdefgh'.index(n[0]);r=int(n[1])-1
 return r*4+((f-(r&1))>>1)
def X(t,B,W,K,s):
 q=[S(t[i:i+2]) for i in range(0,len(t),2)];c=0;v=0
 for a,b in zip(q,q[1:]):
  if abs((b>>2)-(a>>2))==2:
   m=(a+b)//2+((a>>2)&1);c|=Q[m];v+=V if K&Q[m] else 100
 f,z=q[0],q[-1]
 return (f,z,c,not(K&Q[f]) and z>>2==7-7*s,v)
while 1:
 g=Z('/game',{})
 if g['status']=='done':break
 TT.clear()
 while g['status']=='your_move':
  p=g['position'].split();B=W=K=0
  for i,ch in enumerate(p[0]):
   if ch!='.':
    if ch in 'bB':B|=Q[i]
    else:W|=Q[i]
    if ch.isupper():K|=Q[i]
  s=0 if p[1]=='b' else 1
  L=[X(t,B,W,K,s) for t in g['legal_moves']]
  if len(TT)>1e5:TT.clear()
  m=R(B,W,K,s,int(p[2]),g['plies'],L)
  g=Z('/move',{'game':g['game'],'move':g['legal_moves'][L.index(m)]})
