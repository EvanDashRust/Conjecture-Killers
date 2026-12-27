import VivianDeepEligible
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem eligible_min_internal_degree_two_on (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3) :
    ∀ v∈C,2≤degIn G C v := by
  intro v hv
  by_contra hnot
  have hleaf : degIn G C v≤1 := by omega
  have hcut := cubic_leaf_erase_lowers_cut G C v hv hcubic hleaf
  have hcut4 : (orientedCut G (C.erase v)).card≤3 := by have h:=he.1.2.2.1;omega
  have hsize := smallShore_card_ge_three G he.1
  have hsize' : 3≤(C.erase v).card := by
    by_contra hs
    have hc : (C.erase v).card=2 := by rw [Finset.card_erase_of_mem hv] at hs ⊢;omega
    have hds := cubic_shore_degree_sum G (C.erase v) (fun w hw=>hcubic w (Finset.mem_of_mem_erase hw))
    have hEdge := (G.induce (↑(C.erase v) : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥(C.erase v)).choose 2 at hEdge
    rw [Fintype.card_coe,hc] at hEdge
    norm_num at hEdge
    omega
  obtain ⟨a,ha⟩ := he.1.2.2.2.1
  obtain ⟨b,hb,hbv⟩ := Finset.exists_mem_ne (by omega : 1<C.card) v
  have hconn := erase_leaf_connected G C v b (rooted_connected_rebase G ha hb) hbv hleaf
  have hcyc := cubic_small_edge_cut_has_cycle G (C.erase v) hsize' (fun w hw=>hcubic w (Finset.mem_of_mem_erase hw)) (by omega)
  have hs : SmallShore G W (C.erase v) :=
    ⟨(Finset.erase_subset _ _).trans he.1.1,(Finset.card_le_card (Finset.erase_subset _ _)).trans he.1.2.1,
      by omega,⟨b,hconn⟩,hcyc⟩
  exact (Finset.disjoint_left.mp (he.2 _ hs hcut) hb hconn.1).elim

theorem eligible_cut_distinct_ports_on (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3) :
    Set.InjOn Prod.fst (↑(orientedCut G C) : Set (V×V)) := by
  intro a ha b hb heq
  obtain ⟨u,x⟩ := a
  obtain ⟨v,y⟩ := b
  change u=v at heq
  subst v
  obtain ⟨hu,hx,hadjx⟩ := mem_orientedCut.mp (Finset.mem_coe.mp ha)
  obtain ⟨_,hy,hadjy⟩ := mem_orientedCut.mp (Finset.mem_coe.mp hb)
  have hdeg := eligible_min_internal_degree_two_on G he hcubic u hu
  by_contra hne
  have hxy : x≠y := fun h=>hne (by rw [h])
  have hsub : ({x,y}:Finset V)⊆G.neighborFinset u\C := by
    intro z hz
    simp only [Finset.mem_insert,Finset.mem_singleton] at hz
    rcases hz with rfl|rfl
    · exact Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G u _).mpr hadjx,hx⟩
    · exact Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G u _).mpr hadjy,hy⟩
  have hs := Finset.card_le_card hsub
  rw [Finset.card_pair hxy] at hs
  have hi : (G.neighborFinset u∩C).card=degIn G C u := by
    unfold degIn
    congr 1
    ext z
    simp [and_comm]
  have hsplit := Finset.card_sdiff_add_card_inter (G.neighborFinset u) C
  rw [hi,SimpleGraph.card_neighborFinset_eq_degree,hcubic u hu] at hsplit
  omega


