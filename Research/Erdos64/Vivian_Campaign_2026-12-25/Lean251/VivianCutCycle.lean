import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import VivianShoreFormal

namespace Erdos64Vivian
open Finset SimpleGraph
open scoped Classical BigOperators
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def internalArcs (G : SimpleGraph V) (S : Finset V) : Finset (V × V) :=
  (S.product S).filter (fun e => G.Adj e.1 e.2)
noncomputable def outgoingArcs (G : SimpleGraph V) (S : Finset V) : Finset (V × V) :=
  (S.product Finset.univ).filter (fun e => G.Adj e.1 e.2)

lemma outgoing_card_eq_sum (G : SimpleGraph V) (S : Finset V) :
    (outgoingArcs G S).card = ∑ u ∈ S, G.degree u := by
  classical
  have hmap : Set.MapsTo Prod.fst (↑(outgoingArcs G S) : Set (V×V)) (↑S : Set V) := by
    intro e he
    exact (Finset.mem_product.mp (Finset.mem_filter.mp (Finset.mem_coe.mp he)).1).1
  rw [Finset.card_eq_sum_card_fiberwise hmap]
  apply Finset.sum_congr rfl
  intro u hu
  have heq : ((outgoingArcs G S).filter (fun e => e.1 = u)) =
      ({u} : Finset V).product (G.neighborFinset u) := by
    ext e
    obtain ⟨a,b⟩ := e
    simp only [outgoingArcs,Finset.product_eq_sprod,Finset.mem_filter,Finset.mem_product,Finset.mem_univ,
      and_true,Finset.mem_singleton,SimpleGraph.mem_neighborFinset]
    constructor
    · rintro ⟨⟨_,hab⟩,rfl⟩
      exact ⟨rfl,hab⟩
    · rintro ⟨rfl,hab⟩
      exact ⟨⟨hu,hab⟩,rfl⟩
  rw [heq,Finset.product_eq_sprod,Finset.card_product,Finset.card_singleton,one_mul,
    SimpleGraph.card_neighborFinset_eq_degree]

lemma outgoing_partition (G : SimpleGraph V) (S : Finset V) :
    (outgoingArcs G S).card =
      (internalArcs G S).card + (orientedCut G S).card := by
  classical
  have heq : outgoingArcs G S = internalArcs G S ∪ orientedCut G S := by
    ext e
    obtain ⟨a,b⟩ := e
    simp only [outgoingArcs,internalArcs,orientedCut,Finset.product_eq_sprod,Finset.mem_union,Finset.mem_filter,
      Finset.mem_product,Finset.mem_univ,Finset.mem_sdiff, true_and,and_true]
    by_cases hb : b ∈ S <;> simp [hb]
  have hdisj : Disjoint (internalArcs G S) (orientedCut G S) := by
    rw [Finset.disjoint_left]
    intro e hi ho
    obtain ⟨a,b⟩ := e
    exact (mem_orientedCut.mp ho).2.1 (Finset.mem_product.mp (Finset.mem_filter.mp hi).1).2
  rw [heq,Finset.card_union_of_disjoint hdisj]

lemma internal_arcs_card (G : SimpleGraph V) (S : Finset V) :
    (internalArcs G S).card = 2 * (G.induce (↑S : Set V)).edgeFinset.card := by
  classical
  let H := G.induce (↑S : Set V)
  rw [H.two_mul_card_edgeFinset]
  let emb : (↥(↑S : Set V) × ↥(↑S : Set V)) ↪ (V × V) :=
    (Function.Embedding.subtype (· ∈ (↑S : Set V))).prodMap
      (Function.Embedding.subtype (· ∈ (↑S : Set V)))
  let A : Finset (↥(↑S : Set V) × ↥(↑S : Set V)) :=
    Finset.univ.filter (fun e => H.Adj e.1 e.2)
  change (internalArcs G S).card = A.card
  have heq : A.map emb = internalArcs G S := by
    ext e
    obtain ⟨a,b⟩ := e
    constructor
    · intro he
      obtain ⟨⟨x,y⟩,hxy,heq⟩ := Finset.mem_map.mp he
      have hx : x.val ∈ S := x.property
      have hy : y.val ∈ S := y.property
      have hAdj : G.Adj x.val y.val := (Finset.mem_filter.mp hxy).2
      have hp : (x.val,y.val) = (a,b) := heq
      simp only [Prod.mk.injEq] at hp
      rcases hp with ⟨ha,hb⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨ha ▸ hx,hb ▸ hy⟩,
        ha ▸ hb ▸ hAdj⟩
    · intro he
      rcases Finset.mem_filter.mp he with ⟨hab,hAdj⟩
      rcases Finset.mem_product.mp hab with ⟨ha,hb⟩
      refine Finset.mem_map.mpr ?_
      exact ⟨(⟨a,ha⟩,⟨b,hb⟩),Finset.mem_filter.mpr ⟨Finset.mem_univ _,hAdj⟩,rfl⟩
  rw [← heq,Finset.card_map]

