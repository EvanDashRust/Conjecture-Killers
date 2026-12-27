import VivianIncidencePeeling263
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

theorem sum_min_two (n : Nat) (hn : 2≤n) :
    (∑j∈Finset.range n,min 2 j)=2*n-3 := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases h:2≤n
    · rw [Finset.sum_range_succ,ih h,min_eq_left h]
      omega
    · have he:n=1 := by omega
      subst n
      decide

theorem sum_min_three (n : Nat) (hn : 3≤n) :
    (∑j∈Finset.range n,min 3 j)=3*n-6 := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases h:3≤n
    · rw [Finset.sum_range_succ,ih h,min_eq_left h]
      omega
    · have he:n=2 := by omega
      subst n
      decide

variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]
variable (R : A→B→Prop)
variable (G : SimpleGraph V) (f : A↪V) (g : B↪V)
variable (hsep : ∀a b,f a≠g b) (hR : ∀a b,R a b→G.Adj (f a) (g b))
variable (hsmall : Fintype.card A<Fintype.card V)
variable (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
variable (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k))

include G f g hsep hR hsmall hNo hMin in
/-- Weighted two/three contacts: m2+2*m3≤3|A|-6, for |A|≥3.
This is Mabel's improved four-branch peeling, formally checked. -/
theorem minimum_weighted_shared_bound (hcap : ∀b,middleInc R b≤3)
    (hA : 3≤Fintype.card A) :
    (∑b:B,(middleInc R b-1))≤3*Fintype.card A-6 := by
  have h := sharedWeight_sum_bound R G f g hsep hR hNo 3
    (shared_peel_three R G f g hsep hR hsmall hNo hMin hcap) Finset.univ
  unfold sharedWeight at h
  simp only [Finset.card_univ] at h
  rw [sum_min_three _ hA] at h
  exact h

include G f g hsep hR hsmall hNo hMin in
/-- The unweighted shared-middle bound requires no cap on middle
degree. Pick two neighbors at each shared middle, then peel. -/
theorem minimum_shared_count_bound (hA : 2≤Fintype.card A) :
    (Finset.univ.filter (fun b=>2≤middleInc R b)).card≤2*Fintype.card A-3 := by
  classical
  let C := Finset.univ.filter (fun b=>2≤middleInc R b)
  have hsel : ∀b:C,∃T:Finset A,T⊆Finset.univ.filter (fun a=>R a b.val)∧T.card=2 :=
    fun b=>Finset.exists_subset_card_eq (show 2≤middleInc R b.val from (Finset.mem_filter.mp b.property).2)
  let P : C→Finset A := fun b=>Classical.choose (hsel b)
  let RR : A→C→Prop := fun a b=>a∈P b
  let g' : C↪V := (⟨Subtype.val,Subtype.val_injective⟩ : C↪B).trans g
  have hpair : ∀b:C,middleInc RR b=2 := by
    intro b
    rw [middleInc_eq_card]
    have hEq : (Finset.univ.filter (fun a=>RR a b))=P b := by ext a;simp [RR]
    rw [hEq]
    exact (Classical.choose_spec (hsel b)).2
  have hRR : ∀a b,RR a b→G.Adj (f a) (g' b) := by
    intro a b ha
    exact hR a b.val (Finset.mem_filter.mp ((Classical.choose_spec (hsel b)).1 ha)).2
  have h := sharedWeight_sum_bound RR G f g' (fun a b=>hsep a b.val) hRR hNo 2
    (shared_peel_two RR G f g' (fun a b=>hsep a b.val) hRR hsmall hNo hMin (fun b=>(hpair b).le)) Finset.univ
  unfold sharedWeight at h
  simp only [Finset.card_univ] at h
  rw [sum_min_two _ hA] at h
  have hEq : (∑b:C,(retainedInc RR Finset.univ b-1))=C.card := by
    calc _ = ∑_b:C,1 := Finset.sum_congr rfl (fun b _=>by
          change middleInc RR b-1=1
          rw [hpair])
      _ = C.card := by simp
  rw [hEq] at h
  exact h

#print axioms minimum_weighted_shared_bound
#print axioms minimum_shared_count_bound
end VivianPortFlow
