"""Fibre products over C_q, q an odd prime (same idea as fibre.py):
  |G| = |A||B|/q,  c0(G) = c0 c0' + (q-1) cn cn',  c1(G) = c1 c1',  k(G) = c0(G) + (q-1) c1(G).
Usage: fibre_q.py q j   -- pairs for target 16*2^j; also appends all pairs of order <= 21065 to nk_fibre.txt"""
import sys, numpy as np
q=int(sys.argv[1]); j=int(sys.argv[2]); T=16*2**j; LIM=27*T//16
pool={}
for l in open(f'fib_table_q{q}.txt'):
    n,c0,cn,c1,i=map(int,l.split()); pool.setdefault((n,c0,cn,c1),f"SmallGroup({n},{i})")
P=np.array(sorted(pool),dtype=np.int64); N,C0,CN,C1=P.T
hits=set(); small={}
for a in range(len(P)):
    n,c0,cn,c1=P[a]
    order=n*N//q; k=c0*C0+(q-1)*cn*CN+(q-1)*c1*C1
    for b in np.nonzero((order-k==T)&(np.arange(len(P))>=a))[0]:
        hits.add((int(order[b]),int(k[b]),pool[tuple(P[a])],pool[tuple(P[b])]))
    for b in np.nonzero((order<=21065)&(np.arange(len(P))>=a))[0]:
        small.setdefault((int(order[b]),int(k[b])),f"[{pool[tuple(P[a])]} x_C{q} {pool[tuple(P[b])]}]")
print("q",q,"pool",len(P),"target",T,"hits",len(hits),sorted(hits)[:3])
if '--save' in sys.argv:
    with open('nk_fibre.txt','a') as f:
        for (n,k),la in sorted(small.items()): f.write(f"{n} {k} {la}\n")
    print("saved",len(small))
