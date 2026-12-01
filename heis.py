"""G = N x| C3, gcd(|N|,3)=1, N = L x Q:  L abelian with fixed-point-free action (|L| Loeschian),
Q a product of Heisenberg groups p^3 with a C3-action.  Coprime formula:
  k(G) = (k(N) - kappa)/3 + 3*kappa,  kappa = k(C_N(t));  so  9|N| - k(N) - 8*kappa = 3*(|G|-k(G)).
Heisenberg types (order, k, kappa):
  p = 1 mod 3, fixed-point-free:        (p^3, p^2+p-1, 1)
  any p != 3, centre fixed by t:        (p^3, p^2+p-1, p)
Any hit must be verified by explicit construction."""
import sys, itertools
from sympy import primerange, factorint
def loesch(n): return n%3!=0 and all(e%2==0 for p,e in factorint(n).items() if p%3==2)
types=[]
for p in primerange(5,60):
    if p%3==1: types.append((p**3,p*p+p-1,1,f"Heis({p}) fpf"))
    types.append((p**3,p*p+p-1,p,f"Heis({p}) centre fixed"))
def run(j):
    T=16*2**j; R=3*T; out=[]
    nmax=27*T//16//3
    for r in (1,2):
        for combo in itertools.combinations_with_replacement(types,r):
            q=1;kq=1;kap=1
            for (a,b,c,_) in combo: q*=a;kq*=b;kap*=c
            if q>nmax: continue
            num=R+8*kap; den=9*q-kq
            if num%den==0:
                L=num//den
                if L==1 or loesch(L): out.append((j,L,[c[3] for c in combo],3*L*q))
    return out
for j in [int(x) for x in sys.argv[1:]]:
    r=run(j); print(j, r[:3] if r else "-")
