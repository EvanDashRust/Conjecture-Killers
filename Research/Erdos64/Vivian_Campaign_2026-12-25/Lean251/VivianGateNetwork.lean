import VivianStallCertificate

namespace Erdos64Vivian
open TheoremC SimpleGraph
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Routing graph with five distinct dummy source labels. They are not part
of the ordinary routing vertices or physical source shore. Their only
network edges are to their individually designated physical exits. All
edges between non-dummy vertices retain the actual host adjacency. -/
noncomputable def dedicatedGateGraph (G : SimpleGraph V) (s e : Fin 5 → V)
    (hsep : ∀ i j, s i ≠ e j) : SimpleGraph V where
  Adj u v := ((∀ i, u ≠ s i) ∧ (∀ i, v ≠ s i) ∧ G.Adj u v) ∨
    (∃ i, u = s i ∧ v = e i) ∨ (∃ i, v = s i ∧ u = e i)
  symm := ⟨by
    intro u v h
    rcases h with ⟨hu,hv,ha⟩ | h | h
    · exact Or.inl ⟨hv,hu,G.symm.1 _ _ ha⟩
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨by
    intro u h
    rcases h with ⟨_,_,h⟩ | ⟨i,hs,he⟩ | ⟨i,hs,he⟩
    · exact G.loopless.irrefl _ h
    · exact hsep i i (hs.symm.trans he)
    · exact hsep i i (hs.symm.trans he)⟩

theorem dedicated_ordinary_edge (G : SimpleGraph V) (s e : Fin 5 → V)
    (hsep : ∀ i j, s i ≠ e j) {u v : V}
    (hu : ∀ i, u ≠ s i) (hv : ∀ i, v ≠ s i) (h : G.Adj u v) :
    (dedicatedGateGraph G s e hsep).Adj u v :=
  Or.inl ⟨hu,hv,h⟩

theorem dedicated_gate_unique (G : SimpleGraph V) (s e : Fin 5 → V)
    (hsep : ∀ i j, s i ≠ e j) (hinj : Function.Injective s)
    (Ord : Finset V) (T : Fin 5 → Finset V)
    (hOrd : ∀ v ∈ Ord, ∀ i, v ≠ s i)
    (i : Fin 5) (v w : V)
    (hv : BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
          (.gateS i) (.vin v))
    (hw : BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
          (.gateS i) (.vin w)) : v=w := by
  have hExit : ∀ z, BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
      (.gateS i) (.vin z) → z=e i := by
    intro z hz
    rcases hz with ⟨hzOrd,a,ha,haz⟩
    have ha' : a=s i := Finset.mem_singleton.mp ha
    subst a
    rcases haz with ⟨hn,_,_⟩ | ⟨j,hj,he⟩ | ⟨j,hj,he⟩
    · exact (hn i rfl).elim
    · have hij := hinj hj
      subst j
      exact he
    · exact (hOrd z hzOrd j hj).elim
  exact (hExit v hv).trans (hExit w hw).symm

theorem dedicated_gate_exit (G : SimpleGraph V) (s e : Fin 5 → V)
    (hsep : ∀ i j, s i ≠ e j) (Ord : Finset V) (T : Fin 5 → Finset V)
    (i : Fin 5) (he : e i ∈ Ord) :
    BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
      (.gateS i) (.vin (e i)) :=
  ⟨he,s i,Finset.mem_singleton_self _,Or.inr (Or.inl ⟨i,rfl,rfl⟩)⟩

/-- Physical-host and routing-network separation. Unlike the earlier
specialized stall theorem, host degrees and deficits are never computed
in a graph containing artificial gate edges. -/
theorem physical_host_stall_certificate
    (G H : SimpleGraph V) (W A centers Ord : Finset V)
    (S T : Fin 5 → Finset V) (hW : MinimalCore G W)
    (F : Flow01 H Ord S T) (hcf : F.IsCycleFree) (c : Nat)
    (hval : F.val ≤ 4) (hsize : 3 ≤ A.card)
    (hsmall : (A ∪ absorb G A).card < W.card)
    (hdeg : ∀ v ∈ A ∪ absorb G A, G.degree v = 3)
    (hOrd : vertexBoundary G A ⊆ Ord)
    (hA : A ⊆ centers ∪ multiReach F c)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc H Ord S T (.gateS i) (.vin v) →
      BaseArc H Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ centers, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc H Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → H.Adj u v)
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
    · have huOrd := (Finset.mem_filter.mp hreach).1
      exact Or.inl ⟨u,hreach,hordinary u huOrd w (hOrd hw) huw⟩

/-- Instantiated dedicated-source-gate stall theorem. In the physical host
all center-to-ordinary incidences must be represented among the five exits.
Actual labels can be chosen from an unused protected reservoir; their dummy
edges affect only the routing graph, not the host. -/
theorem dedicated_gate_stall_certificate
    (G : SimpleGraph V) (W A centers Ord : Finset V)
    (s e : Fin 5 → V) (hsep : ∀ i j, s i ≠ e j) (hinj : Function.Injective s)
    (T : Fin 5 → Finset V) (hW : MinimalCore G W)
    (F : Flow01 (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T)
    (hcf : F.IsCycleFree) (c : Nat) (hval : F.val ≤ 4)
    (hsize : 3 ≤ A.card) (hsmall : (A ∪ absorb G A).card < W.card)
    (hdeg : ∀ v ∈ A ∪ absorb G A, G.degree v = 3)
    (hOrd : vertexBoundary G A ⊆ Ord)
    (hA : A ⊆ centers ∪ multiReach F c)
    (hlabels : ∀ v ∈ Ord, ∀ i, v ≠ s i)
    (hexits : ∀ u ∈ centers, ∀ v ∈ Ord, G.Adj u v → ∃ i, e i=v)
    (hstop : Disjoint (vertexBoundary G A) (multiReach F (c+2))) :
    (A ∪ absorb G A).card ≤ 5354 ∧
    (orientedCut G (A ∪ absorb G A)).card ≤ 4 ∧
    ∃ (v : ↥(↑(A ∪ absorb G A) : Set V))
      (q : (G.induce (↑(A ∪ absorb G A) : Set V)).Walk v v), q.IsCycle := by
  apply physical_host_stall_certificate G _ W A centers Ord _ T hW F hcf c hval hsize
    hsmall hdeg hOrd hA (dedicated_gate_unique G s e hsep hinj Ord T hlabels) ?_ ?_ hstop
  · intro u hu v hv hadj
    obtain ⟨i,hi⟩ := hexits u hu v hv hadj
    exact ⟨i,hi ▸ dedicated_gate_exit G s e hsep Ord T i (hi.symm ▸ hv)⟩
  · intro u hu v hv hadj
    exact dedicated_ordinary_edge G s e hsep (hlabels u hu) (hlabels v hv) hadj

#print axioms dedicated_gate_stall_certificate
#print axioms dedicated_gate_unique
#print axioms dedicated_gate_exit
#print axioms physical_host_stall_certificate
end Erdos64Vivian
