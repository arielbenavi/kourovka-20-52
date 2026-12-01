"""Which m = 2^j are realised by G = N x| C3 (N abelian)?  Criterion derived from |G|-k = 8(n-c)/3:
 (A) 6m+1 is Loeschian (x^2+xy+y^2), or (B) 2m+1 is Loeschian.
Loeschian <=> every prime p = 2 mod 3 divides it to an even power."""
from sympy import factorint
import sys
def loesch(n):
    return all(e%2==0 for p,e in factorint(n).items() if p%3==2)
# independent cross-check of the Loeschian test by direct search for small n
def loesch_direct(n):
    x=0
    while x*x<=n:
        y=0
        while x*x+x*y+y*y<=n:
            if x*x+x*y+y*y==n: return True
            y+=1
        x+=1
    return False
assert all(loesch(n)==loesch_direct(n) for n in range(1,3000))
J=int(sys.argv[1]); unc=[]
for j in range(J+1):
    m=2**j; A=loesch(6*m+1); B=loesch(2*m+1)
    if not (A or B): unc.append(j)
    print(j, "A" if A else "-", "B" if B else "-")
print("uncovered j:",unc, " covered:",J+1-len(unc),"of",J+1)
# all m up to 2000 with odd-multiple closure
ok=set()
for m in range(1,2001):
    if loesch(6*m+1) or loesch(2*m+1):
        a=1
        while a*m<=2000: ok.add(a*m); a+=2
miss=[m for m in range(1,2001) if m not in ok]
print("m<=2000 not covered (after odd-multiple closure):",miss)
