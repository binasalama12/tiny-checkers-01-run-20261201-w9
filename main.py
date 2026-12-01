import os,json,urllib.request as u
NB=10000;DC=12;INF=10**9
TT={};KL={};nd=[0]
class O(Exception):pass
def rc(i):
 r=i//4;return(i%4)*2+r%2,r
def ix(f,r):
 return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 and f%2==r%2 else-1
def nb(i,df,dr):
 f,r=rc(i);return ix(f+df,r+dr)
def drs(p):
 return((1,1),(1,-1),(-1,1),(-1,-1))if p%2==0 else((1,1),(-1,1))if p<3 else((1,-1),(-1,-1))
def cap(b,s,i,pa):
 p=b[i];o=[]
 for df,dr in drs(p):
  j=nb(i,df,dr)
  if j<0:continue
  q=b[j]
  if q and(q-1)//2!=s:
   k=nb(j,df,dr)
   if k>=0 and not b[k]:
    b[i]=0;b[j]=0;b[k]=p;r=k//4
    if(p==1 and r==7)or(p==3 and r==0):o.append(pa+[k])
    else:
     x=cap(b,s,k,pa+[k]);o+=x if x else[pa+[k]]
    b[i]=p;b[j]=q;b[k]=0
 return o
def gen(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   c+=cap(b,s,i,[i])
   for df,dr in drs(p):
    j=nb(i,df,dr)
    if j>=0 and not b[j]:q.append([i,j])
 return c or q
def app(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  fa,ra=rc(a);fz,rz=rc(z)
  if abs(rz-ra)==2:c[ix((fa+fz)//2,(ra+rz)//2)]=0
 r=m[-1]//4
 if p==1 and r==7:p=2
 if p==3 and r==0:p=4
 c[m[-1]]=p;return c
def cv(b,m):
 v=0
 for a,z in zip(m,m[1:]):
  fa,ra=rc(a);fz,rz=rc(z)
  if abs(rz-ra)==2:
   q=b[ix((fa+fz)//2,(ra+rz)//2)];v+=100 if q&1 else 130
 return v
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=(i%4)*2+r%2;v=100 if p&1 else 130
   if p==1:v+=r*9-3*(r==0)
   elif p==3:v+=(7-r)*9-3*(r==7)
   else:v+=max(0,6-abs(r-3)-abs(f-3))
   t+=v if p<3 else-v
 if n<=10:t=t*6//5
 return t if s==0 else-t
def order(b,ms,tm,kl):
 def k(m):
  v=cv(b,m)
  if v:v+=len(m)*20
  z=m[-1];r=z//4
  if(b[m[0]]==1 and r==7)or(b[m[0]]==3 and r==0):v+=400
  if tm is not None and m==tm:v+=10000
  if m in kl:v+=300
  return v
 return sorted(ms,key=k,reverse=True)
def qs(b,s,a,be,pl):
 nd[0]+=1
 if nd[0]>NB:raise O
 ms=gen(b,s)
 if not ms:return-99999+pl
 if abs(ms[0][1]//4-ms[0][0]//4)!=2:return ev(b,s)
 bst=-INF
 for m in order(b,ms,None,()):
  v=-qs(app(b,m),1-s,-be,-a,pl+1)
  if v>bst:bst=v
  if v>a:a=v
  if a>=be:break
 return bst
def ab(b,s,d,a,be,pl):
 nd[0]+=1
 if nd[0]>NB:raise O
 if d<=0:return qs(b,s,a,be,pl)
 k=(bytes(b),s,d);e=TT.get(k);tm=None
 if e:
  tm=e[1]
  if e[2]==0:return e[0]
  if e[2]==1 and e[0]>=be:return e[0]
  if e[2]==2 and e[0]<=a:return e[0]
 ms=gen(b,s)
 if not ms:return-99999+pl
 ms=order(b,ms,tm,KL.get(pl,()))
 bst=-INF;bm=None;fl=2
 for m in ms:
  v=-ab(app(b,m),1-s,d-1,-be,-a,pl+1)
  if v>bst:bst=v;bm=m
  if v>a:a=v;fl=0
  if a>=be:
   fl=1;KL[pl]=[bm]+KL.get(pl,[])[:1];break
 TT[k]=(bst,bm,fl)
 return bst
def search(b,s):
 ms=gen(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 ms=order(b,ms,None,());nd[0]=0;best=ms[0]
 for d in range(1,DC+1):
  try:
   a=-INF;bv=-INF;bm=ms[0]
   for m in order(b,ms,None,()):
    v=-ab(app(b,m),1-s,d-1,-INF,-a,1)
    if v>bv:bv=v;bm=m
    if v>a:a=v
   best=bm
  except O:break
 return best
def sq(i):
 f,r=rc(i);return chr(97+f)+str(r+1)
if __name__=="__main__":
 U=os.environ.get("MAKEFUN_ENV_URL","")
 def post(p,d):
  q=u.Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
  try:return json.load(u.urlopen(q))
  except Exception:return{"err":1}
 while 1:
  g=post("/game",{})
  if"err"in g or g.get("status")=="done":break
  if g.get("status")!="your_move":continue
  mp={'b':1,'B':2,'w':3,'W':4,'.':0}
  ps=g["position"];b=[mp[c] for c in ps[:32]];s=0 if ps[33]=='b' else 1
  mv=search(b,s);ok=0
  if mv:
   r=post("/move",{"game":g["game"],"move":"".join(sq(i)for i in mv)});ok="err"not in r
  if not ok:
   for lm in g.get("legal_moves",[]):
    r=post("/move",{"game":g["game"],"move":lm})
    if"err"not in r:break
