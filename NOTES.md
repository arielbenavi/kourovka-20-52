# Kourovka 20.52: working notes

Problem (D. MacHale): for every integer m > 0, is there a finite non-abelian group G of odd order
with |G| - k(G) = 16m? Here k(G) is the number of conjugacy classes.

Status (2026-12-06): sections 1 to 9 are the original exploration, kept as written. Sections 10 to
12 are newer and change the picture: the family of section 5 is now machine-checked in Lean 4
(section 10); a literature check found earlier and overlapping work (section 11); and a 2026
preprint claims that m = 16384 has no group, which section 12 re-checks independently. Read
sections 6 and 7 with that in mind.

## 1. Reduction to m = 2^j

If G works for m and a is odd, then G x C_a works for a*m, because
|G x C_a| - k(G x C_a) = a(|G| - k(G)). So only powers of two matter.

## 2. Formula for N x| C3 with N abelian

Let N be abelian of odd order n, t an automorphism of order 3, c = |C_N(t)|, G = N x| <t>.

- Classes inside N: (n + 2c)/3 (Burnside count for <t> acting on N).
- Classes in each coset Nt, Nt^2: c. (N acts on Nt with orbits of size |[N,t]| = n/c, and t fixes
  each orbit.)

So k(G) = (n + 2c)/3 + 2c and |G| - k(G) = 8(n - c)/3.

Consequence: m is realised if 6m + 1 or 2m + 1 has the form x^2 + xy + y^2 (take c = 1 or c = 3,
N a quotient of the Eisenstein integers Z[w] with t = multiplication by w).

## 3. Checks

- `verify52.py`: brute-force class counts for 15 explicit groups. All match the formula.
  Includes the order 4617 group ((C9 x C9) x C19) x| C3, which gives m = 256.
- `table52.py`: which m = 2^j the criterion covers. For j <= 70 it covers 57 of 71.
  Uncovered j: 10, 14, 16, 24, 32, 34, 46, 50, 52, 54, 58, 64, 68, 70.
  After the odd-multiple step, every m <= 2000 is covered except m = 1024.
- `search52.py`: N x| H with H abelian (22 choices), gcd(|N|,|H|) = 1. Finds a second m = 256
  group (order 4221). Finds nothing for m = 1024.
- `scan.g`, `skip.g` (GAP 4, SmallGroups library): exhaustive scan. A non-abelian odd-order
  group has k/|G| <= 11/27, so |G| - k = d forces d < |G| <= 27d/16.
  - d = 16: exactly 3 groups (orders 21, 27, 27).
  - d = 4096 (m = 256): 5 groups, including both groups found above.
  - d = 16384 (m = 1024): no group in 5,485 of the 5,632 odd orders in range.
    147 orders are not in the library (all are divisible by a cube; one is 3^9 = 19683).

## 4. m = 1024 is realised (settled)

Section 3 found no group for m = 1024 in the SmallGroups library. The missing piece is a direct
product of two non-abelian groups, which lands in an order the library does not cover:

    G = (C3 wr C3) x (C41 x| C5) = SmallGroup(81,7) x SmallGroup(205,1)
    |G| = 16605,  k(G) = 17 * 13 = 221,  |G| - k(G) = 16384 = 16 * 1024.

Checked twice: `verify_1024.g` (GAP) and an independent brute-force class count in Python.
My earlier guess that m = 1024 might be a counterexample was wrong.

## 5. Infinitely many powers of two with even exponent (proved)

Claim: m = 2^(3^r - 1) is realised for every r >= 0. So is every odd multiple of it.

Proof. Put e = 3^r. If a prime p != 3 divides 2^e + 1, the order of 2 mod p is 2d with d | e and
d > 1 (d = 1 gives p = 3). So 3 | d and p = 1 mod 3. Hence 2^e + 1 = 3^(r+1) * (primes = 1 mod 3),
which has the form x^2 + xy + y^2. With m = 2^(e-1), this is 2m + 1, so section 2 applies.

The same argument shows: if 2^w + 1 has the form x^2+xy+y^2 with w odd, so does 2^(3^r w) + 1.
So w = 7 gives m = 2^(7*3^r - 1) for every r. Checked numerically for r <= 5 (`table52.py` logic).

## 6. Why I cannot prove it for every m

Every family I can write down has |G| and k(G) given by norms from Z[w] (numbers x^2+xy+y^2),
prime powers, or products of those. Asking for |G| - k(G) = 2^s then becomes one of:

