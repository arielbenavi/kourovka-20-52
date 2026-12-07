# Partial results for Kourovka 20.52

MacHale asks whether every positive integer $m$ admits a finite non-abelian group $G$ of odd order with $|G|-k(G)=16m$, where $k(G)$ is the number of conjugacy classes. Burnside's theorem guarantees divisibility by 16 for groups of odd order.

Status on 2026-12-06:

* **Formally verified here:** for every $r\ge 0$ there is such a group for $m=2^{3^r-1}$. The Lean 4 proof is in [`lean/`](lean/Kourovka2052/Family.lean). I did not find this family in the literature.
* **Known before this repository:** every $m<16384$ is realised (Ferudun, Oct 2026). My searches found the same independently, but later.
* **Claimed by others:** no group exists for $m=16384$, so the answer to the problem is no (H. Jiao with GPT-6.2 Astra, Nov 2026, not refereed). [NOTES.md](NOTES.md) section 12 re-checks this claim and reaches the same answer: independent code for all but 5 candidate orders, and a reading of the preprint's hand arguments for those 5. The check was done with Claude and is not a peer review.

## The Lean proof

```
theorem kourovka_20_52_family (r : ℕ) :
    ∃ (G : Type) (_ : Group G), Finite G ∧ (∃ a b : G, a * b ≠ b * a) ∧
      Odd (Nat.card G) ∧ Nat.card G = Nat.card (ConjClasses G) + 16 * 2 ^ (3 ^ r - 1)
```

This is the formal-conjectures statement of 20.52 for $m=2^{3^r-1}$. The proof uses no `sorry` and only the axioms `propext`, `Classical.choice`, `Quot.sound`. To check it: `cd lean && lake build` (Lean v4.33.1 with Mathlib).

The group is $G=N\rtimes C_3$ with $N=\mathbb{Z}[\omega]/(\beta)$, $|N|=3(2^{3^r}+1)$, and $C_3$ acting by multiplication by $\omega$. It has order $9(2^{3^r}+1)$ and $2^{3^r}+9$ conjugacy classes.

## Theoretical observations

Taking the direct product with a cyclic group of odd order $a$ multiplies $m$ by $a$, reducing the problem to powers of two.

For an abelian group $N$ of odd order $n$ with an automorphism of order 3 having $c$ fixed points, $G=N\rtimes C_3$ has

$$|G|-k(G)=\frac{8(n-c)}{3}.$$

This gives a construction whenever $6m+1$ or $2m+1$ can be written as $x^2+xy+y^2$. The formula is a special case of a standard class count for a normal subgroup of prime index. It is proved in Lean here (as $3k(G)=n+8c$) and was checked against explicit class counts for 15 groups in Python.

Since $2^{3^r}+1$ is always of the form $x^2+xy+y^2$, this gives $m=2^{3^r-1}$ for every $r$. The same argument gives $m=2^{7\cdot3^r-1}$ (hand proof only).

## Computational results

* $m=256$: $((C_9\times C_9)\times C_{19})\rtimes C_3$, of order 4617.
* $m=1024$: $(C_3\wr C_3)\times(C_{41}\rtimes C_5)$, of order 16605, with 221 conjugacy classes. Checked in GAP and independently in Python.

## The case $m=16384$

Any candidate group has odd order between 262,145 and 442,368. My first searches (about 115,000 library groups and several construction families) found nothing, but could not prove non-existence.

The Jiao preprint claims a proof of non-existence. I re-checked it with Claude, without running the preprint's code (folder [`m16384/`](m16384), NOTES.md section 12): a separately written sieve cuts the 90,112 odd orders in the range to 11, exact GAP enumeration and one hand argument remove 6, and the last 5 are the same 5 orders that the preprint excludes by hand. Claude read those five arguments line by line and reported no gap; a second Claude pass excluded the five orders with its own hand arguments. No mathematician has reviewed this. The check depends on GAP's SmallGroups library and on hand arguments that are not formalised.

## Related work

* S. Buckley, D. MacHale, Irish Math. Soc. Bull. 71 (2013) 13-19: origin of the question.
* Kourovka Notebook, arXiv:1401.0300v51: comment of 2026 on Problem 20.52 (M. Martín Salvador: all odd $m$, and all $m$ with 2 to an odd power).
* Ferudun, doi:10.5281/zenodo.23685552 (Oct 2026): $m=2^j$ for $j\le 13$ and most $j\le 120$.
* H. Jiao, github.com/MortisQAQ/kourovka-20-52 (Nov 2026): claimed non-existence for $m=16384$.

The scripts, data and derivations are in this repository. Start with [NOTES.md](NOTES.md).

AI disclosure: Used Claude to explore group constructions, derive the formulas, write the Lean proof, write and run the GAP and Python scripts, check the literature, and analyze the results.