theorem eligible_subcut_ge_ports_on (G : SimpleGraph V) {W C S : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3)
    (hSC : S⊆C) (hS : 2≤S.card) :
    (orientedCut G C).card≤(orientedCut G S).card := by
  by_contra hn
  have hlt : (orientedCut G S).card<(orientedCut G C).card := by omega
  have hcutC := he.1.2.2.1
  have hcutS : (orientedCut G S).card≤3 := by omega
  have hs3 : 3≤S.card := by
    by_contra h
    have hs2 : S.card=2 := by omega
    have hs := cubic_shore_degree_sum G S (fun v hv=>hcubic v (hSC hv))
    have hE := (G.induce (↑S : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥S).choose 2 at hE
    rw [Fintype.card_coe,hs2] at hE
    norm_num at hE
    omega
  obtain ⟨v,p,hp⟩ := cubic_small_edge_cut_has_cycle G S hs3 (fun v hv=>hcubic v (hSC hv)) (by omega)
  obtain ⟨D,hDS,hroot,hcut,hcyc⟩ := cyclic_component_cut_subset G S p hp
  have hcard := Finset.card_le_card (hDS.trans hSC)
  have hdcut := Finset.card_le_card hcut
  have hd : SmallShore G W D :=
    ⟨(hDS.trans hSC).trans he.1.1,hcard.trans he.1.2.1,by omega,⟨v.val,hroot⟩,hcyc⟩
  exact (Finset.disjoint_left.mp (he.2 D hd (by omega)) (hSC (hDS hroot.1)) hroot.1).elim


lemma eligible_port_card_on (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3) :
    (portSet G C).card=(orientedCut G C).card :=
  Finset.card_image_of_injOn (eligible_cut_distinct_ports_on G he hcubic)


theorem apex_degree_on (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3)
    (z : V) (hz : z∉C) :
    (apexGraph G C z hz).degree z=(orientedCut G C).card := by
  classical
  let A := apexGraph G C z hz
  have hN : A.neighborFinset z=portSet G C := by
    ext v
    rw [SimpleGraph.mem_neighborFinset]
    change (z∈C∧v∈C∧G.Adj z v)∨(z=z∧v∈portSet G C)∨(v=z∧z∈portSet G C) ↔ _
    have hn : z∉portSet G C := fun h=>hz (port_set_subset G C h)
    simp [hz,hn]
  rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,eligible_port_card_on G he hcubic]

theorem apex_center_degree_on (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3)
    (z : V) (hz : z∉C) (u : V) (hu : u∈C) :
    (apexGraph G C z hz).degree u=3 := by
  classical
  let A := apexGraph G C z hz
  have hne : u≠z := fun h=>hz (h ▸ hu)
  have hd := eligible_min_internal_degree_two_on G he hcubic u hu
  have hinner : (G.neighborFinset u∩C).card=degIn G C u := by
    unfold degIn
    congr 1
    ext v
    simp [and_comm]
  have hsplit := Finset.card_sdiff_add_card_inter (G.neighborFinset u) C
  rw [SimpleGraph.card_neighborFinset_eq_degree,hcubic u hu] at hsplit
  by_cases hp : u∈portSet G C
  · have hN : A.neighborFinset u=insert z (G.neighborFinset u∩C) := by
      ext v
      rw [SimpleGraph.mem_neighborFinset]
      change (u∈C∧v∈C∧G.Adj u v)∨(u=z∧v∈portSet G C)∨(v=z∧u∈portSet G C) ↔ _
      simp [hu,hne,hp,or_comm,and_comm]
    obtain ⟨_,v,hvC,hAdj⟩ := (mem_portSet G C u).mp hp
    have hOutPos : 0<(G.neighborFinset u\C).card :=
      Finset.card_pos.mpr ⟨v,Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G u v).mpr hAdj,hvC⟩⟩
    rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp [hz])]
    omega
  · have hN : A.neighborFinset u=(G.neighborFinset u∩C) := by
      ext v
      rw [SimpleGraph.mem_neighborFinset]
      change (u∈C∧v∈C∧G.Adj u v)∨(u=z∧v∈portSet G C)∨(v=z∧u∈portSet G C) ↔ _
      simp [hu,hne,hp,and_comm]
    have hOutZero : G.neighborFinset u\C=∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro v hv
      obtain ⟨hvN,hvC⟩ := Finset.mem_sdiff.mp hv
      exact hp ((mem_portSet G C u).mpr ⟨hu,v,hvC,(SimpleGraph.mem_neighborFinset G u v).mp hvN⟩)
    rw [hOutZero,Finset.card_empty] at hsplit
    rw [←SimpleGraph.card_neighborFinset_eq_degree,hN]
    omega

