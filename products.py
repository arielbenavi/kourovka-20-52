"""Kourovka 20.52: direct products A x B of two non-abelian odd-order groups.
|A x B| - k(A x B) = |A||B| - k(A)k(B).  Sources of (order, k) pairs:
  nk_table.txt  (GAP: every non-abelian odd-order group of order <= 1315)
  family N x| C3, N abelian: order 3n, k = (n + 8c)/3, with c = 1 (n Loeschian, 3 !| n) or c = 3 (n = 3L, L Loeschian).
Usage: products.py j1 j2 ...   (targets 16 * 2^j)"""
import sys, numpy as np
from sympy import factorint
def loesch(n): return all(e%2==0 for p,e in factorint(n).items() if p%3==2)
pairs={}
for l in open('nk_table.txt'):
    n,k,i=map(int,l.split()); pairs.setdefault((n,k),f"SmallGroup({n},{i})")
J=[int(x) for x in sys.argv[1:]]
T=max(16*2**j for j in J); lim=27*T//16//21
for n in range(7,lim//3+1,2):
    if n%3 and loesch(n): pairs.setdefault((3*n,(n+8)//3),f"Z[w]/I(n={n}) x| C3 (c=1)")
    if n%3==0 and n>3 and loesch(n//3): pairs.setdefault((3*n,(n+24)//3),f"N(n={n}) x| C3 (c=3)")
keys=sorted(pairs); X=np.array([k[0] for k in keys],dtype=np.int64); K=np.array([k[1] for k in keys],dtype=np.int64)
print(len(keys),"(order,k) pairs")
for j in J:
    t=16*2**j; found=[]
    for a in range(len(keys)):
        v=X[a]*X[a:]-K[a]*K[a:]
        idx=np.nonzero(v==t)[0]
        for b in idx: found.append((keys[a],pairs[keys[a]],keys[a+b],pairs[keys[a+b]]))
        if len(found)>=3: break
    print("j=",j,"m=",2**j,"->",found[:2] if found else "no product found")
