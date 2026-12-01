"""Kourovka 20.52, m = 2^j: search G = N x| H, N abelian (3-part allowed), H an abelian 3-group.
Exact count (commuting pairs):  k(G) = (1/|H|) * sum_{(u,s) in H^2} |N / ((1-u)N + (1-s)N)|.
Blocks of N, each attached to a subgroup K < H with H/K cyclic of order q = 3^e:
  ('c', K, a): coprime module of order a (prime factors = 1 mod q), H/K acts fixed-point-freely.
               coinvariants under S: a if S <= K else 1.
  ('t', K, k): Z[zeta_q]/(lambda^k), order 3^k. coinvariants under S: 3^k if S <= K,
               else 3^min(k, 3^(e-f)) where 3^f = |SK/K|.
Every hit must be re-verified in GAP by explicit construction (verify_hit.g)."""
import itertools, sys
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
    H=elems(shape); h=len(H); subs={}
    for u in H:
        for s in H:
            S=gen(shape,[u,s]); subs[S]=subs.get(S,0)+1
    allsubs=set(subs)
    for tr in itertools.combinations(H,3): allsubs.add(gen(shape,tr))
    Ks=[]
    for K in allsubs:
        q=h//len(K)
        if q==1: continue
        for x in H:
            y=x;o=1
            while y not in K:
                y=tuple((a+b)%m for a,b,m in zip(y,x,shape)); o+=1
            if o==q: Ks.append((K,q)); break
    return H,h,subs,Ks
def join_index(shape,S,K):  # |SK/K|
    SK=gen(shape,list(S)+list(K)); return len(SK)//len(K)
def search(shape,maxt=2):
    H,h,subs,Ks=analyse(shape)
    lo=TARGET//h+1; hi=27*TARGET//(16*h)
    Slist=list(subs.items())
    idx={(i,j):join_index(shape,S,K) for i,(S,_) in enumerate(Slist) for j,(K,q) in enumerate(Ks)}
    # options per K: (order, vector of coinvariant sizes over Slist, label)
    opts=[]
    for j,(K,q) in enumerate(Ks):
        o=[(1,[1]*len(Slist),None)]
        for a in range(2,hi+1):
            if a%3 and all(p%q==1 for p in factorint(a)):
                o.append((a,[a if idx[(i,j)]==1 else 1 for i in range(len(Slist))],('c',q,a)))
        # one or two 3-blocks on the same K
        ks=[kk for kk in range(1,12) if 3**kk<=hi]
        def tv(k): return [3**k if idx[(i,j)]==1 else 3**min(k,q//idx[(i,j)]) for i in range(len(Slist))]
        tb=[(3**k,tv(k),('t',q,k)) for k in ks]
        combos=[[x] for x in tb]+[[x,y] for x in tb for y in tb if x[0]<=y[0]]
        base=list(o)
        for cmb in combos:
            od=1; vec=[1]*len(Slist); lab=[]
            for (oo,vv,ll) in cmb:
                od*=oo; vec=[p*q2 for p,q2 in zip(vec,vv)]; lab.append(ll)
            if od>hi: continue
            for (a,av,al) in base:
                if od*a>hi: continue
                o.append((od*a,[p*q2 for p,q2 in zip(vec,av)],tuple(lab)+((al,) if al else ())))
        opts.append(o)
    res=[]
    def rec(j,od,vec,labs):
        if j==len(Ks):
            if od<lo: return
            ks=sum(cnt*v for (S,cnt),v in zip(Slist,vec))
            if ks%h==0 and h*od-ks//h==TARGET: res.append((shape,h*od,ks//h,labs))
            return
        for (o,v,l) in opts[j]:
            if od*o>hi: continue
            rec(j+1,od*o,[p*q2 for p,q2 in zip(vec,v)],labs+([l] if l else []))
    rec(0,1,[1]*len(Slist),[])
    return res
shapes=[(3,),(9,),(3,3),(27,),(3,9)]
for sh in shapes:
    r=search(sh); seen=set()
    for x in r:
        key=str(sorted(map(str,x[3])))
        if key in seen: continue
        seen.add(key); print(x)
    print("shape",sh,"distinct hits",len(seen),flush=True)
