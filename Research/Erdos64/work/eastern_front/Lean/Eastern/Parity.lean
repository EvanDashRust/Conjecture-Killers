import Eastern.RouteUniform

/-!
Private-route configurations. Within a local state all selected routes
must coexist. Different states of the same region need not coexist or use
the same matching. Low binary moments replace the independent choice among
pairs. The moment orders add for independent regions.
-/
namespace Eastern.Parity
open Finset SimpleGraph MvPolynomial
open Eastern.RouteBinary
open scoped Classical
noncomputable section

variable {V A S T E J : Type} {k l : ℕ}

/-- A parity certificate of order k for an array of endpoint incidences.
    This includes the empty monomial whenever k is positive. -/
def Moments [Fintype S] (x : S → E → ZMod 2) (k : ℕ) : Prop :=
  ∀ I : Finset E, I.card < k → (∑ s, ∏ i ∈ I, x s i) = 0

def combine (x : S → E → ZMod 2) (y : T → J → ZMod 2) :
    (S × T) → (E ⊕ J) → ZMod 2 := fun s => Sum.elim (x s.1) (y s.2)

theorem Moments.combine [Fintype S] [Fintype T] {x : S → E → ZMod 2}
    {y : T → J → ZMod 2} (hx : Moments x k) (hy : Moments y l) :
    Moments (Parity.combine x y) (k+l) := by
  intro I hi
  have parts : I.toLeft.disjSum I.toRight = I := by
    ext a
    cases a <;> simp
  have eq (s : S) (t : T) :
      (∏ i ∈ I, Parity.combine x y (s,t) i) =
        (∏ i ∈ I.toLeft, x s i) * (∏ j ∈ I.toRight, y t j) := by
    have h := prod_disjSum I.toLeft I.toRight (Parity.combine x y (s,t))
    rw [parts] at h
    exact h
  rw [Fintype.sum_prod_type]
  simp_rw [eq]
  rw [← sum_mul_sum]
  have := card_toLeft_add_card_toRight (u := I)
  by_cases small : I.toLeft.card < k
  · rw [hx _ small,zero_mul]
  rw [hy _ (show I.toRight.card < l by omega),mul_zero]

theorem power (a : ZMod 2) {n : ℕ} (h : n ≠ 0) : a ^ n = a := by
  by_cases ha : a = 0
  · rw [ha,zero_pow h]
  rw [binary _ ha,one_pow]

theorem Moments.cancel [Fintype S] {x : S → E → ZMod 2} (hx : Moments x k)
    (p : MvPolynomial E (ZMod 2)) (deg : p.totalDegree < k) :
    (∑ s, eval (x s) p) = 0 := by
  rw [p.as_sum]
  simp_rw [map_sum]
  rw [sum_comm]
  refine sum_eq_zero fun m hm => ?_
  have bound : m.support.card < k := by
    have low : ∑ _ ∈ m.support, (1 : ℕ) ≤ m.sum (fun _ a => a) :=
      sum_le_sum fun _ h => Nat.pos_of_ne_zero (Finsupp.mem_support_iff.mp h)
    simpa using low.trans_lt ((le_totalDegree hm).trans_lt deg)
  have eq (s : S) : eval (x s) (monomial m (p.coeff m)) =
      p.coeff m * ∏ i ∈ m.support, x s i := by
    rw [eval_monomial]
    congr 1
    exact prod_congr rfl (fun _ h => power _ (Finsupp.mem_support_iff.mp h))
  simp_rw [eq]
  rw [← mul_sum,hx _ bound,mul_zero]


/-- Each nonempty realization must have a nonexceptional terminal of
    degree one or two. Its indicator polynomial is a factor in the product. -/
