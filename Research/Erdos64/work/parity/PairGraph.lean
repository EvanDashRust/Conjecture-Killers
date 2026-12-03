namespace ParityDescent
open SimpleGraph

variable {V R : Type*} [DecidableEq V]

/-- One edge for every routed two-element row; parallel copies are merged. -/
def pairGraph (P : R → Finset V) : SimpleGraph V where
  Adj a b := a ≠ b ∧ ∃ r, P r = {a,b}
  symm := ⟨fun a b h => ⟨Ne.symm h.1, by simpa [Finset.pair_comm] using h.2⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

private noncomputable def edgeRow (P : R → Finset V) (fallback : R) (e : Sym2 V) : R :=
  open Classical in if h : ∃ r, P r = e.toFinset then h.choose else fallback

private theorem edgeRow_spec (P : R → Finset V) (fallback : R) {e : Sym2 V}
    (he : e ∈ (pairGraph P).edgeSet) : P (edgeRow P fallback e) = e.toFinset := by
  classical
  induction e with
  | h a b =>
    have witness : ∃ r, P r = s(a,b).toFinset := by
      rw [Sym2.toFinset_mk_eq]
      exact ((pairGraph P).mem_edgeSet.mp he).2
    unfold edgeRow
    rw [dif_pos witness]
    exact witness.choose_spec

/-- The physical incidence graph can have additional edges. -/
noncomputable def pairRouting (P : R → Finset V) (fallback : R) (G : SimpleGraph (V ⊕ R))
    (incident : ∀ r v, v ∈ P r → G.Adj (.inl v) (.inr r)) : Routing (pairGraph P) G where
  middle := edgeRow P fallback
  unique := by
    intro e he f hf eq
    have hs := (edgeRow_spec P fallback he).symm.trans
      ((congrArg P eq).trans (edgeRow_spec P fallback hf))
    apply Sym2.ext
    intro v
    simp only [← Sym2.mem_toFinset, hs]
  left := by
    intro a b h
    apply incident
    rw [edgeRow_spec P fallback ((pairGraph P).mem_edgeSet.mpr h), Sym2.toFinset_mk_eq]
    simp
  right := by
    intro a b h
    apply SimpleGraph.adj_symm
    apply incident
    rw [edgeRow_spec P fallback ((pairGraph P).mem_edgeSet.mpr h), Sym2.toFinset_mk_eq]
    simp

/-- If a row has size two and contains v, its other endpoint is unique. -/
private theorem other_endpoint (P : Finset V) (v : V) (hp : P.card = 2) (hv : v ∈ P) :
    ∃ u, v ≠ u ∧ P = {v,u} := by
  obtain ⟨a,b,hab,rfl⟩ := Finset.card_eq_two.mp hp
  simp only [Finset.mem_insert, Finset.mem_singleton] at hv
  rcases hv with rfl | rfl
  · exact ⟨b,hab,rfl⟩
  · exact ⟨a,Ne.symm hab,Finset.pair_comm ..⟩

open Classical in
/-- When no two used rows agree, the new degree of v counts its used rows. -/
theorem neighbor_count [Fintype R] [Fintype V] (P : R → Finset V)
    (sizes : ∀ r, (P r).card = 0 ∨ (P r).card = 2)
    (unique : ∀ r t, (P r).Nonempty → P r = P t → r = t) (v : V) :
    (Finset.univ.filter (fun u => (pairGraph P).Adj v u)).card =
      (Finset.univ.filter (fun r => v ∈ P r)).card := by
  classical
  symm
  let rows := Finset.univ.filter (fun r => v ∈ P r)
  have endpt (r : R) (hr : r ∈ rows) : ∃ u, v ≠ u ∧ P r = {v,u} := by
    have hv : v ∈ P r := (Finset.mem_filter.mp hr).2
    have pos := Finset.card_pos.mpr ⟨v,hv⟩
    exact other_endpoint _ _ (by rcases sizes r with h|h <;> omega) hv
  apply Finset.card_bij (fun r h => (endpt r h).choose)
  · intro r hr
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(endpt r hr).choose_spec.1,
      r,(endpt r hr).choose_spec.2⟩
  · intro r hr t ht he
    apply unique r t ⟨v,(Finset.mem_filter.mp hr).2⟩
    rw [(endpt r hr).choose_spec.2,(endpt t ht).choose_spec.2,he]
  · intro u hu
    obtain ⟨hvu,r,hpr⟩ := (Finset.mem_filter.mp hu).2
    have hr : r ∈ rows := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by rw [hpr]; simp⟩
    refine ⟨r,hr,?_⟩
    have edge := (endpt r hr).choose_spec
    have mem : (endpt r hr).choose ∈ ({v,u} : Finset V) := by
      exact (edge.2.symm.trans hpr) ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self _)
    simpa [Ne.symm edge.1] using mem

end ParityDescent
