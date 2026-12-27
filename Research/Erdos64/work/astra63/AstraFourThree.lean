import AstraBranchChoice
import VivianTripleThinning

/-! Exact finite consequence using the physical lifting and Hall proofs
of Vivian 261. See branch_thinning.md for the pinned inputs.
-/
namespace Erdos64
open Finset SimpleGraph TheoremC VivianPortFlow
open scoped Classical
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]

theorem thinFour (R : A → B → Prop)
    (hm : ∀ b, 2 ≤ middleInc R b ∧ middleInc R b ≤ 3)
    (hd : ∀ a, 4 ≤ branchInc R a)
    (hp : 0 < Fintype.card A) :
    ∃ (S : Finset A) (T : ↥S → B → Prop), 0 < S.card ∧
      (∀ a b, T a b → R a.val b) ∧
      (∀ b, middleInc T b = 2) ∧ (∀ a, 3 ≤ branchInc T a) := by
  classical
  obtain ⟨S,pos,middle,capacity⟩ := branchBudget R hm hd hp
  let U : ↥S → B → Prop := fun a b => R a.val b
  obtain ⟨T,hT,mid,lo⟩ := triple_thinning U middle capacity
  exact ⟨S,T,pos,hT,mid,lo⟩

theorem minimum_forbids_four_three_incidence (G : SimpleGraph V) (f : A ↪ V) (g : B ↪ V)
    (hsep : ∀ a b, f a ≠ g b) (R : A → B → Prop)
    (hR : ∀ a b, R a b → G.Adj (f a) (g b))
    (hm : ∀ b, 2 ≤ middleInc R b ∧ middleInc R b ≤ 3)
    (hd : ∀ a, 4 ≤ branchInc R a)
    (hp : 0 < Fintype.card A) (hs : Fintype.card A < Fintype.card V)
    (hNo : ¬ ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen G (2^k))
    (hMin : ∀ n : ℕ, 0 < n → n < Fintype.card V → ∀ J : SimpleGraph (Fin n),
      (∀ v, 3 ≤ J.degree v) → ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen J (2^k)) : False := by
  classical
  obtain ⟨S,T,hS,sub,twice,deg⟩ := thinFour R hm hd hp
  let f' : ↥S ↪ V := ⟨fun a => f a.val, fun _ _ he => Subtype.ext (f.injective he)⟩
  have lo : 0 < Fintype.card ↥S := by rw [Fintype.card_coe]; exact hS
  have hi : Fintype.card ↥S < Fintype.card V := by
    rw [Fintype.card_coe]
    exact lt_of_le_of_lt (Finset.card_le_univ S) hs
  exact minimum_forbids_pair_system G f' g (fun a b => hsep a.val b)
    T (fun a b hab => hR a.val b (sub a b hab)) twice deg lo hi hNo hMin

#print axioms thinFour
#print axioms minimum_forbids_four_three_incidence
end Erdos64
