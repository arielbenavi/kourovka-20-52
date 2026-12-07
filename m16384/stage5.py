# Stage 5 (independent): same rules as stages 2-4, but a pair K < H with H/K cyclic must satisfy
# the prime-index class formula  k(X) = (k(N) + (p^2-1) f)/p,  1 <= f <= k(N),  f = k(N) mod 2p,
# along a chain of prime-index steps.
import math, sys
from functools import lru_cache
from fractions import Fraction as F
from stage1 import factor, R
from stage2 import divisors, kok, forced_normal
from stage3 import fac
sys.setrecursionlimit(100000)
def cands(x): return range(x%16 or 16, x+1, 16)
@lru_cache(None)
def pair_ok(x,kx,y,ky):
    """Necessary for: Y normal in X, X/Y cyclic, |X|=x, k(X)=kx, |Y|=y, k(Y)=ky."""
    if x==y: return kx==ky
    idx=x//y
    if not (kx<=idx*ky and ky<=idx*kx): return False
    p=min(factor(idx)); j=x//p            # J: the subgroup of index p in X containing Y
    f=1
    while True:
        kJ=p*kx-(p*p-1)*f
        if kJ<f: break
        if (kJ-f)%(2*p)==0 and kJ<=j and can(j,kJ) and pair_ok(j,kJ,y,ky): return True
        f+=1
    return False
@lru_cache(None)
def can(x,k):
    if k==x: return True
    if not kok(x,k): return False
    f=dict(fac(x)); cp=F(k,x)
    for p in f:
        if f[p]==1 and forced_normal(x,f,p,cp):
            if not cp_ok(x,p,k,True): return False
        if f[p]==2 and forced_normal(x,f,p,cp):
            if not q2_ok(x,p,k,True): return False
    return True
def cp_ok(x,p,k,allow_trivial):
    """normal Sylow subgroup of prime order p"""
    h=x//p
    if allow_trivial and k%p==0 and can(h,k//p): return True
    for d in divisors(math.gcd(p-1,h)):
        if d==1: continue
        for kK in cands(h//d):
            kH=k-(p-1)*kK//d
            if kH<1: break
            if can(h//d,kK) and can(h,kH) and pair_ok(h,kH,h//d,kK): return True
    return False
def q2_ok(n,q,k,allow_trivial):
    h=n//(q*q); lo=1 if allow_trivial else 2
    for d in divisors(math.gcd(q*q-1,h)):
        if d<lo: continue
        for kK in cands(h//d):
            kH=k-(q*q-1)*kK//d
            if kH<1: break
            if can(h//d,kK) and can(h,kH) and pair_ok(h,kH,h//d,kK): return True
    g=math.gcd(q-1,h)
    for d in divisors(g):
        if d<lo: continue
        for e in divisors(g):
            if e<d or e<lo: continue
            l=d*e//math.gcd(d,e)
            for i in divisors(math.gcd(d*e,h)):
                if i%l: continue
                for kT in cands(h//i):
                    r1=k-(q-1)**2*kT//i
                    if r1<1: break
                    if not can(h//i,kT): continue
                    for kK in cands(h//d):
                        r2=r1-(q-1)*kK//d
                        if r2<1: break
                        if not (can(h//d,kK) and pair_ok(h//d,kK,h//i,kT)): continue
                        for kL in cands(h//e):
                            kH=r2-(q-1)*kL//e
                            if kH<1: break
                            if kH<=i*kT and kT<=i*kH and can(h//e,kL) and can(h,kH) \
                               and pair_ok(h//e,kL,h//i,kT) and pair_ok(h,kH,h//d,kK) and pair_ok(h,kH,h//e,kL):
                                return True
    return False
def top(n):
    k=n-R; f=dict(fac(n)); cp=F(k,n)
    A=1
    for p in f:
        if f[p]<=2 and forced_normal(n,f,p,cp): A*=p**f[p]
    if 9*k>n+8*n//A: return False
    for p in f:
        if f[p]==1 and forced_normal(n,f,p,cp) and not cp_ok(n,p,k,False): return False
        if f[p]==2 and forced_normal(n,f,p,cp) and not q2_ok(n,p,k,False): return False
    return True
if __name__=="__main__":
    import glob
    if len(sys.argv)>1:
        bad=0;tot=0
        for p in glob.glob('../nk_*.txt'):
            if 'fibre' in p: continue
            for l in open(p):
                t=l.split()
                if len(t)>=2 and t[0].isdigit() and t[1].isdigit():
                    tot+=1
                    if not can(int(t[0]),int(t[1])): bad+=1; print("REJECTED",t[:2])
        for l in open('q2test.txt'):
            n,k,q=map(int,l.split()); tot+=1
            if not q2_ok(n,q,k,True): bad+=1; print("REJECTED q2",n,k,q)
        for l in open('pairtest.txt') if glob.glob('pairtest.txt') else []:
            x,kx,y,ky=map(int,l.split()); tot+=1
            if not pair_ok(x,kx,y,ky): bad+=1; print("REJECTED pair",x,kx,y,ky)
        print("soundness: tested",tot,"rejected",bad)
    else:
        s2=[int(x) for x in open('stage2.txt').read().split()]
        s5=[n for n in s2 if top(n)]
        print("remaining after stage 5:",len(s5))
        for n in s5: print(n,dict(fac(n)))
        open('stage5.txt','w').write("\n".join(map(str,s5)))
