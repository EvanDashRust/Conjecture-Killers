import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring

/-!
# Elementary Multilinear Chevalley–Warning over `ZMod 2`

Provides a fast, self-contained proof of Chevalley–Warning over `ZMod 2` using
multilinear polynomials represented as lists of monomial supports `Finset (Fin n)`,
together with the quadratic degree indicator `e1 + e2` for `k = 0 ∨ k ≥ 3`.
-/

namespace Clarence
open Finset
open scoped BigOperators

abbrev Poly (n : Nat) := List (Finset (Fin n))

def evalMono {n : Nat} (x : Fin n → ZMod 2) (S : Finset (Fin n)) : ZMod 2 :=
  ∏ i ∈ S, x i

def evalPoly {n : Nat} (x : Fin n → ZMod 2) (P : Poly n) : ZMod 2 :=
  (P.map (evalMono x)).sum

def degLe {n : Nat} (d : Nat) (P : Poly n) : Prop :=
  ∀ S ∈ P, S.card ≤ d

def polyZero {n : Nat} : Poly n := []

def polyOne {n : Nat} : Poly n := [∅]

def polyAdd {n : Nat} (P Q : Poly n) : Poly n := P ++ Q

def polyMul {n : Nat} (P Q : Poly n) : Poly n :=
  P.flatMap (fun S => Q.map (fun T => S ∪ T))

def polyListSum {n : Nat} (L : List (Poly n)) : Poly n :=
  L.foldr polyAdd polyZero

def polyListProd {n : Nat} (L : List (Poly n)) : Poly n :=
  L.foldr polyMul polyOne

theorem zmod2_sq (a : ZMod 2) : a * a = a := by
  fin_cases a
  · show (0 : ZMod 2) * 0 = 0; decide
  · show (1 : ZMod 2) * 1 = 1; decide

theorem zmod2_add_self (a : ZMod 2) : a + a = 0 := by
  fin_cases a
  · show (0 : ZMod 2) + 0 = 0; decide
  · show (1 : ZMod 2) + 1 = 0; decide

theorem zmod2_eq_zero_or_one (a : ZMod 2) : a = 0 ∨ a = 1 := by
  fin_cases a
  · left; rfl
  · right; rfl

theorem zmod2_one_add_eq_ite (a : ZMod 2) : 1 + a = if a = 0 then 1 else 0 := by
  fin_cases a
  · show (1 : ZMod 2) + 0 = if (0 : ZMod 2) = 0 then 1 else 0; decide
  · show (1 : ZMod 2) + 1 = if (1 : ZMod 2) = 0 then 1 else 0; decide

@[simp] theorem evalMono_empty {n : Nat} (x : Fin n → ZMod 2) :
    evalMono x (∅ : Finset (Fin n)) = 1 := by
  simp [evalMono]

theorem evalMono_union {n : Nat} (x : Fin n → ZMod 2) (S T : Finset (Fin n)) :
    evalMono x (S ∪ T) = evalMono x S * evalMono x T := by
  induction S using Finset.induction_on with
  | empty => simp [evalMono_empty]
  | @insert a S ha ih =>
    unfold evalMono at ih ⊢
    rw [Finset.prod_insert ha, mul_assoc, ← ih]
    by_cases hT : a ∈ T
    · have hu : insert a S ∪ T = S ∪ T := by
        ext i
        simp only [Finset.mem_union, Finset.mem_insert]
        constructor
        · rintro ((rfl | hi) | hi)
          · exact Or.inr hT
          · exact Or.inl hi
          · exact Or.inr hi
        · rintro (hi | hi)
          · exact Or.inl (Or.inr hi)
          · exact Or.inr hi
      have hmem : a ∈ S ∪ T := Finset.mem_union_right S hT
      rw [hu, ← Finset.mul_prod_erase (S ∪ T) x hmem, ← mul_assoc, zmod2_sq]
    · have hnot : a ∉ S ∪ T := by simp [ha, hT]
      rw [Finset.insert_union, Finset.prod_insert hnot]

@[simp] theorem evalPoly_polyZero {n : Nat} (x : Fin n → ZMod 2) :
    evalPoly x (polyZero : Poly n) = 0 := by
  simp [evalPoly, polyZero]

@[simp] theorem evalPoly_polyOne {n : Nat} (x : Fin n → ZMod 2) :
    evalPoly x (polyOne : Poly n) = 1 := by
  simp [evalPoly, polyOne, evalMono_empty]

@[simp] theorem evalPoly_polyAdd {n : Nat} (x : Fin n → ZMod 2) (P Q : Poly n) :
    evalPoly x (polyAdd P Q) = evalPoly x P + evalPoly x Q := by
  simp [evalPoly, polyAdd]

