import VivianLargeCubicRoutes
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Extend a protected route to a fresh reservoir by a fixed genuine
path. The new endpoint meets its reservoir only at the first contact.
This distinction permits further extension and a terminal parity join. -/
theorem ProtectedFamily.extend {G : SimpleGraph V} {W X : Finset V}
    {RS : ReservoirSystem G W} (P : ProtectedFamily RS)
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40) (hPX : P.thin⊆X)
    (next : Fin (tRes W.card)) (hn : next∉P.used) :
    ∃ (R : ProtectedFamily RS) (Y : Finset V),
      R.left=P.left∧R.right=next∧R.leftPt=P.leftPt∧
      R.used=insert next P.used∧R.thin=P.thin∪Y∧
      Y.card≤2*(H W.card+1)+2∧Disjoint Y X∧Disjoint Y RS.allVerts∧
      P.base+1≤R.base∧R.base≤P.base+4*H W.card+2∧R.span=P.span := by
  classical
  have hne : P.right≠next := fun h=>hn (h ▸ P.right_used)
  obtain ⟨u,hu,v,hv,c,hc,hclo,hchi,hcInt⟩ := connection_rule G hW hOk RS hne hX
  obtain ⟨p,hp,hpl,_⟩ := (RS.res P.right).treePath P.rightPt P.right_mem u hu
  let pG := p.mapLe (subG_le G (RS.res P.right).verts)
  let cG := c.mapLe (subG_le G W)
  have hpG : pG.IsPath := hp.mapLe _
  have hcG : cG.IsPath := hc.mapLe _
  have hpS : ∀w∈pG.support,w∈(RS.res P.right).verts := by
    intro w hw
    exact walk_support_subset_of_subG p P.right_mem w (by simpa only [pG,walk_support_mapLe] using hw)
  have hcS : ∀w∈cG.support,w∈c.support := by intro w hw;simpa only [cG,walk_support_mapLe] using hw
  let tail := pG.append cG
  have htail : tail.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hpG hcG
    intro w hw hw'
    by_contra hn'
    have hnv : w≠v := fun h=>Finset.disjoint_left.mp (RS.disjoint _ _ hne) (hpS w hw) (h.symm ▸ hv)
    exact (hcInt w (hcS w hw') hn' hnv).2 (reservoir_vertex_in_all RS _ (hpS w hw))
  let Y := c.support.toFinset\RS.allVerts
  have hYcard : Y.card≤2*(H W.card+1)+2 := by
    have h1 := Finset.card_le_card (show Y⊆c.support.toFinset from Finset.sdiff_subset)
    have h2 := TheoremC.walk_support_toFinset_card_le c
    omega
  have hYX : Disjoint Y X := by
    rw [Finset.disjoint_left]
    intro w hw hwX
    obtain ⟨hwc,hwn⟩ := Finset.mem_sdiff.mp hw
    have hnu : w≠u := fun h=>hwn (h.symm ▸ reservoir_vertex_in_all RS _ hu)
    have hnv : w≠v := fun h=>hwn (h.symm ▸ reservoir_vertex_in_all RS _ hv)
    exact (hcInt w (List.mem_toFinset.mp hwc) hnu hnv).1 hwX
  have hYR : Disjoint Y RS.allVerts := Finset.disjoint_left.mpr (fun w hw hr=>(Finset.mem_sdiff.mp hw).2 hr)
  let C : Set V := ↑Y ∪ ↑(RS.res P.right).verts ∪ {v}
  have hC : ∀w∈tail.support,w∈C := by
    intro w hw
    rcases walk_support_append_mem pG cG hw with h|h
    · exact Or.inl (Or.inr (hpS w h))
    · by_cases hwu : w=u
      · exact Or.inl (Or.inr (hwu.symm ▸ hu))
      by_cases hwv : w=v
      · exact Or.inr hwv
      exact Or.inl (Or.inl (Finset.mem_sdiff.mpr ⟨List.mem_toFinset.mpr (hcS w h),(hcInt w (hcS w h) hwu hwv).2⟩))
  have hPC : ∀w∈P.carrier,w∈C→w=P.rightPt := by
    intro w hw hc
    rcases hc with (h|h)|h
    · rcases P.carrier_sub w hw with hP|⟨i,hi,hw'⟩
      · exact (Finset.disjoint_left.mp hYX h (hPX hP)).elim
      · exact (Finset.disjoint_left.mp hYR h (reservoir_vertex_in_all RS _ hw')).elim
    · exact P.right_only w hw h
    · have hres : w∈(RS.res next).verts := (Set.mem_singleton_iff.mp h).symm ▸ hv
      rcases P.carrier_sub w hw with hP|⟨i,hi,hw'⟩
      · exact (Finset.disjoint_left.mp P.thin_no_res hP (reservoir_vertex_in_all RS _ hres)).elim
      · exact (Finset.disjoint_left.mp (RS.disjoint i next (fun e=>hn (e ▸ hi))) hw' hres).elim
  have hfix : AdjustableFamily G P.rightPt v C tail.length 0 := by
    intro k hk
    have : k=0 := by omega
    subst k
    exact ⟨tail,htail,by simp,hC⟩
  have hf := append_adjustable_families G P.leftPt P.rightPt v P.carrier C P.base tail.length P.span 0 P.family hfix hPC
  let R : ProtectedFamily RS := {
    left := P.left
    right := next
    leftPt := P.leftPt
    rightPt := v
    left_mem := P.left_mem
    right_mem := hv
    ne := fun h=>hn (h ▸ P.left_used)
    used := insert next P.used
    left_used := Finset.mem_insert_of_mem P.left_used
    right_used := Finset.mem_insert_self _ _
    thin := P.thin∪Y
    thin_no_res := Finset.disjoint_union_left.mpr ⟨P.thin_no_res,hYR⟩
    carrier := P.carrier∪C
    carrier_sub := by
      intro w hw
      rcases hw with h|h
      · rcases P.carrier_sub w h with h|⟨i,hi,h⟩
        · exact Or.inl (Finset.mem_union_left _ h)
        · exact Or.inr ⟨i,Finset.mem_insert_of_mem hi,h⟩
      · rcases h with (h|h)|h
        · exact Or.inl (Finset.mem_union_right _ h)
        · exact Or.inr ⟨P.right,Finset.mem_insert_of_mem P.right_used,h⟩
        · exact Or.inr ⟨next,Finset.mem_insert_self _ _,(Set.mem_singleton_iff.mp h).symm ▸ hv⟩
    left_only := by
      intro w hw hres
      rcases hw with h|h
      · exact P.left_only w h hres
      · rcases h with (h|h)|h
        · exact (Finset.disjoint_left.mp hYR h (reservoir_vertex_in_all RS _ hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint _ _ P.ne) hres h).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint P.left next (fun e=>hn (e ▸ P.left_used))) hres
            ((Set.mem_singleton_iff.mp h).symm ▸ hv)).elim
    right_only := by
      intro w hw hres
      rcases hw with h|h
      · rcases P.carrier_sub w h with h|⟨i,hi,h⟩
        · exact (Finset.disjoint_left.mp P.thin_no_res h (reservoir_vertex_in_all RS _ hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint i next (fun e=>hn (e ▸ hi))) h hres).elim
      · rcases h with (h|h)|h
        · exact (Finset.disjoint_left.mp hYR h (reservoir_vertex_in_all RS _ hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint _ _ hne) h hres).elim
        · exact h
    base := P.base+tail.length
    span := P.span
    family := by simpa using hf }
  refine ⟨R,Y,rfl,rfl,rfl,rfl,rfl,hYcard,hYX,hYR,?_,?_,rfl⟩
  · change P.base+1≤P.base+tail.length
    simp only [tail,pG,cG,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_mapLe]
    omega
  · change P.base+tail.length≤P.base+4*H W.card+2
    simp only [tail,pG,cG,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_mapLe]
    omega

#print axioms ProtectedFamily.extend
end VivianPortFlow