/-- Every subset entirely in the physical module has exactly its
original physical cut in the apex graph. -/
theorem apex_preserves_physical_cut_on (G : SimpleGraph V) {W C S : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3) (hSC : S⊆C)
    (z : V) (hz : z∉C) :
    (orientedCut (apexGraph G C z hz) S).card=(orientedCut G S).card := by
  classical
  let A := apexGraph G C z hz
  have h1 := outgoing_card_eq_sum A S
  have h2 := outgoing_card_eq_sum G S
  rw [Finset.sum_congr rfl (fun v hv=>apex_center_degree_on G he hcubic z hz v (hSC hv))] at h1
  rw [Finset.sum_congr rfl (fun v hv=>hcubic v (hSC hv))] at h2
  rw [outgoing_partition] at h1 h2
  have hEq : internalArcs A S=internalArcs G S := by
    ext p
    obtain ⟨u,v⟩ := p
    simp only [internalArcs,Finset.product_eq_sprod,Finset.mem_filter,Finset.mem_product]
    constructor
    · rintro ⟨⟨hu,hv⟩,ha⟩
      exact ⟨⟨hu,hv⟩,(apex_adj_center G C z hz (hSC hu) (hSC hv)).mp ha⟩
    · rintro ⟨⟨hu,hv⟩,ha⟩
      exact ⟨⟨hu,hv⟩,(apex_adj_center G C z hz (hSC hu) (hSC hv)).mpr ha⟩
  rw [hEq] at h1
  change (orientedCut A S).card=(orientedCut G S).card
  omega


theorem apex_nontrivial_cut_on (G : SimpleGraph V) {W C S : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3)
    (z : V) (hz : z∉C)
    (hports : 3≤(orientedCut G C).card)
    (hS : S⊆insert z C) (hne : S.Nonempty) (hprop : (insert z C\S).Nonempty) :
    3≤(orientedCut (apexGraph G C z hz) S).card ∧
    (2≤S.card→2≤(insert z C\S).card→
      (orientedCut G C).card≤(orientedCut (apexGraph G C z hz) S).card) := by
  classical
  let A := apexGraph G C z hz
  let U := insert z C
  have hU : SupportedOn A U := fun h=>apex_support G C z hz h
  have hlow : ∀T⊆C,T.Nonempty→
      3≤(orientedCut A T).card ∧
      (2≤T.card→(orientedCut G C).card≤(orientedCut A T).card) := by
    intro T hTC ht
    have hEq := apex_preserves_physical_cut_on G he hcubic hTC z hz
    change (orientedCut A T).card=(orientedCut G T).card at hEq
    have htwo : 2≤T.card→(orientedCut G C).card≤(orientedCut A T).card := by
      intro hn
      rw [hEq]
      exact eligible_subcut_ge_ports_on G he hcubic hTC hn
    refine ⟨?_,htwo⟩
    by_cases ht2 : 2≤T.card
    · exact hports.trans (htwo ht2)
    · have hc : T.card=1 := by have := Finset.card_pos.mpr ht;omega
      obtain ⟨u,rfl⟩ := Finset.card_eq_one.mp hc
      rw [singleton_cut_eq_degree]
      exact le_of_eq (apex_center_degree_on G he hcubic z hz u (hTC (Finset.mem_singleton_self _))).symm
  by_cases hzS : z∈S
  · have hTC : U\S⊆C := by
      intro v hv
      obtain ⟨hvU,hvn⟩ := Finset.mem_sdiff.mp hv
      exact (Finset.mem_insert.mp hvU).resolve_left (fun h=>hvn (h.symm ▸ hzS))
    have h := hlow _ hTC hprop
    have hEq := cut_complement_in_support A U S hU hS
    exact ⟨hEq ▸ h.1,fun _ hb=>hEq ▸ h.2 hb⟩
  · have hTC : S⊆C := by
      intro v hv
      exact (Finset.mem_insert.mp (hS hv)).resolve_left (fun h=>hzS (h ▸ hv))
    exact ⟨(hlow S hTC hne).1,fun ha _=>(hlow S hTC hne).2 ha⟩


