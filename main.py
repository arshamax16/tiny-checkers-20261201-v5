import json,os,sys,urllib.request as u
E=os.getenv('MAKEFUN_ENV_URL')
M=100000;Z=99872
D=((1,-1),(1,1),(-1,-1),(-1,1))
def q(a,b):return a*4+b//2 if 0<=a<8 and 0<=b<8 else -1
S=[];J=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;S.append([q(r+d,f+e) for d,e in D]);J.append([q(r+2*d,f+2*e) for d,e in D])
PS=[99,119,118,117,93,99,103,115,107,104,108,100,100,111,96,107,96,91,91,91,87,97,103,95,81,105,107,100]
NB,NW=[[sum(1<<x for x in S[i][d:d+2] if x>=0) for i in range(32)] for d in (0,2)]
TT={};KI=[0]*256;HS=[0]*2048;NN=[0];NL=[0];AB=[False]
def L(m):return (m&-m).bit_length()-1
def P(p,b):
 try:return json.load(u.urlopen(E+p,json.dumps(b).encode()))
 except:sys.exit(1)
def mk(B,W,K,sd,m,c):
 f=m&31;t=m>>5&31
 if sd:W^=1<<f|1<<t;B&=~c
 else:B^=1<<f|1<<t;W&=~c
 K&=~c
 if K>>f&1:K^=1<<f|1<<t
 elif m&1024:K|=1<<t
 return B,W,K
def ev(B,W,K,sd):
 s=mb=0;md=kd=0;m=B|W;o=m;bk=wk=0
 while m:
  q=L(m);m&=m-1;k=K>>q&1;g=(B>>q&1)*2-1;t=q^31*(g<0)
  s+=g*(150 if k else PS[t])
  if k:bk+=g>0;wk+=g<0;kd+=g
  else:md+=g
  mb+=g*((((NB[q]|NW[q]) if k else (NB[q] if g>0 else NW[q]))&~o).bit_count())
 n=o.bit_count();a=100*md+150*kd
 s+=4*mb+a*(24-n)//66+46*((bk and not wk)-(wk and not bk))
 return s if sd==0 else -s
def gen(B,W,K,sd):
 us=W if sd else B;th=B if sd else W;oc=us|th;cr=15 if sd else 15<<28;ms=[];qs=[]
 ds=((sd*2,sd*2+1),(0,1,2,3))
 def jp(st,sq,kg,o2,t2,tk):
  an=False
  for d in ds[kg]:
   la=J[sq][d];mi=S[sq][d]
   if la<0 or o2>>la&1 or not t2>>mi&1:continue
   an=True;t=tk|1<<mi
   if not kg and cr>>la&1:ms.append((st|la<<5|1024,t))
   else:jp(st,la,kg,o2&~(1<<mi),t2&~(1<<mi),t)
  if not an and tk:ms.append((st|sq<<5,tk))
 u=us
 while u:
  s=L(u);u&=u-1;kg=K>>s&1;jp(s,s,kg,oc&~(1<<s),th,0)
  for d in ds[kg]:
   t=S[s][d]
   if t>=0 and not oc>>t&1:qs.append((s|t<<5|1024*(not kg and cr>>t&1),0))
 return ms or qs
def nm(B,W,K,sd,qu,dp,al,be,pl):
 NN[0]+=1
 if NL[0] and NN[0]>=NL[0]:AB[0]=True;return 0
 if qu>=40:return 0
 if dp<0:dp=0
 ky=B|W<<32|K<<64|sd<<96|qu<<97;e=TT.get(ky);tm=-1;tc=0
 if e:
  tm=e[3];tc=e[4]
  if e[0]>=dp:
   s=e[1];s+=-pl if s>Z else pl if s<-Z else 0
   if not e[2] or e[2]==1 and s>=be or e[2]==2 and s<=al:return s
 ms=gen(B,W,K,sd)
 if not ms:return -M+pl
 if pl>=CP:return 0
 if dp<=0 and not ms[0][1]:return ev(B,W,K,sd)
 def ky2(mc):
  m,c=mc;k=m|c<<11
  if m==tm and c==tc:return 6e6
  if c:return 5e6+c.bit_count()*8+(c&K).bit_count()*2+(m>>10&1)
  if m&1024:return 4e6
  if k==KI[pl*2] or k==KI[pl*2+1]:return 3000002-(k==KI[pl*2+1])
  return HS[m&1023|sd<<10]
 ms.sort(key=ky2,reverse=True)
 a0=al;bs=-M-1;bm,bc=ms[0]
 for m,c in ms:
  B2,W2,K2=mk(B,W,K,sd,m,c)
  sc=-nm(B2,W2,K2,sd^1,0 if c else qu+1,dp-1,-be,-al,pl+1)
  if AB[0]:return 0
  if sc>bs:bs,bm,bc=sc,m,c
  if sc>al:al=sc
  if al>=be:
   if c==0 and not m&1024:
    k=m|c<<11
    if KI[pl*2]!=k:KI[pl*2+1]=KI[pl*2];KI[pl*2]=k
    HS[m&1023|sd<<10]+=dp*dp+1
   break
 TT[ky]=(dp,bs+(pl if bs>Z else -pl if bs<-Z else 0),(bs>=be)+2*(bs<=a0),bm,bc)
 return bs
def root(B,W,K,sd,qu):
 ms=gen(B,W,K,sd)
 if len(ms)==1:return ms[0]
 od=[(m,c,0) for m,c in ms];bs=od[0];NN[0]=0;AB[0]=False
 for d in range(1,64):
  NL[0]=0 if d==1 else N
  al=-M-1
  for i,(m,c,s) in enumerate(od):
   B2,W2,K2=mk(B,W,K,sd,m,c)
   sc=-nm(B2,W2,K2,sd^1,0 if c else qu+1,d-1,-M-1,-al,1)
   od[i]=(m,c,sc)
   if AB[0]:break
   if sc>al:al=sc
  if AB[0]:break
  od.sort(key=lambda x:-x[2]);bs=od[0]
 return bs[0],bs[1]
def qi(n):return (ord(n[1])-49)*4+(ord(n[0])-97)//2
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  a=g['position'].split();B=W=K=0
  for i,ch in enumerate(a[0]):
   if ch in'bB':B|=1<<i
   elif ch in'wW':W|=1<<i
   if ch.isupper():K|=1<<i
  sd=a[1]!='b';qu=int(a[2]);CP=g['max_plies']-g['plies']
  N=(16000,12000,8000)[min(g['game']-1,16)//8]
  m,c=root(B,W,K,sd,qu);f=m&31;t=m>>5&31;n=c.bit_count();V=g['legal_moves']
  for x in V:
   if qi(x[:2])==f and qi(x[-2:])==t and ((len(x)//2-1) if int(x[3])-int(x[1])in(2,-2) else 0)==n:mv=x;break
  else:mv=V[0]
  g=P('/move',{'game':g['game'],'move':mv})
