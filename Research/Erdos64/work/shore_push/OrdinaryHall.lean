import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Fintype.Card

namespace Erdos64.OrdinaryHall

/-- A balanced bipartite graph with dominating marked classes is strictly Hall
expanding if it admits a matching after every opposite marked deletion. -/
theorem strict_hall_of_marked_deletions
    {X Y : Type*} [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y]
    (N : X → Finset Y) (markedX : X → Prop) (markedY : Y → Prop)
    (balanced : Fintype.card X = Fintype.card Y)
    (fromX : ∀ x, ∃ y ∈ N x, markedY y)
    (fromY : ∀ y, ∃ x, markedX x ∧ y ∈ N x)
    (deletions : ∀ x, markedX x → ∀ y, markedY y →
      ∃ f : X → Y, (∀ i, i ≠ x → f i ∈ N i ∧ f i ≠ y) ∧
        Set.InjOn f {i | i ≠ x})
    (S : Finset X) (hne : S.Nonempty) (hproper : S ≠ Finset.univ) :
    S.card < (S.biUnion N).card := by
  classical
  by_cases hall : S.biUnion N = Finset.univ
  · rw [hall, Finset.card_univ, ← balanced, ← Finset.card_univ]
    exact Finset.card_lt_card (Finset.ssubset_univ_iff.mpr hproper)
  have outside : ¬ ∀ w, w ∈ S.biUnion N := fun h => hall (Finset.eq_univ_of_forall h)
  obtain ⟨w, hw⟩ := Classical.not_forall.mp outside
  obtain ⟨x, hmx, hwx⟩ := fromY w
  have hx : x ∉ S := fun h => hw (Finset.mem_biUnion.mpr ⟨x, h, hwx⟩)
  obtain ⟨i, hi⟩ := hne
  obtain ⟨y, hyi, hmy⟩ := fromX i
  have hy : y ∈ S.biUnion N := Finset.mem_biUnion.mpr ⟨i, hi, hyi⟩
  obtain ⟨f, hf, hinj⟩ := deletions x hmx y hmy
  have avoid : ∀ j ∈ S, j ≠ x := fun j hj h => hx (h ▸ hj)
  have bound : S.card ≤ ((S.biUnion N).erase y).card :=
    Finset.card_le_card_of_injOn f
      (fun j hj => Finset.mem_erase.mpr
        ⟨(hf j (avoid j hj)).2, Finset.mem_biUnion.mpr
          ⟨j, hj, (hf j (avoid j hj)).1⟩⟩)
      (fun j hj k hk h => hinj (avoid j hj) (avoid k hk) h)
  exact lt_of_le_of_lt bound (Finset.card_erase_lt_of_mem hy)

#print axioms strict_hall_of_marked_deletions
end Erdos64.OrdinaryHall
