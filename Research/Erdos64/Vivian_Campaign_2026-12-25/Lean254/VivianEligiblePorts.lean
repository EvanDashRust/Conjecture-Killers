import VivianGlobalPortSupply
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

lemma degIn_neighbors_unique (G : SimpleGraph V) (C : Finset V) (v : V)
    (h : degIn G C v≤1) {x y : V}
    (hx : x∈C) (hy : y∈C) (hvx : G.Adj v x) (hvy : G.Adj v y) : x=y := by
  by_contra hn
  have hsub : ({x,y}:Finset V)⊆C.filter (fun u=>G.Adj v u) := by
    intro z hz
    simp only [Finset.mem_insert,Finset.mem_singleton] at hz
    rcases hz with rfl|rfl
    · exact Finset.mem_filter.mpr ⟨hx,hvx⟩
    · exact Finset.mem_filter.mpr ⟨hy,hvy⟩
  have hc := Finset.card_le_card hsub
  rw [Finset.card_pair hn] at hc
  unfold degIn at h
  omega

/-- A simple path between two other vertices cannot pass through a leaf
of the induced host on C. -/
theorem path_avoids_leaf (G : SimpleGraph V) (C : Finset V) (v : V)
    (hleaf : degIn G C v≤1) {a b : V} (p : G.Walk a b)
    (hp : p.IsPath) (hsub : ∀w∈p.support,w∈C) (ha : a≠v) (hb : b≠v) :
    v∉p.support := by
  induction p with
  | nil => simpa using ha.symm
  | @cons a x b hax q ih =>
    have hq := hp.of_cons
    have hqsub : ∀w∈q.support,w∈C := fun w hw=>hsub w (List.mem_cons_of_mem _ hw)
    have hx : x≠v := by
      intro he
      subst x
      cases q with
      | nil => exact hb rfl
      | @cons v y b hvy t =>
        have haC := hsub a List.mem_cons_self
        have hyC := hsub y (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ t.start_mem_support))
        have hay := degIn_neighbors_unique G C v hleaf haC hyC (G.symm.1 _ _ hax) hvy
        exact (List.nodup_cons.mp hp.support_nodup).1
          (List.mem_cons_of_mem _ (hay.symm ▸ t.start_mem_support))
    rw [SimpleGraph.Walk.support_cons,List.mem_cons,not_or]
    exact ⟨ha.symm,ih hq hqsub hx hb⟩

/-- Actual rooted connectedness survives deletion of an internal leaf. -/
theorem erase_leaf_connected (G : SimpleGraph V) (C : Finset V) (v a : V)
    (h : RootedConnected G C a) (ha : a≠v) (hleaf : degIn G C v≤1) :
    RootedConnected G (C.erase v) a := by
  refine ⟨Finset.mem_erase.mpr ⟨ha,h.1⟩,?_⟩
  intro b hb
  obtain ⟨hbv,hbC⟩ := Finset.mem_erase.mp hb
  obtain ⟨p,_,hsub⟩ := rooted_connected_short_walk G h hbC
  let q : G.Walk a b := p.toPath
  have hqsub : ∀w∈q.support,w∈C := fun w hw=>hsub w (p.support_toPath_subset_support hw)
  have havoid := path_avoids_leaf G C v hleaf q p.toPath.property hqsub ha hbv
  exact ⟨q,fun w hw=>Finset.mem_erase.mpr ⟨fun he=>havoid (he ▸ hw),hqsub w hw⟩⟩