theorem apex_no_small_separator_on (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3)
    (z : V) (hz : z∉C) (hports : 3≤(orientedCut G C).card)
    (A B X : Finset V)
    (hA : A⊆insert z C) (hB : B⊆insert z C) (hXU : X⊆insert z C)
    (hcover : insert z C⊆A∪B∪X)
    (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hX : X.card≤2) :
    ∃a∈A,∃b∈B,(apexGraph G C z hz).Adj a b := by
  classical
  let H := apexGraph G C z hz
  let U := insert z C
  let k := (orientedCut G C).card
  have hk4 : k≤4 := he.1.2.2.1
  have hU : SupportedOn H U := fun h=>apex_support G C z hz h
  have hdeg : ∀v∈U,H.degree v=if v=z then k else 3 := by
    intro v hv
    rcases Finset.mem_insert.mp hv with rfl|hv
    · simpa [H,k] using apex_degree_on G he hcubic v hz
    · have hne : v≠z := fun h=>hz (h ▸ hv)
      simpa [H,k,hne] using apex_center_degree_on G he hcubic z hz v hv
  have hcut : ∀S⊆U,S.Nonempty→(U\S).Nonempty→
      3≤(orientedCut H S).card ∧
       (2≤S.card→2≤(U\S).card→k≤(orientedCut H S).card) :=
    fun S hS hn hp=>apex_nontrivial_cut_on G he hcubic z hz hports hS hn hp
  by_cases hk3 : k=3
  · exact cubic_three_cut_no_separator H U A B X hU hA hB hXU hcover hAB hAX hBX
      (fun v hv=>by rw [hdeg v hv,hk3];split_ifs <;> rfl)
      (fun S hS hn hp=>(hcut S hS hn hp).1) hAn hBn hX
  · by_contra hNo
    push Not at hNo
    have hk : k=4 := by change 3≤k at hports;omega
    have hmin : ∀v∈U,3≤H.degree v := by intro v hv;rw [hdeg v hv,hk];split_ifs <;> omega
    obtain ⟨hAc,hBc⟩ := nonempty_part_not_singleton H U A B X hU hcover hA hB hmin hAn hBn hX hNo
    have hBS : B⊆U\A := fun v hv=>Finset.mem_sdiff.mpr ⟨hB hv,fun ha=>Finset.disjoint_left.mp hAB ha hv⟩
    have hAS : A⊆U\B := fun v hv=>Finset.mem_sdiff.mpr ⟨hA hv,fun hb=>Finset.disjoint_left.mp hAB hv hb⟩
    have ha := (hcut A hA hAn (hBn.mono hBS)).2 hAc (hBc.trans (Finset.card_le_card hBS))
    have hb := (hcut B hB hBn (hAn.mono hAS)).2 hBc (hAc.trans (Finset.card_le_card hAS))
    have hsum := separator_incidence_bound H U A B X hU hA hB hcover hAB hNo
    have hXdeg : ∑v∈X,H.degree v≤7 := by
      calc ∑v∈X,H.degree v = ∑v∈X,(if v=z then 4 else 3) :=
          Finset.sum_congr rfl (fun v hv=>by rw [hdeg v (hXU hv),hk])
        _ = (∑v∈X,3)+(∑v∈X,if v=z then 1 else 0) := by
          rw [←Finset.sum_add_distrib];apply Finset.sum_congr rfl;intro v hv;split_ifs <;> omega
        _ ≤ 7 := by
          rw [Finset.sum_const,Finset.sum_boole]
          have hfil : (X.filter (fun v=>v=z)).card≤1 :=
            (Finset.card_le_card (show X.filter (fun v=>v=z)⊆({z}:Finset V) from
              fun v hv=>Finset.mem_singleton.mpr (Finset.mem_filter.mp hv).2)).trans (by simp)
          simp only [smul_eq_mul, Nat.cast_id]
          omega
    omega


