import VivianMinimalShore
import VivianResidualFormal

/-! A combined physical obstruction when a multi-source growth round stops.
    The statement deliberately retains the clean-region and source-interface
    assumptions; the reservoir selection and higher global theorem remain open. -/
namespace Erdos64Vivian
open TheoremC SimpleGraph
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem stalled_multi_source_forces_small_cyclic_shore
    (G : SimpleGraph V) (W A centers Ord : Finset V)
    (S T : Fin 5 → Finset V) (hW : MinimalCore G W)
    (F : Flow01 G Ord S T) (hcf : F.IsCycleFree) (c : Nat)
    (hval : F.val ≤ 4)
    (hsize : 3 ≤ A.card)
    (hsmall : (A ∪ absorb G A).card < W.card)
    (hdeg : ∀ v ∈ A ∪ absorb G A, G.degree v = 3)
    (hOrd : vertexBoundary G A ⊆ Ord)
    (hA : A ⊆ centers ∪ multiReach F c)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc G Ord S T (.gateS i) (.vin v) →
      BaseArc G Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ centers, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc G Ord S T (.gateS i) (.vin v))
    (hstop : Disjoint (vertexBoundary G A) (multiReach F (c+2))) :
    (A ∪ absorb G A).card ≤ 5354 ∧
    (orientedCut G (A ∪ absorb G A)).card ≤ 4 ∧
    ∃ (v : ↥(↑(A ∪ absorb G A) : Set V))
      (q : (G.induce (↑(A ∪ absorb G A) : Set V)).Walk v v), q.IsCycle := by
  classical
  have hc := multi_source_growth_step F hcf (vertexBoundary G A) hOrd c huniqueExit ?_
  · have hempty := Finset.disjoint_iff_inter_eq_empty.mp hstop
    rw [hempty] at hc
    simp only [Finset.card_empty,zero_add] at hc
    exact minimal_cubic_failed_round_certificate G W A hW hsize hsmall hdeg (le_trans hc hval)
  · intro w hw
    rcases mem_vertexBoundary.mp hw with ⟨_,u,hu,huw⟩
    rcases Finset.mem_union.mp (hA hu) with hcent | hreach
    · exact Or.inr (hcover u hcent w (hOrd hw) huw)
    · exact Or.inl ⟨u,hreach,huw⟩

#print axioms stalled_multi_source_forces_small_cyclic_shore
end Erdos64Vivian
