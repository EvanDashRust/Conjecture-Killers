import VivianPhysicalStems
import VivianDeficitPocket

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- An actual failed multi-source residual round in arbitrary degree
forces a bounded cyclic DEFICIT pocket. No outgoing edge-cut or port
bound is claimed. The host/induced core/routing graph are kept separate. -/
theorem stalled_arbitrary_degree_deficit_pocket
    (G Hnet : SimpleGraph V) (W A C Ord : Finset V)
    (S T : Fin 5→Finset V) (hW : MinimalCore G W)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (c : Nat)
    (hval : F.val≤4) (hsize : 3≤A.card)
    (hdeg : ∀v∈A,3≤(subG G W).degree v)
    (hsub : A∪absorb (subG G W) A⊆W)
    (hsmall : (A∪absorb (subG G W) A).card<W.card)
    (hOrd : vertexBoundary (subG G W) A⊆Ord)
    (hA : A⊆C∪multiReach F c)
    (hunique : ∀(i : Fin 5)(v w : V),BaseArc Hnet Ord S T (.gateS i) (.vin v)→
      BaseArc Hnet Ord S T (.gateS i) (.vin w)→v=w)
    (hcover : ∀u∈C,∀v∈Ord,(subG G W).Adj u v→
      ∃i : Fin 5,BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀u∈Ord,∀v∈Ord,(subG G W).Adj u v→Hnet.Adj u v)
    (hstop : Disjoint (vertexBoundary (subG G W) A) (multiReach F (c+2))) :
    (A∪absorb (subG G W) A).card≤5354 ∧
    deficit G (A∪absorb (subG G W) A)≤4 ∧
    ∃ (v : ↥(↑(A∪absorb (subG G W) A) : Set V))
      (q : (G.induce (↑(A∪absorb (subG G W) A) : Set V)).Walk v v), q.IsCycle := by
  classical
  have hc := multi_source_growth_step F hcf (vertexBoundary (subG G W) A) hOrd c hunique ?_
  · have hempty := Finset.disjoint_iff_inter_eq_empty.mp hstop
    rw [hempty] at hc
    simp only [Finset.card_empty,zero_add] at hc
    exact arbitrary_degree_deficit_pocket G W A hW hsize hdeg hsub hsmall (le_trans hc hval)
  · intro w hw
    rcases mem_vertexBoundary.mp hw with ⟨_,u,hu,huw⟩
    rcases Finset.mem_union.mp (hA hu) with hcent | hreach
    · exact Or.inr (hcover u hcent w (hOrd hw) huw)
    · exact Or.inl ⟨u,hreach,hordinary u (Finset.mem_filter.mp hreach).1 w (hOrd hw) huw⟩

#print axioms stalled_arbitrary_degree_deficit_pocket
end Erdos64Vivian