private theorem evalPoly_map_union {n : Nat} (x : Fin n → ZMod 2)
    (S : Finset (Fin n)) (Q : Poly n) :
    ((Q.map (fun T => S ∪ T)).map (evalMono x)).sum = evalMono x S * evalPoly x Q := by
  induction Q with
  | nil => simp [evalPoly]
  | cons T qs ihq =>
    simp only [List.map_cons, List.sum_cons, evalMono_union, ihq, evalPoly, mul_add]

theorem evalPoly_polyMul {n : Nat} (x : Fin n → ZMod 2) (P Q : Poly n) :
    evalPoly x (polyMul P Q) = evalPoly x P * evalPoly x Q := by
  induction P with
  | nil => simp [polyMul, evalPoly]
  | cons S rest ih =>
    simp only [polyMul, List.flatMap_cons, List.map_append, List.sum_append,
      List.map_cons, List.sum_cons, evalPoly, add_mul] at ih ⊢
    rw [evalPoly_map_union x S Q, ih]
    rfl

theorem evalPoly_polyListSum {n : Nat} (x : Fin n → ZMod 2) (L : List (Poly n)) :
    evalPoly x (polyListSum L) = (L.map (evalPoly x)).sum := by
  induction L with
  | nil => simp [polyListSum]
  | cons P rest ih =>
    show evalPoly x (polyAdd P (polyListSum rest)) = evalPoly x P + (rest.map (evalPoly x)).sum
    rw [evalPoly_polyAdd, ih]

theorem evalPoly_polyListProd {n : Nat} (x : Fin n → ZMod 2) (L : List (Poly n)) :
    evalPoly x (polyListProd L) = (L.map (evalPoly x)).prod := by
  induction L with
  | nil => simp [polyListProd]
  | cons P rest ih =>
    show evalPoly x (polyMul P (polyListProd rest)) = evalPoly x P * (rest.map (evalPoly x)).prod
    rw [evalPoly_polyMul, ih]

theorem degLe_mono {n d1 d2 : Nat} {P : Poly n} (h : d1 ≤ d2) (hp : degLe d1 P) :
    degLe d2 P :=
  fun S hS => (hp S hS).trans h

theorem degLe_polyZero {n d : Nat} : degLe d (polyZero : Poly n) := by
  intro _ h; cases h

theorem degLe_polyOne {n d : Nat} : degLe d (polyOne : Poly n) := by
  intro S h
  simp [polyOne] at h
  subst h
  simp

theorem degLe_polyAdd {n d : Nat} {P Q : Poly n} (hP : degLe d P) (hQ : degLe d Q) :
    degLe d (polyAdd P Q) := by
  intro S hS
  simp [polyAdd] at hS
  exact hS.elim (hP S) (hQ S)

theorem degLe_polyMul {n d1 d2 : Nat} {P Q : Poly n} (hP : degLe d1 P) (hQ : degLe d2 Q) :
    degLe (d1 + d2) (polyMul P Q) := by
  intro U hU
  simp [polyMul] at hU
  obtain ⟨S, hS, T, hT, rfl⟩ := hU
  exact (Finset.card_union_le S T).trans (Nat.add_le_add (hP S hS) (hQ T hT))

theorem degLe_polyListSum {n d : Nat} {L : List (Poly n)} (h : ∀ P ∈ L, degLe d P) :
    degLe d (polyListSum L) := by
  induction L with
  | nil => exact degLe_polyZero
  | cons P rest ih =>
    exact degLe_polyAdd (h P List.mem_cons_self)
      (ih (fun Q hQ => h Q (List.mem_cons_of_mem _ hQ)))

theorem degLe_polyListProd {n : Nat} {L : List (Poly n)} {ds : List Nat}
    (h : List.Forall₂ (fun d P => degLe d P) ds L) :
    degLe ds.sum (polyListProd L) := by
  induction h with
  | nil => simpa [polyListProd] using degLe_polyOne
  | cons hd _ ih =>
    simp only [List.sum_cons, polyListProd, List.foldr_cons]
    exact degLe_polyMul hd ih

