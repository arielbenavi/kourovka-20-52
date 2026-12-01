"""Kourovka 20.52: fibre products over C3.
For a group A with a normal subgroup A0 of index 3 put
  c0 = #A-classes inside A0, cn = those whose centralizer lies in A0, c1 = #classes in one other coset.
For G = A x_C3 B (pairs with equal image in C3):
  |G| = |A||B|/3,  c0(G) = c0 c0' + 2 cn cn',  cn(G) = cn cn' + cn c0' + c0 cn',  c1(G) = c1 c1',
  k(G) = c0(G) + 2 c1(G).
Data: fib_table.txt (GAP, every non-abelian library group of odd order <= 21065 with a C3 quotient).
Usage: fibre.py j [3]   (target 16*2^j; '3' also tries triple fibre products)"""
import sys, numpy as np
j=int(sys.argv[1]); T=16*2**j; LIM=27*T//16; triple=len(sys.argv)>2
pool={}
for l in open('fib_table.txt'):
    n,c0,cn,c1,i=map(int,l.split()); pool.setdefault((n,c0,cn,c1),f"SmallGroup({n},{i})")
P=np.array(sorted(pool),dtype=np.int64); N,C0,CN,C1=P.T
print("pool",len(P),"target",T)
hits=[]
def check(n,c0,cn,c1,lab):
    order=n*N//3
    k=c0*C0+2*cn*CN+2*c1*C1
    idx=np.nonzero((order-k==T)&(order<=LIM))[0]
    for b in idx: hits.append((int(order[b]),int(k[b]),lab+(pool[tuple(P[b])],)))
for a in range(len(P)):
    check(*P[a],(pool[tuple(P[a])],))
print("pairs:",len(hits))
if triple:
    part={}
    small=[p for p in P if p[0]*21//3<=3*LIM//21]
    for a in range(len(P)):
        n,c0,cn,c1=P[a]
        m=(n*N//3<=3*LIM//21)&(np.arange(len(P))>=a)
        for b in np.nonzero(m)[0]:
            q=(int(n*N[b]//3),int(c0*C0[b]+2*cn*CN[b]),int(cn*CN[b]+cn*C0[b]+c0*CN[b]),int(c1*C1[b]))
            part.setdefault(q,(pool[tuple(P[a])],pool[tuple(P[b])]))
    print("partial pairs:",len(part))
    for q,lab in part.items(): check(*q,lab)
seen=set()
for h in sorted(hits):
    key=tuple(sorted(h[2]))
    if key in seen: continue
    seen.add(key)
    if len(seen)<=6: print("HIT order",h[0],"k",h[1],h[2])
print("distinct hits:",len(seen))