theorem Moments.bound [Fintype S] {x : S → E → ZMod 2} (hx : Moments x k)
    (z : S) (hz : ∀ e, x z e = 0) (Y : Finset A) (fiber : A → Finset E)
    (cover : ∀ s, s ≠ z → ∃ a ∈ Y,
      (active (x s) (fiber a)).card = 1 ∨ (active (x s) (fiber a)).card = 2) :
    k ≤ 2 * Y.card := by
  let p : MvPolynomial E (ZMod 2) := ∏ a ∈ Y, (1 + test (fiber a))
  have degree : p.totalDegree ≤ 2 * Y.card := by
    apply (totalDegree_finsetProd Y _).trans
    have b := sum_le_card_nsmul Y
      (fun a => (1 + test (fiber a)).totalDegree) 2 fun a _ =>
        (totalDegree_add _ _).trans
          (max_le (by simp) (degTest (fiber a)))
    simpa [Nat.mul_comm] using b
  have one : eval (x z) p = 1 := by
    unfold p
    rw [map_prod]
    refine prod_eq_one fun a _ => ?_
    have ha : active (x z) (fiber a) = ∅ := by simp [active,hz]
    rw [map_add,map_one,evalTest,ha]
    simp
  have vanishes (s : S) (ne : s ≠ z) : eval (x s) p = 0 := by
    obtain ⟨a,ha,lo⟩ := cover s ne
    unfold p
    rw [map_prod]
    apply prod_eq_zero ha
    rw [map_add,map_one,evalTest]
    rcases lo with h|h <;> rw [h] <;> decide
  by_contra! lt
  have h := hx.cancel p (degree.trans_lt lt)
  rw [sum_eq_single z (fun s _ ne => vanishes s ne)
    (fun h => (h (mem_univ z)).elim),one] at h
  exact one_ne_zero h

/-- Uniform dyadic paths at an unrestricted minimum. The type of selected
    edges, their pairing and even their geometric realization may depend on
    the state. Only the counted degrees must agree with the endpoint bits.
    Distinct selected edges within the state have disjoint interiors. -/
theorem budget [Fintype V] [Fintype S] [Fintype A] {G : SimpleGraph V}
    (g : Least G) (d : ℕ) (half : 2*Fintype.card A ≤ Fintype.card V)
    (p : A) (x : S → E → ZMod 2) (z : S) (hz : ∀ e, x z e = 0)
    (fiber : A → Finset E) (hx : Moments x k)
    (realize : ∀ s, s ≠ z → ∃ (I : Type) (_ : Fintype I) (_ : Nonempty I)
      (P : RouteUniform.System G (2^(d+1)) A I),
      ∀ a, P.count a = (active (x s) (fiber a)).card) :
    k ≤ 2*(Fintype.card A-1) := by
  let Y := (univ : Finset A).erase p
  have yc : Y.card = Fintype.card A - 1 := by simp [Y]
  rw [← yc]
  apply hx.bound z hz Y fiber
  intro s ne
  obtain ⟨I, fi, ni, P, eq⟩ := realize s ne
  by_contra h
  refine P.exclude g (d := d) rfl half p fun a ap => ?_
  have ha : a ∈ Y := mem_erase.mpr ⟨ap,mem_univ _⟩
  have no : ¬ ((active (x s) (fiber a)).card = 1 ∨
      (active (x s) (fiber a)).card = 2) := fun hx => h ⟨a,ha,hx⟩
  rw [eq]
  omega

end
end Eastern.Parity

namespace Eastern.Parity

/-- Empty, then the five consecutive pairs on an odd cycle. -/
def pentagon (s : Fin 6) (i : Fin 5) : ZMod 2 :=
  if [0,3,6,12,24,17][s.val]!.testBit i.val then 1 else 0

/-- Empty, all six pairs, and all four endpoints at once. In the last
    state it suffices to realize any one of the three perfect matchings. -/
def quartet (s : Fin 8) (i : Fin 4) : ZMod 2 :=
  if [0,3,5,6,9,10,12,15][s.val]!.testBit i.val then 1 else 0

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2000000 in
theorem pentagon_two : Moments pentagon 2 := by
  unfold Moments
  decide +kernel

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2000000 in
theorem quartet_three : Moments quartet 3 := by
  unfold Moments
  decide +kernel

theorem two_regions : Moments (combine pentagon quartet) 5 :=
  pentagon_two.combine quartet_three

end Eastern.Parity
