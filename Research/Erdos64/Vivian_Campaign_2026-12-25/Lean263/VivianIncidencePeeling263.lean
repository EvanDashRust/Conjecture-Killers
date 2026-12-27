import VivianRestrictBranch263
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]
variable (R : A→B→Prop)

noncomputable def sharedMids (S : Finset A) : Finset B :=
  Finset.univ.filter (fun b=>2≤retainedInc R S b)

noncomputable def sharedInc (S : Finset A) (a : A) : Nat :=
  ((sharedMids R S).filter (fun b=>R a b)).card

noncomputable def sharedWeight (S : Finset A) : Nat :=
  ∑b: B,(retainedInc R S b-1)

theorem sharedWeight_erase (S : Finset A) {a : A} (ha : a∈S) :
    sharedWeight R (S.erase a)+sharedInc R S a=sharedWeight R S := by
  classical
  unfold sharedWeight sharedInc sharedMids
  have he : ((Finset.univ.filter (fun b=>2≤retainedInc R S b)).filter (fun b=>R a b))=
      Finset.univ.filter (fun b=>2≤retainedInc R S b∧R a b) := by ext b;simp [and_assoc]
  have hcard : (∑b:B,if 2≤retainedInc R S b∧R a b then (1:Nat) else 0)=(Finset.univ.filter (fun b=>2≤retainedInc R S b∧R a b)).card := Finset.sum_boole (R:=Nat) _ _
  rw [he,←hcard,←Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro b hb
  rw [retained_erase R S a b ha]
  by_cases h:R a b
  · simp [h]
    split_ifs <;> omega
  · simp [h]

/-- Distinct shared middles incident at a must use distinct
other branches. No upper bound on middle degree is needed. -/
theorem sharedInc_le_pred (G : SimpleGraph V)
    (f : A↪V) (g : B↪V) (hsep : ∀a b,f a≠g b)
    (hNo : ¬HasSimpleCycleOfLen G 4)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (S : Finset A) {a : A} (ha : a∈S) :
    sharedInc R S a≤S.card-1 := by
  classical
  let C := (sharedMids R S).filter (fun b=>R a b)
  have hAlt : ∀b:C,∃x∈S.erase a,R x b.val := by
    intro b
    have h2 := (Finset.mem_filter.mp (Finset.mem_filter.mp b.property).1).2
    have hR' := (Finset.mem_filter.mp b.property).2
    have he := retained_erase R S a b.val ha
    have hpos : 0<retainedInc R (S.erase a) b.val := by simp [hR'] at he;omega
    obtain ⟨x,hx⟩ := Finset.card_pos.mp hpos
    exact ⟨x,(Finset.mem_filter.mp hx).1,(Finset.mem_filter.mp hx).2⟩
  let F : C→(S.erase a) := fun b=>⟨Classical.choose (hAlt b),(Classical.choose_spec (hAlt b)).1⟩
  have hInj : Function.Injective F := by
    intro b b' h
    have hEq : Classical.choose (hAlt b)=Classical.choose (hAlt b') := congrArg Subtype.val h
    have h1 := Classical.choose_spec (hAlt b)
    have h2 := Classical.choose_spec (hAlt b')
    apply Subtype.ext
    exact pair_middle_unique R G f g hsep hNo hR a _ b.val b'.val
      ((Finset.mem_erase.mp h1.1).1.symm) (Finset.mem_filter.mp b.property).2 h1.2
      (Finset.mem_filter.mp b'.property).2 (by rw [hEq];exact h2.2)
  have h := Finset.card_le_card_of_injective hInj
  change sharedInc R S a≤(S.erase a).card at h
  rwa [Finset.card_erase_of_mem ha] at h

section Physical
variable (G : SimpleGraph V) (f : A↪V) (g : B↪V)
variable (hsep : ∀a b,f a≠g b) (hR : ∀a b,R a b→G.Adj (f a) (g b))
variable (hsmall : Fintype.card A<Fintype.card V)
variable (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
variable (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k))

theorem shared_restrict_middle (S : Finset A) (b : sharedMids R S) :
    middleInc (fun a:S=>fun b:sharedMids R S=>R a.val b.val) b=retainedInc R S b.val := by
  classical
  exact retainedInc_subtype R S b.val

theorem shared_restrict_branch (S : Finset A) (a : S) :
    branchInc (fun a:S=>fun b:sharedMids R S=>R a.val b.val) a=sharedInc R S a.val := by
  classical
  rw [branchInc_eq_card]
  unfold sharedInc
  apply Finset.card_bij (fun b _=>b.val)
  · intro b hb
    exact Finset.mem_filter.mpr ⟨b.property,(Finset.mem_filter.mp hb).2⟩
  · intro b hb b' hb' h
    exact Subtype.ext h
  · intro b hb
    exact ⟨⟨b,(Finset.mem_filter.mp hb).1⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp hb).2⟩,rfl⟩

include G f g hsep hR hsmall hNo hMin in
theorem shared_peel_three (hcap : ∀b,middleInc R b≤3)
    (S : Finset A) (hS : S.Nonempty) : ∃a∈S,sharedInc R S a≤3 := by
  classical
  by_contra h
  push Not at h
  let T := sharedMids R S
  let RR : S→T→Prop := fun a b=>R a.val b.val
  let f' : S↪V := (⟨Subtype.val,Subtype.val_injective⟩ : S↪A).trans f
  let g' : T↪V := (⟨Subtype.val,Subtype.val_injective⟩ : T↪B).trans g
  have hmidd : ∀b:T,2≤middleInc RR b∧middleInc RR b≤3 := by
    intro b
    rw [show middleInc RR b=retainedInc R S b.val from shared_restrict_middle R S b]
    exact ⟨(Finset.mem_filter.mp b.property).2,(retainedInc_mono R (Finset.subset_univ S) b.val).trans (hcap b.val)⟩
  have hd : ∀a:S,4≤branchInc RR a := by
    intro a
    have hh := h a.val a.property
    rw [show branchInc RR a=sharedInc R S a.val from shared_restrict_branch R S a]
    omega
  have hp : 0<Fintype.card S := by simpa using Finset.card_pos.mpr hS
  have hs : Fintype.card S<Fintype.card V :=
    (Fintype.card_le_of_injective (fun x:S=>x.val) Subtype.val_injective).trans_lt hsmall
  exact minimum_forbids_four_three_incidence RR G f' g' (fun a b=>hsep a.val b.val)
    (fun a b hh=>hR a.val b.val hh) hmidd hd hp hs hNo hMin

include G f g hsep hR hsmall hNo hMin in
theorem shared_peel_two (hcap : ∀b,middleInc R b≤2)
    (S : Finset A) (hS : S.Nonempty) : ∃a∈S,sharedInc R S a≤2 := by
  classical
  by_contra h
  push Not at h
  let T := sharedMids R S
  let RR : S→T→Prop := fun a b=>R a.val b.val
  let f' : S↪V := (⟨Subtype.val,Subtype.val_injective⟩ : S↪A).trans f
  let g' : T↪V := (⟨Subtype.val,Subtype.val_injective⟩ : T↪B).trans g
  have hpair : ∀b:T,middleInc RR b=2 := by
    intro b
    rw [show middleInc RR b=retainedInc R S b.val from shared_restrict_middle R S b]
    have h1 := (Finset.mem_filter.mp b.property).2
    have h2 := (retainedInc_mono R (Finset.subset_univ S) b.val).trans (hcap b.val)
    omega
  have hd : ∀a:S,3≤branchInc RR a := by
    intro a
    have hh := h a.val a.property
    rw [show branchInc RR a=sharedInc R S a.val from shared_restrict_branch R S a]
    omega
  have hp : 0<Fintype.card S := by simpa using Finset.card_pos.mpr hS
  have hs : Fintype.card S<Fintype.card V :=
    (Fintype.card_le_of_injective (fun x:S=>x.val) Subtype.val_injective).trans_lt hsmall
  exact minimum_forbids_pair_system G f' g' (fun a b=>hsep a.val b.val)
    RR (fun a b hh=>hR a.val b.val hh) hpair hd hp hs hNo hMin

include G f g hsep hR hNo in
/-- Explicit finite peeling weight bound, including the square-free
small-order tail. c=2 or 3. -/
theorem sharedWeight_sum_bound (c : Nat)
    (hPeel : ∀S:Finset A,S.Nonempty→∃a∈S,sharedInc R S a≤c) (S : Finset A) :
    sharedWeight R S≤∑j∈Finset.range S.card,min c j := by
  classical
  have h4 : ¬HasSimpleCycleOfLen G 4 := fun h=>hNo ⟨2,by decide,h⟩
  induction S using Finset.strongInduction with
  | H S ih =>
    by_cases hs : S.Nonempty
    · obtain ⟨a,ha,hd⟩ := hPeel S hs
      have hpred := sharedInc_le_pred R G f g hsep h4 hR S ha
      have hrec := ih (S.erase a) (Finset.erase_ssubset ha)
      rw [Finset.card_erase_of_mem ha] at hrec
      have hpos := Finset.card_pos.mpr hs
      have hcount := sharedWeight_erase R S ha
      have hb : sharedInc R S a≤min c (S.card-1) := le_min hd hpred
      have hRange : (∑j∈Finset.range S.card,min c j)=
          (∑j∈Finset.range (S.card-1),min c j)+min c (S.card-1) := by
        conv_lhs => rw [show S.card=S.card-1+1 by omega,Finset.sum_range_succ]
      omega
    · rw [Finset.not_nonempty_iff_eq_empty.mp hs]
      simp [sharedWeight,retainedInc]
end Physical

#print axioms shared_peel_three
#print axioms shared_peel_two
#print axioms sharedWeight_sum_bound
end VivianPortFlow
