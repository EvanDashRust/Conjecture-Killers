import VivianLocallyCubicApex
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem marker_degree_on (G : SimpleGraph V) {W L : Finset V}
    (he : EligibleShore G W L) (hcubic : ∀v∈L,G.degree v=3)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y)
    (u : V) (hu : u∈L) :
    (markerGraph G L x y hxy hx hy).degree u=3 := by
  classical
  let H := markerGraph G L x y hxy hx hy
  have hdeg := eligible_min_internal_degree_two_on G he hcubic u hu
  have hinner : (G.neighborFinset u∩L).card=degIn G L u := by
    unfold degIn
    congr 1
    ext v
    simp [and_comm]
  have hsplit := Finset.card_sdiff_add_card_inter (G.neighborFinset u) L
  rw [SimpleGraph.card_neighborFinset_eq_degree,hcubic u hu] at hsplit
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

theorem marker_cut_eq_on (G : SimpleGraph V) {W L S : Finset V}
    (he : EligibleShore G W L) (hcubic : ∀v∈L,G.degree v=3)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y)
    (hS : S⊆L) (hNot : ¬(x∈S∧y∈S)) :
    (orientedCut (markerGraph G L x y hxy hx hy) S).card=(orientedCut G S).card := by
  classical
  let H := markerGraph G L x y hxy hx hy
  have h1 := outgoing_card_eq_sum H S
  have h2 := outgoing_card_eq_sum G S
  rw [Finset.sum_congr rfl (fun v hv=>marker_degree_on G he hcubic x y hxy hx hy hP hnAdj v (hS hv))] at h1
  rw [Finset.sum_congr rfl (fun v hv=>hcubic v (hS hv))] at h2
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


