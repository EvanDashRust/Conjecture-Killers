import VivianForwardPhases

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]
variable {G Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin 5 → Finset V}

/-- Every reached physical vertex has a short physical host walk from the
center. The walk is not a routing-network walk. -/
theorem forwardSeq_physical_radius
    (F : Flow01 Hnet Ord S T) (R C : Finset V) (c₀ : Nat) (b : V)
    (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤1) :
    ∀ t v, v∈forwardSeq F G R C c₀ t → ∃ p : G.Walk b v, p.length≤t+1 := by
  intro t
  induction t with
  | zero =>
    intro v hv
    exact hcenter v hv
  | succ k ih =>
    intro v hv
    rcases Finset.mem_union.mp hv with hvold | hvnew
    · obtain ⟨p,hp⟩ := ih v hvold
      exact ⟨p,by omega⟩
    · rcases mem_extN.mp (Finset.mem_inter.mp hvnew).1 with ⟨_,_,u,hu,huv⟩
      obtain ⟨p,hp⟩ := ih u hu
      let q : G.Walk b v := p.append (.cons huv .nil)
      refine ⟨q,?_⟩
      simp [q,SimpleGraph.Walk.length_append]
      omega

/-- Every exterior neighbor of a reached set is at most one further
physical edge from the center. -/
theorem forwardSeq_boundary_radius
    (F : Flow01 Hnet Ord S T) (R C : Finset V) (c₀ : Nat) (b : V)
    (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤1) :
    ∀ t v, v∈vertexBoundary G (forwardSeq F G R C c₀ t) →
      ∃ p : G.Walk b v, p.length≤t+2 := by
  intro t v hv
  rcases mem_vertexBoundary.mp hv with ⟨_,u,hu,huv⟩
  obtain ⟨p,hp⟩ := forwardSeq_physical_radius F R C c₀ b hcenter t u hu
  let q : G.Walk b v := p.append (.cons huv .nil)
  refine ⟨q,?_⟩
  simp [q,SimpleGraph.Walk.length_append]
  omega

/-- Supply the clean-region premise of the instantiated small-growth
obstruction by an actual physical radius condition. -/
theorem initial_forward_clean_ball
    (W R C : Finset V) (hW : MinimalCore G W)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val≤4)
    (b : V) (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤1)
    (hC : C⊆R) (hCsize : 3≤C.card) (hRsmall : R.card<W.card)
    (hRA : R⊆C∪Ord)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v)
    (hball : ∀ v, (∃ p : G.Walk b v, p.length≤s₀+1) → v∈R ∧ G.degree v=3) :
    (∃ A : Finset V, A⊆R ∧ C⊆A ∧ A⊆C∪multiReach F (2*s₀) ∧ s₀≤A.card) ∨
    (∃ K : Finset V, C⊆K ∧ K.card≤5354 ∧ (orientedCut G K).card≤4 ∧
      ∃ (v : ↥(↑K : Set V)) (p : (G.induce (↑K : Set V)).Walk v v), p.IsCycle) := by
  apply initial_forward_phase_or_small_shore W R C hW F hcf hval hC hCsize hRA
    huniqueExit hcover hordinary
  intro t ht
  dsimp only
  intro hsmall
  let A := forwardSeq F G R C 0 t
  have hinside : ∀ v ∈ A, v∈R ∧ G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := forwardSeq_physical_radius F R C 0 b hcenter t v hv
    exact hball v ⟨p,by omega⟩
  have hboundary : ∀ v ∈ vertexBoundary G A, v∈R ∧ G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := forwardSeq_boundary_radius F R C 0 b hcenter t v hv
    exact hball v ⟨p,by omega⟩
  have hfull : ∀ v ∈ A∪absorb G A, v∈R ∧ G.degree v=3 := by
    intro v hv
    rcases Finset.mem_union.mp hv with hvA | hvB
    · exact hinside v hvA
    · exact hboundary v (Finset.mem_filter.mp hvB).1
  have hsub : A∪absorb G A ⊆ R := fun v hv => (hfull v hv).1
  exact ⟨fun v hv => (hboundary v hv).1,
    lt_of_le_of_lt (Finset.card_le_card hsub) hRsmall,
    fun v hv => (hfull v hv).2⟩

#print axioms forwardSeq_physical_radius
#print axioms initial_forward_clean_ball
end Erdos64Vivian