theorem apex_fan_from_anywhere_on (G : SimpleGraph V) {W C Q : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v∈C,G.degree v=3)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hports : 3≤(orientedCut G C).card) (w : V)
    (hw : w∈insert z C) (hwQ : w∉Q)
    (hQ : Q⊆insert z C) (hQcard : 3≤Q.card) :
    ∃ (ct : Fin 3→V) (s : ∀i : Fin 3,(apexGraph G C z hz).Walk w (ct i)),
      (∀i,ct i∈Q) ∧ (∀i,(s i).IsPath) ∧
      (∀i v,v∈(s i).support→v=ct i∨v∈((insert z C)\Q)) ∧
      (∀i j,i≠j→∀v,v∈(s i).support→v∈(s j).support→v=w) ∧ Function.Injective ct := by
  classical
  let H := apexGraph G C z hz
  let U := insert z C
  let D := U.erase w
  have hEq : insert w D=U := by rw [Finset.insert_erase hw]
  have hD : w∉D := Finset.notMem_erase _ _
  have htU : t∉U := by simp [U,hzt.symm,ht]
  have htw : w≠t := fun h=>htU (h ▸ hw)
  have hQ' : Q⊆D := by
    intro v hv
    exact Finset.mem_erase.mpr ⟨fun h=>hwQ (h ▸ hv),hQ hv⟩
  have hSupport : SupportedOn H (insert w D) := by rw [hEq];exact fun h=>apex_support G C z hz h
  have hSep : ∀ A B X : Finset V,A⊆insert w D→B⊆insert w D→X⊆insert w D→insert w D⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<3→
      ∃a∈A,∃b∈B,H.Adj a b := by
    intro A B X hA hB hX hCov hAB hAX hBX hAn hBn hXc
    rw [hEq] at hA hB hX hCov
    exact apex_no_small_separator_on G he hcubic z hz hports A B X hA hB hX hCov hAB hAX hBX hAn hBn (by omega)
  obtain ⟨ct,s,hct,hs,hsub,hcontact,hDis,hInj⟩ :=
    generic_physical_fan H w t hD (fun h=>htU (Finset.mem_of_mem_erase h)) htw hQ' hQcard hSupport hSep
  exact ⟨ct,s,hct,hs,fun i v hv=>by
    by_cases h : v=ct i
    · exact Or.inl h
    · exact Or.inr (Finset.mem_sdiff.mpr ⟨(show v∈U from hEq ▸ hsub i v hv),fun hvQ=>h (hcontact i v hv hvQ)⟩),
    hDis,hInj⟩


theorem shortest_port_path_outside_neighbor_on {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hcubic : ∀v∈M.C,G.degree v=3) (i j : Fin M.ports) (hij : i≠j) :
    ∃ P : G.Walk (M.center i) (M.center j), P.IsPath ∧
      (∀v∈P.support,v∈M.C)∧
      ∃ w∈M.C,w∉P.support∧G.Adj (M.center i) w := by
  classical
  have hiC : M.center i∈M.C := (mem_orientedCut.mp (M.edge i)).1
  have hjC : M.center j∈M.C := (mem_orientedCut.mp (M.edge j)).1
  let H := G.induce (↑M.C : Set V)
  letI : DecidableEq ↥(↑M.C : Set V) := Classical.decEq _
  letI : BEq ↥(↑M.C : Set V) := instBEqOfDecidableEq
  let a : ↥(↑M.C : Set V) := ⟨M.center i,hiC⟩
  let b : ↥(↑M.C : Set V) := ⟨M.center j,hjC⟩
  have hab : a≠b := fun h=>hij (M.center_inj (congrArg Subtype.val h))
  obtain ⟨root,hroot⟩ := M.eligible.1.2.2.2.1
  have hconn := rootedConnected_induce_connected G hroot
  obtain ⟨p,hpLen⟩ := (hconn a b).exists_walk_length_eq_dist
  have hp : p.IsPath := p.isPath_of_length_eq_dist hpLen
  let f : H→g G := ⟨Subtype.val,fun h=>h⟩
  have hf : Function.Injective f := Subtype.val_injective
  let P := p.map f
  have hP : P.IsPath := hp.map hf
  have hPC : ∀v∈P.support,v∈M.C := by
    intro v hv
    rw [SimpleGraph.Walk.support_map] at hv
    obtain ⟨u,_,rfl⟩ := List.mem_map.mp hv
    exact u.property
  have hn : ¬p.Nil := SimpleGraph.Walk.not_nil_of_ne hab
  have hsAdj := p.adj_snd hn
  have hdeg : 2≤degIn G M.C (M.center i) := eligible_min_internal_degree_two_on G M.eligible hcubic _ hiC
  have hfilter : 1<(M.C.filter (fun u=>G.Adj (M.center i) u)).card := by
    change 2≤(M.C.filter (fun u=>G.Adj (M.center i) u)).card at hdeg
    omega
  obtain ⟨w,hw,hwne⟩ := Finset.exists_mem_ne hfilter p.snd.val
  obtain ⟨hwC,hwAdj⟩ := Finset.mem_filter.mp hw
  refine ⟨P,hP,hPC,w,hwC,?_,hwAdj⟩
  intro hwP
  rw [SimpleGraph.Walk.support_map] at hwP
  obtain ⟨w',hw'p,he⟩ := List.mem_map.mp hwP
  change w'.val=w at he
  have hw'a : H.Adj a w' := by change G.Adj (M.center i) w'.val;rw [he];exact hwAdj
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


