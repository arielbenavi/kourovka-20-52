module

public import Mathlib

@[expose] public section

/-!
# Kourovka Notebook, problem 20.52 (D. MacHale): the family `m = 2 ^ (3 ^ r - 1)`

Problem 20.52 asks: is it true that for every integer `m > 0` there is a finite non-abelian group
`G` of odd order with `|G| - k(G) = 16 m`, where `k(G)` is the number of conjugacy classes?

The theorem below is a partial result, not a solution: such a group exists for
`m = 2 ^ (3 ^ r - 1)`, for every natural number `r`.
-/

namespace Kourovka2052

/-- **Kourovka 20.52 holds for `m = 2 ^ (3 ^ r - 1)`**: for every `r` there is a finite
non-abelian group `G` of odd order with `|G| = k(G) + 16 * 2 ^ (3 ^ r - 1)`. -/
theorem kourovka_20_52_family (r : ℕ) :
    ∃ (G : Type) (_ : Group G), Finite G ∧ (∃ a b : G, a * b ≠ b * a) ∧
      Odd (Nat.card G) ∧ Nat.card G = Nat.card (ConjClasses G) + 16 * 2 ^ (3 ^ r - 1) := by
  sorry

end Kourovka2052
