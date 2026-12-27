import VivianTwoMarker
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Restore a marker between the two actual ports; the marker is auxiliary only. -/
noncomputable def markerGraph (G : SimpleGraph V) (L : Finset V) (x y : V)
    (hxy : x≠y) (hx : x∈L) (hy : y∈L) : SimpleGraph V where
  Adj u v := (u∈L∧v∈L∧G.Adj u v) ∨ (u=x∧v=y) ∨ (u=y∧v=x)
  symm := ⟨by
    intro u v h
    rcases h with ⟨hu,hv,ha⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · exact Or.inl ⟨hv,hu,G.symm.1 _ _ ha⟩
    · exact Or.inr (Or.inr ⟨rfl,rfl⟩)
    · exact Or.inr (Or.inl ⟨rfl,rfl⟩)⟩
  loopless := ⟨by
    intro v h
    rcases h with ⟨_,_,h⟩|⟨a,b⟩|⟨a,b⟩
    · exact G.loopless.irrefl v h
    · exact hxy (a.symm.trans b)
    · exact hxy (b.symm.trans a)⟩

theorem marker_support (G : SimpleGraph V) (L : Finset V) (x y : V)
    (hxy : x≠y) (hx : x∈L) (hy : y∈L) :
    SupportedOn (markerGraph G L x y hxy hx hy) L := by
  intro u v h
  rcases h with ⟨hu,hv,_⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact ⟨hu,hv⟩
  · exact ⟨hx,hy⟩
  · exact ⟨hy,hx⟩

theorem marker_degree (G : SimpleGraph V) {W L : Finset V}
    (he : EligibleShore G W L) (hcubic : ∀v,G.degree v=3)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y)
    (u : V) (hu : u∈L) :
    (markerGraph G L x y hxy hx hy).degree u=3 := by
  classical
  let H := markerGraph G L x y hxy hx hy
  have hdeg := eligible_min_internal_degree_two G he hcubic u hu
  have hinner : (G.neighborFinset u∩L).card=degIn G L u := by
    unfold degIn
    congr 1
    ext v
    simp [and_comm]
  have hsplit := Finset.card_sdiff_add_card_inter (G.neighborFinset u) L
  rw [SimpleGraph.card_neighborFinset_eq_degree,hcubic u] at hsplit
  by_cases hux : u=x
  · subst u
    have hN : H.neighborFinset x=insert y (G.neighborFinset x∩L) := by
      ext v
      rw [SimpleGraph.mem_neighborFinset]
      change (x∈L∧v∈L∧G.Adj x v)∨(x=x∧v=y)∨(x=y∧v=x) ↔ _
      simp [hx,hxy,or_comm,and_comm]
    have hp : x∈portSet G L := by rw [hP];simp
    obtain ⟨_,v,hv,ha⟩ := (mem_portSet G L x).mp hp
    have hOut : 0<(G.neighborFinset x\L).card :=
      Finset.card_pos.mpr ⟨v,Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G x v).mpr ha,hv⟩⟩
    change H.degree x=3
    rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp [hnAdj])]
    omega
  · by_cases huy : u=y
    · subst u
      have hN : H.neighborFinset y=insert x (G.neighborFinset y∩L) := by
        ext v
        rw [SimpleGraph.mem_neighborFinset]
        change (y∈L∧v∈L∧G.Adj y v)∨(y=x∧v=y)∨(y=y∧v=x) ↔ _
        simp [hy,hxy.symm,or_comm,and_comm]
      have hp : y∈portSet G L := by rw [hP];simp
      obtain ⟨_,v,hv,ha⟩ := (mem_portSet G L y).mp hp
      have hOut : 0<(G.neighborFinset y\L).card :=
        Finset.card_pos.mpr ⟨v,Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G y v).mpr ha,hv⟩⟩
      have hn : ¬G.Adj y x := fun h=>hnAdj (G.symm.1 _ _ h)
      change H.degree y=3
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp [hn])]
      omega
    · have hN : H.neighborFinset u=(G.neighborFinset u∩L) := by
        ext v
        rw [SimpleGraph.mem_neighborFinset]
        change (u∈L∧v∈L∧G.Adj u v)∨(u=x∧v=y)∨(u=y∧v=x) ↔ _
        simp [hu,hux,huy,and_comm]
      have hp : u∉portSet G L := by rw [hP];simp [hux,huy]
      have hOutZero : G.neighborFinset u\L=∅ := by
        apply Finset.eq_empty_iff_forall_notMem.mpr
        intro v hv
        obtain ⟨hvN,hvC⟩ := Finset.mem_sdiff.mp hv
        exact hp ((mem_portSet G L u).mpr ⟨hu,v,hvC,(SimpleGraph.mem_neighborFinset G u v).mp hvN⟩)
      rw [hOutZero,Finset.card_empty] at hsplit
      change H.degree u=3
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN]
      omega

