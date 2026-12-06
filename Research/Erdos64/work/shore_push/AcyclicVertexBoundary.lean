import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Order.Preorder.Finite
import Mathlib.Logic.Relation

namespace Erdos64.AcyclicVertexBoundary

variable {V : Type*} {G : SimpleGraph V} {T S : Finset V} {p q : ℕ}

/-- A finite nonempty shore with p actual lower neighbors and q actual upper
neighbors at every site needs at least p+q distinct exterior sites. The order
need not be total. The ambient graph need not be finite or locally finite. -/
theorem separator_card_of_order [Preorder V] (nonempty : T.Nonempty)
    (boundary : ∀ x ∈ T, ∀ y, G.Adj x y → y ∉ T → y ∈ S)
    (lower : ∀ x ∈ T, ∃ A : Finset V, p ≤ A.card ∧ ∀ y ∈ A, G.Adj x y ∧ y < x)
    (upper : ∀ x ∈ T, ∃ B : Finset V, q ≤ B.card ∧ ∀ y ∈ B, G.Adj x y ∧ x < y) :
    p + q ≤ S.card := by
  classical
  obtain ⟨s, hs⟩ := T.exists_minimal nonempty
  obtain ⟨t, hst, ht⟩ := T.exists_le_maximal hs.1
  obtain ⟨A, sizeA, propsA⟩ := lower s hs.1
  obtain ⟨B, sizeB, propsB⟩ := upper t ht.1
  have left : A ⊆ S := by
    intro y hy
    obtain ⟨edge, hys⟩ := propsA y hy
    exact boundary s hs.1 y edge (fun h ↦ hys.not_ge (hs.2 h hys.le))
  have right : B ⊆ S := by
    intro y hy
    obtain ⟨edge, hty⟩ := propsB y hy
    exact boundary t ht.1 y edge (fun h ↦ hty.not_ge (ht.2 h hty.le))
  have apart : Disjoint A B := by
    apply Finset.disjoint_left.mpr
    intro y hyA hyB
    exact (propsA y hyA).2.not_ge (hst.trans (propsB y hyB).2.le)
  calc
    p + q ≤ A.card + B.card := Nat.add_le_add sizeA sizeB
    _ = (A ∪ B).card := (Finset.card_union_of_disjoint apart).symm
    _ ≤ S.card := Finset.card_le_card (Finset.union_subset left right)

/-- The order is constructed from the directed incidences themselves. A
nonempty directed closed walk is forbidden anywhere in the ambient graph.
Only the p incoming and q outgoing arcs at sites of T are required. -/
theorem separator_card_of_acyclic (D : V → V → Prop)
    (physical : ∀ {x y}, D x y → G.Adj x y)
    (acyclic : ∀ x, ¬ Relation.TransGen D x x) (nonempty : T.Nonempty)
    (boundary : ∀ x ∈ T, ∀ y, G.Adj x y → y ∉ T → y ∈ S)
    (incoming : ∀ x ∈ T, ∃ A : Finset V, p ≤ A.card ∧ ∀ y ∈ A, D y x)
    (outgoing : ∀ x ∈ T, ∃ B : Finset V, q ≤ B.card ∧ ∀ y ∈ B, D x y) :
    p + q ≤ S.card := by
  let _ : Preorder V := {
    le := Relation.ReflTransGen D
    le_refl _ := .refl
    le_trans _ _ _ := Relation.ReflTransGen.trans }
  have forward {x y : V} (edge : D x y) : x < y :=
    lt_iff_le_not_ge.mpr ⟨Relation.ReflTransGen.single edge,
      fun back ↦ acyclic x (Relation.TransGen.head' edge back)⟩
  apply separator_card_of_order nonempty boundary
  · intro x hx
    obtain ⟨A, hA, arcs⟩ := incoming x hx
    exact ⟨A, hA, fun y hy ↦ ⟨(physical (arcs y hy)).symm, forward (arcs y hy)⟩⟩
  · intro x hx
    obtain ⟨B, hB, arcs⟩ := outgoing x hx
    exact ⟨B, hB, fun y hy ↦ ⟨physical (arcs y hy), forward (arcs y hy)⟩⟩

/-- In particular, two distinct incoming and two distinct outgoing physical
arcs at every interior site rule out separators of size at most three. -/
theorem four_le_separator_card (D : V → V → Prop)
    (physical : ∀ {x y}, D x y → G.Adj x y)
    (acyclic : ∀ x, ¬ Relation.TransGen D x x) (nonempty : T.Nonempty)
    (boundary : ∀ x ∈ T, ∀ y, G.Adj x y → y ∉ T → y ∈ S)
    (incoming : ∀ x ∈ T, ∃ a b, a ≠ b ∧ D a x ∧ D b x)
    (outgoing : ∀ x ∈ T, ∃ a b, a ≠ b ∧ D x a ∧ D x b) : 4 ≤ S.card := by
  classical
  apply separator_card_of_acyclic (p := 2) (q := 2) D physical acyclic nonempty boundary
  · intro x hx
    obtain ⟨a, b, hab, ha, hb⟩ := incoming x hx
    refine ⟨{a, b}, by simp [hab], ?_⟩
    intro y hy
    simp only [Finset.mem_insert, Finset.mem_singleton] at hy
    rcases hy with rfl | rfl
    · exact ha
    · exact hb
  · intro x hx
    obtain ⟨a, b, hab, ha, hb⟩ := outgoing x hx
    refine ⟨{a, b}, by simp [hab], ?_⟩
    intro y hy
    simp only [Finset.mem_insert, Finset.mem_singleton] at hy
    rcases hy with rfl | rfl
    · exact ha
    · exact hb

/-- The actual exterior neighbor set of the shore, with no candidate
separator supplied, in a locally finite graph. -/
theorem physical_boundary_card_of_acyclic [DecidableEq V]
    [∀ v, Fintype (G.neighborSet v)] (D : V → V → Prop)
    (physical : ∀ {x y}, D x y → G.Adj x y)
    (acyclic : ∀ x, ¬ Relation.TransGen D x x) (nonempty : T.Nonempty)
    (incoming : ∀ x ∈ T, ∃ A : Finset V, p ≤ A.card ∧ ∀ y ∈ A, D y x)
    (outgoing : ∀ x ∈ T, ∃ B : Finset V, q ≤ B.card ∧ ∀ y ∈ B, D x y) :
    p + q ≤ (T.biUnion (fun v ↦ G.neighborFinset v) \ T).card := by
  refine separator_card_of_acyclic D physical acyclic nonempty ?_ incoming outgoing
  intro x hx y edge off
  exact Finset.mem_sdiff.mpr ⟨Finset.mem_biUnion.mpr ⟨x, hx,
    (G.mem_neighborFinset x y).mpr edge⟩, off⟩

#print axioms separator_card_of_order
#print axioms separator_card_of_acyclic
#print axioms four_le_separator_card
#print axioms physical_boundary_card_of_acyclic

end Erdos64.AcyclicVertexBoundary