/-- Degree-sum identity with the exact outward edge-cut cardinality. -/
theorem cubic_shore_degree_sum (G : SimpleGraph V) (S : Finset V)
    (hdeg : ∀ v ∈ S, G.degree v = 3) :
    3*S.card = 2*(G.induce (↑S : Set V)).edgeFinset.card + (orientedCut G S).card := by
  have hsum := outgoing_card_eq_sum G S
  rw [Finset.sum_congr rfl hdeg] at hsum
  rw [outgoing_partition,internal_arcs_card] at hsum
  simpa [Nat.mul_comm] using hsum.symm

/-- A physical full-cubic induced shore of order at least three and
edge boundary at most four must contain a simple cycle. -/
theorem cubic_small_edge_cut_has_cycle (G : SimpleGraph V) (S : Finset V)
    (hs : 3 ≤ S.card) (hdeg : ∀ v ∈ S, G.degree v = 3)
    (hcut : (orientedCut G S).card ≤ 4) :
    ∃ (v : ↥(↑S : Set V)) (c : (G.induce (↑S : Set V)).Walk v v), c.IsCycle := by
  classical
  let H := G.induce (↑S : Set V)
  have hpos : 0 < S.card := by omega
  haveI : Nonempty ↥(↑S : Set V) := by
    obtain ⟨v,hv⟩ := Finset.card_pos.mp hpos
    exact ⟨⟨v,hv⟩⟩
  have hsum := cubic_shore_degree_sum G S hdeg
  by_contra hn
  have hacy : H.IsAcyclic := by
    intro v c hc
    exact hn ⟨v,c,hc⟩
  have hforest := hacy.ncard_edgeSet_add_one_le_card
  have hcard : Nat.card ↥(↑S : Set V) = S.card := by
    simp [Nat.card_eq_fintype_card]
  have hedges : H.edgeSet.ncard = H.edgeFinset.card := by
    exact Set.ncard_eq_toFinset_card' _
  rw [hcard,hedges] at hforest
  change 3*S.card = 2*H.edgeFinset.card + (orientedCut G S).card at hsum
  omega

/-- End-to-end local obstruction: a shore with at least three vertices,
at most four external vertex neighbors, and full-cubic absorbed vertices,
contains a cycle after the boundary absorption. -/
theorem cubic_small_vertex_cut_has_cycle (G : SimpleGraph V) (S : Finset V)
    (hs : 3 ≤ S.card)
    (hdeg : ∀ v ∈ S ∪ absorb G S, G.degree v = 3)
    (hboundary : (vertexBoundary G S).card ≤ 4) :
    ∃ (v : ↥(↑(S ∪ absorb G S) : Set V))
      (c : (G.induce (↑(S ∪ absorb G S) : Set V)).Walk v v), c.IsCycle := by
  have hsize : S.card ≤ (S ∪ absorb G S).card :=
    Finset.card_le_card Finset.subset_union_left
  have habs : ∀ v ∈ absorb G S, G.degree v ≤ 3 := by
    intro v hv
    exact le_of_eq (hdeg v (Finset.mem_union_right _ hv))
  have hcut := le_trans (absorb_boundary_card G S habs) hboundary
  exact cubic_small_edge_cut_has_cycle G (S ∪ absorb G S) (by omega) hdeg hcut

#print axioms cubic_shore_degree_sum
#print axioms cubic_small_edge_cut_has_cycle
#print axioms cubic_small_vertex_cut_has_cycle
end Erdos64Vivian
