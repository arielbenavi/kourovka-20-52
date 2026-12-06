import Mathlib

/-!
# Kourovka 20.52: the family `m = 2 ^ (3 ^ r - 1)`

For every `r` there is a finite non-abelian group `G` of odd order with
`|G| - k(G) = 16 * 2 ^ (3 ^ r - 1)`, where `k(G)` is the number of conjugacy classes.

* Part 1: for an abelian group `N` with an endomorphism `t`, `t ^ 3 = 1`, the group
  `G = N ⋊ C₃` has `3 * k(G) = |N| + 8 * c`, where `c` is the number of fixed points of `t`.
* Part 2: `N = ℤ² / B ℤ²`, where `B` is the matrix of multiplication by `(1 - ω) * (p + q ω)` on
  the Eisenstein integers `ℤ[ω] = ℤ²`, and `p ^ 2 - p * q + q ^ 2 = 2 ^ (3 ^ r) + 1`.
  Then `|N| = 3 * (2 ^ (3 ^ r) + 1)` and `c = 3`.
-/

namespace Kourovka2052

/-! ## Part 1: the semidirect product `N ⋊ C₃` and its class number -/

section General

variable {N : Type*} [AddCommGroup N]

/-- The semidirect product `N ⋊ C₃`, where a generator of `C₃` acts on `N` by `t`. -/
@[nolint unusedArguments]
def Ext (t : AddMonoid.End N) (_ht : t ^ 3 = 1) : Type _ := N × ZMod 3

variable {t : AddMonoid.End N} {ht : t ^ 3 = 1}

theorem pow_val_add (ht : t ^ 3 = 1) (i j : ZMod 3) :
    t ^ (i + j).val = t ^ i.val * t ^ j.val := by
  rw [ZMod.val_add, ← pow_add, ← pow_eq_pow_mod _ ht]

instance : Mul (Ext t ht) := ⟨fun a b => (a.1 + (t ^ a.2.val) b.1, a.2 + b.2)⟩
instance : One (Ext t ht) := ⟨((0, 0) : N × ZMod 3)⟩
instance : Inv (Ext t ht) := ⟨fun a => (-(t ^ (-a.2).val) a.1, -a.2)⟩

instance : Group (Ext t ht) :=
  Group.ofLeftAxioms
    (by
      rintro ⟨x, i⟩ ⟨y, j⟩ ⟨z, k⟩
      refine Prod.ext ?_ (add_assoc i j k)
      change x + (t ^ i.val) y + (t ^ (i + j).val) z = x + (t ^ i.val) (y + (t ^ j.val) z)
      rw [pow_val_add ht, map_add, AddMonoid.End.coe_mul, Function.comp_apply, add_assoc])
    (by
      rintro ⟨x, i⟩
      refine Prod.ext ?_ (zero_add i)
      change 0 + (t ^ (0 : ZMod 3).val) x = x
      simp)
    (by
      rintro ⟨x, i⟩
      refine Prod.ext ?_ (neg_add_cancel i)
      change -(t ^ (-i).val) x + (t ^ (-i).val) x = 0
      simp)

theorem mul_def (a b : Ext t ht) :
    a * b = ((a.1 + (t ^ a.2.val) b.1, a.2 + b.2) : N × ZMod 3) := rfl

instance [Finite N] : Finite (Ext t ht) := inferInstanceAs (Finite (N × ZMod 3))

theorem card_ext : Nat.card (Ext t ht) = Nat.card N * 3 := by
  change Nat.card (N × ZMod 3) = _
  rw [Nat.card_prod, Nat.card_zmod]

