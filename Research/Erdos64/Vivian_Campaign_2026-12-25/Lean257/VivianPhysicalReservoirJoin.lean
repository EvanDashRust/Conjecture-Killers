import VivianUniformSignedSupply
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

lemma reservoir_vertex_in_all {G : SimpleGraph V} {W : Finset V}
    (RS : ReservoirSystem G W) (i : Fin (tRes W.card)) {u : V}
    (hu : u∈(RS.res i).verts) : u∈RS.allVerts :=
  Finset.mem_biUnion.mpr ⟨i,Finset.mem_univ _,hu⟩

/-- One genuine serial connector between prescribed terminal points
of fresh distinct reservoirs. The only newly occupied non-reservoir
vertices are in a small set disjoint from the entire protected bank
and all previously forbidden connector interiors. -/
theorem physical_reservoir_join (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W) {i j : Fin (tRes W.card)} (hij : i≠j)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40)
    (a b : V) (ha : a∈(RS.res i).verts) (hb : b∈(RS.res j).verts) :
    ∃ (q : G.Walk a b) (Y : Finset V),
      q.IsPath∧1≤q.length∧q.length≤6*H W.card+2∧
      Y.card≤2*(H W.card+1)+2∧Disjoint Y X∧Disjoint Y RS.allVerts∧
      (∀w∈q.support,w∈Y∨w∈(RS.res i).verts∨w∈(RS.res j).verts) := by
  classical
  obtain ⟨u,hu,v,hv,c,hc,hclo,hchi,hcInt⟩ := connection_rule G hW hOk RS hij hX
  obtain ⟨p,hp,hpl,_⟩ := (RS.res i).treePath a ha u hu
  obtain ⟨r,hr,hrl,_⟩ := (RS.res j).treePath v hv b hb
  let pG := p.mapLe (subG_le G (RS.res i).verts)
  let cG := c.mapLe (subG_le G W)
  let rG := r.mapLe (subG_le G (RS.res j).verts)
  have hpG : pG.IsPath := hp.mapLe _
  have hcG : cG.IsPath := hc.mapLe _
  have hrG : rG.IsPath := hr.mapLe _
  have hpS : ∀w∈pG.support,w∈(RS.res i).verts := by
    intro w hw
    exact walk_support_subset_of_subG p ha w (by simpa only [pG,walk_support_mapLe] using hw)
  have hrS : ∀w∈rG.support,w∈(RS.res j).verts := by
    intro w hw
    exact walk_support_subset_of_subG r hv w (by simpa only [rG,walk_support_mapLe] using hw)
  have hcS : ∀w∈cG.support,w∈c.support := by
    intro w hw
    simpa only [cG,walk_support_mapLe] using hw
  have hDis := RS.disjoint i j hij
  have hpC : ∀w∈pG.support,w∈cG.support→w=u := by
    intro w hw hw'
    by_contra hn
    have hnv : w≠v := fun h=>Finset.disjoint_left.mp hDis (hpS w hw) (h.symm ▸ hv)
    exact (hcInt w (hcS w hw') hn hnv).2 (reservoir_vertex_in_all RS i (hpS w hw))
  have hcR : ∀w∈cG.support,w∈rG.support→w=v := by
    intro w hw hw'
    by_contra hn
    have hnu : w≠u := fun h=>Finset.disjoint_left.mp hDis (h.symm ▸ hu) (hrS w hw')
    exact (hcInt w (hcS w hw) hnu hn).2 (reservoir_vertex_in_all RS j (hrS w hw'))
  let q := (pG.append cG).append rG
  have hq : q.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj
      (Erdos64VivianAssembly.isPath_append_of_disj hpG hcG hpC) hrG
    intro w hw hw'
    rcases walk_support_append_mem pG cG hw with h|h
    · exact (Finset.disjoint_left.mp hDis (hpS w h) (hrS w hw')).elim
    · exact hcR w h hw'
  let Y := c.support.toFinset\RS.allVerts
  have hYcard : Y.card≤2*(H W.card+1)+2 := by
    have h1 := Finset.card_le_card (show Y⊆c.support.toFinset from Finset.sdiff_subset)
    have h2 := TheoremC.walk_support_toFinset_card_le c
    omega
  have hYX : Disjoint Y X := by
    rw [Finset.disjoint_left]
    intro w hw hwX
    obtain ⟨hwc,hwn⟩ := Finset.mem_sdiff.mp hw
    have hnu : w≠u := fun h=>hwn (h.symm ▸ reservoir_vertex_in_all RS i hu)
    have hnv : w≠v := fun h=>hwn (h.symm ▸ reservoir_vertex_in_all RS j hv)
    exact (hcInt w (List.mem_toFinset.mp hwc) hnu hnv).1 hwX
  refine ⟨q,Y,hq,?_,?_,hYcard,hYX,(Finset.disjoint_left.mpr (fun w hw hw'=>(Finset.mem_sdiff.mp hw).2 hw')),?_⟩
  · simp only [q,pG,cG,rG,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_mapLe]
    omega
  · simp only [q,pG,cG,rG,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_mapLe]
    omega
  · intro w hw
    rcases walk_support_append_mem _ _ hw with h|h
    · rcases walk_support_append_mem _ _ h with h|h
      · exact Or.inr (Or.inl (hpS w h))
      · by_cases hwu : w=u
        · exact Or.inr (Or.inl (hwu.symm ▸ hu))
        by_cases hwv : w=v
        · exact Or.inr (Or.inr (hwv.symm ▸ hv))
        exact Or.inl (Finset.mem_sdiff.mpr ⟨List.mem_toFinset.mpr (hcS w h),(hcInt w (hcS w h) hwu hwv).2⟩)
    · exact Or.inr (Or.inr (hrS w h))

#print axioms physical_reservoir_join
end VivianPortFlow