- "3 * 2^t + 1 or 2^t + 1 is a norm from Z[w]". True for many t, false for many t, and no known
  method decides it for all t.
- an equation in powers of 2 and 3 only (3-groups, Heisenberg-type groups). Such equations have
  finitely many solutions; I found only d = 16 and d = 64 this way.
- a factorisation condition, for products of two groups, such as
  (10L - 1)(10M - 1) = 5 * 2^(s-2) + 81 with L, M norms. Again luck, case by case.

A full positive answer needs a family with a free parameter that is not a norm condition.
A negative answer needs one m with no group at all, which means classifying all odd-order groups
in a range such as 262,145..442,368. I can do neither here. The problem stays open. (Written before section 12; see there.)

## 7. Where it stands

- Every m < 16384 is realised. (m = a * 2^j with a odd and j <= 13; each such 2^j has a group:
  j = 10 by the product above, the others by the criterion in section 2.)
- m = 16384 (j = 14) is the smallest value for which I have no group. Not settled. Checked so far,
  all with no group found:
  - the criterion of section 2 (98305 and 32769 are not norms);
  - `search52.py` and `search_noncoprime.py` (abelian N, 22 coprime and 5 non-coprime acting groups);
  - `heis.py` (Heisenberg-type kernels with a C3 action);
  - `products_multi.py`: products of 2, 3 or 4 non-abelian groups from a pool of 6,282 (order, k)
    pairs (every library group of odd order up to 21,065, plus the N x| C3 family);
  - an exhaustive scan of every library group of odd order in 262,145..442,368 (`scan_chunk.g`,
    output in `scan_262144_*.txt`): finished, no group. The first 7 workers each report their group
    count; 5 workers were cut off by a shutdown and their tails were rerun, so there is no single
    total. Orders that are not in the library (most orders divisible by a cube) and orders with
    more than 400 groups are not covered, so this does not prove non-existence.
  - fibre products over C3, C5, C7 of two library groups, and over C3 of three (`fibre.py`,
    `fibre_q.py`; formula in section 9). The formula reproduces every group found earlier
    (orders 1161, 4221, 4617, 16605). No group for m = 16384.
  - direct products again, with all fibre products of order <= 21,065 added to the pool
    (`products_multi.py`, 7,215 pairs): no group.
- The problem asks for every m, so it stays open. Finite searches cannot close it. (Written before
  section 12, which reports a claimed negative answer.)

## 8. More files

- `search_noncoprime.py`: N x| H with N abelian (3-part allowed), H in {C3, C9, C3xC3, C27, C3xC9},
  using k(G) = (1/|H|) * sum over (u,s) in H^2 of |N / ((1-u)N + (1-s)N)|. Reproduces both
  m = 256 groups. Finds nothing for m = 1024.
- `table_nk.g`, `nk_table.txt`: (order, k) for all 1,154 non-abelian odd-order groups of order <= 1315.
- `products.py`: direct products of two non-abelian groups. Finds the m = 1024 group.

## 9. Fibre products (formula)

Let A have a normal subgroup A0 of prime index q. Put c0 = number of A-classes inside A0,
cn = number of those whose centralizer lies in A0, c1 = number of classes in one other coset.
For G = A x_Cq B = {(a,b) : a and b have the same image in C_q}:

    |G| = |A||B|/q,   c0(G) = c0 c0' + (q-1) cn cn',   c1(G) = c1 c1',
    cn(G) = cn cn' + cn c0' + c0 cn'  (written for q = 3),   k(G) = c0(G) + (q-1) c1(G).

Reason: C_G(a,b) is the fibre product of C_A(a) and C_B(b). Its order is |C_A(a)||C_B(b)|/q,
unless both centralizers lie in the kernels, when it is |C_A(a)||C_B(b)|. Then count classes
as (1/|G|) * sum of centralizer orders.

Data: `fib_table.txt`, `fib_table_q5.txt`, `fib_table_q7.txt` (GAP, `fib_chunk.g`).

## 10. Lean 4 proof of the family m = 2^(3^r - 1)

`lean/Kourovka2052/Family.lean` proves, with Mathlib and no `sorry`:

    theorem kourovka_20_52_family (r : ℕ) :
        ∃ (G : Type) (_ : Group G), Finite G ∧ (∃ a b : G, a * b ≠ b * a) ∧
          Odd (Nat.card G) ∧ Nat.card G = Nat.card (ConjClasses G) + 16 * 2 ^ (3 ^ r - 1)

