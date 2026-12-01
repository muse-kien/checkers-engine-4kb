import json,os,sys,urllib.request as R
U=(os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")).rstrip("/")
F="abcdefgh"
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 s=[];j=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:s.append(a*4+(b-a%2)//2)
  a,b=r+2*dr,f+2*df
  if 0<=a<8 and 0<=b<8:j.append(((r+dr)*4+(f+df-(r+dr)%2)//2,a*4+(b-a%2)//2))
 S.append(s);J.append(j)
E=""
def jm(b,i,p,pa,ca):
 r=i//4;o=[]
 for m,d in J[i]:
  if b[m] in E and b[d]=='.' and (p.isupper() or (d//4>r)==(p=='b')):
   q=b[m];b[m]='.';b[i]='.';b[d]=p
   if (p=='b' and d//4==7)or(p=='w' and d//4==0):o.append((pa+(d,),ca+(m,)))
   else:
    t=jm(b,d,p,pa+(d,),ca+(m,));o+=t if t else [(pa+(d,),ca+(m,))]
   b[d]='.';b[i]=p;b[m]=q
 return o
def gen(b,s):
 global E
 E='wW' if s=='b' else 'bB';P='bB' if s=='b' else 'wW';c=[]
 for i,p in enumerate(b):
  if p in P:c+=jm(b,i,p,(i,),())
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p in P:
   r=i//4
   for d in S[i]:
    if b[d]=='.' and (p.isupper() or (d//4>r)==(s=='b')):q.append(((i,d),()))
 return q
def hz(b,s):
 E='wW' if s=='b' else 'bB';q=0
 for i,p in enumerate(b):
  if p.lower()==s:
   for m,d in J[i]:
    if b[m] in E and b[d]=='.' and (p in 'BW' or (d//4>i//4)==(s=='b')):return 1
   for d in S[i]:
    if b[d]=='.' and (p in 'BW' or (d//4>i//4)==(s=='b')):q=1
 return q-1
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p!='.':
   n+=1;r=i//4;f=(i%4)*2+r%2
   if p in 'bw':
    a=r if p=='b' else 7-r
    v=100+3*a+(4 if 2<=f<=5 else 0)+(5 if (p=='b' and r==0)or(p=='w' and r==7) else 0)
    s+=v if p=='b' else -v
   else:
    v=150+(6 if 2<=f<=5 else 0)+(2 if 2<=r<=5 else 0)
    s+=v if p=='B' else -v
 if n<=8:
  for i,p in enumerate(b):
   if p=='B':s+=3*(2<=i//4<=5)
   elif p=='W':s-=3*(2<=i//4<=5)
 return s+s*(24-n)//48
def ap(b,m):
 i=m[0][0];p=b[i];b[i]='.'
 c=[(x,b[x]) for x in m[1]]
 for x,_ in c:b[x]='.'
 e=m[0][-1];q='B' if p=='b' and e//4==7 else 'W' if p=='w' and e//4==0 else p
 b[e]=q
 return (p,i,e,c)
def un(b,u):
 p,i,e,c=u;b[e]='.';b[i]=p
 for x,v in c:b[x]=v
N=0;TT={};H=[];GH=set()
class A(Exception):pass
def sr(b,s,d,a,be,pl):
 global N
 N+=1
 if N>15000:raise A
 k=(''.join(b),s)
 if k in H or k in GH:return 0
 if d==0:
  h=hz(b,s)
  if h<0:return -9999+pl
  if h==0:return (1 if s=='b' else -1)*ev(b)
 mv=gen(b,s)
 if not mv:return -9999+pl
 o='w' if s=='b' else 'b'
 t=TT.get(k)
 if t:
  td,tf,ts,tm=t
  if td>=d:
   if tf==0:return ts
   if tf==1 and ts>=be:return ts
   if tf==2 and ts<=a:return ts
 H.append(k)
 mv.sort(key=lambda m:(-len(m[1]),(m[0][-1]//4)*(1 if s=='w' else -1)))
 if t:mv=[tm]+[x for x in mv if x!=tm]
 ao=a;bm=mv[0]
 for m in mv:
  u=ap(b,m);v=-sr(b,o,d-1 if d else 0,-be,-a,pl+1);un(b,u)
  if v>=be:TT[k]=(d,1,v,m);H.pop();return be
  if v>a:a=v;bm=m
 TT[k]=(d,0 if a>ao else 2,a,bm);H.pop();return a
def best(b,s):
 b=list(b)
 if len(TT)>200000:TT.clear()
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 global N
 bm=mv[0];N=0;H.clear();o='w' if s=='b' else 'b'
 for d in range(1,8):
  try:
   a=-10**9;cm=bm
   if bm in mv:mv=[bm]+[x for x in mv if x!=bm]
   for m in mv:
    u=ap(b,m);v=-sr(b,o,d-1,-10**9,-a,1);un(b,u)
    if v>a:a=v;cm=m
   bm=cm
  except A:break
 return bm
def post(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q,timeout=9) as r:return json.load(r)
 except Exception as e:
  print(p,e,file=sys.stderr);return None
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 GH.clear()
 while g and g.get("status")=="your_move":
  b=list(g["position"].split()[0]);s=g["position"].split()[1]
  m=best(b,s);GH.add((''.join(b),s))
  t="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in m[0])
  if t not in g["legal_moves"]:t=g["legal_moves"][0]
  h=post("/move",{"game":g["game"],"move":t}) or post("/move",{"game":g["game"],"move":t})
  if not h:
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if not h:break
  g=h
 if g:print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
