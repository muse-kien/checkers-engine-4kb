import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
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
   if p=='B':s+=3*(i//4)
   elif p=='W':s-=3*(7-i//4)
 return s+s*(24-n)//48
def ap(b,m):
 i=m[0][0];p=b[i];b[i]='.'
 c=[(x,b[x]) for x in m[1]]
 for x,_ in c:b[x]='.'
 e=m[0][-1];q='B' if p=='b' and e//4==7 else 'W' if p=='w' and e//4==0 else p
 b[e]=q
 return (p,i,e,c)
def un(b,u):
 p,i,e,c=u;b[i]=p;b[e]='.'
 for x,v in c:b[x]=v
N=0;TT={}
class A(Exception):pass
def sr(b,s,d,a,be,pl):
 global N
 N+=1
 if N>20000:raise A
 mv=gen(b,s)
 if not mv:return -9999+pl
 if d==0:
  st=(1 if s=='b' else -1)*ev(b)
  if not mv[0][1]:return st
  if st>=be:return be
  if st>a:a=st
 o='w' if s=='b' else 'b'
 k=(''.join(b),s);t=TT.get(k)
 if t and t in mv:mv=[t]+[x for x in mv if x!=t]
 mv.sort(key=lambda m:(-len(m[1]),-(m[0][-1]//4==(7 if s=='b' else 0))))
 for m in mv:
  u=ap(b,m);v=-sr(b,o,d-1 if d else 0,-be,-a,pl+1);un(b,u)
  if v>=be:TT[k]=m;return be
  if v>a:a=v;TT[k]=m
 return a
def best(b,s):
 b=list(b)
 if len(TT)>200000:TT.clear()
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 global N
 bm=mv[0];N=0;o='w' if s=='b' else 'b'
 for d in range(1,11 if sum(p!='.' for p in b)<=10 else 9):
  try:
   a=-10**9;cm=bm
   for m in mv:
    u=ap(b,m);v=-sr(b,o,d-1,-10**9,-a,1);un(b,u)
    if v>a:a=v;cm=m
   bm=cm
  except A:break
 return bm
def post(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception as e:
  print(p,e,file=sys.stderr);return None
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  b=list(g["position"].split()[0]);s=g["position"].split()[1]
  m=best(b,s)
  t="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in m[0])
  h=post("/move",{"game":g["game"],"move":t})
  if not h:
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if not h:break
  g=h
 if g:print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
