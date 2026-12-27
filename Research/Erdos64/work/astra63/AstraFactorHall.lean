import AstraFactorCuts
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow Vivian266
open scoped Classical
set_option maxHeartbeats 1600000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- An arc is a single ordered adjacency. Either the source claims it
for use, or its target claims it as unused. -/
noncomputable def boxes (G : SimpleGraph V) (X Y : Finset V) : Finset (V × V) :=
  (X ×ˢ Y).filter (fun e => G.Adj e.1 e.2)

omit [Fintype V] [DecidableEq V] in
theorem boxesCard (G : SimpleGraph V) (X Y : Finset V) :
    (boxes G X Y).card = cross G X Y := by
  unfold boxes cross dIn
  rw [card_filter,sum_product]
  apply sum_congr rfl
  intro v _
  exact (card_filter (fun y => G.Adj v y) Y).symm

noncomputable def arcSet (G : SimpleGraph V) : V ⊕ V → Finset (V × V)
  | .inl x => boxes G {x} univ
  | .inr y => boxes G univ {y}

noncomputable def sideQuota (G : SimpleGraph V) (q : V → ℕ) : V ⊕ V → ℕ
  | .inl v => q v
  | .inr v => G.degree v - q v

theorem allArcs (G : SimpleGraph V) (X Y : Finset V) :
    (X.disjSum Y).biUnion (arcSet G) = boxes G X (univ \ Y) ∪ boxes G univ Y := by
  ext ⟨x,y⟩
  simp only [mem_biUnion,mem_union,boxes,mem_filter,mem_product,mem_sdiff,mem_univ,true_and]
  constructor
  · rintro ⟨v,hv,he⟩
    cases v with
    | inl a =>
      simp only [arcSet,boxes,mem_filter,mem_product,mem_singleton,mem_univ,and_true] at he
      rw [inl_mem_disjSum] at hv
      by_cases h : y ∈ Y
      · exact Or.inr ⟨h,he.2⟩
      · exact Or.inl ⟨⟨he.1.symm ▸ hv,h⟩,he.2⟩
    | inr b =>
      simp only [arcSet,boxes,mem_filter,mem_product,mem_singleton,mem_univ,true_and] at he
      rw [inr_mem_disjSum] at hv
      exact Or.inr ⟨he.1.symm ▸ hv,he.2⟩
  · rintro (⟨⟨hx,_⟩,he⟩|⟨hy,he⟩)
    · exact ⟨.inl x,inl_mem_disjSum.mpr hx,by simp [arcSet,boxes,he]⟩
    · exact ⟨.inr y,inr_mem_disjSum.mpr hy,by simp [arcSet,boxes,he]⟩

theorem sideHall (G : SimpleGraph V) (q : V → ℕ) (qd : ∀ v, q v ≤ G.degree v)
    (cuts : ∀ X Y : Finset V,
     (∑ v ∈ X, q v) ≤ (∑ v ∈ Y,q v) + cross G X (univ \ Y))
    (R : Finset (V ⊕ V)) :
    (∑ z ∈ R, sideQuota G q z) ≤ (R.biUnion (arcSet G)).card := by
  suffices h : ∀ X Y : Finset V,
      (∑ z ∈ X.disjSum Y, sideQuota G q z) ≤ ((X.disjSum Y).biUnion (arcSet G)).card by
    simpa only [toLeft_disjSum_toRight] using h R.toLeft R.toRight
  intro X Y
  have sep : Disjoint (boxes G X (univ \ Y)) (boxes G univ Y) := by
    rw [Finset.disjoint_left]
    intro a ha hb
    exact (mem_sdiff.mp (mem_product.mp (mem_filter.mp ha).1).2).2
      (mem_product.mp (mem_filter.mp hb).1).2
  rw [sum_disjSum,allArcs,card_union_of_disjoint sep,boxesCard,boxesCard,cross_comm G univ]
  simp only [sideQuota]
  have deg : (∑ v ∈ Y, q v) + (∑ v ∈ Y, (G.degree v - q v)) = cross G Y univ := by
    rw [←sum_add_distrib]
    apply sum_congr rfl
    intro v _
    rw [Nat.add_sub_of_le (qd v)]
    unfold dIn
    rw [← SimpleGraph.neighborFinset_eq_filter,G.card_neighborFinset_eq_degree]
  have := cuts X Y
  omega

theorem claimArcs (G : SimpleGraph V) (q : V → ℕ) (qd : ∀ v, q v ≤ G.degree v)
    (cuts : ∀ X Y : Finset V,
     (∑ v ∈ X, q v) ≤ (∑ v ∈ Y,q v) + cross G X (univ \ Y)) :
    ∃ f : Slot (sideQuota G q) → (V × V), Function.Injective f ∧
      ∀ s, f s ∈ arcSet G s.1 := by
  classical
  apply (Finset.all_card_le_biUnion_card_iff_existsInjective'
     (fun s : Slot (sideQuota G q) => arcSet G s.1)).mp
  intro A
  rw [slot_union (arcSet G) A]
  exact (slot_card_le A).trans (sideHall G q qd cuts _)

#print axioms claimArcs
end Erdos64.BinaryIncidence
