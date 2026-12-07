import os,json,urllib.request as q
B,W,K,L=([[]for _ in range(32)]for _ in range(4));C=[0]*32
for i in range(32):
 r=i//4;f=2*(i&3)+(r&1);C[i]=max(0,4-abs(f-3)-abs(r-3))
 for a in(-1,1):
  for b in(-1,1):
   x,y=f+a,r+b
   if 0<=x<8 and 0<=y<8:
    j=y*4+x//2
    if b>0:B[i].append(j)
    else:W[i].append(j)
    u,v=f+2*a,r+2*b
    if 0<=u<8 and 0<=v<8:
     t=(j,v*4+u//2)
     if b>0:K[i].append(t)
     else:L[i].append(t)
def jc(s,man,op,oc,pa,cp,ou,sd):
 f=0
 for m,l in((K,L)[sd][s]if man else K[s]+L[s]):
  if op>>m&1 and not oc>>l&1:
   f=1
   if man and l//4==7-7*sd:ou.append((pa+(l,),cp|1<<m))
   else:jc(l,man,op&~(1<<m),oc&~(1<<m)&~(1<<s)|1<<l,pa+(l,),cp|1<<m,ou,sd)
 if not f and len(pa)>1:ou.append((pa,cp))
def gn(bm,bk,wm,wk,sd):
 if sd==0:om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 oc=bm|bk|wm|wk;op=em|ek;ou=[];qu=[];p=om|ok
 while p:
  l=p&-p;p^=l;s=l.bit_length()-1;jc(s,(om>>s)&1,op,oc,(s,),0,ou,sd)
  if not ou:
   for t in((B,W)[sd][s]if(om>>s)&1 else B[s]+W[s]):
    if not oc>>t&1:qu.append(((s,t),0))
 return ou or qu
def ap(bm,bk,wm,wk,sd,pa,cp):
 s,e=pa[0],pa[-1]
 if sd==0:om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 if om>>s&1:
  om&=~(1<<s)
  if e//4==7-7*sd:ok|=1<<e
  else:om|=1<<e
 else:ok&=~(1<<s);ok|=1<<e
 em&=~cp;ek&=~cp
 return(om,ok,em,ek)if sd==0 else(em,ek,om,ok)
def ev(bm,bk,wm,wk,sd):
 oc=bm|bk|wm|wk;s=g=h=tb=tw=mt=0
 for p,sg,kg in((bm,1,0),(bk,1,1),(wm,-1,0),(wk,-1,1)):
  while p:
   l=p&-p;p^=l;i=l.bit_length()-1;j=i if sg>0 else 31-i
   s+=sg*(130+C[j]*3 if kg else 104+(j//4)*5 if j<4 else 100+(j//4)*5);mt+=sg*(100+30*kg)
   z=sum(1 for t in(B[i]+W[i]if kg else(B,W)[(1-sg)//2][i])if not oc>>t&1)
   if sg>0:g+=z;tw+=not z
   else:h+=z;tb+=not z
 s+=2*(g-h)
 if mt>=200:s+=10*tb
 if mt<=-200:s-=10*tw
 return s if sd==0 else -s
N=0;D=12000;T={}
class E(Exception):pass
def qs(bm,bk,wm,wk,sd,a,b,pl,nc):
 global N;N+=1
 if N>D:raise E
 if nc>=40:return 0
 st=ev(bm,bk,wm,wk,sd)
 if st>=b:return b
 if st>a:a=st
 for pa,cp in[m for m in gn(bm,bk,wm,wk,sd)if m[1]]:
  x=ap(bm,bk,wm,wk,sd,pa,cp)
  v=-qs(*x,1-sd,-b,-a,pl+1,0)
  if v>a:a=v
  if a>=b:break
 return a
def sr(bm,bk,wm,wk,sd,d,a,b,pl,nc):
 global N;N+=1
 if N>D:raise E
 if nc>=40:return 0
 mv=gn(bm,bk,wm,wk,sd)
 if not mv:return -99990+pl
 if d<=0:return qs(bm,bk,wm,wk,sd,a,b,pl,nc)
 k=(bm,bk,wm,wk,sd,nc);e=T.get(k);bm0=e[3]if e else None
 if e and e[0]>=d and(e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a):return e[2]
 o=sorted(mv,key=lambda m:(m[0]==bm0,m[1].bit_count()),reverse=True)
 al=a;bs=-10**9;bp=None
 for pa,cp in o:
  x=ap(bm,bk,wm,wk,sd,pa,cp)
  v=-sr(*x,1-sd,d-1,-b,-al,pl+1,nc+(0 if cp else 1))
  if v>bs:bs=v;bp=pa
  if bs>al:al=bs
  if al>=b:break
 T[k]=(d,0 if a<bs<b else(1 if bs>=b else 2),bs,bp)
 return bs
def rt(bm,bk,wm,wk,sd,mv,nc):
 global N;N=0;T.clear();sc={};best=mv[0][0]
 for d in range(1,14):
  try:
   o=sorted(mv,key=lambda m:(sc.get(m[0],0),m[1].bit_count()),reverse=True)
   bb=-10**9;bp=best
   for pa,cp in o:
    x=ap(bm,bk,wm,wk,sd,pa,cp)
    v=-sr(*x,1-sd,d-1,-10**9,10**9,1,nc+(0 if cp else 1))
    sc[pa]=v
    if v>bb:bb=v;bp=pa
   best=bp
  except E:break
 return best
U=os.environ['MAKEFUN_ENV_URL']
def pt(p,d):
 r=q.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.load(q.urlopen(r))
def ps(mv):
 pa=tuple((int(mv[i+1])-1)*4+(ord(mv[i])-97)//2 for i in range(0,len(mv),2));cp=0
 for a,b in zip(pa,pa[1:]):
  if abs(a-b)>5:cp|=1<<(a+b)//2
 return pa,cp
def main():
 while 1:
  g=pt('/game',{})
  if g['status']=='done':break
  n=g['game']
  while g['status']=='your_move':
   p=g['position'].split();b=[0]*4
   for i,ch in enumerate(p[0]):
    if ch!='.':b['bBwW'.index(ch)]|=1<<i
   bm,bk,wm,wk=b;sd=0 if p[1]=='b' else 1;nc=int(p[2]);lm=g['legal_moves']
   if len(lm)==1:mv=lm[0]
   else:mv=''.join(chr(97+2*(i&3)+(i//4&1))+str(i//4+1)for i in rt(bm,bk,wm,wk,sd,[ps(x)for x in lm],nc))
   g=pt('/move',{'game':n,'move':mv})
if __name__=='__main__':main()
