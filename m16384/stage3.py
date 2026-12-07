# Stage 3 (independent, simple): recursive use of normal Sylow subgroups of prime order,
# plus the bound 9k <= n + 8n/|A| for a normal abelian Hall subgroup A.
import math, sys
from functools import lru_cache
from fractions import Fraction as F
from stage1 import factor, mord, R
from stage2 import divisors, kok, forced_normal
sys.setrecursionlimit(10000)
@lru_cache(None)
def fac(n): return tuple(sorted(factor(n).items()))
@lru_cache(None)
def sylow_forced(x,p):
    f=dict(fac(x)); m=x//p**f[p]
    return all(d%p!=1 for d in divisors(m) if d>1)
@lru_cache(None)
def can(x,k):
    """Necessary conditions for: some group of odd order x has exactly k classes."""
    if k==x: return True
    if not kok(x,k): return False
    f=dict(fac(x)); cp=F(k,x)
    for p in f:
        if f[p]!=1: continue
        if not forced_normal(x,f,p,cp): continue
        h=x//p; good=False
        if k%p==0 and can(h,k//p): good=True      # trivial action: direct factor C_p
        if not good:
            for d in divisors(math.gcd(p-1,h)):
                if d==1: continue
                kk=h//d
                for kK in range(kk%16 or 16, kk+1, 16):
                    kH=k-(p-1)*kK//d
                    if kH<1: break
                    if kH<=d*kK and kK<=d*kH and can(kk,kK) and can(h,kH): good=True; break
                if good: break
        if not good: return False
    return True
def top(n):
    k=n-R; f=dict(fac(n)); cp=F(k,n)
    A=1
    for p in f:
        if f[p]<=2 and forced_normal(n,f,p,cp): A*=p**f[p]
    if 9*k>n+8*n//A: return False
    for p in f:
        if f[p]!=1 or not forced_normal(n,f,p,cp): continue
        h=n//p; good=False
        for d in divisors(math.gcd(p-1,h)):
            if d==1: continue
            kk=h//d
            for kK in range(kk%16 or 16, kk+1, 16):
                kH=k-(p-1)*kK//d
                if kH<1: break
                if kH<=d*kK and kK<=d*kH and can(kk,kK) and can(h,kH): good=True; break
            if good: break
        if not good: return False
    return True
if __name__=="__main__":
    av={int(l.split()[0]):int(l.split()[1]) for l in open('avail.txt')}
    s2=[int(x) for x in open('stage2.txt').read().split()]
    s3=[n for n in s2 if av[n]<0 and top(n)]
    print("remaining after stage 3:",len(s3))
    for n in s3: print(n,dict(fac(n)), "cubefree" if max(dict(fac(n)).values())<=2 else "")
    open('stage3.txt','w').write("\n".join(map(str,s3)))
    # sanity: known witnesses must pass the generic test `can`
    for (x,k) in [(21,5),(27,11),(4617,521),(16605,221),(1161,137),(4221,125),(81,17)]:
        assert can(x,k),(x,k)
    print("sanity ok")