theorem shore_shortest_path_outside_neighbor_on (G : SimpleGraph V) {W L : Finset V}
    (he : EligibleShore G W L) (hcubic : ∀v∈L,G.degree v=3)
    (x y : V) (hx : x∈L) (hy : y∈L) (hxy : x≠y) :
    ∃ P : G.Walk x y, P.IsPath ∧
      (∀v∈P.support,v∈L)∧
      ∃ w∈L,w∉P.support∧G.Adj x w := by
  classical
  let H := G.induce (↑L : Set V)
  letI : DecidableEq ↥(↑L : Set V) := Classical.decEq _
  letI : BEq ↥(↑L : Set V) := instBEqOfDecidableEq
  let a : ↥(↑L : Set V) := ⟨x,hx⟩
  let b : ↥(↑L : Set V) := ⟨y,hy⟩
  have hab : a≠b := fun h=>hxy (congrArg Subtype.val h)
  obtain ⟨root,hroot⟩ := he.1.2.2.2.1
  have hconn := rootedConnected_induce_connected G hroot
  obtain ⟨p,hpLen⟩ := (hconn a b).exists_walk_length_eq_dist
  have hp : p.IsPath := p.isPath_of_length_eq_dist hpLen
  let f : H→g G := ⟨Subtype.val,fun h=>h⟩
  have hf : Function.Injective f := Subtype.val_injective
  let P := p.map f
  have hP : P.IsPath := hp.map hf
  have hPC : ∀v∈P.support,v∈L := by
    intro v hv
    rw [SimpleGraph.Walk.support_map] at hv
    obtain ⟨u,_,rfl⟩ := List.mem_map.mp hv
    exact u.property
  have hn : ¬p.Nil := SimpleGraph.Walk.not_nil_of_ne hab
  have hsAdj := p.adj_snd hn
  have hdeg : 2≤degIn G L (x) := eligible_min_internal_degree_two_on G he hcubic _ hx
  have hfilter : 1<(L.filter (fun u=>G.Adj (x) u)).card := by
    change 2≤(L.filter (fun u=>G.Adj (x) u)).card at hdeg
    omega
  obtain ⟨w,hw,hwne⟩ := Finset.exists_mem_ne hfilter p.snd.val
  obtain ⟨hwC,hwAdj⟩ := Finset.mem_filter.mp hw
  refine ⟨P,hP,hPC,w,hwC,?_,hwAdj⟩
  intro hwP
  rw [SimpleGraph.Walk.support_map] at hwP
  obtain ⟨w',hw'p,he⟩ := List.mem_map.mp hwP
  change w'.val=w at he
  have hw'a : H.Adj a w' := by change G.Adj (x) w'.val;rw [he];exact hwAdj
  have hne' : w'≠p.snd := fun h=>hwne (he.symm.trans (congrArg Subtype.val h))
  let r := p.dropUntil w' hw'p
  let p' : H.Walk a b := .cons hw'a r
  have hshort := H.dist_le p'
  rw [←hpLen] at hshort
  have hidx1 : 1<List.idxOf w' p.support := by
    by_contra h
    have hcases : List.idxOf w' p.support=0∨List.idxOf w' p.support=1 := by omega
    have hg : p.getVert (List.idxOf w' p.support) = w' := p.getVert_support_idxOf hw'p
    rcases hcases with h0|h1
    · rw [h0,SimpleGraph.Walk.getVert_zero] at hg
      exact H.ne_of_adj hw'a hg
    · rw [h1] at hg
      exact hne' hg.symm
  simp only [p',SimpleGraph.Walk.length_cons] at hshort
  have hlen : r.length=p.length-List.idxOf w' p.support := p.length_dropUntil hw'p
  have hbnd := p.length_takeUntil_le_length hw'p
  rw [SimpleGraph.Walk.length_takeUntil] at hbnd
  omega


lemma module_nonempty_cut_ge_two_local_on (G : SimpleGraph V) {W L S : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card)
    (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3) (hL : SmallShore G W L)
    (hS : S⊆L) (hne : S.Nonempty) : 2≤(orientedCut G S).card := by
  by_contra h
  have hpos := Finset.card_pos.mpr hne
  have hs3 : 3≤S.card := by
    by_contra hn
    have hd := cubic_shore_degree_sum G S (fun v hv=>hcubic v (hS hv))
    have hE := (G.induce (↑S : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥S).choose 2 at hE
    rw [Fintype.card_coe] at hE
    have hcases : S.card=1∨S.card=2 := by omega
    rcases hcases with h1|h2
    · obtain ⟨u,rfl⟩ := Finset.card_eq_one.mp h1
      have huL : u∈L := hS (Finset.mem_singleton_self _)
      rw [singleton_cut_eq_degree,hcubic u huL] at h
      omega
    · rw [h2] at hE hd
      norm_num at hE
      omega
  obtain ⟨v,p,hp⟩ := cubic_small_edge_cut_has_cycle G S hs3 (fun v hv=>hcubic v (hS hv)) (by omega)
  obtain ⟨C,hCS,hroot,hcut,hcyc⟩ := cyclic_component_cut_subset G S p hp
  have hCcard := (Finset.card_le_card hCS).trans ((Finset.card_le_card hS).trans hL.2.1)
  have hCcut := Finset.card_le_card hcut
  have hC : SmallShore G W C :=
    ⟨(hCS.trans hS).trans hL.1,hCcard,by omega,⟨v.val,hroot⟩,hcyc⟩
  have hmin := hG C hC
  omega

theorem innermost_two_proper_subcut_ge_three_local_on (G : SimpleGraph V) {W L S : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3)
    (hL : InnermostTwoShore G W L) (hS : S⊆L) (hs2 : 2≤S.card) (hproper : S.card<L.card) :
    3≤(orientedCut G S).card := by
  by_contra hn
  have hmin := module_nonempty_cut_ge_two_local_on G hG hW hcubic hL.1 hS (Finset.card_pos.mp (by omega))
  have hcut : (orientedCut G S).card=2 := by omega
  have hs3 : 3≤S.card := by
    by_contra h
    have h2 : S.card=2 := by omega
    have hds := cubic_shore_degree_sum G S (fun u hu=>hcubic u (hS hu))
    have hE := (G.induce (↑S : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥S).choose 2 at hE
    rw [Fintype.card_coe,h2] at hE
    norm_num at hE
    omega
  obtain ⟨v,p,hp⟩ := cubic_small_edge_cut_has_cycle G S hs3 (fun v hv=>hcubic v (hS hv)) (by omega)
  obtain ⟨D,hDS,hroot,hcut',hcyc⟩ := cyclic_component_cut_subset G S p hp
  have hDcard := Finset.card_le_card hDS
  have hSL := Finset.card_le_card hS
  have hdcut := Finset.card_le_card hcut'
  have hDcut := module_nonempty_cut_ge_two_local_on G hG hW hcubic hL.1 (hDS.trans hS) ⟨v.val,hroot.1⟩
  have hD2 : (orientedCut G D).card=2 := by omega
  have hD : SmallShore G W D :=
    ⟨(hDS.trans hS).trans hL.1.1,hDcard.trans (hSL.trans hL.1.2.1),by omega,⟨v.val,hroot⟩,hcyc⟩
  exact (Nat.not_lt_of_ge (hL.2.2 D (hDS.trans hS) hD hD2)) (hDcard.trans_lt hproper)

/-- All small shores of cut two are eligible when the host is
two-edge-connected and has a sufficiently large W. -/

theorem innermost_two_ports_local_on (G : SimpleGraph V) {W L : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3)
    (hL : InnermostTwoShore G W L) :
    4≤L.card∧∃x y,x≠y∧portSet G L={x,y} := by
  have hsize := smallShore_card_ge_three G hL.1
  have hEq := cubic_shore_degree_sum G L (hcubic)
  rw [hL.2.1] at hEq
  have h4 : 4≤L.card := by omega
  have he := two_shore_is_eligible_local G hG hW hL.1 hL.2.1
  have hpc : (portSet G L).card=2 := (eligible_port_card_on G he hcubic).trans hL.2.1
  obtain ⟨x,y,hxy,hp⟩ := Finset.card_eq_two.mp hpc
  exact ⟨h4,x,y,hxy,hp⟩


theorem innermost_ports_nonadjacent_local_on (G : SimpleGraph V) {W L : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3)
    (hL : InnermostTwoShore G W L) {x y z : V}
    (hxy : x≠y) (hP : portSet G L={x,y}) (hz : z∉L) : ¬G.Adj x y := by
  classical
  intro hAdj
  have hxP : x∈portSet G L := by rw [hP];simp
  have hyP : y∈portSet G L := by rw [hP];simp
  have hxL := port_set_subset G L hxP
  have hyL := port_set_subset G L hyP
  have hxz : x≠z := fun h=>hz (h ▸ hxL)
  have hyz : y≠z := fun h=>hz (h ▸ hyL)
  have he := two_shore_is_eligible_local G hG hW hL.1 hL.2.1
  let H := apexGraph G L z hz
  let U := insert z L
  let X : Finset V := {x,y,z}
  have hU : SupportedOn H U := fun h=>apex_support G L z hz h
  have hX : X⊆U := by
    intro v hv
    simp only [X,Finset.mem_insert,Finset.mem_singleton] at hv
    rcases hv with rfl|rfl|rfl
    · exact Finset.mem_insert_of_mem hxL
    · exact Finset.mem_insert_of_mem hyL
    · exact Finset.mem_insert_self _ _
  have hxyH : H.Adj x y := (apex_adj_center G L z hz hxL hyL).mpr hAdj
  have hxzH : H.Adj x z := Or.inr (Or.inr ⟨rfl,hxP⟩)
  have hyzH : H.Adj y z := Or.inr (Or.inr ⟨rfl,hyP⟩)
  let E : Finset (V×V) := {(x,y),(y,x),(x,z),(z,x),(y,z),(z,y)}
  have hE : E⊆internalArcs H X := by
    intro e he
    simp only [E,Finset.mem_insert,Finset.mem_singleton] at he
    rcases he with rfl|rfl|rfl|rfl|rfl|rfl
    all_goals
      apply Finset.mem_filter.mpr
      constructor
      · exact Finset.mem_product.mpr ⟨by simp [X],by simp [X]⟩
      · first | exact hxyH | exact hxzH | exact hyzH | exact (H.symm.1 _ _ hxyH) | exact (H.symm.1 _ _ hxzH) | exact (H.symm.1 _ _ hyzH)
  have hEcard : E.card=6 := by
    simp [E,Prod.mk.injEq,hxy,hxy.symm,hxz,hxz.symm,hyz,hyz.symm]
  have hInt := Finset.card_le_card hE
  rw [hEcard] at hInt
  have hdegX : ∑v∈X,H.degree v=8 := by
    have hx := apex_center_degree_on G he hcubic z hz x hxL
    have hy := apex_center_degree_on G he hcubic z hz y hyL
    have hzD := apex_degree_on G he hcubic z hz
    rw [hL.2.1] at hzD
    unfold X
    rw [Finset.sum_insert (by simp [hxy,hxz]),Finset.sum_insert (by simp [hyz]),Finset.sum_singleton]
    change (apexGraph G L z hz).degree x+((apexGraph G L z hz).degree y+(apexGraph G L z hz).degree z)=8;omega
  have hOut := outgoing_card_eq_sum H X
  rw [outgoing_partition,hdegX] at hOut
  have hcutX : (orientedCut H X).card≤2 := by omega
  let S := L\({x,y}:Finset V)
  have hS : S=U\X := by
    ext v
    simp only [S,U,X,Finset.mem_sdiff,Finset.mem_insert,Finset.mem_singleton,not_or]
    constructor
    · rintro ⟨hv,hx',hy'⟩
      exact ⟨Or.inr hv,hx',hy',fun he=>hz (he ▸ hv)⟩
    · rintro ⟨hv,hx',hy',hz'⟩
      exact ⟨hv.resolve_left hz',hx',hy'⟩
  have hcutS := cut_complement_in_support H U X hU hX
  rw [←hS] at hcutS
  have hPres := apex_preserves_physical_cut_on G he hcubic (show S⊆L from Finset.sdiff_subset) z hz
  change (orientedCut H S).card=(orientedCut G S).card at hPres
  have hsize : 4≤L.card := (innermost_two_ports_local_on G hG hW hcubic hL).1
  have hxySub : ({x,y}:Finset V)⊆L := by intro v hv;simp only [Finset.mem_insert,Finset.mem_singleton] at hv;rcases hv with rfl|rfl <;> assumption
  have hsCard : S.card=L.card-2 := by
    unfold S
    rw [Finset.card_sdiff_of_subset hxySub,Finset.card_pair hxy]
  have hProperCut := innermost_two_proper_subcut_ge_three_local_on G hG hW hcubic hL
    (show S⊆L from Finset.sdiff_subset) (by omega) (by omega)
  omega


theorem innermost_marker_cut_ge_three_local_on (G : SimpleGraph V) {W L : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3)
    (hL : InnermostTwoShore G W L)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y) :
    ∀ S⊆L, S.Nonempty→(L\S).Nonempty→
      3≤(orientedCut (markerGraph G L x y hxy hx hy) S).card := by
  classical
  let H := markerGraph G L x y hxy hx hy
  have he := two_shore_is_eligible_local G hG hW hL.1 hL.2.1
  have hbase : ∀S⊆L,S.Nonempty→(L\S).Nonempty→¬(x∈S∧y∈S)→3≤(orientedCut H S).card := by
    intro S hS hn hcomp hNot
    by_cases hs : S.card=1
    · obtain ⟨u,rfl⟩ := Finset.card_eq_one.mp hs
      rw [singleton_cut_eq_degree]
      exact le_of_eq (marker_degree_on G he hcubic x y hxy hx hy hP hnAdj u (hS (Finset.mem_singleton_self _))).symm
    · have hCard := Finset.card_pos.mpr hn
      have hCompCard := Finset.card_pos.mpr hcomp
      have hDiff := Finset.card_sdiff_of_subset hS
      rw [marker_cut_eq_on G he hcubic x y hxy hx hy hP hnAdj hS hNot]
      exact innermost_two_proper_subcut_ge_three_local_on G hG hW hcubic hL hS (by omega) (by omega)
  intro S hS hn hcomp
  by_cases hboth : x∈S∧y∈S
  · have hd : L\(L\S)=S := Finset.sdiff_sdiff_eq_self hS
    have hcut := hbase (L\S) Finset.sdiff_subset hcomp (hd.symm ▸ hn)
      (fun h=> (Finset.mem_sdiff.mp h.1).2 hboth.1)
    have hEq := cut_complement_in_support H L S (marker_support G L x y hxy hx hy) hS
    change 3≤(orientedCut H S).card
    omega
  · exact hbase S hS hn hcomp hboth

theorem innermost_marker_no_separator_local_on (G : SimpleGraph V) {W L : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3)
    (hL : InnermostTwoShore G W L)
    (x y : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (hnAdj : ¬G.Adj x y)
    (A B X : Finset V) (hA : A⊆L) (hB : B⊆L) (hX : X⊆L)
    (hcover : L⊆A∪B∪X) (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hXc : X.card<3) :
    ∃a∈A,∃b∈B,(markerGraph G L x y hxy hx hy).Adj a b :=
  cubic_three_cut_no_separator _ L A B X (marker_support G L x y hxy hx hy)
    hA hB hX hcover hAB hAX hBX
    (marker_degree_on G (two_shore_is_eligible_local G hG hW hL.1 hL.2.1) hcubic x y hxy hx hy hP hnAdj)
    (innermost_marker_cut_ge_three_local_on G hG hW hcubic hL x y hxy hx hy hP hnAdj)
    hAn hBn (by omega)


theorem innermost_signed_three_local_on (G : SimpleGraph V) {W L : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈L,G.degree v=3)
    (hL : InnermostTwoShore G W L)
    (x y t : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (ht : t∉L) :
    PhysicalSignedThree G L x y := by
  classical
  have hnAdj := innermost_ports_nonadjacent_local_on G hG hW hcubic hL hxy hP ht
  have he := two_shore_is_eligible_local G hG hW hL.1 hL.2.1
  obtain ⟨P,hPath,hPC,w₀,hw₀C,hw₀Not,hw₀Adj⟩ :=
    shore_shortest_path_outside_neighbor_on G he hcubic x y hx hy hxy
  let H := markerGraph G L x y hxy hx hy
  let Q := P.support.toFinset
  let Off := (↑(L\Q):Set V)
  have hQ : Q⊆L := fun v hv=>hPC v (List.mem_toFinset.mp hv)
  have hxQ : x∈Q := List.mem_toFinset.mpr P.start_mem_support
  have hyQ : y∈Q := List.mem_toFinset.mpr P.end_mem_support
  have hQcard : 3≤Q.card := by
    have hlen : 2≤P.length := by
      by_contra hn
      have hz : P.length≠0 := fun h=>hxy (SimpleGraph.Walk.eq_of_length_eq_zero h)
      have h1 : P.length=1 := by omega
      exact hnAdj (P.adj_of_length_eq_one h1)
    unfold Q
    rw [List.toFinset_card_of_nodup hPath.support_nodup,SimpleGraph.Walk.length_support]
    omega
  have hw₀Q : w₀∉Q := fun h=>hw₀Not (List.mem_toFinset.mp h)
  have hOffQ : Disjoint Off (↑Q:Set V) := Set.disjoint_left.mpr (fun v hv hh=>(Finset.mem_sdiff.mp hv).2 hh)
  let rank : V→Nat := fun v=>P.support.idxOf v
  have hRankInj : Set.InjOn rank (↑Q:Set V) := by
    intro a ha b hb hEq
    change a∈Q at ha
    change b∈Q at hb
    rw [←P.getVert_support_idxOf (List.mem_toFinset.mp ha),←P.getVert_support_idxOf (List.mem_toFinset.mp hb)]
    exact congrArg P.getVert hEq
  have hSupp : SupportedOn H L := marker_support G L x y hxy hx hy
  have hSep := innermost_marker_no_separator_local_on G hG hW hcubic hL x y hxy hx hy hP hnAdj
  obtain ⟨ct,s,hct,hs,hsU,hDis,hInj⟩ :=
    three_fan_from_anywhere H L Q t w₀ ht hw₀C hw₀Q hQ hQcard hSupp hSep
  have hD : Function.Injective (rank∘ct) := fun a b e=>hInj (hRankInj (hct a) (hct b) e)
  obtain ⟨mid,lo,hi,hlo,hhi,hloNe,hhiNe⟩ := three_rank_median (rank∘ct) hD
  let b := ct mid
  let a₀ := ct lo
  let c₀ := ct hi
  have hbQ : b∈Q := hct mid
  have ha₀Q : a₀∈Q := hct lo
  have hc₀Q : c₀∈Q := hct hi
  have hlo' : rank a₀<rank b := hlo
  have hhi' : rank b<rank c₀ := hhi
  obtain ⟨w,hwOff,hwb,hAccess⟩ := fan_penultimate_access H Off (↑Q:Set V) hOffQ
    (Finset.mem_sdiff.mpr ⟨hw₀C,hw₀Q⟩) ct s hct hs hsU hDis mid
  have hwC : w∈L := (Finset.mem_sdiff.mp hwOff).1
  have hwQ : w∉Q := (Finset.mem_sdiff.mp hwOff).2
  have hwNot : w∉P.support := fun h=>hwQ (List.mem_toFinset.mpr h)
  obtain ⟨r₀,hr₀,hr₀U⟩ := hAccess lo hloNe
  obtain ⟨r₁,hr₁,hr₁U⟩ := hAccess hi hhiNe
  obtain ⟨ct',s',hct',hs',hsU',hDis',hInj'⟩ :=
    three_fan_from_anywhere H L Q t w ht hwC hwQ hQ hQcard hSupp hSep
  obtain ⟨a,c,hab,hcb,l,r,hTwo,_,_⟩ := force_unit_arm H Off (↑Q:Set V) hOffQ hwOff hbQ hwb
    ct' s' hct' hInj' hs' hsU' hDis'
  obtain ⟨a,c,l,r,hTwo,hla,hbc⟩ := balance_two_arms H Off (↑Q:Set V) rank hOffQ hRankInj
    hbQ ha₀Q hc₀Q hlo' hhi' l r hTwo hab hcb r₀ r₁ hr₀ hr₁ hr₀U hr₁U
  obtain ⟨hl,hr,haQ,hcQ,hac,hlU,hrU,hDis⟩ := hTwo
  have haP : a∈P.support := List.mem_toFinset.mp haQ
  have hbP : b∈P.support := List.mem_toFinset.mp hbQ
  have hcP : c∈P.support := List.mem_toFinset.mp hcQ
  have hwbG : G.Adj w b := by
    rcases hwb with ⟨_,_,h⟩|⟨he,_⟩|⟨he,_⟩
    · exact h
    · exact (hwQ (he.symm ▸ hxQ)).elim
    · exact (hwQ (he.symm ▸ hyQ)).elim
  obtain ⟨lG,hlSup,_,hlG⟩ := marker_arm_to_physical G L Q x y hxy hx hy hxQ hyQ l hl
    (fun v hv hvQ=>(hlU v hv).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 hvQ))
  obtain ⟨rG,hrSup,_,hrG⟩ := marker_arm_to_physical G L Q x y hxy hx hy hxQ hyQ r hr
    (fun v hv hvQ=>(hrU v hv).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 hvQ))
  have hlGQ : ∀v∈lG.support,v∈P.support→v=a := fun v hv hvP=>
    (hlU v (hlSup ▸ hv)).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 (List.mem_toFinset.mpr hvP))
  have hrGQ : ∀v∈rG.support,v∈P.support→v=c := fun v hv hvP=>
    (hrU v (hrSup ▸ hv)).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 (List.mem_toFinset.mpr hvP))
  obtain ⟨p₁,p₂,p₃,hp₁,hp₂,hp₃,hSum,hs₁,hs₂,hs₃⟩ :=
    three_arm_comparisons G P hPath haP hbP hcP hla hbc hwbG hwNot lG rG hlG hrG hlGQ hrGQ
      (fun v hv hv'=>hDis v (hlSup ▸ hv) (hrSup ▸ hv'))
  have hsC : ∀v,v∈P.support∨v∈lG.support∨v∈rG.support→v∈L := by
    intro v hv
    rcases hv with h|h|h
    · exact hPC v h
    · rcases hlU v (hlSup ▸ h) with e|e
      · exact e.symm ▸ hPC a haP
      · exact (Finset.mem_sdiff.mp e).1
    · rcases hrU v (hrSup ▸ h) with e|e
      · exact e.symm ▸ hPC c hcP
      · exact (Finset.mem_sdiff.mp e).1
  exact ⟨P,p₁,p₂,p₃,hPath,hp₁,hp₂,hp₃,hSum,hPC,
    fun v hv=>hsC v (hs₁ v hv),fun v hv=>hsC v (hs₂ v hv),fun v hv=>hsC v (hs₃ v hv)⟩



