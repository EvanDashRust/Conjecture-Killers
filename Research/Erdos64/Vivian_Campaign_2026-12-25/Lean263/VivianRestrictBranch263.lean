import VivianTripleThinning
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]
variable (R : A→B→Prop)

noncomputable def retainedInc (S : Finset A) (b : B) : Nat :=
  (S.filter (fun a=>R a b)).card

theorem retainedInc_mono {S T : Finset A} (h : S⊆T) (b : B) :
    retainedInc R S b≤retainedInc R T b := by
  unfold retainedInc
  apply Finset.card_le_card
  intro a ha
  exact Finset.mem_filter.mpr ⟨h (Finset.mem_filter.mp ha).1,(Finset.mem_filter.mp ha).2⟩

theorem retainedInc_subtype (S : Finset A) (b : B) :
    middleInc (fun a:S=>fun b=>R a.val b) b=retainedInc R S b := by
  classical
  rw [middleInc_eq_card]
  unfold retainedInc
  apply Finset.card_bij (fun a _=>a.val)
  · intro a ha
    exact Finset.mem_filter.mpr ⟨a.property,(Finset.mem_filter.mp ha).2⟩
  · intro a ha a' ha' h
    exact Subtype.ext h
  · intro a ha
    exact ⟨⟨a,(Finset.mem_filter.mp ha).1⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp ha).2⟩,rfl⟩

theorem retained_erase (S : Finset A) (a : A) (b : B) (ha : a∈S) :
    retainedInc R (S.erase a) b=retainedInc R S b-(if R a b then 1 else 0) := by
  classical
  unfold retainedInc
  have hEq : (S.erase a).filter (fun x=>R x b)=(S.filter (fun x=>R x b)).erase a := by
    ext x
    simp only [Finset.mem_filter,Finset.mem_erase]
    tauto
  rw [hEq]
  by_cases h : R a b
  · rw [Finset.card_erase_of_mem (Finset.mem_filter.mpr ⟨ha,h⟩)]
    simp [h]
  · have hn : a∉S.filter (fun x=>R x b) := fun h'=>h (Finset.mem_filter.mp h').2
    rw [Finset.erase_eq_of_notMem hn]
    simp [h]

/-- Restrict the branch family first. Every retained branch has
an incident middle of retained degree exactly two, because removal
of that branch would otherwise preserve the lower bound. -/
theorem minimal_branch_restriction (hmid : ∀b,2≤middleInc R b) :
    ∃S : Finset A,(∀b,2≤retainedInc R S b)∧
      (∀a∈S,∃b:B,R a b∧retainedInc R S b=2) := by
  classical
  let good := fun S : Finset A=>∀b,2≤retainedInc R S b
  have hExists : ∃n:Nat,∃S:Finset A,S.card=n∧good S :=
    ⟨Fintype.card A,Finset.univ,by simp,hmid⟩
  obtain ⟨S,hcard,hS⟩ := Nat.find_spec hExists
  refine ⟨S,hS,?_⟩
  intro a ha
  by_contra h
  push Not at h
  have hg : good (S.erase a) := by
    intro b
    rw [retained_erase R S a b ha]
    by_cases hb:R a b
    · have hne := h b hb
      have h2 := hS b
      simp [hb]
      omega
    · simpa [hb] using hS b
  have hn := Nat.find_min' hExists (show ∃T:Finset A,T.card=(S.erase a).card∧good T from ⟨S.erase a,rfl,hg⟩)
  rw [←hcard,Finset.card_erase_of_mem ha] at hn
  have hpos := Finset.card_pos.mpr ⟨a,ha⟩
  omega

/-- The degree-four threshold suffices after restricting branches.
Every retained branch keeps all of its incident middles, and has at
least one double middle, so the Pass 261 local Hall budget holds. -/
theorem four_branch_thinning (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hdeg : ∀a,4≤branchInc R a)
    (hB : Nonempty B) :
    ∃S : Finset A,S.Nonempty∧∃R' : ↥S→B→Prop,
      (∀a b,R' a b→R a.val b)∧(∀b,middleInc R' b=2)∧(∀a,3≤branchInc R' a) := by
  classical
  obtain ⟨S,hS,hDouble⟩ := minimal_branch_restriction R (fun b=>(hmid b).1)
  have hSne : S.Nonempty := by
    obtain ⟨b⟩ := hB
    have hc := hS b
    exact Finset.card_pos.mp (by unfold retainedInc at hc;have := Finset.card_filter_le S (fun a=>R a b);omega)
  let T : S→B→Prop := fun a b=>R a.val b
  have hmidd : ∀b,2≤middleInc T b∧middleInc T b≤3 := by
    intro b
    rw [retainedInc_subtype]
    exact ⟨hS b,(retainedInc_mono R (Finset.subset_univ S) b).trans (hmid b).2⟩
  have hcap : ∀a:S,3≤branchInc T a∧tripleInc T a≤3*(branchInc T a-3) := by
    intro a
    have hd : 4≤branchInc T a := hdeg a.val
    obtain ⟨b,hb,hDouble'⟩ := hDouble a.val a.property
    have h2 : middleInc T b=2 := (retainedInc_subtype R S b).trans hDouble'
    have hsub : (Finset.univ.filter (fun x=>T a x∧middleInc T x=3))⊆
        (Finset.univ.filter (fun x=>T a x)).erase b := by
      intro x hx
      have ⟨_,hax,h3⟩ := Finset.mem_filter.mp hx
      refine Finset.mem_erase.mpr ⟨?_,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hax⟩⟩
      rintro rfl
      omega
    have ht := Finset.card_le_card hsub
    rw [Finset.card_erase_of_mem (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hb⟩)] at ht
    change tripleInc T a≤branchInc T a-1 at ht
    omega
  obtain ⟨R',hR',hp,hd⟩ := triple_thinning T hmidd hcap
  exact ⟨S,hSne,R',hR',hp,hd⟩

/-- Exact physical descent for the stronger four-to-two/three
threshold, valid without independent branch vertices. -/
theorem minimum_forbids_four_three_incidence (G : SimpleGraph V)
    (f : A↪V) (g : B↪V) (hsep : ∀a b,f a≠g b)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hdeg : ∀a,4≤branchInc R a)
    (hpos : 0<Fintype.card A) (hsmall : Fintype.card A<Fintype.card V)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) : False := by
  classical
  have hA : Nonempty A := Fintype.card_pos_iff.mp hpos
  obtain ⟨a⟩ := hA
  have hB : Nonempty B := by
    have h := hdeg a
    have hb : 0<Fintype.card B := by unfold branchInc at h; have := Finset.card_filter_le (Finset.univ : Finset B) (fun b=>R a b);simp at this;omega
    exact Fintype.card_pos_iff.mp hb
  obtain ⟨S,hS,R',hR',hpair,hd⟩ := four_branch_thinning R hmid hdeg hB
  let f' : S↪V := (⟨Subtype.val,Subtype.val_injective⟩ : S↪A).trans f
  have hps : 0<Fintype.card S := by simpa using Finset.card_pos.mpr hS
  have hss : Fintype.card S<Fintype.card V :=
    (Fintype.card_le_of_injective (fun x:S=>x.val) Subtype.val_injective).trans_lt hsmall
  exact minimum_forbids_pair_system G f' g (fun a b=>hsep a.val b)
    R' (fun a b h=>hR a.val b (hR' a b h)) hpair hd hps hss hNo hMin

#print axioms minimum_forbids_four_three_incidence
end VivianPortFlow
