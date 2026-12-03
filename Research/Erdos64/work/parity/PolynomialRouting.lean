import Mathlib.FieldTheory.ChevalleyWarning
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases

namespace BipartitePairing
open MvPolynomial
open scoped BigOperators

abbrev F := ZMod 2

/-- First elementary symmetric polynomial, then first plus second. -/
def stats {A : Type*} [CommSemiring A] : List A → A × A
  | [] => (0,0)
  | x::xs =>
    let t := stats xs
    (x + t.1, x + t.2 + x*t.1)

theorem map_stats {A B : Type*} [CommSemiring A] [CommSemiring B]
    (f : A →+* B) (l : List A) :
    (f (stats l).1, f (stats l).2) = stats (l.map f) := by
  induction l with
  | nil => simp [stats]
  | cons a l ih =>
    simp only [List.map_cons, stats, map_add, map_mul]
    rw [← ih]

theorem stats_deg {I : Type*} (l : List (MvPolynomial I F))
    (h : ∀ p ∈ l, p.totalDegree ≤ 1) :
    (stats l).1.totalDegree ≤ 1 ∧ (stats l).2.totalDegree ≤ 2 := by
  induction l with
  | nil => simp [stats]
  | cons a l ih =>
    obtain ⟨ha,hb⟩ := ih (fun p hp => h _ (List.mem_cons_of_mem _ hp))
    have h₁ := h a (List.mem_cons_self ..)
    have hx := (totalDegree_mul a (stats l).1).trans (Nat.add_le_add h₁ ha)
    exact ⟨(totalDegree_add ..).trans (max_le h₁ ha),
      (totalDegree_add ..).trans (max_le ((totalDegree_add ..).trans (max_le (by omega) hb)) hx)⟩

def weight (l : List F) : Nat := l.count 1

private theorem bitval (x : F) : x=0 ∨ x=1 := by fin_cases x <;> first | exact Or.inl rfl | exact Or.inr rfl
private theorem bit2 : (1+1:F)=0 := by decide

theorem three_small (l : List F) :
    (weight l=0 → stats l=(0,0)) ∧ (weight l=1 → stats l=(1,1)) ∧
    (weight l=2 → stats l=(0,1)) := by
  induction l with
  | nil => simp [weight,stats]
  | cons a l ih =>
    rcases bitval a with rfl|rfl
    · simpa [weight,stats,List.count_cons] using ih
    · have hw : weight ((1:F)::l) = weight l+1 := by simp [weight]
      obtain ⟨h0,h1,h2⟩ := ih
      constructor
      · intro h; omega
      constructor
      · intro h
        simp [stats,h0 (by omega)]
      · intro h
        simp [stats,h1 (by omega),bit2]

theorem no_small_of_quadratic (l : List F) (h : (stats l).2 = 0) :
    weight l=0 ∨ 3≤weight l := by
  have t := three_small l
  by_contra! hn
  rcases (show weight l=1 ∨ weight l=2 by omega) with h1|h2
  · simp [t.2.1 h1] at h
  · simp [t.2.2 h2] at h

theorem no_one_of_linear (l : List F) (h : (stats l).1=0) : weight l≠1 := by
  intro he
  simp [(three_small l).2.1 he] at h