theorem LinkedModule.apex_signed_three_on {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hcubic : ∀v∈M.C,G.degree v=3) (hk : 3≤M.ports)
    (z t : V) (hz : z∉M.C) (ht : t∉M.C) (hzt : z≠t) : SignedThree M := by
  classical
  have hports : 3≤(orientedCut G M.C).card := by rw [M.cut_eq];exact hk
  let i : Fin M.ports := ⟨0,by omega⟩
  let j : Fin M.ports := ⟨1,by omega⟩
  have hij : i≠j := by intro h; have := congrArg Fin.val h; simp [i,j] at this
  obtain ⟨P,hP,hPC,w₀,hw₀C,hw₀Not,hw₀Adj⟩ := shortest_port_path_outside_neighbor_on M hcubic i j hij
  let H := apexGraph G M.C z hz
  let U := insert z M.C
  let Q := insert z P.support.toFinset
  let Off := (↑(U\Q):Set V)
  have hQ : Q⊆U := by
    intro v hv
    rcases Finset.mem_insert.mp hv with rfl|hv
    · exact Finset.mem_insert_self _ _
    · exact Finset.mem_insert_of_mem (hPC v (List.mem_toFinset.mp hv))
  have hzP : z∉P.support := fun h=>hz (hPC z h)
  have hQcard : 3≤Q.card := by
    have hpos : 0<P.length := by
      by_contra hn
      have hn' : P.length=0 := by omega
      exact hij (M.center_inj (SimpleGraph.Walk.eq_of_length_eq_zero hn'))
    unfold Q
    rw [Finset.card_insert_of_notMem (fun h=>hzP (List.mem_toFinset.mp h)),
      List.toFinset_card_of_nodup hP.support_nodup,SimpleGraph.Walk.length_support]
    omega
  have hw₀U : w₀∈U := Finset.mem_insert_of_mem hw₀C
  have hw₀Q : w₀∉Q := fun h=>by
    rcases Finset.mem_insert.mp h with he|he
    · exact hz (he ▸ hw₀C)
    · exact hw₀Not (List.mem_toFinset.mp he)
  have hw₀Off : w₀∈Off := Finset.mem_sdiff.mpr ⟨hw₀U,hw₀Q⟩
  have hOffQ : Disjoint Off (↑Q:Set V) := Set.disjoint_left.mpr (fun v hv hh=>(Finset.mem_sdiff.mp hv).2 hh)
  have hOffC : ∀v∈Off,v∈M.C := by
    intro v hv
    obtain ⟨hvU,hvNot⟩ := Finset.mem_sdiff.mp hv
    exact (Finset.mem_insert.mp hvU).resolve_left (fun h=>hvNot (h.symm ▸ Finset.mem_insert_self _ _))
  let rank : V→Nat := fun v=>if v=z then P.support.length else P.support.idxOf v
  have hQreal : ∀v∈Q,v≠z→v∈P.support := fun v hv hn=>List.mem_toFinset.mp ((Finset.mem_insert.mp hv).resolve_left hn)
  have hRankReal : ∀v∈Q,v≠z→ rank v<P.support.length := by
    intro v hv hn
    simp only [rank,if_neg hn]
    exact List.idxOf_lt_length_of_mem (hQreal _ hv hn)
  have hRankZ : rank z=P.support.length := by simp [rank]
  have hRankInj : Set.InjOn rank (↑Q:Set V) := by
    intro a ha b hb hEq
    by_cases haz : a=z
    · subst a
      by_contra hne
      have h := hRankReal b hb (fun h=>hne h.symm)
      omega
    by_cases hbz : b=z
    · subst b
      have h := hRankReal a ha haz
      omega
    have he : P.support.idxOf a=P.support.idxOf b := by simpa [rank,haz,hbz] using hEq
    rw [←P.getVert_support_idxOf (hQreal a ha haz),←P.getVert_support_idxOf (hQreal b hb hbz),he]
  obtain ⟨ct,s,hct,hs,hsU,hDis,hInj⟩ :=
    apex_fan_from_anywhere_on G M.eligible hcubic z t hz ht hzt hports w₀ hw₀U hw₀Q hQ hQcard
  have hD : Function.Injective (rank∘ct) := fun a b he=>hInj (hRankInj (hct a) (hct b) he)
  obtain ⟨mid,lo,hi,hlo,hhi,hloNe,hhiNe⟩ := three_rank_median (rank∘ct) hD
  let b := ct mid
  let a₀ := ct lo
  let c₀ := ct hi
  have hbQ : b∈Q := hct mid
  have ha₀Q : a₀∈Q := hct lo
  have hc₀Q : c₀∈Q := hct hi
  have hlo' : rank a₀<rank b := hlo
  have hhi' : rank b<rank c₀ := hhi
  have hbz : b≠z := by
    intro h
    have hcne : c₀≠z := fun he=>by rw [he,h,hRankZ] at hhi';omega
    have hlt := hRankReal c₀ hc₀Q hcne
    rw [h,hRankZ] at hhi'
    omega
  have hbP := hQreal b hbQ hbz
  obtain ⟨w,hwOff,hwb,hAccess⟩ := fan_penultimate_access H Off (↑Q:Set V) hOffQ hw₀Off ct s hct hs hsU hDis mid
  have hwC := hOffC w hwOff
  have hwU : w∈U := (Finset.mem_sdiff.mp hwOff).1
  have hwQ : w∉Q := (Finset.mem_sdiff.mp hwOff).2
  have hwNot : w∉P.support := fun h=>hwQ (Finset.mem_insert_of_mem (List.mem_toFinset.mpr h))
  obtain ⟨r₀,hr₀,hr₀U⟩ := hAccess lo hloNe
  obtain ⟨r₁,hr₁,hr₁U⟩ := hAccess hi hhiNe
  obtain ⟨ct',s',hct',hs',hsU',hDis',hInj'⟩ :=
    apex_fan_from_anywhere_on G M.eligible hcubic z t hz ht hzt hports w hwU hwQ hQ hQcard
  obtain ⟨a,c,hab,hcb,l,r,hTwo,_,_⟩ := force_unit_arm H Off (↑Q:Set V) hOffQ hwOff hbQ hwb
    ct' s' hct' hInj' hs' hsU' hDis'
  obtain ⟨a,c,l,r,hTwo,hla,hbc⟩ := balance_two_arms H Off (↑Q:Set V) rank hOffQ hRankInj
    hbQ ha₀Q hc₀Q hlo' hhi' l r hTwo hab hcb r₀ r₁ hr₀ hr₁ hr₀U hr₁U
  obtain ⟨hl,hr,haQ,hcQ,hac,hlU,hrU,hDis⟩ := hTwo
  have haz : a≠z := fun h=>by
    rw [h,hRankZ] at hla
    have h := hRankReal b hbQ hbz
    omega
  have haP := hQreal a haQ haz
  have haC := hPC a haP
  have hbC := hPC b hbP
  have habRank : P.support.idxOf a<P.support.idxOf b := by simpa [rank,haz,hbz] using hla
  have hwbG := (apex_adj_center G M.C z hz hwC hbC).mp hwb
  have hlC : ∀v∈l.support,v∈M.C := by
    intro v hv
    rcases hlU v hv with rfl|h
    · exact haC
    · exact hOffC v h
  obtain ⟨lG,hlSup,_,hlG⟩ := apex_lift_real_walk G M.C z hz l hlC
  have hlGC : ∀v∈lG.support,v∈M.C := fun v hv=>hlC _ (hlSup ▸ hv)
  have hlGQ : ∀v∈lG.support,v∈P.support→v=a := by
    intro v hv hP'
    rcases hlU v (hlSup ▸ hv) with e|h
    · exact e
    · exact ((Finset.mem_sdiff.mp h).2 (Finset.mem_insert_of_mem (List.mem_toFinset.mpr hP'))).elim
  by_cases hcz : c=z
  · subst c
    have hrC : ∀v∈r.support,v≠z→v∈M.C := fun v hv hn=>hOffC v ((hrU v hv).resolve_left hn)
    obtain ⟨q,hqPort,tG,htG,htSup⟩ := apex_arm_to_physical_port G M.C z hz r hr hwC hrC
    have htGC : ∀v∈tG.support,v∈M.C := fun v hv=>(htSup v hv).1
    have htGQ : ∀v∈tG.support,v∉P.support := by
      intro v hv hp'
      rcases hrU v (htSup v hv).2 with e|h
      · exact hz (e ▸ hPC v hp')
      · exact (Finset.mem_sdiff.mp h).2 (Finset.mem_insert_of_mem (List.mem_toFinset.mpr hp'))
    have hDG : ∀v∈tG.support,v∈lG.support→v=w := fun v hv ht=>hDis v (hlSup ▸ ht) (htSup v hv).2
    obtain ⟨k,hkq⟩ := portSet_exists_index M hqPort
    have hki : k≠i := fun h=>htGQ q tG.start_mem_support (by rw [←hkq,h];exact P.start_mem_support)
    have hRevB : b∈P.reverse.support := by simpa using hbP
    have hRevA : a∈P.reverse.support := by simpa using haP
    have hrevRank : P.reverse.support.idxOf b<P.reverse.support.idxOf a := by
      rw [reverse_idxOf_path G P hP hbP,reverse_idxOf_path G P hP haP]
      have h := P.length_takeUntil_le_length hbP
      rw [SimpleGraph.Walk.length_takeUntil] at h
      omega
    have hPRC : ∀v∈P.reverse.support,v∈M.C := by intro v hv;exact hPC v (by simpa using hv)
    have hRevNot : w∉P.reverse.support := by simpa using hwNot
    let tG' := tG.copy hkq.symm rfl
    -- copy from q to M.center k using q = M.center k
    have htG'P : tG'.IsPath := by simpa [tG'] using htG
    have htG'C : ∀v∈tG'.support,v∈M.C := by simpa [tG'] using htGC
    have htG'Q : ∀v∈tG'.support,v∉P.reverse.support := by
      intro v hv hu;exact htGQ v (by simpa [tG'] using hv) (by simpa using hu)
    have htD : ∀v∈tG'.support,v∈lG.support→v=w := by simpa [tG'] using hDG
    exact signed_three_from_apex_arm M j i k hij.symm hki P.reverse hP.reverse hPRC
      hRevB hRevA hrevRank hwbG hRevNot lG (hlG hl) hlGC tG' htG'P htG'C
      (fun v hv hQ=>hlGQ v hv (by simpa using hQ)) htG'Q htD
  · have hcP := hQreal c hcQ hcz
    have hbcRank : P.support.idxOf b<P.support.idxOf c := by simpa [rank,hbz,hcz] using hbc
    have hrC : ∀v∈r.support,v∈M.C := by
      intro v hv
      rcases hrU v hv with rfl|h
      · exact hPC _ hcP
      · exact hOffC v h
    obtain ⟨rG,hrSup,_,hrG⟩ := apex_lift_real_walk G M.C z hz r hrC
    have hrGC : ∀v∈rG.support,v∈M.C := fun v hv=>hrC _ (hrSup ▸ hv)
    have hrGQ : ∀v∈rG.support,v∈P.support→v=c := by
      intro v hv hP'
      rcases hrU v (hrSup ▸ hv) with e|h
      · exact e
      · exact ((Finset.mem_sdiff.mp h).2 (Finset.mem_insert_of_mem (List.mem_toFinset.mpr hP'))).elim
    exact signed_three_from_real_arms M i j hij P hP hPC haP hbP hcP habRank hbcRank hwbG hwNot
      lG rG (hlG hl) (hrG hr) hlGC hrGC hlGQ hrGQ (fun v hv hv'=>hDis v (hlSup ▸ hv) (hrSup ▸ hv'))


#print axioms LinkedModule.apex_signed_three_on
end VivianPortFlow