theorem two_apex_no_separator_local_on (G : SimpleGraph V) {W C : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈C,G.degree v=3)
    (he : EligibleShore G W C) (h2 : (orientedCut G C).card=2)
    (z : V) (hz : z∉C) (A B X : Finset V)
    (hA : A⊆insert z C) (hB : B⊆insert z C) (hX : X⊆insert z C)
    (hcover : insert z C⊆A∪B∪X) (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hXc : X.card<2) :
    ∃a∈A,∃b∈B,(apexGraph G C z hz).Adj a b := by
  classical
  let H := apexGraph G C z hz
  let U := insert z C
  have hU : SupportedOn H U := fun h=>apex_support G C z hz h
  have hdeg : ∀v∈U,H.degree v≤3 := by
    intro v hv
    rcases Finset.mem_insert.mp hv with rfl|h
    · have hzd := apex_degree_on G he hcubic v hz
      rw [h2] at hzd
      change (apexGraph G C v hz).degree v≤3
      omega
    · exact le_of_eq (apex_center_degree_on G he hcubic z hz v h)
  have hcut : ∀S⊆U,S.Nonempty→(U\S).Nonempty→2≤(orientedCut H S).card := by
    intro S hS hn hcomp
    by_cases hzS : z∈S
    · let D := U\S
      have hDC : D⊆C := by
        intro v hv
        rcases Finset.mem_insert.mp (Finset.mem_sdiff.mp hv).1 with rfl|he
        · exact ((Finset.mem_sdiff.mp hv).2 hzS).elim
        · exact he
      have h := module_nonempty_cut_ge_two_local_on G hG hW hcubic he.1 hDC hcomp
      have heq := apex_preserves_physical_cut_on G he hcubic hDC z hz
      have heq' := cut_complement_in_support H U S hU hS
      change (orientedCut H D).card=(orientedCut G D).card at heq
      change (orientedCut H D).card=(orientedCut H S).card at heq'
      omega
    · have hSC : S⊆C := by
        intro v hv
        exact (Finset.mem_insert.mp (hS hv)).resolve_left (fun e=>hzS (e ▸ hv))
      have h := module_nonempty_cut_ge_two_local_on G hG hW hcubic he.1 hSC hn
      exact (apex_preserves_physical_cut_on G he hcubic hSC z hz).symm ▸ h
  by_contra hn
  push Not at hn
  obtain ⟨a,ha⟩ := hAn
  obtain ⟨b,hb⟩ := hBn
  have hAc := hcut A hA ⟨a,ha⟩ ⟨b,Finset.mem_sdiff.mpr ⟨hB hb,fun hab=>Finset.disjoint_left.mp hAB hab hb⟩⟩
  have hBc := hcut B hB ⟨b,hb⟩ ⟨a,Finset.mem_sdiff.mpr ⟨hA ha,fun hab=>Finset.disjoint_left.mp hAB ha hab⟩⟩
  have hs := separator_cut_bound H U A B X hU hcover hAB hAX hBX hn
  have hXdeg := outgoing_card_eq_sum H X
  rw [outgoing_partition] at hXdeg
  have hsum : ∑v∈X,H.degree v≤3*X.card := by
    calc
      _ ≤ ∑v∈X,3 := Finset.sum_le_sum (fun v hv=>hdeg v (hX hv))
      _ = _ := by simp [Nat.mul_comm]
  omega