/-- A homogeneous system below the Chevalley-Warning threshold has
another zero besides the all-zero vector. -/
theorem nonzero_common_zero {I V : Type*} [Fintype I] [Fintype V]
    (f : V → MvPolynomial I F) (h : (∑ x, (f x).totalDegree) < Fintype.card I)
    (hz : ∀ x, eval (0 : I → F) (f x) = 0) :
    ∃ z : I → F, z ≠ 0 ∧ ∀ x, eval z (f x)=0 := by
  classical
  by_contra! hn
  let Z := { z : I → F // ∀ x, eval z (f x)=0 }
  let base : Z := ⟨0,hz⟩
  have eq (z : Z) : z=base := by
    apply Subtype.ext
    by_contra hne
    obtain ⟨x,hx⟩ := hn z.val hne
    exact hx (z.property x)
  have one : Fintype.card Z = 1 := Fintype.card_eq_one_iff.mpr ⟨base,eq⟩
  have dv := char_dvd_card_solutions_of_fintype_sum_lt 2 h
  change 2 ∣ Fintype.card Z at dv
  omega

/-- Arbitrarily many incident linear forms at each branch are allowed.
Skip one branch constraint. This includes the one-short cut criterion. -/
theorem polynomial_routing {I V : Type*} [Fintype I] [Fintype V]
    (r : V) (rows : V → List (MvPolynomial I F))
    (linear : ∀ x p, p∈rows x → p.totalDegree≤1)
    (zero : ∀ x p, p∈rows x → eval (0 : I → F) p=0)
    (size : 2*(Fintype.card V-1) < Fintype.card I) :
    ∃ z : I → F, z ≠ 0 ∧ ∀ x, x≠r →
      let d := weight ((rows x).map (eval z))
      d=0 ∨ 3≤d := by
  classical
  let f (x : {x : V // x ≠ r}) := (stats (rows x.val)).2
  have count : Fintype.card {x : V // x ≠ r} = Fintype.card V - 1 := by
    rw [Fintype.card_subtype_compl (fun x : V => x=r),Fintype.card_subtype_eq]
  have sd : (∑ x,(f x).totalDegree) < Fintype.card I := by
    apply lt_of_le_of_lt _ size
    calc
      (∑ x,(f x).totalDegree) ≤ ∑ _ : {x : V // x≠r}, 2 :=
        Finset.sum_le_sum fun x _ => (stats_deg _ (linear x.val)).2
      _ = _ := by simp [count,Nat.mul_comm]
  have z0 (x : {x : V // x≠r}) : eval (0 : I → F) (f x)=0 := by
    have wt : weight ((rows x.val).map (eval (0 : I → F)))=0 := by
      simp only [weight,List.count_eq_zero]
      intro hm
      obtain ⟨p,hp,he⟩ := List.mem_map.mp hm
      change eval (0 : I → F) p = 1 at he
      rw [zero x.val p hp] at he
      exact zero_ne_one he
    have hs := (three_small _).1 wt
    have ht := congrArg Prod.snd (map_stats (eval (0 : I → F)) (rows x.val))
    exact ht.trans (congrArg Prod.snd hs)
  obtain ⟨z,hn,sol⟩ := nonzero_common_zero f sd z0
  refine ⟨z,hn,fun x hx => no_small_of_quadratic _ ?_⟩
  have ht := congrArg Prod.snd (map_stats (eval z) (rows x))
  exact ht.symm.trans (sol ⟨x,hx⟩)

/-- The binary pairing polynomial can keep the distinguished degree even
when the number of input bits is at least twice the number of branches. -/
theorem routing_even_exception {I V : Type*} [Fintype I] [Fintype V]
    (r : V) (rows : V → List (MvPolynomial I F))
    (lin : ∀ x p, p∈rows x → p.totalDegree≤1)
    (zero : ∀ x p, p∈rows x → eval (0 : I → F) p=0)
    (size : 2*Fintype.card V ≤ Fintype.card I) :
    ∃ z : I → F, z≠0 ∧ ∀ x,
      let d := weight ((rows x).map (eval z))
      (d=0 ∨ 2≤d) ∧ (x≠r → d=0 ∨ 3≤d) := by
  classical
  let f (x : V) := if x=r then (stats (rows x)).1 else (stats (rows x)).2
  have sd : (∑ x,(f x).totalDegree) < Fintype.card I := by
    rw [← Finset.sum_erase_add _ _ (Finset.mem_univ r)]
    have exc : (f r).totalDegree ≤ 1 := by simpa [f] using (stats_deg _ (lin r)).1
    have reg : (∑ x ∈ Finset.univ.erase r,(f x).totalDegree) ≤
        (Finset.univ.erase r).card * 2 := by
      apply le_trans (Finset.sum_le_sum (g := fun _ => 2) ?_)
      · simp
      · intro i hi
        simpa [f,(Finset.mem_erase.mp hi).1] using (stats_deg _ (lin i)).2
    rw [Finset.card_erase_of_mem (Finset.mem_univ r),Finset.card_univ] at reg
    have pos := Fintype.card_pos_iff.mpr (⟨r⟩ : Nonempty V)
    omega
  have z0 (x : V) : eval (0 : I → F) (f x)=0 := by
    have wt : weight ((rows x).map (eval (0 : I → F)))=0 := by
      simp only [weight,List.count_eq_zero]
      intro hm
      obtain ⟨p,hp,he⟩ := List.mem_map.mp hm
      change eval (0 : I → F) p = 1 at he
      rw [zero x p hp] at he
      exact zero_ne_one he
    have both := (map_stats (eval (0 : I → F)) (rows x)).trans ((three_small _).1 wt)
    by_cases h : x=r
    · simpa only [f,if_pos h] using congrArg Prod.fst both
    · simpa only [f,if_neg h] using congrArg Prod.snd both
  obtain ⟨z,hn,sol⟩ := nonzero_common_zero f sd z0
  refine ⟨z,hn,fun x => ?_⟩
  have hm := map_stats (eval z) (rows x)
  have hs := sol x
  by_cases hx : x=r
  · simp only [f,if_pos hx] at hs
    have hne := no_one_of_linear _ ((congrArg Prod.fst hm).symm.trans hs)
    exact ⟨by omega,fun h => False.elim (h hx)⟩
  · simp only [f,if_neg hx] at hs
    have hq := no_small_of_quadratic _ ((congrArg Prod.snd hm).symm.trans hs)
    exact ⟨by omega,fun _ => hq⟩

/-- Distinct ports at each middle vertex; the sides need not be regular. -/
structure Triple (V : Type*) where
  a : V
  b : V
  c : V
  ab : a ≠ b
  ac : a ≠ c
  bc : b ≠ c

noncomputable def portForm {Y V : Type*} [DecidableEq V] (row : Y → Triple V) (y : Y) (v : V) :
    MvPolynomial (Y × Bool) F :=
  if v=(row y).a then X (y,false)
  else if v=(row y).b then X (y,true)
  else if v=(row y).c then X (y,false) + X (y,true)
  else 0

theorem port_degree {Y V : Type*} [DecidableEq V] (row : Y → Triple V) (y : Y) (v : V) :
    (portForm row y v).totalDegree ≤ 1 := by
  unfold portForm
  split <;> try simp
  split <;> try simp
  split
  · exact (totalDegree_add ..).trans (by simp)
  · simp

theorem port_zero {Y V : Type*} [DecidableEq V] (row : Y → Triple V) (y : Y) (v : V) :
    eval (0 : Y × Bool → F) (portForm row y v)=0 := by
  unfold portForm
  split_ifs <;> simp only [eval_X, Pi.zero_apply, map_add, map_zero, zero_add]

noncomputable def portRows {Y V : Type*} [DecidableEq V] [Fintype Y] (row : Y → Triple V) (v : V) :
    List (MvPolynomial (Y × Bool) F) :=
  Finset.univ.toList.map fun y => portForm row y v

theorem triple_routing {Y V : Type*} [DecidableEq V] [Fintype Y] [Fintype V]
    (row : Y → Triple V) (r : V) (size : Fintype.card V ≤ Fintype.card Y) :
    ∃ z : Y × Bool → F, z ≠ 0 ∧ ∀ x,
      let d := weight ((portRows row x).map (eval z))
      (d=0 ∨ 2≤d) ∧ (x≠r → d=0 ∨ 3≤d) := by
  apply routing_even_exception r
  · intro x p hp
    obtain ⟨y,_,rfl⟩ := List.mem_map.mp hp
    exact port_degree .. 
  · intro x p hp
    obtain ⟨y,_,rfl⟩ := List.mem_map.mp hp
    exact port_zero ..
  · simp only [Fintype.card_prod,Fintype.card_bool]
    omega

#print axioms polynomial_routing
#print axioms triple_routing
end BipartitePairing

