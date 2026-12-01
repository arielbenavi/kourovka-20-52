# Partial results for Kourovka 20.52

MacHale asks whether every positive integer $m$ admits a finite non-abelian group $G$ of odd order with $|G|-k(G)=16m$, where $k(G)$ is the number of conjugacy classes. Burnside's theorem guarantees divisibility by 16 for groups of odd order.

The search produced constructions for every positive $m<16384$, but found no group for $m=16384$.

## Theoretical observations

Taking the direct product with a cyclic group of odd order $a$ multiplies $m$ by $a$, reducing the problem to powers of two.

For an abelian group $N$ of odd order $n$ with an automorphism of order 3 having $c$ fixed points, the following formula was derived for $G=N\rtimes C_3$:

$$|G|-k(G)=\frac{8(n-c)}{3}.$$

This gives a construction whenever either $6m+1$ or $2m+1$ can be written as $x^2+xy+y^2$. The formula was checked against explicit conjugacy class counts for 15 groups in Python.

A class-counting formula for fibre products was also derived. A short argument using the semidirect product formula gives solutions for two infinite families: $m=2^{3^r-1}$ and $m=2^{7\cdot3^r-1}$.

I have not searched the literature for these results, and both formulas may already be known. Neither derivation has been reviewed by a group theorist.

## Computational results

* $m=256$: $((C_9\times C_9)\times C_{19})\rtimes C_3$, of order 4617. The search found five groups in the SmallGroups library. It could not check 30 orders missing from the library and skipped order 5103 because it contains 4,034 groups.
* $m=1024$: $(C_3\wr C_3)\times(C_{41}\rtimes C_5)$, of order 16605, with 221 conjugacy classes. This was checked in GAP and independently in Python.

## The case $m=16384$

Any candidate group must have odd order between 262,145 and 442,368.

The search checked at least 115,000 groups in GAP's library, along with additional semidirect products, Heisenberg-type kernels, direct products and fibre products.

No group was found. An estimated 10% of candidate orders are missing from the library, and another 63 orders were skipped because they contained more than 400 groups.

The search therefore does not establish nonexistence.

The scripts, data and derivations are in this repository. Start with [NOTES.md](NOTES.md).

AI disclosure: Used Claude to explore group constructions, derive the formulas, helped write and run the GAP and Python search scripts, and analyze the results.