theorem marker_cut_eq (G : SimpleGraph V) {W L S : Finset V}
    (he : EligibleShore G W L) (hcubic : ∀v,G.degree v=3)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y)
    (hS : S⊆L) (hNot : ¬(x∈S∧y∈S)) :
    (orientedCut (markerGraph G L x y hxy hx hy) S).card=(orientedCut G S).card := by
  classical
  let H := markerGraph G L x y hxy hx hy
  have h1 := outgoing_card_eq_sum H S
  have h2 := outgoing_card_eq_sum G S
  rw [Finset.sum_congr rfl (fun v hv=>marker_degree G he hcubic x y hxy hx hy hP hnAdj v (hS hv))] at h1
  rw [Finset.sum_congr rfl (fun v _=>hcubic v)] at h2
  rw [outgoing_partition] at h1 h2
  have hEq : internalArcs H S=internalArcs G S := by
    ext p
    obtain ⟨u,v⟩ := p
    simp only [internalArcs,Finset.product_eq_sprod,Finset.mem_filter,Finset.mem_product]
    constructor
    · rintro ⟨⟨hu,hv⟩,ha⟩
      rcases ha with ⟨_,_,ha⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
      · exact ⟨⟨hu,hv⟩,ha⟩
      · exact (hNot ⟨hu,hv⟩).elim
      · exact (hNot ⟨hv,hu⟩).elim
    · rintro ⟨⟨hu,hv⟩,ha⟩
      exact ⟨⟨hu,hv⟩,Or.inl ⟨hS hu,hS hv,ha⟩⟩
  rw [hEq] at h1
  change (orientedCut H S).card=(orientedCut G S).card
  omega

theorem innermost_marker_cut_ge_three (G : SimpleGraph V) {W L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (hL : InnermostTwoShore G W L)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y) :
    ∀ S⊆L, S.Nonempty→(L\S).Nonempty→
      3≤(orientedCut (markerGraph G L x y hxy hx hy) S).card := by
  classical
  let H := markerGraph G L x y hxy hx hy
  have he := two_shore_is_eligible G hG hW hL.1 hL.2.1
  have hbase : ∀S⊆L,S.Nonempty→(L\S).Nonempty→¬(x∈S∧y∈S)→3≤(orientedCut H S).card := by
    intro S hS hn hcomp hNot
    by_cases hs : S.card=1
    · obtain ⟨u,rfl⟩ := Finset.card_eq_one.mp hs
      rw [singleton_cut_eq_degree]
      exact le_of_eq (marker_degree G he hcubic x y hxy hx hy hP hnAdj u (hS (Finset.mem_singleton_self _))).symm
    · have hCard := Finset.card_pos.mpr hn
      have hCompCard := Finset.card_pos.mpr hcomp
      have hDiff := Finset.card_sdiff_of_subset hS
      rw [marker_cut_eq G he hcubic x y hxy hx hy hP hnAdj hS hNot]
      exact innermost_two_proper_subcut_ge_three G hG hW hcubic hL hS (by omega) (by omega)
  intro S hS hn hcomp
  by_cases hboth : x∈S∧y∈S
  · have hd : L\(L\S)=S := Finset.sdiff_sdiff_eq_self hS
    have hcut := hbase (L\S) Finset.sdiff_subset hcomp (hd.symm ▸ hn)
      (fun h=> (Finset.mem_sdiff.mp h.1).2 hboth.1)
    have hEq := cut_complement_in_support H L S (marker_support G L x y hxy hx hy) hS
    change 3≤(orientedCut H S).card
    omega
  · exact hbase S hS hn hcomp hboth

theorem innermost_marker_no_separator (G : SimpleGraph V) {W L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (hL : InnermostTwoShore G W L)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y)
    (A B X : Finset V) (hA : A⊆L) (hB : B⊆L) (hX : X⊆L)
    (hcover : L⊆A∪B∪X) (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hXc : X.card<3) :
    ∃a∈A,∃b∈B,(markerGraph G L x y hxy hx hy).Adj a b :=
  cubic_three_cut_no_separator _ L A B X (marker_support G L x y hxy hx hy)
    hA hB hX hcover hAB hAX hBX
    (marker_degree G (two_shore_is_eligible G hG hW hL.1 hL.2.1) hcubic x y hxy hx hy hP hnAdj)
    (innermost_marker_cut_ge_three G hG hW hcubic hL x y hxy hx hy hP hnAdj)
    hAn hBn (by omega)

#print axioms innermost_marker_no_separator
end VivianPortFlow
