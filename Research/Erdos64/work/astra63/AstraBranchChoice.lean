import Mathlib.Combinatorics.Hall.Finite

/-!
Keeping the middle vertices fixed, restrict the branch type to a minimal
subset still covering every middle at least twice.
-/
namespace Erdos64
open Finset
open scoped Classical

variable {A B : Type*} [Fintype A] [Fintype B]

theorem branchSubset (R : A → B → Prop)
    (hm : ∀ b, 2 ≤ (univ.filter (fun a => R a b)).card ∧
               (univ.filter (fun a => R a b)).card ≤ 3)
    (hd : ∀ a, 4 ≤ (univ.filter (fun b => R a b)).card)
    (hp : 0 < Fintype.card A) :
    ∃ S : Finset A, 0 < S.card ∧
      (∀ b, 2 ≤ (S.filter (fun a => R a b)).card ∧
            (S.filter (fun a => R a b)).card ≤ 3) ∧
      (∀ a ∈ S, ∃ b, R a b ∧ (S.filter (fun a' => R a' b)).card = 2) := by
  classical
  let ok (S : Finset A) := ∀ b, 2 ≤ (S.filter (fun a => R a b)).card
  have existsSize : ∃ k : ℕ, ∃ S : Finset A, S.card = k ∧ ok S :=
    ⟨_,univ,rfl,fun b => (hm b).1⟩
  obtain ⟨S,eqS,lower⟩ := Nat.find_spec existsSize
  have positive : 0 < S.card := by
    obtain ⟨a⟩ := Fintype.card_pos_iff.mp hp
    have ha := hd a
    obtain ⟨b,_⟩ := Finset.card_pos.mp (lt_of_lt_of_le (by decide : 0 < 4) ha)
    have := (lower b).trans (Finset.card_filter_le _ _)
    omega
  refine ⟨S,positive,?_,?_⟩
  · intro b
    refine ⟨lower b, (Finset.card_le_card ?_).trans (hm b).2⟩
    intro a ha
    exact mem_filter.mpr ⟨mem_univ _,(mem_filter.mp ha).2⟩
  · intro a ha
    by_contra fail
    have remain : ok (S.erase a) := by
      intro b
      rw [filter_erase]
      have h := lower b
      by_cases r : R a b
      · have hin : a ∈ S.filter (fun a' => R a' b) := mem_filter.mpr ⟨ha,r⟩
        have ne : (S.filter (fun a' => R a' b)).card ≠ 2 := fun e => fail ⟨b,r,e⟩
        rw [card_erase_of_mem hin]
        omega
      · rw [erase_eq_of_notMem (by simp [r])]
        exact h
    have smaller := Nat.find_min' existsSize ⟨S.erase a,rfl,remain⟩
    have := card_erase_lt_of_mem ha
    omega

omit [Fintype A] in
theorem restrictedCard (S : Finset A) (p : A → Prop) :
    (univ.filter (fun a : ↥S => p a.val)).card = (S.filter p).card := by
  classical
  apply Finset.card_bij (fun a _ => a.val)
  · intro a ha
    exact mem_filter.mpr ⟨a.property,(mem_filter.mp ha).2⟩
  · intro a _ a' _ h
    exact Subtype.ext h
  · intro a ha
    obtain ⟨hs,hp⟩ := mem_filter.mp ha
    exact ⟨⟨a,hs⟩,mem_filter.mpr ⟨mem_univ _,hp⟩,rfl⟩

theorem branchBudget (R : A → B → Prop)
    (hm : ∀ b, 2 ≤ (univ.filter (fun a => R a b)).card ∧
               (univ.filter (fun a => R a b)).card ≤ 3)
    (hd : ∀ a, 4 ≤ (univ.filter (fun b => R a b)).card)
    (hp : 0 < Fintype.card A) :
    ∃ S : Finset A, 0 < S.card ∧
      (∀ b, 2 ≤ (univ.filter (fun a : ↥S => R a.val b)).card ∧
            (univ.filter (fun a : ↥S => R a.val b)).card ≤ 3) ∧
      (∀ a : ↥S, 3 ≤ (univ.filter (fun b => R a.val b)).card ∧
         (univ.filter (fun b => R a.val b ∧
            (univ.filter (fun x : ↥S => R x.val b)).card = 3)).card ≤
         3*((univ.filter (fun b => R a.val b)).card-3)) := by
  classical
  obtain ⟨S,hs,bounds,pair⟩ := branchSubset R hm hd hp
  refine ⟨S,hs,?_,?_⟩
  · intro b
    rw [restrictedCard S (fun a => R a b)]
    exact bounds b
  · intro a
    obtain ⟨b,r,h⟩ := pair a.val a.property
    let D := univ.filter (fun y => R a.val y)
    let T := univ.filter (fun y => R a.val y ∧
      (univ.filter (fun x : ↥S => R x.val y)).card = 3)
    have sub : T ⊆ D := by
      intro y hy
      exact mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hy).2.1⟩
    have strict : T ⊂ D := by
      refine (Finset.ssubset_iff_of_subset sub).mpr ⟨b,mem_filter.mpr ⟨mem_univ _,r⟩,?_⟩
      intro hb
      have he := (mem_filter.mp hb).2.2
      rw [restrictedCard S (fun x => R x b),h] at he
      omega
    have h4 : 4 ≤ D.card := hd a.val
    have ht := Finset.card_lt_card strict
    change 3 ≤ D.card ∧ T.card ≤ 3*(D.card-3)
    omega

#print axioms branchBudget
#print axioms branchSubset
#print axioms restrictedCard
end Erdos64
