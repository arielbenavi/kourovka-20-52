# Kourovka 20.52: working notes

Problem (D. MacHale): for every integer m > 0, is there a finite non-abelian group G of odd order
with |G| - k(G) = 16m? Here k(G) is the number of conjugacy classes.

Status: open. These notes record a partial exploration. Nothing here is a solution, and I have
not checked the literature for the formula below. Treat it as probably known.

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

## 5. Infinitely many powers of two (proved)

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
in a range such as 262,145..442,368. I can do neither here. The problem stays open.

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
- The problem asks for every m, so it stays open. Finite searches cannot close it.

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