theorem cubic_leaf_erase_lowers_cut (G : SimpleGraph V) (C : Finset V)
    (v : V) (hv : v∈C) (hcubic : ∀v∈C,G.degree v=3) (hv1 : degIn G C v≤1) :
    (orientedCut G (C.erase v)).card<(orientedCut G C).card := by
  set C' := C.erase v
  have hC'card : C'.card=C.card-1 := Finset.card_erase_of_mem hv
  have hpos := Finset.card_pos.mpr ⟨v,hv⟩
  have htrunc_drop : truncSum G C≤truncSum G C'+2 := by
    unfold truncSum
    rw [←Finset.add_sum_erase _ _ hv]
    have h1 : min 3 (degIn G C v)≤1 := le_trans (Nat.min_le_right _ _) hv1
    have h2 : ∑w∈C',min 3 (degIn G C w) ≤
        ∑w∈C',(min 3 (degIn G C' w)+if G.Adj v w then 1 else 0) := by
      apply Finset.sum_le_sum
      intro w _
      have hd := degIn_erase_le G C v w
      change degIn G C w≤degIn G C' w+if G.Adj v w then 1 else 0 at hd
      split_ifs at hd ⊢ <;> omega
    rw [Finset.sum_add_distrib] at h2
    have h3 : ∑w∈C',(if G.Adj v w then 1 else 0)≤1 := by
      rw [Finset.sum_boole]
      have hsub : C'.filter (fun w=>G.Adj v w)⊆C.filter (fun w=>G.Adj v w) := by
        intro w hw
        exact Finset.mem_filter.mpr ⟨Finset.mem_of_mem_erase (Finset.mem_filter.mp hw).1,(Finset.mem_filter.mp hw).2⟩
      exact (Finset.card_le_card hsub).trans hv1
    change min 3 (degIn G C v)+∑w∈C',min 3 (degIn G C w) ≤
      (∑w∈C',min 3 (degIn G C' w))+2
    omega
  have h1 := truncSum_add_deficit G C
  have h2 := truncSum_add_deficit G C'
  rw [full_cubic_deficit_eq_cut G C hcubic] at h1
  rw [full_cubic_deficit_eq_cut G C' (fun w hw=>hcubic w (Finset.mem_of_mem_erase hw))] at h2
  omega

/-- Every eligible cyclic shore in a cubic host has minimum internal
degree at least two. Therefore each port occurs at a distinct vertex. -/
theorem eligible_min_internal_degree_two (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3) :
    ∀ v∈C,2≤degIn G C v := by
  intro v hv
  by_contra hnot
  have hleaf : degIn G C v≤1 := by omega
  have hcut := cubic_leaf_erase_lowers_cut G C v hv (fun w _=>hcubic w) hleaf
  have hcut4 : (orientedCut G (C.erase v)).card≤3 := by have h:=he.1.2.2.1;omega
  have hsize := smallShore_card_ge_three G he.1
  have hsize' : 3≤(C.erase v).card := by
    by_contra hs
    have hc : (C.erase v).card=2 := by rw [Finset.card_erase_of_mem hv] at hs ⊢;omega
    have hds := cubic_shore_degree_sum G (C.erase v) (fun w _=>hcubic w)
    have hEdge := (G.induce (↑(C.erase v) : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥(C.erase v)).choose 2 at hEdge
    rw [Fintype.card_coe,hc] at hEdge
    norm_num at hEdge
    omega
  obtain ⟨a,ha⟩ := he.1.2.2.2.1
  obtain ⟨b,hb,hbv⟩ := Finset.exists_mem_ne (by omega : 1<C.card) v
  have hconn := erase_leaf_connected G C v b (rooted_connected_rebase G ha hb) hbv hleaf
  have hcyc := cubic_small_edge_cut_has_cycle G (C.erase v) hsize' (fun w _=>hcubic w) (by omega)
  have hs : SmallShore G W (C.erase v) :=
    ⟨(Finset.erase_subset _ _).trans he.1.1,(Finset.card_le_card (Finset.erase_subset _ _)).trans he.1.2.1,
      by omega,⟨b,hconn⟩,hcyc⟩
  exact (Finset.disjoint_left.mp (he.2 _ hs hcut) hb hconn.1).elim

theorem eligible_cut_distinct_ports (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3) :
    Set.InjOn Prod.fst (↑(orientedCut G C) : Set (V×V)) := by
  intro a ha b hb heq
  obtain ⟨u,x⟩ := a
  obtain ⟨v,y⟩ := b
  change u=v at heq
  subst v
  obtain ⟨hu,hx,hadjx⟩ := mem_orientedCut.mp (Finset.mem_coe.mp ha)
  obtain ⟨_,hy,hadjy⟩ := mem_orientedCut.mp (Finset.mem_coe.mp hb)
  have hdeg := eligible_min_internal_degree_two G he hcubic u hu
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
  rw [hi,SimpleGraph.card_neighborFinset_eq_degree,hcubic u] at hsplit
  omega

#print axioms eligible_min_internal_degree_two
#print axioms eligible_cut_distinct_ports
end VivianPortFlow