/-- Two disjoint actual stems from different outer ports to different
inner ports. Neither stem enters the inner shore before its endpoint. -/
theorem nested_two_shore_stems_local_on (G : SimpleGraph V) {W C L : Finset V}
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈C,G.degree v=3)
    (he : EligibleShore G W C) (h2 : (orientedCut G C).card=2)
    (hLC : L⊆C) (hLcard : 2≤L.card)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t) :
    ∃ (a b : V) (u v : V) (p : G.Walk a u) (q : G.Walk b v),
      a∈portSet G C∧b∈portSet G C∧a≠b∧
      u∈portSet G L∧v∈portSet G L∧u≠v∧
      p.IsPath∧q.IsPath∧(∀w∈p.support,w∈C)∧(∀w∈q.support,w∈C)∧
      (∀w∈p.support,w∈L→w=u)∧(∀w∈q.support,w∈L→w=v)∧
      (∀w∈p.support,w∉q.support) := by
  classical
  let H := apexGraph G C z hz
  have hSupp : SupportedOn H (insert z C) := fun h=>apex_support G C z hz h
  obtain ⟨ct,s,hct,hs,hsC,hsHit,hDis,hInj⟩ :=
    generic_physical_fan (k:=2) H z t hz ht hzt hLC hLcard hSupp
      (two_apex_no_separator_local_on G hG hW hcubic he h2 z hz)
  have hBuild : ∀i,∃a∈portSet G C,∃p : G.Walk a (ct i),
      p.IsPath∧(∀w∈p.support,w∈C∧w∈(s i).support)∧
      (∀w∈p.support,w∈L→w=ct i)∧ct i∈portSet G L := by
    intro i
    have hc := hLC (hct i)
    have hrevC : ∀w∈(s i).reverse.support,w≠z→w∈C := by
      intro w hw hne
      exact (Finset.mem_insert.mp (hsC i w (by simpa using hw))).resolve_left hne
    obtain ⟨a,ha,p,hp,hps⟩ := apex_arm_to_physical_port G C z hz (s i).reverse (hs i).reverse hc hrevC
    have hsub : ∀w∈p.support,w∈C∧w∈(s i).support := by
      intro w hw
      exact ⟨(hps w hw).1,by simpa using (hps w hw).2⟩
    have hhit : ∀w∈p.support,w∈L→w=ct i := fun w hw hwL=>hsHit i w (hsub w hw).2 hwL
    refine ⟨a,ha,p,hp,hsub,hhit,?_⟩
    apply (mem_portSet G L (ct i)).mpr
    refine ⟨hct i,?_⟩
    by_cases hEq : a=ct i
    · obtain ⟨_,w,hw,haw⟩ := (mem_portSet G C a).mp ha
      exact ⟨w,fun h=>hw (hLC h),hEq ▸ haw⟩
    · have hnil : ¬p.Nil := SimpleGraph.Walk.not_nil_of_ne hEq
      have hAdj := p.adj_penultimate hnil
      have hpen : p.penultimate∈p.support := by
        rw [←p.support_dropLast_concat hnil]
        exact List.mem_append_left _ p.dropLast.end_mem_support
      refine ⟨p.penultimate,fun h=>?_,G.symm.1 _ _ hAdj⟩
      exact G.ne_of_adj hAdj (hhit _ hpen h)
  obtain ⟨a,ha,p,hp,hps,hpHit,hu⟩ := hBuild 0
  obtain ⟨b,hb,q,hq,hqs,hqHit,hv⟩ := hBuild 1
  have h01 : (0:Fin 2)≠1 := by decide
  have hdis : ∀w∈p.support,w∉q.support := by
    intro w hw hw'
    have heq := hDis 0 1 h01 w (hps w hw).2 (hqs w hw').2
    exact hz (heq ▸ (hps w hw).1)
  have hab : a≠b := fun e=>hdis a p.start_mem_support (e.symm ▸ q.start_mem_support)
  exact ⟨a,b,ct 0,ct 1,p,q,ha,hb,hab,hu,hv,fun e=>h01 (hInj e),hp,hq,
    fun w hw=>(hps w hw).1,fun w hw=>(hqs w hw).1,hpHit,hqHit,hdis⟩



theorem LinkedModule.two_port_signed_three_local_on {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈M.C,G.degree v=3)
    (h2 : M.ports=2) (z t : V) (hz : z∉M.C) (ht : t∉M.C) (hzt : z≠t) :
    SignedThree M := by
  classical
  obtain ⟨L,hLC,hL⟩ := innermost_two_shore_exists M h2
  have hcubicL : ∀v∈L,G.degree v=3 := fun v hv=>hcubic v (hLC hv)
  have hLsize := (innermost_two_ports_local_on G hG hW hcubicL hL).1
  obtain ⟨a,b,u,v,p,q,ha,hb,hab,hu,hv,huv,hp,hq,hpC,hqC,hpL,hqL,hdis⟩ :=
    nested_two_shore_stems_local_on G hG hW hcubic M.eligible (M.cut_eq.trans h2) hLC (by omega) z t hz ht hzt
  have he := two_shore_is_eligible_local G hG hW hL.1 hL.2.1
  have hpc : (portSet G L).card=2 := (eligible_port_card_on G he hcubicL).trans hL.2.1
  have hPair : portSet G L={u,v} := by
    symm
    apply Finset.eq_of_subset_of_card_le
    · intro w hw; simp only [Finset.mem_insert,Finset.mem_singleton] at hw; rcases hw with rfl|rfl <;> assumption
    · rw [Finset.card_pair huv,hpc]
  have huL := port_set_subset G L hu
  have hvL := port_set_subset G L hv
  obtain ⟨P,p₁,p₂,p₃,hP,h₁,h₂,h₃,hSum,hPL,h₁L,h₂L,h₃L⟩ :=
    innermost_signed_three_local_on G hG hW hcubicL hL u v z huv huL hvL hPair (fun h=>hz (hLC h))
  obtain ⟨i,hi⟩ := portSet_exists_index M ha
  obtain ⟨j,hj⟩ := portSet_exists_index M hb
  have hij : i≠j := fun e=>hab (hi.symm.trans (e ▸ hj))
  have hbuild : ∀s : G.Walk u v,s.IsPath→(∀w∈s.support,w∈L)→
    ∃r : G.Walk (M.center i) (M.center j),r.IsPath∧(∀w∈r.support,w∈M.C)∧
      r.length=p.length+s.length+q.length := by
    intro s hs hsL
    obtain ⟨r,hr,hrC,hrlen⟩ := attach_nested_stems G p q s hp hq hs hpC hqC hLC hsL hpL hqL hdis
    exact ⟨r.copy hi.symm hj.symm,by simpa using hr,by simpa using hrC,by simpa using hrlen⟩
  obtain ⟨R,hR,hRC,hRlen⟩ := hbuild P hP hPL
  obtain ⟨R₁,hR₁,hR₁C,hR₁len⟩ := hbuild p₁ h₁ h₁L
  obtain ⟨R₂,hR₂,hR₂C,hR₂len⟩ := hbuild p₂ h₂ h₂L
  obtain ⟨R₃,hR₃,hR₃C,hR₃len⟩ := hbuild p₃ h₃ h₃L
  refine ⟨⟨i,j,hij,R,R₁,hR,hR₁,hRC,hR₁C⟩,
    ⟨i,j,hij,R,R₂,hR,hR₂,hRC,hR₂C⟩,⟨i,j,hij,R₃,R,hR₃,hR,hR₃C,hRC⟩,?_⟩
  change ((R₁.length:Int)-(R.length:Int))+((R₂.length:Int)-(R.length:Int))+
      ((R.length:Int)-(R₃.length:Int))=2
  omega

/-- Every eligible linked module in the bank has the exact signed
three certificate, covering all two, three and four port cases. -/
theorem LinkedModule.full_signed_three_local_on {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5354<W.card) (hcubic : ∀v∈M.C,G.degree v=3)
    (z t : V) (hz : z∉M.C) (ht : t∉M.C) (hzt : z≠t) :
    SignedThree M := by
  by_cases h : M.ports=2
  · exact M.two_port_signed_three_local_on hG hW hcubic h z t hz ht hzt
  · exact M.apex_signed_three_on hcubic (by have := M.ports_low;omega) z t hz ht hzt


theorem LinkedModule.choose_triple_local_on {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hG : ∀C,SmallShore G W C→2≤(orientedCut G C).card) (hW : 5355<W.card) (hcubic : ∀v∈M.C,G.degree v=3) :
    Nonempty (TripleComparison M) := by
  classical
  let D := W\M.C
  have hD : 1<D.card := by
    have h := Finset.card_sdiff_of_subset M.eligible.1.1
    have hc := M.eligible.1.2.1
    change 1<(W\M.C).card
    omega
  obtain ⟨z,hz,t,ht,hzt⟩ := Finset.one_lt_card.mp hD
  exact TripleComparison.exists_of_signed (M.full_signed_three_local_on hG (by omega) hcubic z t
    (Finset.mem_sdiff.mp hz).2 (Finset.mem_sdiff.mp ht).2 hzt)



#print axioms LinkedModule.full_signed_three_local_on
#print axioms LinkedModule.choose_triple_local_on
end VivianPortFlow
