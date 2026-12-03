import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Data.Nat.Prime.Basic

namespace ClassTwoSeparation

variable {G : Type*} [Group G]

/-- Heisenberg coordinates with central cross term i*b in the product. -/
def phase (t u c : G) (i j k : ℤ) : G := c ^ k * (u ^ j * t ^ i)

structure Relations (t u c : G) : Prop where
  commutator : c = t * u * t⁻¹ * u⁻¹
  ct : Commute c t
  cu : Commute c u

variable {t u c : G}

private theorem conj_fixes {g x : G} (h : Commute g x) : MulAut.conj g x = x := by
  rw [MulAut.conj_apply, h.eq, mul_assoc, mul_inv_cancel, mul_one]

private theorem conj_tu (r : Relations t u c) : MulAut.conj t u = c * u := by
  rw [MulAut.conj_apply, r.commutator]
  simp [mul_assoc]

private theorem conj_ut (r : Relations t u c) : MulAut.conj u t = c⁻¹ * t := by
  rw [MulAut.conj_apply, r.commutator]
  simp [mul_assoc]

theorem conj_t_phase (r : Relations t u c) (i j k : ℤ) :
    MulAut.conj t (phase t u c i j k) = c^j * phase t u c i j k := by
  simp only [phase, map_mul, map_zpow, conj_fixes r.ct.symm, conj_fixes (Commute.refl t),
    conj_tu r, r.cu.mul_zpow, mul_assoc]
  exact (Commute.zpow_zpow_self c k j).left_comm _

theorem conj_u_phase (r : Relations t u c) (i j k : ℤ) :
    MulAut.conj u (phase t u c i j k) = c^(-i) * phase t u c i j k := by
  simp only [phase, map_mul, map_zpow, conj_fixes r.cu.symm, conj_fixes (Commute.refl u),
    conj_ut r, r.ct.inv_left.mul_zpow, inv_zpow, zpow_neg]
  rw [← (r.cu.zpow_zpow i j).inv_left.left_comm,
    (Commute.zpow_zpow_self c k i).inv_right.left_comm]

