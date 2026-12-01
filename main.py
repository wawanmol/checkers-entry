import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
N=["abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;w=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  m=-1;l=-1
  if 0<=f+df<8 and 0<=r+dr<8:
   m=(r+dr)*4+(f+df-(r+dr)%2)//2
   if 0<=f+2*df<8 and 0<=r+2*dr<8:l=(r+2*dr)*4+(f+2*df-(r+2*dr)%2)//2
  w.append((m,l,dr))
 D.append(w)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
R=[-1,0,0,0,16,16,16,15,10,14,14,11,7,10,10,6,3,7,7,4,2,5,5,1,-1,0,0,0,8,4,8,-1]
G=15000;V=130
T={};Y={};K={};C=[0]
class B(Exception):pass
def j(b,s,i,p,t,o):
 a=False
 for m,l,dr in D[i]:
  if l<0 or b[l]:continue
  q=b[m]
  if not q or (q<3)==(s==0):continue
  if p&1 and dr!=(1 if s==0 else -1):continue
  a=True;b[i]=0;b[m]=0
  c=p&1 and l//4==(7 if s==0 else 0)
  b[l]=p+1 if c else p
  n=t+(l,)
  if c:o.append(n)
  else:j(b,s,l,b[l],n,o)
  b[l]=0;b[m]=q;b[i]=p
 if not a and len(t)>1:o.append(t)
def g(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==0):
   j(b,s,i,p,(i,),c)
   for m,l,dr in D[i]:
    if m>=0 and not b[m] and (not p&1 or dr==(1 if s==0 else -1)):q.append((i,m))
 return c if c else q
def a(b,m):
 p=b[m[0]];b[m[0]]=0
 for x,y in zip(m,m[1:]):
  if abs(y//4-x//4)==2:
   rx=x//4;fx=(x%4)*2+rx%2;ry=y//4;fy=(y%4)*2+ry%2
   b[((rx+ry)//2)*4+((fx+fy)//2-((rx+ry)//2)%2)//2]=0
 if (p==1 and m[-1]//4==7)or(p==3 and m[-1]//4==0):p+=1
 b[m[-1]]=p
def e(b):
 m=0;t=0;n=0
 for i,p in enumerate(b):
  if p==1:m+=100;t+=P[i];n+=1
  elif p==2:m+=V;t+=Q[i];n+=1
  elif p==3:m-=100;t-=R[i];n+=1
  elif p==4:m-=V;t-=Q[i];n+=1
 return m+t+int(m*(24-n)/96)
def o(b,m,pl,t):
 if len(m)<2:return
 k=K.get(pl,())
 def w(x):
  v=Y.get(x,0)
  if x==t:v+=10**6
  if abs(x[1]//4-x[0]//4)==2:
   v+=10000+100*len(x)
   if (b[x[0]]==1 and x[-1]//4==7)or(b[x[0]]==3 and x[-1]//4==0):v+=30
  elif x in k:v+=5000
  return v
 m.sort(key=w,reverse=True)
def q(b,s,al,be,pl):
 C[0]+=1
 if C[0]>G:raise B
 m=g(b,s)
 if not m:return -9000+pl
 if abs(m[0][1]//4-m[0][0]//4)!=2:return e(b) if s==0 else -e(b)
 o(b,m,pl,None)
 for x in m:
  n=b[:];a(n,x)
  v=-q(n,1-s,-be,-al,pl+1)
  if v>=be:return be
  if v>al:al=v
 return al
def h(b,s,d,al,be,pl,z=0):
 C[0]+=1
 if C[0]>G:raise B
 if d<=0:return q(b,s,al,be,pl)
 k=(bytes(b),s);f=T.get(k)
 if f and f[0]>=d:
  if f[2]==0:return f[1]
  if f[2]==1 and f[1]>=be:return f[1]
  if f[2]==2 and f[1]<=al:return f[1]
 m=g(b,s)
 if not m:return -9000+pl
 if d>=3 and not z and abs(m[0][1]//4-m[0][0]//4)!=2:
  st=e(b) if s==0 else -e(b)
  if st>=be and g(b,1-s):
   v=-h(b,1-s,d-3,-be,-be+1,pl+1,1)
   if v>=be:return be
 a0=al;bm=None
 o(b,m,pl,f[3] if f else None)
 bs=-10**9;kl=K.get(pl,())
 for idx,x in enumerate(m):
  n=b[:];a(n,x)
  cp=abs(x[1]//4-x[0]//4)==2
  if idx>=3 and d>=3 and not cp and x not in kl:
   v=-h(n,1-s,d-2,-be,-al,pl+1)
   if v>al:v=-h(n,1-s,d-1,-be,-al,pl+1)
  else:v=-h(n,1-s,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=x
  if v>al:al=v
  if al>=be:
   if not cp:K[pl]=(x,kl[0]) if kl else (x,)
   Y[x]=Y.get(x,0)+d*d
   break
 if len(T)>250000:T.clear()
 T[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def r(b,s):
 m=g(b,s)
 if len(m)==1:return m[0]
 c={};best=m[0]
 for d in range(1,13):
  C[0]=0
  try:
   al=-10**9;bb=None
   for x in sorted(m,key=lambda x:-c.get(x,0)):
    n=b[:];a(n,x)
    v=-h(n,1-s,d-1,-10**9,-al,1)
    c[x]=v
    if v>al:al=v;bb=x
   best=bb
  except B:break
 return best
def p(h,y):
 q2=u.Request(E+h,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q2) as z:return json.load(z)
def parse(t):
 f=t.split()
 return [".bBwW".index(c) for c in f[0]],0 if f[1]=="b" else 1
while True:
 A=p("/game",{})
 if A["status"]=="done":break
 while A["status"]=="your_move":
  b,s=parse(A["position"])
  m=r(b,s)
  ms="".join(N[i] for i in m)
  try:A=p("/move",{"game":A["game"],"move":ms})
  except:A=p("/move",{"game":A["game"],"move":A["legal_moves"][0]})
