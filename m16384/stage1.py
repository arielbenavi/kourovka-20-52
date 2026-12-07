# Independent re-implementation of the elementary necessary conditions for
# an odd-order group G with |G| - k(G) = R = 2^18.
from fractions import Fraction as F
R=2**18
def factor(n):
    f={}; d=3
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=2
    if n>1: f[n]=f.get(n,0)+1
    return f
def mord(q,p):
    o=1; x=q%p
    while x!=1: x=x*q%p; o+=1
    return o
def main():
    surv=[]; nil=[]
    for n in range(R+1, 27*R//16+1, 2):
        if n%3: continue
        f=factor(n); k=n-R; cp=F(k,n)
        # nilpotent possibility
        if all(e>=3 for e in f.values()):
            b=F(1)
            for p in f: b*=F(p*p+p-1,p**3)
            if cp<=b: nil.append(n)
        ok=False
        for p in f:
            for q in f:
                if p==q: continue
                o=mord(q,p)
                if o<=f[q]:
                    v=q**o
                    if cp<=F(v+p*p-1,p*p*v): ok=True
        if ok: surv.append(n)
    print("nonnilpotent survivors",len(surv),"nilpotent candidates",nil)
    open('stage1.txt','w').write("\n".join(map(str,surv)))
if __name__=="__main__":
    main()
