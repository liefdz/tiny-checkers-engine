import os,json,urllib.request as U
L=lambda b:b.bit_length()-1
R=range(32)
Q=lambda f,r:r*4+(f-(r&1))//2
H=lambda f,r:Q(f,r) if 0<=f<8 and 0<=r<8 else -1
F=lambda s:(2*(s%4)+((s//4)&1),s//4)
N=[]
for s in R:
 f,r=F(s);row=[]
 for df,dr in ((-1,1),(1,1),(-1,-1),(1,-1)):
  f1,r1,f2,r2=f+df,r+dr,f+2*df,r+2*dr
  row.append((H(f1,r1),H(f2,r2)))
 N.append(row)
PM=[[100+a*5+(8 if 2<=f<=5 else -6)+10*(a==0)+6*(a>=5) for s in R for f,r in [F(s)] for a in [r if sd==0 else 7-r]] for sd in (0,1)]
PK=[300+8*(2<=F(s)[0]<=5)-6*(F(s)[0]in(0,7)) for s in R]
def E(B,side):
 sc=0
 for m,t,sg in zip(B,(PM[0],PK,PM[1],PK),(1,1,-1,-1)):
  while m:
   sc+=sg*t[L(m&-m)];m&=m-1
 return -sc if side else sc
def G(B,side):
 i=side*2;om,ok,em,ek=B[i],B[i+1],B[2-i],B[3-i]
 en=em|ek;occ=om|ok|en;fwd=(side*2,side*2+1);far=7-side*7
 caps=[]
 def J(cur,cap,path,king,pm):
  fd=0
  for d in (0,1,2,3) if king else fwd:
   mid,land=N[cur][d]
   if mid<0 or land<0:continue
   mb=1<<mid;lb=1<<land
   if en&mb and not cap&mb and not (occ&~cap&~pm)&lb:
    fd=1;nc=cap|mb
    if not king and F(land)[1]==far:caps.append((path+(land,),nc,1))
    else:J(land,nc,path+(land,),king,pm|lb)
  if not fd and cap:caps.append((path,cap,0))
 m=om|ok
 while m:
  s=L(m&-m);m&=m-1;J(s,0,(s,),ok>>s&1,1<<s)
 if caps:return caps
 st=[];m=om|ok
 while m:
  s=L(m&-m);m&=m-1
  for d in (0,1,2,3) if ok>>s&1 else fwd:
   mid,land=N[s][d]
   if mid>=0 and not occ>>mid&1:st.append(((s,mid),0,F(mid)[1]==far and not ok>>s&1))
 return st
def A(B,side,mv):
 path,cap,pr=mv;src=1<<path[0];dst=1<<path[-1];L=list(B);i=side*2;j=2-i
 if L[i+1]&src:L[i+1]=(L[i+1]&~src)|dst
 elif pr:L[i]&=~src;L[i+1]|=dst
 else:L[i]=(L[i]&~src)|dst
 L[j]&=~cap;L[j+1]&=~cap
 return tuple(L)
def CV(cap,ek):
 v=0
 while cap:
  v+=3 if ek>>L(cap&-cap)&1 else 1;cap&=cap-1
 return v
MT=100000;ND=[0];BG=8000;TT={}
def S(B,side,dep,al,be,nc,pl):
 if nc>=40 or pl>=400:return 0
 mv=G(B,side)
 if not mv:return -MT+pl
 if not dep and not mv[0][1]:return E(B,side)+2*len(mv)-2*len(G(B,1-side))
 key=(B,side);hit=TT.get(key) if dep else 0;tm=0
 if hit:
  tm=hit[3]
  if hit[0]>=dep:
   if hit[2]==0:return hit[1]
   if hit[2]==1:al=max(al,hit[1])
   else:be=min(be,hit[1])
   if al>=be:return hit[1]
 ek=B[3-side*2]
 mv.sort(key=lambda x:-CV(x[1],ek))
 if tm:
  for i,x in enumerate(mv):
   if x[0]==tm:mv.insert(0,mv.pop(i));break
 a0=al;best=-MT-1;bmv=0
 for x in mv:
  ND[0]+=1
  if ND[0]>BG:break
  v=-S(A(B,side,x),1-side,max(dep-1,0),-be,-al,0 if x[1] else nc+1,pl+1)
  if v>best:best=v;bmv=x[0]
  if v>al:al=v
  if al>=be:break
 if dep:
  if len(TT)>3e5:TT.clear()
  TT[key]=(dep,best,0 if a0<best<be else (1 if best>=be else 2),bmv)
 return best
def P(pos):
 L=[0]*4;d=dict(b=0,B=1,w=2,W=3)
 for i,ch in enumerate(pos[:32]):
  if ch in d:L[d[ch]]|=1<<i
 p=pos.split()
 return tuple(L),p[1]!='b',int(p[2])
PO=lambda ms:tuple(Q(ord(ms[i])-97,int(ms[i+1])-1) for i in range(0,len(ms),2))
def AP(B,side,path):
 cap=0
 for a,b in zip(path,path[1:]):
  fa,ra,fb,rb=F(a)+F(b)
  if abs(fa-fb)==2:cap|=1<<Q((fa+fb)//2,(ra+rb)//2)
 pr=B[side*2]>>path[0]&1 and F(path[-1])[1]==7-side*7
 return A(B,side,(path,cap,pr)),cap
def C(g):
 B,side,nc=P(g['position']);pl=g['plies'];legal=g['legal_moves']
 best=0;bv=-MT-1;ND[0]=0;dep=1
 while dep<41:
  cur=0;cv=al=-MT-1
  for ms in legal:
   nb,cap=AP(B,side,PO(ms))
   v=-S(nb,1-side,dep-1,-MT-1,-al,0 if cap else nc+1,pl+1)
   if v>cv:cv=v;cur=ms
   if v>al:al=v
   if ND[0]>BG:break
  if cur and ND[0]<=BG:best,bv=cur,cv
  if ND[0]>BG or bv>MT-1000:break
  dep+=1
 return best or legal[0],bv
def T(path,obj):
 with U.urlopen(U.Request(os.environ['MAKEFUN_ENV_URL']+path,data=json.dumps(obj).encode(),headers={'Content-Type':'application/json'})) as r:return json.loads(r.read())
def M():
 g=T('/game',{})
 while g['status']!='done':
  if g['status']=='your_move':
   try:
    mv,val=C(g)
    if val<-700 and g['plies']>24:
     g=T('/resign',{'game':g['game']});continue
   except Exception:mv=g['legal_moves'][0]
   try:g=T('/move',{'game':g['game'],'move':mv})
   except Exception:g=T('/game',{})
  else:g=T('/game',{})
M()
