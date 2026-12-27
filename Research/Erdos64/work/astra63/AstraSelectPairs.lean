import AstraBinary
import VivianTwoDefectPocket263
import VivianTripleThinning

/-! A selection of incidence pairs. The row counts are trimmed to at
most three before entering this lemma. -/
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow
open scoped Classical
set_option maxHeartbeats 1600000

variable {A B : Type*} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
abbrev Edges (N : B → Finset A) := (b : B) × ↥(N b)

omit [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B] in
theorem sameEdge {N : B → Finset A} {e f : Edges N}
    (l : e.1 = f.1) (r : e.2.val = f.2.val) : e = f := by
  rcases e with ⟨b,⟨a,h⟩⟩
  rcases f with ⟨c,⟨d,g⟩⟩
  change b=c at l
  change a=d at r
  subst c d
  rfl

/-- Nonempty active row set. Every active row has two contacts.
Every active column except the chosen p has at least three. -/
theorem selectPairs (N : B → Finset A) (p : A) (cap : ∀ b, (N b).card ≤ 3)
    (excess : Fintype.card B + 2*(Fintype.card A-1) < ∑ b, (N b).card) :
    ∃ (L : Finset B) (T : A → ↥L → Prop), L.Nonempty ∧
      (∀ a b, T a b → a ∈ N b.val) ∧
      (∀ b, middleInc T b=2) ∧
      (∀ a, a ≠ p → branchInc T a ≠ 0 → 3 ≤ branchInc T a) := by
  classical
  have size : Fintype.card (Edges N) = ∑ b, (N b).card := by
    rw [Fintype.card_sigma]
    simp
  obtain ⟨S,⟨e,he⟩,even,degs⟩ := select (E:=Edges N) Sigma.fst
    (fun i => i.2.val) p (by rw [size]; exact excess)
  let L := S.image Sigma.fst
  let T : A → ↥L → Prop := fun a b => ∃ i∈S, i.1=b.val ∧ i.2.val=a
  refine ⟨L,T,⟨e.1,mem_image_of_mem _ he⟩,?_,?_,?_⟩
  · rintro a b ⟨i,_,h,eq⟩
    rw [←h,←eq]
    exact i.2.property
  · intro b
    let F := S.filter (fun i => i.1=b.val)
    have card : F.card = middleInc T b := by
      rw [middleInc_eq_card]
      apply card_bij (fun i _ => i.2.val)
      · intro i h
        exact mem_filter.mpr ⟨mem_univ _,i,(mem_filter.mp h).1,(mem_filter.mp h).2,rfl⟩
      · intro i hi j hj eq
        exact sameEdge ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm) eq
      · intro a ha
        obtain ⟨i,h,g,f⟩ := (mem_filter.mp ha).2
        exact ⟨i,mem_filter.mpr ⟨h,g⟩,f⟩
    have bound : middleInc T b ≤ 3 := by
      rw [middleInc_eq_card]
      refine (card_le_card ?_).trans (cap b.val)
      intro a ha
      obtain ⟨i,_,g,f⟩ := (mem_filter.mp ha).2
      rw [←g,←f]
      exact i.2.property
    obtain ⟨i,h,eq⟩ := mem_image.mp b.property
    have pos : 0 < F.card := card_pos.mpr ⟨i,mem_filter.mpr ⟨h,eq⟩⟩
    have dv : 2 ∣ F.card := even b.val
    omega
  · intro a h
    have card : (S.filter (fun i => i.2.val=a)).card = branchInc T a := by
      rw [branchInc_eq_card]
      apply card_bij (fun i h => (⟨i.1,mem_image_of_mem _ (mem_filter.mp h).1⟩ : ↥L))
      · intro i hi
        exact mem_filter.mpr ⟨mem_univ _,i,(mem_filter.mp hi).1,rfl,(mem_filter.mp hi).2⟩
      · intro i hi j hj eq
        exact sameEdge (congrArg Subtype.val eq)
          ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm)
      · intro b hb
        obtain ⟨i,g,d,f⟩ := (mem_filter.mp hb).2
        exact ⟨i,mem_filter.mpr ⟨g,f⟩,Subtype.ext d⟩
    rw [←card]
    exact degs a h

#print axioms selectPairs
end Erdos64.BinaryIncidence
