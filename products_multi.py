"""Kourovka 20.52: direct products of 2, 3 or 4 non-abelian odd-order groups.
Pool of (order, k) pairs: nk_table.txt, nk_big.txt (if present), and the N x| C3 family.
Usage: products_multi.py j"""
import sys, os, numpy as np
from sympy import factorint
j=int(sys.argv[1]); T=16*2**j; LIM=27*T//16; SUB=LIM//21
def loesch(n): return all(e%2==0 for p,e in factorint(n).items() if p%3==2)
pool={}
for f in ('nk_table.txt','nk_big.txt'):
    if os.path.exists(f):
        for l in open(f):
            p=l.split()
            if len(p)==3: pool.setdefault((int(p[0]),int(p[1])),f"SmallGroup({p[0]},{p[2]})")
if os.path.exists('nk_fibre.txt'):
    for l in open('nk_fibre.txt'):
        p=l.split(' ',2); pool.setdefault((int(p[0]),int(p[1])),p[2].strip())
for n in range(7,SUB//3+1,2):
    if n%3 and loesch(n): pool.setdefault((3*n,(n+8)//3),f"[N abelian of order {n}, fixed-point-free] x| C3")
    if n%3==0 and n>3 and loesch(n//3): pool.setdefault((3*n,(n+24)//3),f"[N abelian of order {n}, 3 fixed points] x| C3")
base=sorted(pool); print("pool:",len(base),"pairs; target",T,"order range",T+1,"..",LIM)
# single groups
for (x,k) in base:
    if x-k==T: print("SINGLE",(x,k),pool[(x,k)])
# partial products of 1, 2, 3 factors with order <= SUB
small=[b for b in base if b[0]<=SUB//21]
part={b:(pool[b],) for b in base if b[0]<=SUB}
two={}
for i,a in enumerate(small):
    for b in small[i:]:
        if a[0]*b[0]<=SUB: two.setdefault((a[0]*b[0],a[1]*b[1]),(pool[a],pool[b]))
three={}
for (x,k),lab in two.items():
    for b in small:
        if x*b[0]<=SUB: three.setdefault((x*b[0],k*b[1]),lab+(pool[b],))
for d in (two,three):
    for kk,v in d.items(): part.setdefault(kk,v)
print("partial products:",len(part))
X=np.array([b[0] for b in base],dtype=np.int64); K=np.array([b[1] for b in base],dtype=np.int64)
hits=[]
for (x,k),lab in part.items():
    v=x*X-k*K
    for b in np.nonzero(v==T)[0]:
        hits.append((x*int(X[b]),k*int(K[b]),lab+(pool[base[b]],)))
seen=set()
for h in sorted(hits):
    key=tuple(sorted(h[2]))
    if key in seen: continue
    seen.add(key); print("HIT order",h[0],"k",h[1],"factors",h[2])
print("distinct hits:",len(seen))
