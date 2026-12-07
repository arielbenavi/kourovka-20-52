import itertools, math
def pq(r):
    p,q=1,-1
    for j in range(r):
        x=2**(3**j); p,q=p*x-q, p+q*x-q
    return p,q
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
W=[[0,-1],[1,-1]]
for r in range(5):
    p,q=pq(r); K=2**(3**r)+1
    assert p*p-p*q+q*q==K
    G=[[p,-q],[q,p-q]]; B=mul([[1,1],[-1,2]],G)
    det=B[0][0]*B[1][1]-B[0][1]*B[1][0]; assert det==3*K
    assert mul(W,B)==mul(B,W)
    print(r,"n=",det,"order",3*det, "predicted k",(det+24)//3, "diff/16", (3*det-(det+24)//3)/16, 2**(3**r-1)==(3*det-(det+24)//3)//16)
    if r<=2:
        # brute force: N = Z^2 / B Z^2 ; canonical reps via HNF-ish: use adj
        n=det; adj=[[B[1][1],-B[0][1]],[-B[1][0],B[0][0]]]
        # v ~ v' iff adj*(v-v') = 0 mod n ; key = adj*v mod n
        def key(v): return ((adj[0][0]*v[0]+adj[0][1]*v[1])%n,(adj[1][0]*v[0]+adj[1][1]*v[1])%n)
        reps={}
        # enumerate box
        a=0
        for v in itertools.product(range(n),repeat=2):
            k=key(v)
            if k not in reps: reps[k]=v
            if len(reps)==n: break
        assert len(reps)==n
        els=list(reps.keys())
        # action of W on keys: key(Wv) ; W commutes with adj(B)? adj B = det * B^-1 commutes with W
        def act(k,i):
            for _ in range(i): k=((-k[1])%n,(k[0]-k[1])%n)
            return k
        fix=sum(1 for k in els if act(k,1)==k)
        # group elements (k,i); class count by orbits
        def gm(a,b): 
            t=act(b[0],a[1]); return (((a[0][0]+t[0])%n,(a[0][1]+t[1])%n),(a[1]+b[1])%3)
        def inv(a):
            t=act(a[0],(3-a[1])%3); return (((-t[0])%n,(-t[1])%n),(3-a[1])%3)
        Gs=[(k,i) for k in els for i in range(3)]
        gens=[(k,0) for k in els[:1]]  # conj by all is heavy; use generators
        # generators: enough N-generators: images of (1,0),(0,1), and (0,1)
        gens=[(key((1,0)),0),(key((0,1)),0),((0,0),1)]
        seen=set(); cls=0
        for g in Gs:
            if g in seen: continue
            cls+=1; st=[g]; seen.add(g)
            while st:
                h=st.pop()
                for s in gens:
                    c=gm(gm(s,h),inv(s))
                    if c not in seen: seen.add(c); st.append(c)
        print("   brute: fix",fix,"k",cls,"|G|-k",3*n-cls, 16*2**(3**r-1))
