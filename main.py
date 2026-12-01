# Tiny checkers engine, plain Python (no compressed payload, no exec).
# Alpha-beta + forced-capture quiescence, iterative deepening, fixed nodes.
import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
D=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;g=f+df
  if 0<=a<8 and 0<=g<8:
   j=a*4+(g-a%2)//2
   a2=r+2*dr;g2=f+2*df
   l=a2*4+(g2-a2%2)//2 if 0<=a2<8 and 0<=g2<8 else -1
   d.append((j,l,dr))
 D.append(d)
A=[0,0,2,4,7,11,16,0]
MV=[];KV=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 MV.append(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f==0 or f==7 else 0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0))
 KV.append(3*(min(f,7-f)+min(r,7-r))-6)
def ev(b):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p=='b':t+=MV[i];m+=100;n+=1
  elif p=='B':t+=KV[i];m+=130;n+=1
  elif p=='w':t-=MV[31-i];m-=100;n+=1
  elif p=='W':t-=KV[31-i];m-=130;n+=1
 return t+m+int(m*(24-n)/96)
def jm(b,s,i,k,p,c,r):
 fw=1 if s=='b' else -1
 y=0
 for x,l,dr in D[i]:
  if l<0 or b[l]!='.':continue
  q=b[x]
  if q=='.' or q.lower()==s:continue
  if not k and dr!=fw:continue
  y=1;z=b[i]
  b[i]='.';b[x]='.';b[l]=z
  lr=l//4
  if not k and (lr==7 if s=='b' else lr==0):r.append((p+(l,),c+((x,q),)))
  else:jm(b,s,l,k,p+(l,),c+((x,q),),r)
  b[i]=z;b[x]=q;b[l]='.'
 if not y and len(p)>1:r.append((p,c))
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p!='.' and p.lower()==s:jm(b,s,i,p.isupper(),(i,),(),c)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p!='.' and p.lower()==s:
   k=p.isupper();fw=1 if s=='b' else -1
   for x,l,dr in D[i]:
    if (k or dr==fw) and b[x]=='.':q.append(((i,x),()))
 return q
def ap(b,m):
 p=b[m[0][0]];b[m[0][0]]='.'
 for x,q in m[1]:b[x]='.'
 e=m[0][-1]
 if p=='b' and e//4==7:p='B'
 elif p=='w' and e//4==0:p='W'
 b[e]=p
 return p
def un(b,m,p):
 b[m[0][-1]]='.';b[m[0][0]]=p
 for x,q in m[1]:b[x]=q
def ky(s):
 return lambda x:(-sum(100 if q.islower() else 130 for _,q in x[1]),-(x[0][-1]//4 if s=='b' else 7-x[0][-1]//4))
N=0;LM=20000
class O(Exception):pass
def sc(b,s,d,a,be,pl,nc):
 global N;N+=1
 if N>LM:raise O
 if nc>=40:return 0
 m=gn(b,s)
 if not m:return -9999+pl
 if d<=0 and not m[0][1]:
  v=ev(b);return v if s=='b' else -v
 o='w' if s=='b' else 'b'
 m.sort(key=ky(s))
 bs=-99999
 for x in m:
  p=ap(b,x)
  v=-sc(b,o,d-1,-be,-a,pl+1,0 if x[1] else nc+1)
  un(b,x,p)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def ch(b,s,ms,nc):
 if len(ms)==1:return ms[0]
 global N;N=0
 o='w' if s=='b' else 'b'
 ms.sort(key=ky(s))
 bs=ms[0]
 for d in range(2,16,2):
  try:
   cb=None;cs=-99999
   for x in ms:
    p=ap(b,x)
    v=-sc(b,o,d-1,-99999,99999,1,0 if x[1] else nc+1)
    un(b,x,p)
    if v>cs:cs=v;cb=x
   bs=cb;ms.remove(cb);ms.insert(0,cb)
  except O:break
 return bs
def ix(r,f):return r*4+(f-r%2)//2
def fl(i):return (i%4)*2+(i//4)%2
def sq(n):return ix(int(n[1])-1,F.index(n[0]))
def cv(b,mv):
 p=[sq(mv[i:i+2]) for i in range(0,len(mv),2)]
 c=[]
 for a,z in zip(p,p[1:]):
  if abs(a//4-z//4)==2:
   m=ix((a//4+z//4)//2,(fl(a)+fl(z))//2)
   c.append((m,b[m]))
 return (tuple(p),tuple(c))
def nm(i):return F[fl(i)]+str(i//4+1)
def post(p,y):
 q=urllib.request.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split();b=list(f[0]);s=f[1];nc=int(f[2])
  ms=[cv(b,m) for m in g["legal_moves"]]
  mv=ch(b,s,ms,nc)
  g=post("/move",{"game":g["game"],"move":"".join(nm(i) for i in mv[0])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
