# Stage 2 (independent): forced normal Sylow subgroups of prime order.
from fractions import Fraction as F
from stage1 import factor, mord, R
def divisors(n):
    ds=[1]
    for p,e in factor(n).items(): ds=[d*p**i for d in ds for i in range(e+1)]
    return sorted(ds)
def cpb(x):   # bound on k(X)/|X| for nonabelian X of odd order x
    s=min(factor(x)); return F(s*s+s-1,s**3)
def kok(x,kx):  # can a group of odd order x have kx classes (necessary conditions only)
    if kx<1 or kx>x or (x-kx)%16: return False
    if kx==x: return True
    if x==1: return False
    if 3 not in factor(x) and (x-kx)%48: return False
    return F(kx,x)<=cpb(x)
def forced_normal(n,f,p,cp):
    # Sylow congruence
    m=n//p**f[p]
    if all(d%p!=1 for d in divisors(m) if d>1): return True
    for q in f:
        if q==p: continue
        o=mord(q,p)
        if o<=f[q]:
            v=q**o
            if cp<=F(v+p*p-1,p*p*v): return False
    return True
def stage2(n):
    f=factor(n); k=n-R; cp=F(k,n)
    for p in f:
        if f[p]!=1 or not forced_normal(n,f,p,cp): continue
        h=n//p; good=False
        import math
        for d in divisors(math.gcd(p-1,h)):
            if d==1: continue
            kk=h//d
            for kK in range(1,kk+1):
                if not kok(kk,kK): continue
                kH=k-(p-1)*kK//d
                if kH<1: break
                if not kok(h,kH): continue
                if kH<=d*kK and kK<=d*kH: good=True; break
            if good: break
        if not good: return False
    return True
if __name__=="__main__":
    surv=[int(x) for x in open('stage1.txt').read().split()]
    s2=[n for n in surv if stage2(n)]
    print("after stage 2:",len(s2))
    av={int(l.split()[0]):int(l.split()[1]) for l in open('avail.txt')}
    un=[n for n in s2 if av[n]<0]
    print("of these not in library:",len(un))
    for n in un: print(n,factor(n))
    open('stage2.txt','w').write("\n".join(map(str,s2)))
    for n in [264627,266625,268119,269325,273375]: print(n, n in s2)
