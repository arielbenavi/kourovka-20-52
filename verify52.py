"""Kourovka 20.52: brute-force check of  |G| - k(G) = 8(n - c)/3
for G = N x| C3, N abelian of odd order n, c = |C_N(t)|, t an automorphism of order 3.
N is a product of blocks. Block kinds:
  ('cyc', m, r): Z_m, t = multiplication by r (r^3 = 1 mod m)
  ('eis', m):    Z_m x Z_m = Z[w]/(m), t = multiplication by w: (x,y) -> (-y, x-y)
Conjugacy classes are counted by explicit orbit enumeration (no formula used)."""
import itertools, sys
def build(blocks):
    mods=[]; acts=[]
    for b in blocks:
        if b[0]=='cyc':
            m,r=b[1],b[2]; assert pow(r,3,m)==1
            i=len(mods); mods.append(m); acts.append(('c',i,r))
        else:
            m=b[1]; i=len(mods); mods+= [m,m]; acts.append(('e',i))
    def t(v):
        v=list(v)
        for a in acts:
            if a[0]=='c': v[a[1]]=v[a[1]]*a[2]%mods[a[1]]
            else:
                i=a[1]; x,y=v[i],v[i+1]; m=mods[i]; v[i],v[i+1]=(-y)%m,(x-y)%m
        return tuple(v)
    return mods,t
def stats(blocks):
    mods,t=build(blocks)
    N=list(itertools.product(*[range(m) for m in mods]))
    n=len(N)
    assert all(t(t(t(v)))==v for v in N), "t^3 != 1"
    assert any(t(v)!=v for v in N), "t trivial"
    c=sum(1 for v in N if t(v)==v)
    tp=[lambda v:v, t, lambda v:t(t(v))]
    add=lambda v,w: tuple((a+b)%m for a,b,m in zip(v,w,mods))
    neg=lambda v: tuple((-a)%m for a,m in zip(v,mods))
    mul=lambda g,h:(add(g[0],tp[g[1]](h[0])),(g[1]+h[1])%3)
    inv=lambda g:(neg(tp[(-g[1])%3](g[0])),(-g[1])%3)
    gens=[]
    for i in range(len(mods)):
        e=[0]*len(mods); e[i]=1; gens.append((tuple(e),0))
    gens.append((tuple([0]*len(mods)),1))
    # sanity: associativity + inverse on samples
    import random; random.seed(1)
    G=[(v,s) for v in N for s in range(3)]
    for _ in range(200):
        a,b,d=random.choice(G),random.choice(G),random.choice(G)
        assert mul(mul(a,b),d)==mul(a,mul(b,d)); assert mul(a,inv(a))==(tuple([0]*len(mods)),0)
    seen=set(); k=0
    for g in G:
        if g in seen: continue
        k+=1; stack=[g]; seen.add(g)
        while stack:
            x=stack.pop()
            for h in gens:
                y=mul(mul(h,x),inv(h))
                if y not in seen: seen.add(y); stack.append(y)
    nonab=any(mul(a,b)!=mul(b,a) for a in gens for b in gens)
    return n,c,3*n,k,nonab
tests=[[('cyc',7,2)],[('cyc',13,3)],[('cyc',9,4)],[('cyc',27,10)],[('eis',3)],[('eis',5)],[('eis',2*0+7)],
       [('cyc',9,4),('cyc',43,6)],[('eis',3),('cyc',7,2)],[('cyc',3,1),('cyc',7,2)],[('eis',9)],
       [('eis',3),('cyc',9,4)],[('cyc',27,10),('cyc',7,2)],[('eis',5),('cyc',13,3)],
       [('eis',9),('cyc',19,7)]]
ok=True
for b in tests:
    n,c,o,k,nonab=stats(b)
    d=o-k; pred=8*(n-c)//3
    flag = (d==pred and (8*(n-c))%3==0 and nonab and o%2==1 and d%16==0)
    ok&=flag
    print(f"{str(b):48s} |G|={o:5d} k={k:5d} c={c:2d} |G|-k={d:5d} formula={pred:5d} m={d//16:4d} {'OK' if flag else 'MISMATCH'}")
print("ALL OK" if ok else "FAILED")