theorem sum_evalMono_eq_zero {n : Nat} (S : Finset (Fin n)) (hS : S ≠ Finset.univ) :
    (∑ x : Fin n → ZMod 2, evalMono x S) = 0 := by
  have ⟨k, hk⟩ : ∃ k : Fin n, k ∉ S := by
    by_contra h
    push Not at h
    apply hS
    ext i
    simp [h i]
  let F0 : Finset (Fin n → ZMod 2) := Finset.univ.filter (fun x => x k = 0)
  let F1 : Finset (Fin n → ZMod 2) := Finset.univ.filter (fun x => x k = 1)
  have hpart : F0 ∪ F1 = Finset.univ := by
    ext x
    simp only [F0, F1, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
    exact zmod2_eq_zero_or_one (x k)
  have hdis : Disjoint F0 F1 := by
    rw [Finset.disjoint_left]
    intro x h0 h1
    have hx0 := (Finset.mem_filter.mp h0).2
    have hx1 := (Finset.mem_filter.mp h1).2
    rw [hx0] at hx1
    exact (by decide : (0 : ZMod 2) ≠ 1) hx1
  have heq : ∑ x ∈ F1, evalMono x S = ∑ x ∈ F0, evalMono x S := by
    symm
    apply Finset.sum_bij (fun x _ => Function.update x k 1)
    · intro x _
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp⟩
    · intro x hx y hy hxy
      ext i
      by_cases hi : i = k
      · subst hi
        rw [(Finset.mem_filter.mp hx).2, (Finset.mem_filter.mp hy).2]
      · have := congrFun hxy i
        simpa [Function.update, hi] using this
    · intro y hy
      refine ⟨Function.update y k 0,
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp⟩, ?_⟩
      ext i
      by_cases hi : i = k
      · subst hi
        rw [Function.update_self, (Finset.mem_filter.mp hy).2]
      · simp [Function.update, hi]
    · intro x _
      unfold evalMono
      apply Finset.prod_congr rfl
      intro i hi
      have hne : i ≠ k := fun h => hk (h ▸ hi)
      simp [Function.update, hne]
  rw [← hpart, Finset.sum_union hdis, heq, zmod2_add_self]

theorem sum_evalPoly_eq_zero_of_deg_lt {n d : Nat} (P : Poly n)
    (hdeg : degLe d P) (hlt : d < n) :
    (∑ x : Fin n → ZMod 2, evalPoly x P) = 0 := by
  induction P with
  | nil => simp [evalPoly]
  | cons S rest ih =>
    have hS : S ≠ Finset.univ := by
      intro h
      have hc := hdeg S List.mem_cons_self
      rw [h, Finset.card_univ, Fintype.card_fin] at hc
      omega
    have hrest : degLe d rest := fun T hT => hdeg T (List.mem_cons_of_mem _ hT)
    have heq : (∑ x : Fin n → ZMod 2, evalPoly x (S :: rest)) =
        (∑ x : Fin n → ZMod 2, evalMono x S) + ∑ x : Fin n → ZMod 2, evalPoly x rest := by
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro x _
      simp [evalPoly]
    rw [heq, sum_evalMono_eq_zero S hS, ih hrest, add_zero]

private theorem sum_map_finRange {m : Nat} (d : Fin m → Nat) :
    ((List.finRange m).map d).sum = ∑ i : Fin m, d i := by
  have hnodup : (List.finRange m).Nodup := List.nodup_finRange m
  have heq : (List.finRange m).toFinset = (Finset.univ : Finset (Fin m)) := by
    ext i; simp
  rw [← List.sum_toFinset d hnodup, heq]

/-- Chevalley–Warning over `ZMod 2`: a system of polynomials with degree sum
strictly less than the number of variables and vanishing at `0` has a nonzero
common zero. -/
theorem chevalley_warning_f2 (n m : Nat) (Q : Fin m → Poly n) (d : Fin m → Nat)
    (hdeg : ∀ i, degLe (d i) (Q i))
    (hlt : (∑ i : Fin m, d i) < n)
    (hzero : ∀ i, evalPoly (fun _ => 0) (Q i) = 0) :
    ∃ x : Fin n → ZMod 2, x ≠ (fun _ => 0) ∧ ∀ i, evalPoly x (Q i) = 0 := by
  by_contra hno
  push Not at hno
  let L := (List.finRange m).map (fun i => polyAdd polyOne (Q i))
  let ds := (List.finRange m).map d
  let P := polyListProd L
  have hForall : List.Forall₂ (fun di Pi => degLe di Pi) ds L := by
    refine List.forall₂_iff_get.mpr ⟨by simp [ds, L], ?_⟩
    intro idx h1 h2
    simp only [ds, L, List.get_eq_getElem, List.getElem_map]
    exact degLe_polyAdd degLe_polyOne (hdeg _)
  have hPdeg : degLe ds.sum P := degLe_polyListProd hForall
  have hds : ds.sum = ∑ i : Fin m, d i := sum_map_finRange d
  rw [hds] at hPdeg
  have hSumZero : (∑ x : Fin n → ZMod 2, evalPoly x P) = 0 :=
    sum_evalPoly_eq_zero_of_deg_lt P hPdeg hlt
  have hEvalZero : evalPoly (fun _ => 0) P = 1 := by
    rw [evalPoly_polyListProd]
    apply List.prod_eq_one
    intro a ha
    simp [L] at ha
    obtain ⟨i, rfl⟩ := ha
    simp [hzero i]
  have hEvalNe : ∀ x : Fin n → ZMod 2, x ≠ (fun _ => 0) → evalPoly x P = 0 := by
    intro x hx
    obtain ⟨i, hi⟩ := hno x hx
    rw [evalPoly_polyListProd]
    apply List.prod_eq_zero
    have hmem : polyAdd polyOne (Q i) ∈ L :=
      List.mem_map.mpr ⟨i, List.mem_finRange i, rfl⟩
    have hmem' : evalPoly x (polyAdd polyOne (Q i)) ∈ L.map (evalPoly x) :=
      List.mem_map.mpr ⟨_, hmem, rfl⟩
    have hval : evalPoly x (polyAdd polyOne (Q i)) = 0 := by
      simp [zmod2_one_add_eq_ite, hi]
    rwa [hval] at hmem'
  have hSumOne : (∑ x : Fin n → ZMod 2, evalPoly x P) = 1 := by
    rw [Finset.sum_eq_single (fun _ => (0 : ZMod 2))]
    · exact hEvalZero
    · intro x _ hx; exact hEvalNe x hx
    · intro h; exact absurd (Finset.mem_univ _) h
  rw [hSumOne] at hSumZero
  exact (by decide : (1 : ZMod 2) ≠ 0) hSumZero

theorem choose2_step_zmod2 (k : Nat) :
    ((k + 1 : Nat) : ZMod 2) + (Nat.choose (k + 1) 2 : ZMod 2) =
      ((k : ZMod 2) + (Nat.choose k 2 : ZMod 2)) + (1 + (k : ZMod 2)) := by
  have hc : Nat.choose (k + 1) 2 = Nat.choose k 1 + Nat.choose k 2 :=
    Nat.choose_succ_succ k 1
  rw [hc, Nat.choose_one_right]
  push_cast
  ring

theorem quad_deg_mod4_zmod2 (k : Nat) :
    (k : ZMod 2) + (Nat.choose k 2 : ZMod 2) =
      ((k % 4 : Nat) : ZMod 2) + (Nat.choose (k % 4) 2 : ZMod 2) := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    by_cases hlt : k < 4
    · rw [Nat.mod_eq_of_lt hlt]
    · have hk : k = (k - 4) + 4 := by omega
      have h4 : (k % 4) = (k - 4) % 4 := by omega
      have hstep : ((k - 4 + 4 : Nat) : ZMod 2) + (Nat.choose (k - 4 + 4) 2 : ZMod 2) =
          ((k - 4 : Nat) : ZMod 2) + (Nat.choose (k - 4) 2 : ZMod 2) := by
        rw [show k - 4 + 4 = (k - 4 + 3) + 1 by omega, choose2_step_zmod2,
            show k - 4 + 3 = (k - 4 + 2) + 1 by omega, choose2_step_zmod2,
            show k - 4 + 2 = (k - 4 + 1) + 1 by omega, choose2_step_zmod2,
            choose2_step_zmod2]
        have h10 : (10 : ZMod 2) = 0 := by decide
        have h5 : (5 : ZMod 2) = 1 := by decide
        push_cast
        ring_nf
        rw [h10, h5]
        ring
      have hih := ih (k - 4) (by omega)
      calc (k : ZMod 2) + (Nat.choose k 2 : ZMod 2)
          = ((k - 4 + 4 : Nat) : ZMod 2) + (Nat.choose (k - 4 + 4) 2 : ZMod 2) := by rw [← hk]
        _ = ((k - 4 : Nat) : ZMod 2) + (Nat.choose (k - 4) 2 : ZMod 2) := hstep
        _ = (((k - 4) % 4 : Nat) : ZMod 2) + (Nat.choose ((k - 4) % 4) 2 : ZMod 2) := hih
        _ = ((k % 4 : Nat) : ZMod 2) + (Nat.choose (k % 4) 2 : ZMod 2) := by rw [← h4]

theorem quad_deg_zero_iff (k : Nat) :
    ((k : ZMod 2) + (Nat.choose k 2 : ZMod 2) = 0) ↔ (k % 4 = 0 ∨ k % 4 = 3) := by
  rw [quad_deg_mod4_zmod2]
  have hr : k % 4 = 0 ∨ k % 4 = 1 ∨ k % 4 = 2 ∨ k % 4 = 3 := by omega
  rcases hr with h | h | h | h <;> rw [h] <;> decide

theorem quad_deg_zero_imp (k : Nat)
    (h : (k : ZMod 2) + (Nat.choose k 2 : ZMod 2) = 0) :
    k = 0 ∨ 3 ≤ k := by
  have := (quad_deg_zero_iff k).mp h
  omega

/-- Linear elementary symmetric polynomial `e1(L) = ∑_{p ∈ L} p`. -/
def polyE1 {n : Nat} (L : List (Poly n)) : Poly n :=
  polyListSum L

/-- Quadratic polynomial `e1(L) + e2(L)` built recursively with degree ≤ 2. -/
def polyE1AddE2 {n : Nat} : List (Poly n) → Poly n
  | [] => polyZero
  | p :: rest => polyAdd (polyE1AddE2 rest) (polyAdd p (polyMul p (polyE1 rest)))

theorem degLe_polyE1 {n : Nat} {L : List (Poly n)} (h : ∀ p ∈ L, degLe 1 p) :
    degLe 1 (polyE1 L) :=
  degLe_polyListSum h

theorem degLe_polyE1AddE2 {n : Nat} {L : List (Poly n)} (h : ∀ p ∈ L, degLe 1 p) :
    degLe 2 (polyE1AddE2 L) := by
  induction L with
  | nil => exact degLe_polyZero
  | cons p rest ih =>
    have hp : degLe 1 p := h p List.mem_cons_self
    have hr : ∀ q ∈ rest, degLe 1 q := fun q hq => h q (List.mem_cons_of_mem _ hq)
    simp only [polyE1AddE2]
    exact degLe_polyAdd (ih hr)
      (degLe_polyAdd (degLe_mono (by omega) hp) (degLe_polyMul hp (degLe_polyE1 hr)))

theorem evalPoly_polyE1_eq_count {n : Nat} (x : Fin n → ZMod 2) (L : List (Poly n)) :
    evalPoly x (polyE1 L) = ((L.map (evalPoly x)).count 1 : ZMod 2) := by
  induction L with
  | nil => simp [polyE1, polyListSum]
  | cons p rest ih =>
    change evalPoly x (polyAdd p (polyE1 rest)) =
      ((evalPoly x p :: rest.map (evalPoly x)).count 1 : ZMod 2)
    rw [evalPoly_polyAdd, ih]
    rcases zmod2_eq_zero_or_one (evalPoly x p) with hp | hp
    · rw [hp, zero_add]
      have hne : (1 : ZMod 2) ≠ 0 := by decide
      rw [List.count_cons_of_ne hne.symm]
    · rw [hp, List.count_cons_self]
      push_cast
      ring

theorem evalPoly_polyE1AddE2 {n : Nat} (x : Fin n → ZMod 2) (L : List (Poly n)) :
    let k := (L.map (evalPoly x)).count 1
    evalPoly x (polyE1AddE2 L) = (k : ZMod 2) + (Nat.choose k 2 : ZMod 2) := by
  induction L with
  | nil => simp [polyE1AddE2]
  | cons p rest ih =>
    simp only [polyE1AddE2, evalPoly_polyAdd, evalPoly_polyMul, List.map_cons]
    rw [ih, evalPoly_polyE1_eq_count]
    rcases zmod2_eq_zero_or_one (evalPoly x p) with hp | hp
    · rw [hp]
      have hne : (1 : ZMod 2) ≠ 0 := by decide
      rw [List.count_cons_of_ne hne.symm]
      simp
    · rw [hp, List.count_cons_self, choose2_step_zmod2]
      ring

theorem evalPoly_polyE1AddE2_zero {n : Nat} (L : List (Poly n))
    (h : ∀ p ∈ L, evalPoly (fun _ => 0) p = 0) :
    evalPoly (fun _ => 0) (polyE1AddE2 L) = 0 := by
  rw [evalPoly_polyE1AddE2]
  have hc : (L.map (evalPoly (fun _ => 0))).count 1 = 0 := by
    rw [List.count_eq_zero]
    intro hm
    obtain ⟨p, hp, he⟩ := List.mem_map.mp hm
    rw [h p hp] at he
    exact (by decide : (0 : ZMod 2) ≠ 1) he
  simp [hc]

#print axioms chevalley_warning_f2
#print axioms quad_deg_zero_iff
#print axioms evalPoly_polyE1AddE2

end Clarence
