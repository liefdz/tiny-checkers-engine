import json,os,urllib.request as U
r32=range(32)
R=[s//4 for s in r32]
F=[2*(s%4)+(R[s]&1) for s in r32]
I={(R[s],F[s]):s for s in r32}
D=(-1,-1),(-1,1),(1,-1),(1,1)
N=[[I.get((R[s]+a,F[s]+b),-1) for a,b in D] for s in r32]
J=[[I.get((R[s]+2*a,F[s]+2*b),-1) for a,b in D] for s in r32]
Z=10**9
FW=(2,3),(0,1)
CF=[8-abs(2*F[s]-7) for s in r32]
ky=lambda m:(-m[2],m[1])
A4=0,1,2,3
def bt(x):
 while x:
  yield (x&-x).bit_length()-1
  x&=x-1
def G(bd,sd):
 o=sum(bd)
 mi=sd*2;ki=mi+1;ei=2-mi;ek=ei+1
 cp=[]
 def df(p,cb,pa,cv,ik):
  o2=sum(cb)
  e2=cb[ei]+cb[ek]
  ex=0
  for d in(A4 if ik else FW[sd]):
   m=N[p][d]
   t=J[p][d]
   if m<0 or t<0 or not e2>>m&1 or o2>>t&1:continue
   ex=1
   pi=ki if ik else mi
   nb=list(cb)
   nb[pi]&=~(1<<p)
   vk=cb[ek]>>m&1
   nb[ek if vk else ei]&=~(1<<m)
   np=pa+(t,)
   nv=cv+300 if vk else cv+100
   if not ik and R[t]==7-7*sd:
    nb[ki]|=1<<t
    cp.append(((*nb,),np,nv,1))
   else:
    nb[pi]|=1<<t
    df(t,nb,np,nv,ik)
  if not ex and pa[1:]:cp.append(((*cb,),pa,cv,1))
 for s in bt(bd[mi]|bd[ki]):df(s,list(bd),(s,),0,bd[ki]>>s&1)
 if cp:return cp
 q=[]
 for s in bt(bd[mi]|bd[ki]):
  ik=bd[ki]>>s&1
  for d in(A4 if ik else FW[sd]):
   t=N[s][d]
   if t+1 and not o>>t&1:
    pi=ki if ik else mi
    nb=list(bd)
    nb[pi]&=~(1<<s)
    nb[ki if ik or R[t]==7-7*sd else mi]|=1<<t
    q.append(((*nb,),(s,t),0,0))
 return q
def K(s):return CF[s]+(8-abs(2*R[s]-7))-6*(F[s]%7==0 or R[s]%7==0)
def MB(bd,sd):
 o=sum(bd);mi=sd*2;c=0
 for s in bt(bd[mi]|bd[mi+1]):
  for d in(A4 if bd[mi+1]>>s&1 else FW[sd]):
   t=N[s][d]
   if t+1 and not o>>t&1:c+=1
 return c
def E(bd,sd):
 sc=0
 for s in bt(bd[0]):sc+=100+R[s]*7+CF[s]+(R[s]==0)*4
 for s in bt(bd[1]):sc+=300+K(s)
 for s in bt(bd[2]):sc-=100+(7-R[s])*7+CF[s]+(R[s]==7)*4
 for s in bt(bd[3]):sc-=300+K(s)
 sc+=2*(MB(bd,0)-MB(bd,1))
 return-sc if sd else sc
class X(Exception):pass
H={}
nd=[0]
BG=6000
def Q(bd,sd,hf,tt,a,be,pl):
 nd[0]+=1
 if nd[0]>BG:raise X
 if hf>=40 or tt>400:return 0
 ms=G(bd,sd)
 if not ms:return-10**5+pl
 if not ms[0][3]:return E(bd,sd)
 ms.sort(key=ky)
 bs=-Z
 for m in ms:
  v=-Q(m[0],1-sd,0,tt+1,-be,-a,pl+1)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def S(bd,sd,hf,tt,dp,a,be,pl):
 nd[0]+=1
 if nd[0]>BG:raise X
 if hf>=40 or tt>400:return 0
 if dp<=0:return Q(bd,sd,hf,tt,a,be,pl)
 k=(bd,sd,hf)
 e=H.get(k)
 tm=None
 if e:
  ed,ev,ef,tm=e
  if ed>=dp:
   if ef==0:return ev
   if ef==1 and ev>a:a=ev
   if ef==2 and ev<be:be=ev
   if a>=be:return ev
 ms=G(bd,sd)
 if not ms:return-10**5+pl
 ms.sort(key=lambda m:(-(m[1]==tm),-m[2],m[1]))
 a0,bs,bm=a,-Z,ms[0][1]
 for m in ms:
  v=-S(m[0],1-sd,0 if m[3]else hf+1,tt+1,dp-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m[1]
  if v>a:a=v
  if a>=be:break
 H[k]=(dp,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def C(po,lg,pl):
 ps=po.split()
 sd=ps[1]!='b'
 hf=int(ps[2])if ps[2:]else 0
 bd=[0,0,0,0]
 for i,ch in enumerate(ps[0]):
  j='bBwW'.find(ch)
  if~j:bd[j]|=1<<i
 al={tuple((int(mv[i+1])-1)*4+(ord(mv[i])-97)//2 for i in range(0,len(mv),2)):mv for mv in lg}
 ms=[m for m in G(bd,sd)if m[1]in al]
 if not ms:return lg[0],0
 if len(ms)==1:return al[ms[0][1]],0
 H.clear()
 nd[0]=0
 ms.sort(key=ky)
 bp=ms[0][1]
 bsc=0
 try:
  for dp in range(1,9):
   cb,cs,a=None,-Z,-Z
   for m in sorted(ms,key=lambda m:(-(m[1]==bp),-m[2],m[1])):
    v=-S(m[0],1-sd,0 if m[3]else hf+1,pl+1,dp-1,-Z,-a,1)
    if v>cs:cs=v;cb=m[1]
    if v>a:a=v
   bp=cb
   bsc=cs
   if nd[0]>BG:break
 except X:pass
 return al[bp],bsc
def P(p,o):return json.loads(U.urlopen(U.Request(os.getenv("MAKEFUN_ENV_URL").rstrip("/")+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"}),timeout=30).read())
if __name__=="__main__":
 while 1:
  st=P("/game",{})
  if st.get("status")=="done":break
  while st.get("status")=="your_move":
   lg=st["legal_moves"];pl=st["plies"];gm=st["game"]
   try:
    mv,sc=C(st["position"],lg,pl)
    if sc<-700 and pl>24:st=P("/resign",{"game":gm});break
   except:
    if not lg:break
    mv=lg[0]
   st=P("/move",{"game":gm,"move":mv})
  if st.get("status")=="done":break