private theorem crossing (r : Relations t u c) (i b : ℤ) :
    t^i * u^b = c^(i*b) * (u^b * t^i) := by
  have hu : u * t^i * u⁻¹ = c^(-i) * t^i := by
    simpa [phase, MulAut.conj_apply] using conj_u_phase r i 0 0
  have hu' : u * t^i = c^(-i) * (t^i * u) := by
    simpa [mul_assoc] using congrArg (· * u) hu
  have hs : SemiconjBy (t^i) u (c^i * u) := by
    change t^i * u = (c^i * u) * t^i
    rw [mul_assoc, hu', zpow_neg, mul_inv_cancel_left]
  have h := hs.zpow_right b
  change t^i * u^b = (c^i * u)^b * t^i at h
  rwa [(r.cu.zpow_left i).mul_zpow, ← zpow_mul, mul_assoc] at h

/-- Exact multiplication rule used by the class-two theta phase search. -/
theorem phase_mul (r : Relations t u c) (i j k a b e : ℤ) :
    phase t u c i j k * phase t u c a b e =
      phase t u c (i+a) (j+b) (k+e+i*b) := by
  simp only [phase, zpow_add, mul_assoc]
  rw [(r.ct.zpow_zpow e i).symm.left_comm,
    (r.cu.zpow_zpow e j).symm.left_comm,
    ← mul_assoc (t^i) (u^b) (t^a), crossing r i b, mul_assoc,
    (r.cu.zpow_zpow (i*b) j).symm.left_comm]
  simp only [mul_assoc]

structure Coord where
  x : ℤ
  y : ℤ
  z : ℤ
  deriving DecidableEq, Repr

/-- Right multiplication of phases, in the same order as walking along the arms. -/
def step (s d : Coord) : Coord :=
  ⟨s.x+d.x, s.y+d.y, s.z+d.z+s.x*d.y⟩

def eval (t u c : G) (s : Coord) : G := phase t u c s.x s.y s.z

theorem eval_steps (r : Relations t u c) (s : Coord) (ds : List Coord) :
    eval t u c (ds.foldl step s) = eval t u c s * (ds.map (eval t u c)).prod := by
  induction ds generalizing s with
  | nil => simp
  | cons d ds ih =>
    simp only [List.foldl_cons, List.map_cons, List.prod_cons]
    rw [ih, ← mul_assoc]
    exact congrArg (· * (ds.map (eval t u c)).prod)
      (phase_mul r s.x s.y s.z d.x d.y d.z).symm

theorem horizontal_dvd (r : Relations t u c) {i j k a b e : ℤ}
    (h : phase t u c i j k = phase t u c a b e) :
    (orderOf c : ℤ) ∣ i-a ∧ (orderOf c : ℤ) ∣ j-b := by
  have hi := congrArg (MulAut.conj u) h
  rw [conj_u_phase r, conj_u_phase r, h] at hi
  have hni : c^(-i) = c^(-a) := mul_right_cancel hi
  have hj := congrArg (MulAut.conj t) h
  rw [conj_t_phase r, conj_t_phase r, h] at hj
  exact ⟨orderOf_dvd_sub_iff_zpow_eq_zpow.mpr (by simpa using hni),
    orderOf_dvd_sub_iff_zpow_eq_zpow.mpr (mul_right_cancel hj)⟩

theorem central_dvd {i j k e : ℤ}
    (h : phase t u c i j k = phase t u c i j e) : (orderOf c : ℤ) ∣ k-e :=
  orderOf_dvd_sub_iff_zpow_eq_zpow.mpr (mul_right_cancel h)

private theorem odd_not_dvd_two_pow {q : ℕ} (hq : 1 < q) (odd : Odd q) (n : ℕ) :
    ¬(q : ℤ) ∣ (2 : ℤ)^n := by
  intro h
  have hn : q ∣ 2^n := by exact_mod_cast h
  have := Nat.eq_one_of_dvd_coprimes (odd.coprime_two_right.pow_right n) (dvd_refl q) hn
  omega

/-- Signed power-of-two difference, including both signs of 1 and 2. -/
def SignedDyadic (z : ℤ) : Prop := ∃ n : ℕ, z = (2 : ℤ)^n ∨ z = -(2 : ℤ)^n

theorem signedDyadic_iff_natAbs (z : ℤ) :
    SignedDyadic z ↔ ∃ n : ℕ, z.natAbs = 2^n := by
  constructor
  · rintro ⟨n, h|h⟩ <;> exact ⟨n, by simp [h]⟩
  · rintro ⟨n,h⟩
    refine ⟨n, Int.natAbs_eq_natAbs_iff.mp ?_⟩
    simpa using h

theorem separates (r : Relations t u c) (hq : 1 < orderOf c) (odd : Odd (orderOf c))
    {i j k a b e : ℤ}
    (sep : SignedDyadic (i-a) ∨ SignedDyadic (j-b) ∨
        (i=a ∧ j=b ∧ SignedDyadic (k-e))) :
    phase t u c i j k ≠ phase t u c a b e := by
  intro h
  have kill {z : ℤ} (hz : SignedDyadic z) (hd : (orderOf c : ℤ) ∣ z) : False := by
    obtain ⟨n,eq|eq⟩ := hz
    · exact odd_not_dvd_two_pow hq odd n (eq ▸ hd)
    · apply odd_not_dvd_two_pow hq odd n
      simpa only [eq, dvd_neg] using hd
  obtain ⟨hi,hj⟩ := horizontal_dvd r h
  rcases sep with s|s|⟨rfl,rfl,s⟩
  · exact kill s hi
  · exact kill s hj
  · exact kill s (central_dvd h)

/-- No extra element-order assumptions are needed in an odd finite deck group. -/
theorem separates_of_odd_card [Finite G] (r : Relations t u c)
    (odd : Odd (Nat.card G)) (hc : c ≠ 1) {i j k a b e : ℤ}
    (sep : SignedDyadic (i-a) ∨ SignedDyadic (j-b) ∨
        (i=a ∧ j=b ∧ SignedDyadic (k-e))) :
    phase t u c i j k ≠ phase t u c a b e := by
  have hpos := orderOf_pos c
  have hne : orderOf c ≠ 1 := fun h => hc (orderOf_eq_one_iff.mp h)
  exact separates r (by omega) (Odd.of_dvd_nat odd (orderOf_dvd_natCard c)) sep

#print axioms eval_steps
#print axioms separates_of_odd_card
#print axioms phase_mul
#print axioms horizontal_dvd
#print axioms central_dvd
#print axioms separates
end ClassTwoSeparation