This is the statement of Problem 20.52 in google-deepmind/formal-conjectures, restricted to
m = 2^(3^r - 1). Axioms used: `propext`, `Classical.choice`, `Quot.sound` only (checked by
`#guard_msgs` in `lean/Kourovka2052.lean`). Build: `cd lean && lake build` (Lean v4.36.0 with Mathlib
v4.36.0; the proof also builds unchanged on v4.33.1, the formal-conjectures toolchain). `palomar/` holds the same proof in the layout that the
Palomar registry asks for (`Challenge.lean`, `Solution.lean`, `comparator.json`, and a draft
`formalization.yaml`).

The proof has three parts.

1. For any abelian group N with an endomorphism t, t^3 = 1, define G = N x| C3 on the type
   N x ZMod 3. Count commuting pairs: for each of the 9 pairs (i, j) in C3 x C3 the pairs (x, y)
   with (x,i)(y,j) = (y,j)(x,i) number |N|^2 (i = j = 0) or |N| c (the other 8 cases), where c is the
   number of fixed points of t. So 3 k(G) = |N| + 8c. This replaces the orbit count of section 2.
2. N = Z^2 / B Z^2, where B is the integer matrix of multiplication by (1 - w)(p + q w) on
   Z[w] = Z^2. Mathlib gives |N| = |det B| = 3 (p^2 - pq + q^2). The fixed points of w on N are
   the kernel of 1 - w, and N / (1 - w) N = Z^2 / (1 - w) Z^2 has 3 elements, so c = 3.
3. 2^(3^r) + 1 = p^2 - pq + q^2 has an integer solution for every r. Induction: multiply
   p + q w by 2^(3^r) + w, whose norm is x^2 - x + 1 with x = 2^(3^r), and use
   (x + 1)(x^2 - x + 1) = x^3 + 1. This replaces the prime-factor argument of section 5.

Then |G| = 9 (2^(3^r) + 1) and k(G) = 2^(3^r) + 9, so |G| - k(G) = 8 * 2^(3^r).
`lean/check_construction.py` checks the construction by brute force for r = 0, 1, 2 (orders 27,
81, 4617) and the numbers for r = 3, 4.

## 11. Literature (checked 2026-12-06)

- Origin: S. Buckley and D. MacHale, Irish Math. Soc. Bull. 71 (2013) 13-19, Problem 5. They give
  |G| - k(G) = 2^k for 4 <= k <= 12.
- Kourovka Notebook, arXiv:1401.0300v51 (30 Nov 2026), has a 2026 comment on 20.52: a group exists
  for every odd m and for every m in which 2 occurs to an odd power (M. Martín Salvador, github.com/marcosmartinsalvador/conjecture-proofs,
  with a Lean proof of the c = 1 case of the formula in section 2).
- Ferudun (Zenodo, 27 Oct 2026, doi:10.5281/zenodo.23685552): groups for m = 2^j for every j <= 13
  and for j <= 120 except 14, 34, 64. So "every m < 16384 is realised" (section 7) was already
  known before this repository.
- H. Jiao with GPT-6.2 Astra (github.com/MortisQAQ/kourovka-20-52, 28 Nov 2026, not refereed):
  claims that no group exists for m = 16384, so the answer to 20.52 is no. See section 12.
- The formula of section 2 is a special case of the standard class count over a normal subgroup
  of prime index (equation (3) of the Jiao preprint).
- Not found in a one-day search: the infinite family m = 2^(3^r - 1) as a family. The exponent 3^r - 1 is even,
  so it is not covered by the Notebook comment or by the Lean proof of Martín Salvador (which
  covers 2 to an odd power). Ferudun covers r <= 4 one by one.

So what appears to be new here is the family for all r, and its Lean proof. The rest was known.

## 12. m = 16384: independent check of the non-existence claim

Claim (Jiao preprint): no group of odd order has |G| - k(G) = 2^18 = 262144.
I did not run their code. I wrote my own sieve (`m16384/`), tested each rule against real groups,
and checked their five final hand arguments line by line. Result: I get the same answer. This is
a second check by one more AI-assisted pass, not a peer review and not a formal proof.

Write R = 2^18, n = |G|, k = n - R. Then gcd(n, k) = 1, so G has no abelian direct factor.