/-- Pairs `(x, y)` with `g y = g (h x)` are parametrised by `x` and an element of `ker g`. -/
theorem card_pairs (g h : N →+ N) :
    Nat.card {p : N × N // g p.2 = g (h p.1)} = Nat.card N * Nat.card {x : N // g x = 0} := by
  rw [← Nat.card_prod]
  refine Nat.card_congr
    { toFun := fun p => (p.1.1, ⟨p.1.2 - h p.1.1, by rw [map_sub, p.2, sub_self]⟩)
      invFun := fun p => ⟨(p.1, p.2.1 + h p.1), by simp [p.2.2]⟩
      left_inv := fun p => by simp
      right_inv := fun p => by ext <;> simp }

/-- The same with the roles of the two coordinates exchanged. -/
theorem card_pairs' (g h : N →+ N) :
    Nat.card {p : N × N // g p.1 = g (h p.2)} = Nat.card N * Nat.card {x : N // g x = 0} := by
  rw [← card_pairs g h]
  exact Nat.card_congr ((Equiv.prodComm N N).subtypeEquiv fun p => Iff.rfl)

/-- The commuting pairs of `N ⋊ C₃` with given `C₃`-components. -/
abbrev CommPairs (t : AddMonoid.End N) (ij : ZMod 3 × ZMod 3) : Type _ :=
  {p : N × N // p.1 + (t ^ ij.1.val) p.2 = p.2 + (t ^ ij.2.val) p.1}

theorem fix_iff (ht : t ^ 3 = 1) (x : N) : t (t x) = x ↔ t x = x := by
  have h3 : t (t (t x)) = x := by
    have := DFunLike.congr_fun ht x
    simpa [pow_succ] using this
  constructor
  · intro h
    rw [h] at h3
    exact h3
  · intro h
    rw [h, h]

section Count

variable (t)

private def D1 : N →+ N := AddMonoidHom.id N - (show N →+ N from t)
private def D2 : N →+ N := AddMonoidHom.id N - (show N →+ N from t * t)
private def S1 : N →+ N := AddMonoidHom.id N + (show N →+ N from t)

private theorem D1_apply (x : N) : D1 t x = x - t x := rfl
private theorem D2_apply (x : N) : D2 t x = x - t (t x) := rfl
private theorem S1_apply (x : N) : S1 t x = x + t x := rfl

private theorem iff_of_sub_eq {a b c d : N} (h : a - b = c - d) : a = b ↔ c = d := by
  rw [← sub_eq_zero, h, sub_eq_zero]

private theorem iff_of_sub_eq' {a b c d : N} (h : a - b = d - c) : a = b ↔ c = d := by
  rw [← sub_eq_zero, h, sub_eq_zero, eq_comm]

theorem card_ker_D1 : Nat.card {x : N // D1 t x = 0} = Nat.card {x : N // t x = x} :=
  Nat.card_congr (Equiv.subtypeEquivRight fun x => by
    rw [D1_apply, sub_eq_zero, eq_comm])

theorem card_ker_D2 (ht : t ^ 3 = 1) :
    Nat.card {x : N // D2 t x = 0} = Nat.card {x : N // t x = x} :=
  Nat.card_congr (Equiv.subtypeEquivRight fun x => by
    rw [D2_apply, sub_eq_zero, eq_comm, fix_iff ht])

theorem card_univ_zero : Nat.card {x : N // (0 : N →+ N) x = 0} = Nat.card N :=
  Nat.card_congr (Equiv.subtypeUnivEquiv fun _ => rfl)

theorem two_val : (2 : ZMod 3).val = 2 := rfl

/-- Normalises the commutation condition and closes it with `abel`. -/
local macro "comm_tac" : tactic => `(tactic| (
  simp only [D1_apply, D2_apply, S1_apply, ZMod.val_zero, pow_zero, AddMonoid.End.coe_one, id_eq,
    ZMod.val_one, pow_one, two_val, pow_two, AddMonoid.End.coe_mul, Function.comp_apply,
    AddMonoidHom.zero_apply, AddMonoidHom.id_apply, map_zero, map_add]
  first
    | (refine iff_of_sub_eq ?_; abel; done)
    | (refine iff_of_sub_eq' ?_; abel; done)))

theorem card_commPairs_00 : Nat.card (CommPairs t (0, 0)) = Nat.card N * Nat.card N := by
  have h := card_pairs (0 : N →+ N) 0
  rw [card_univ_zero] at h
  rw [← h]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by simp [add_comm])

theorem card_commPairs_01 :
    Nat.card (CommPairs t (0, 1)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D1, ← card_pairs' (D1 t) 0]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_02 (ht : t ^ 3 = 1) :
    Nat.card (CommPairs t (0, 2)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D2 t ht, ← card_pairs' (D2 t) 0]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_10 :
    Nat.card (CommPairs t (1, 0)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D1, ← card_pairs (D1 t) 0]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_20 (ht : t ^ 3 = 1) :
    Nat.card (CommPairs t (2, 0)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D2 t ht, ← card_pairs (D2 t) 0]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_11 :
    Nat.card (CommPairs t (1, 1)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D1, ← card_pairs (D1 t) (AddMonoidHom.id N)]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_22 (ht : t ^ 3 = 1) :
    Nat.card (CommPairs t (2, 2)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D2 t ht, ← card_pairs (D2 t) (AddMonoidHom.id N)]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_12 :
    Nat.card (CommPairs t (1, 2)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D1, ← card_pairs (D1 t) (S1 t)]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

theorem card_commPairs_21 :
    Nat.card (CommPairs t (2, 1)) = Nat.card N * Nat.card {x : N // t x = x} := by
  rw [← card_ker_D1, ← card_pairs' (D1 t) (S1 t)]
  exact Nat.card_congr (Equiv.subtypeEquivRight fun p => by comm_tac)

end Count

theorem sum_zmod3_sq (f : ZMod 3 × ZMod 3 → ℕ) :
    ∑ ij, f ij = f (0, 0) + f (0, 1) + f (0, 2) + f (1, 0) + f (1, 1) + f (1, 2)
      + f (2, 0) + f (2, 1) + f (2, 2) := by
  rw [Fintype.sum_prod_type]
  change ∑ i : Fin 3, ∑ j : Fin 3, f (i, j) = _
  simp only [Fin.sum_univ_three]
  ring_nf
  rfl

/-- The commuting pairs of `N ⋊ C₃`, sorted by their `C₃`-components. -/
def commEquiv (t : AddMonoid.End N) (ht : t ^ 3 = 1) :
    {p : Ext t ht × Ext t ht // Commute p.1 p.2} ≃ Σ ij : ZMod 3 × ZMod 3, CommPairs t ij where
  toFun p := ⟨(p.1.1.2, p.1.2.2), ⟨(p.1.1.1, p.1.2.1), congrArg Prod.fst p.2⟩⟩
  invFun s := ⟨((s.2.1.1, s.1.1), (s.2.1.2, s.1.2)), Prod.ext s.2.2 (add_comm _ _)⟩
  left_inv _ := rfl
  right_inv _ := rfl

/-- **Class number of `N ⋊ C₃`**: `3 * k(G) = |N| + 8 * c`, with `c` the number of fixed points
of `t` on `N`. -/
theorem three_mul_card_conjClasses [Finite N] (t : AddMonoid.End N) (ht : t ^ 3 = 1) :
    3 * Nat.card (ConjClasses (Ext t ht)) = Nat.card N + 8 * Nat.card {x : N // t x = x} := by
  have key := card_comm_eq_card_conjClasses_mul_card (Ext t ht)
  rw [Nat.card_congr (commEquiv t ht), Nat.card_sigma, sum_zmod3_sq, card_ext,
    card_commPairs_00, card_commPairs_01, card_commPairs_02 t ht, card_commPairs_10,
    card_commPairs_11, card_commPairs_12, card_commPairs_20 t ht, card_commPairs_21,
    card_commPairs_22 t ht] at key
  have hN : 0 < Nat.card N := Nat.card_pos
  have : Nat.card N * (3 * Nat.card (ConjClasses (Ext t ht))) =
      Nat.card N * (Nat.card N + 8 * Nat.card {x : N // t x = x}) := by
    linarith
  exact Nat.eq_of_mul_eq_mul_left hN this

end General

/-! ## Part 2: the lattice quotient `ℤ² / B ℤ²` -/

open Matrix

/-- Multiplication by `ω` on `ℤ[ω] = ℤ²`, where `ω ^ 2 + ω + 1 = 0`. -/
def W : Matrix (Fin 2) (Fin 2) ℤ := !![0, -1; 1, -1]

/-- Multiplication by `p + q ω` on `ℤ[ω] = ℤ²`. -/
def Gam (p q : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![p, -q; q, p - q]

/-- Multiplication by `(1 - ω) * (p + q ω)`. -/
def Bm (p q : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := (1 - W) * Gam p q

theorem W_pow_three : W * W * W = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [W, Matrix.mul_apply, Fin.sum_univ_two]

theorem W_mul_Bm (p q : ℤ) : W * Bm p q = Bm p q * W := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [W, Bm, Gam, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem det_one_sub_W : (1 - W).det = 3 := by
  simp [W, Matrix.det_fin_two]

theorem det_Bm (p q : ℤ) : (Bm p q).det = 3 * (p ^ 2 - p * q + q ^ 2) := by
  rw [Bm, Matrix.det_mul, det_one_sub_W, Gam, Matrix.det_fin_two_of]
  ring

/-- The index of the lattice `A ℤ²` in `ℤ²` is `|det A|`. -/
theorem card_quot_range (A : Matrix (Fin 2) (Fin 2) ℤ) (hA : A.det ≠ 0) :
    Nat.card ((Fin 2 → ℤ) ⧸ LinearMap.range A.mulVecLin) = A.det.natAbs := by
  have inj : Function.Injective A.mulVecLin := by
    rw [injective_iff_map_eq_zero]
    intro v hv
    exact Matrix.eq_zero_of_mulVec_eq_zero hA hv
  have h := Submodule.natAbs_det_equiv (LinearMap.range A.mulVecLin)
    (LinearEquiv.ofInjective A.mulVecLin inj)
  rw [← h]
  congr 1
  rw [← LinearMap.det_toLin' A]
  congr 1

/-- The lattice `B ℤ²`. -/
abbrev L (p q : ℤ) : Submodule ℤ (Fin 2 → ℤ) := LinearMap.range (Bm p q).mulVecLin

theorem L_le_comap (p q : ℤ) : L p q ≤ (L p q).comap W.mulVecLin := by
  rintro _ ⟨v, rfl⟩
  refine ⟨W.mulVecLin v, ?_⟩
  simp only [Matrix.mulVecLin_apply, Matrix.mulVec_mulVec, W_mul_Bm]

/-- The automorphism of `ℤ² / B ℤ²` induced by multiplication by `ω`. -/
def tL (p q : ℤ) : (Fin 2 → ℤ) ⧸ L p q →ₗ[ℤ] (Fin 2 → ℤ) ⧸ L p q :=
  (L p q).mapQ (L p q) W.mulVecLin (L_le_comap p q)

/-- The same map as an additive endomorphism. -/
def tE (p q : ℤ) : AddMonoid.End ((Fin 2 → ℤ) ⧸ L p q) := (tL p q).toAddMonoidHom

theorem tE_pow_three (p q : ℤ) : tE p q ^ 3 = 1 := by
  ext x
  obtain ⟨v, rfl⟩ := Submodule.Quotient.mk_surjective _ x
  simp only [pow_three, AddMonoid.End.coe_mul, Function.comp_apply, AddMonoid.End.coe_one, id_eq]
  change tL p q (tL p q (tL p q (Submodule.Quotient.mk v))) = Submodule.Quotient.mk v
  simp only [tL, Submodule.mapQ_apply, Matrix.mulVecLin_apply, Matrix.mulVec_mulVec]
  rw [← Matrix.mul_assoc, W_pow_three, Matrix.one_mulVec]

variable {p q : ℤ} {K : ℕ}

theorem card_N (h : p ^ 2 - p * q + q ^ 2 = K) (hK : 0 < K) :
    Nat.card ((Fin 2 → ℤ) ⧸ L p q) = 3 * K := by
  rw [card_quot_range _ (by rw [det_Bm, h]; positivity), det_Bm, h]
  norm_cast

theorem range_one_sub_tL (p q : ℤ) :
    LinearMap.range (LinearMap.id - tL p q) =
      (LinearMap.range (1 - W).mulVecLin).map (L p q).mkQ := by
  have h1 : (LinearMap.id - tL p q) ∘ₗ (L p q).mkQ = (L p q).mkQ ∘ₗ (1 - W).mulVecLin := by
    refine LinearMap.ext fun v => ?_
    simp only [LinearMap.comp_apply, LinearMap.sub_apply, LinearMap.id_apply,
      Submodule.mkQ_apply, tL, Submodule.mapQ_apply, Matrix.mulVecLin_apply, Matrix.sub_mulVec,
      Matrix.one_mulVec, Submodule.Quotient.mk_sub]
  rw [← LinearMap.range_comp, ← h1, LinearMap.range_comp_of_range_eq_top]
  exact Submodule.range_mkQ _

theorem L_le (p q : ℤ) : L p q ≤ LinearMap.range (1 - W).mulVecLin := by
  rintro _ ⟨v, rfl⟩
  exact ⟨(Gam p q).mulVecLin v, by simp [Bm]⟩

theorem card_fixed (h : p ^ 2 - p * q + q ^ 2 = K) (hK : 0 < K) :
    Nat.card {x : (Fin 2 → ℤ) ⧸ L p q // tE p q x = x} = 3 := by
  have hn := card_N h hK
  have : Finite ((Fin 2 → ℤ) ⧸ L p q) := Nat.finite_of_card_ne_zero (by omega)
  set D := LinearMap.id - tL p q with hD
  -- the fixed points are the kernel of `1 - t`
  have h1 : Nat.card {x : (Fin 2 → ℤ) ⧸ L p q // tE p q x = x} = Nat.card (LinearMap.ker D) :=
    Nat.card_congr (Equiv.subtypeEquivRight fun x => by
      simp only [hD, LinearMap.mem_ker, LinearMap.sub_apply, LinearMap.id_apply, sub_eq_zero]
      exact eq_comm)
  -- `|ker| * |range| = |N|`
  have h2 := Submodule.card_eq_card_quotient_mul_card (LinearMap.ker D)
  rw [Nat.card_congr D.quotKerEquivRange.toEquiv] at h2
  -- `|range| * 3 = |N|`
  have h3 := Submodule.card_eq_card_quotient_mul_card (LinearMap.range D)
  have h4 : Nat.card (((Fin 2 → ℤ) ⧸ L p q) ⧸ LinearMap.range D) = 3 := by
    rw [hD, range_one_sub_tL,
      Nat.card_congr (Submodule.quotientQuotientEquivQuotient _ _ (L_le p q)).toEquiv,
      card_quot_range _ (by rw [det_one_sub_W]; norm_num), det_one_sub_W]
    rfl
  rw [h4] at h3
  rw [h1]
  have hpos : 0 < Nat.card (LinearMap.range D) := Nat.card_pos
  nlinarith

/-! ## Part 3: the family -/

/-- `2 ^ (3 ^ r) + 1` is a norm from the Eisenstein integers. -/
theorem exists_norm (r : ℕ) : ∃ p q : ℤ, p ^ 2 - p * q + q ^ 2 = (2 ^ 3 ^ r + 1 : ℕ) := by
  induction r with
  | zero => exact ⟨1, -1, by norm_num⟩
  | succ r ih =>
    obtain ⟨p, q, h⟩ := ih
    refine ⟨p * 2 ^ 3 ^ r - q, p + q * 2 ^ 3 ^ r - q, ?_⟩
    push_cast at h ⊢
    rw [pow_succ 3 r, pow_mul]
    linear_combination ((2 : ℤ) ^ 3 ^ r * 2 ^ 3 ^ r - 2 ^ 3 ^ r + 1) * h

/-- **Kourovka 20.52 holds for `m = 2 ^ (3 ^ r - 1)`**: for every `r` there is a finite
non-abelian group `G` of odd order with `|G| = k(G) + 16 * 2 ^ (3 ^ r - 1)`. -/
theorem kourovka_20_52_family (r : ℕ) :
    ∃ (G : Type) (_ : Group G), Finite G ∧ (∃ a b : G, a * b ≠ b * a) ∧
      Odd (Nat.card G) ∧ Nat.card G = Nat.card (ConjClasses G) + 16 * 2 ^ (3 ^ r - 1) := by
  obtain ⟨p, q, h⟩ := exists_norm r
  have hK : 0 < 2 ^ 3 ^ r + 1 := Nat.succ_pos _
  have hn := card_N h hK
  have hc := card_fixed h hK
  have : Finite ((Fin 2 → ℤ) ⧸ L p q) := Nat.finite_of_card_ne_zero (by omega)
  have hk := three_mul_card_conjClasses (tE p q) (tE_pow_three p q)
  rw [hn, hc] at hk
  have hpow : 2 ^ 3 ^ r = 2 * 2 ^ (3 ^ r - 1) := by
    rw [← pow_succ', Nat.sub_add_cancel (Nat.one_le_pow _ _ (by norm_num))]
  refine ⟨Ext (tE p q) (tE_pow_three p q), inferInstance, inferInstance, ?_, ?_, ?_⟩
  · -- not abelian: some `x` is not fixed by `t`
    obtain ⟨x, hx⟩ : ∃ x : (Fin 2 → ℤ) ⧸ L p q, tE p q x ≠ x := by
      by_contra hne
      have hall : ∀ x : (Fin 2 → ℤ) ⧸ L p q, tE p q x = x := fun x => by
        by_contra hx
        exact hne ⟨x, hx⟩
      have h3 : Nat.card {x : (Fin 2 → ℤ) ⧸ L p q // tE p q x = x} =
          Nat.card ((Fin 2 → ℤ) ⧸ L p q) := Nat.card_congr (Equiv.subtypeUnivEquiv hall)
      rw [hc, hn] at h3
      linarith [Nat.one_le_two_pow (n := 3 ^ r)]
    refine ⟨(show Ext (tE p q) (tE_pow_three p q) from (x, 0)),
      (show Ext (tE p q) (tE_pow_three p q) from (0, 1)), fun hab => hx ?_⟩
    have h1 := congrArg Prod.fst hab
    change x + (tE p q ^ 0) 0 = 0 + (tE p q ^ 1) x at h1
    simpa using h1.symm
  · rw [card_ext, hn, hpow]
    exact ⟨9 * 2 ^ (3 ^ r - 1) + 4, by ring⟩
  · rw [card_ext, hn]
    omega

end Kourovka2052
