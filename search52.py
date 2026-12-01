"""Search G = N x| H, N abelian, H abelian of odd order, gcd(|N|,|H|)=1, for |G|-k(G) = TARGET.
N = sum over subgroups K<H with H/K cyclic of order q>1 of modules N_K (H/K acts fixed-point-freely),
|N_K| = a_K with all prime factors = 1 mod q (so N_K can be taken as a product of cyclic groups).
k(G) = (1/|H|) * sum over pairs (u,s) in H^2 of |C_N(<u,s>)|  (checked by brute force on every hit)."""
import itertools, sys
from math import gcd
from sympy import factorint
TARGET=int(sys.argv[1])
def elems(shape): return list(itertools.product(*[range(m) for m in shape]))
def gen(shape, gs):
    z=tuple([0]*len(shape)); S={z}; fr=[z]
    while fr:
        x=fr.pop()
        for g in gs:
            y=tuple((a+b)%m for a,b,m in zip(x,g,shape))
            if y not in S: S.add(y); fr.append(y)
    return frozenset(S)
def analyse(shape):
    H=elems(shape); h=len(H)
    subs={}
    for u in H:
        for s in H:
            S=gen(shape,[u,s]); subs[S]=subs.get(S,0)+1
    allsubs=set(subs)
    # all subgroups (need those with cyclic quotient); for our small H every subgroup is <=3-generated
    for tr in itertools.combinations(H,3): allsubs.add(gen(shape,tr))
    Ks=[]
    for K in allsubs:
        q=h//len(K)
        if q==1: continue
        # quotient cyclic iff exists x with order of x mod K equal q
        cyc=False
        for x in H:
            y=x; o=1
            while y not in K:
                y=tuple((a+b)%m for a,b,m in zip(y,x,shape)); o+=1
            if o==q: cyc=True;break
        if cyc: Ks.append((K,q))
    return h,subs,Ks
def allowed(q,h,lim):
    return [a for a in range(1,lim+1) if all(p%q==1 for p in factorint(a)) ]
def search(shape):
    h,subs,Ks=analyse(shape)
    lo=TARGET//h+1; hi=27*TARGET//(16*h)
    res=[]
    al=[allowed(q,h,hi) for K,q in Ks]
    def rec(i,prod,cur):
        if i==len(Ks):
            if prod<lo: return
            ksum=0
            for S,cnt in subs.items():
                f=1
                for (K,q),a in zip(Ks,cur):
                    if S<=K: f*=a
                ksum+=cnt*f
            if ksum%h: return
            if h*prod-ksum//h==TARGET: res.append((shape,[(q,a) for (K,q),a in zip(Ks,cur) if a>1],h*prod,ksum//h))
            return
        for a in al[i]:
            if prod*a>hi: break
            rec(i+1,prod*a,cur+[a])
    rec(0,1,[])
    return res
for shape in [(3,),(9,),(3,3),(27,),(5,),(7,),(15,),(21,),(11,),(13,),(3,9),(5,5),(7,7),(3,3,3),(35,),(33,),(39,),(45,),(25,),(49,),(3,15),(3,21)]:
    r=search(shape)
    seen=set()
    for x in r:
        key=(x[0],tuple(sorted(x[1])))
        if key in seen: continue
        seen.add(key); print(x)
print("done")