Step 1 (`stage1.py`). 3 | n (if 3 does not divide |X| then 48 | |X| - k(X)), and
R < n <= 27R/16. If G is nilpotent then n = 273375 = 3^7 5^3 and 29 | k, false. Otherwise some
p-element acts non-trivially on a chief factor of characteristic q, which gives a section
V x| C_p with |V| = v = q^ord_p(q) and so k/n <= (v + p^2 - 1)/(p^2 v). Orders left: 5,738 (the
preprint has the same number).

Step 2 (`stage2.py`, `stage5.py`). Rules, each applied to G and recursively to its subgroups:
- a Sylow p-subgroup is normal if the Sylow congruence or the section test above forces it;
- a normal Sylow C_p with complement H and kernel K of index d: k = k(H) + (p - 1) k(K)/d,
  d | gcd(p - 1, |H|), and d > 1 for G itself;
- a normal Sylow subgroup of order q^2: one free module of size q^2, or two of size q (formulas
  (5), (6) of the preprint);
- H/K cyclic: along a chain of prime-index steps, k(X) = (k(J) + (p^2 - 1) f)/p with
  1 <= f <= k(J) and f = k(J) mod 2p;
- |X| - k(X) = 0 mod 16, k(X)/|X| <= (s^2 + s - 1)/s^3 for non-abelian X with least prime s;
- for a normal abelian Hall subgroup A of G: 9k <= n + 8n/|A|.
Orders left: 11. Soundness test (`python3 stage5.py test`): the rules accept all 16,467 real data
points I have (12,163 (order, k) pairs of real groups, 711 groups with a normal Sylow subgroup of
order q^2, 3,593 pairs K < H with cyclic quotient). 7 of the 97 orders left after the first rules
are in the SmallGroups library; `scan7.g` checks all their groups directly: no group.

Step 3: 6 orders the preprint does not need to treat by hand (its recursion is stronger).
- 262521, 263325, 266511: a normal Sylow C_p (p = 463, 3511, 37) with complement H of order 567,
  75, 7203. `close6.g` runs over every such H in the library and every normal K with cyclic
  quotient: k(H) + (p - 1) k(K)/d never equals k.
- 263655 = 3^5 5 7 31: C_7 and C_31 are normal, H has order 1215. `close6.g`, formula (6), all
  60,423 triples (H, K, L): no hit.
- 263169 = 3^6 19^2: the Sylow 19-subgroup is normal, H has order 729 (504 groups). `close6.g`,
  formulas (5) and (6), 10,852 pairs (H, K) and 565,674 triples (H, K, L): no hit.
- 299475 = 3^2 5^2 11^3: the Sylow 11-subgroup Q is normal. 9(k - a) <= n - a gives
  a = |G/G'| >= 4563. If Q is abelian, a <= 225. If not, a = a(H) |C_{Q/Q'}(H)| >= 4563 forces H
  to act trivially on Q/Q', hence on Q, so G = Q x H and 131 | k. False.

Step 4: the same 5 orders as in the preprint: 264627, 266625, 268119, 269325, 273375. I read the
five arguments in its section 5 and found no gap. Two remarks. For 266625 the argument needs no
computer output: k(P x| H) is one of 783, 319, 207, 127 and k(K) is 261 or 69, and no sum
k(P x| H) + 26 k(K) equals 4481. For 269325 the argument uses two rows from the sieve,
(d, k(H), k(K)) = (3, 431, 1125) for p = 19 and (3, 4283, 1449) for p = 7; my sieve returns exactly
these rows.

Positive controls (`control.g`, `control.out`): with R = 4096 the same GAP code finds the known
groups of order 4617 and 4221, and the Python sieve keeps both orders. Outputs: `close6.out`,
`scan7.out`. To rerun: `python3 stage1.py && python3 stage2.py && python3 stage5.py`, then
`gap -q scan7.g` and `gap -q close6.g` (about 30 minutes).

What this check rests on: the SmallGroups library for orders 75, 567, 729, 1215, 7203 and for the 7
orders of `scan7.g`; the Feit-Thompson theorem; standard character theory (Clifford, Gallagher,
coprime action); and my reading of the hand arguments. None of it is formalised.

If the claim holds, Problem 20.52 has the answer no, with m = 16384 the first failure. The family
of section 10 is not affected: it shows that infinitely many powers of two with even exponent are realised (odd exponents
were already known, section 11).
