import VivianSignedSwitch
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Physical ports as the image of the actual oriented cut. -/
noncomputable def portSet (G : SimpleGraph V) (C : Finset V) : Finset V :=
  (orientedCut G C).image Prod.fst

lemma mem_portSet (G : SimpleGraph V) (C : Finset V) (u : V) :
    u∈portSet G C ↔ u∈C ∧ ∃v∉C,G.Adj u v := by
  constructor
  · intro h
    obtain ⟨⟨a,b⟩,he,ha⟩ := Finset.mem_image.mp h
    rcases mem_orientedCut.mp he with ⟨haC,hbC,hab⟩
    exact ⟨ha ▸ haC,b,hbC,ha ▸ hab⟩
  · rintro ⟨hu,v,hv,hadj⟩
    exact Finset.mem_image.mpr ⟨(u,v),mem_orientedCut.mpr ⟨hu,hv,hadj⟩,rfl⟩

lemma eligible_port_card (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3) :
    (portSet G C).card=(orientedCut G C).card :=
  Finset.card_image_of_injOn (eligible_cut_distinct_ports G he hcubic)

lemma port_set_subset (G : SimpleGraph V) (C : Finset V) :
    portSet G C⊆C := fun u hu=>(mem_portSet G C u).mp hu |>.1

/-- Add an apex z outside the physical shore, using the same vertex
type for ease of exact cut accounting. All vertices outside C∪{z}
are isolated in this auxiliary graph. -/
noncomputable def apexGraph (G : SimpleGraph V) (C : Finset V) (z : V)
    (hz : z∉C) : SimpleGraph V where
  Adj u v := (u∈C∧v∈C∧G.Adj u v) ∨
    (u=z∧v∈portSet G C) ∨ (v=z∧u∈portSet G C)
  symm := ⟨by
    intro u v h
    rcases h with ⟨hu,hv,ha⟩|h|h
    · exact Or.inl ⟨hv,hu,G.symm.1 _ _ ha⟩
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨by
    intro v h
    rcases h with ⟨_,_,ha⟩|⟨rfl,hp⟩|⟨rfl,hp⟩
    · exact G.loopless.irrefl _ ha
    · exact hz (port_set_subset G C hp)
    · exact hz (port_set_subset G C hp)⟩

lemma apex_adj_center (G : SimpleGraph V) (C : Finset V) (z : V) (hz : z∉C)
    {u v : V} (hu : u∈C) (hv : v∈C) :
    (apexGraph G C z hz).Adj u v ↔ G.Adj u v := by
  constructor
  · intro h
    rcases h with ⟨_,_,h⟩|⟨h,_⟩|⟨h,_⟩
    · exact h
    · exact (hz (h ▸ hu)).elim
    · exact (hz (h ▸ hv)).elim
  · intro h
    exact Or.inl ⟨hu,hv,h⟩

theorem apex_degree (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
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
  rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,eligible_port_card G he hcubic]

theorem apex_center_degree (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z : V) (hz : z∉C) (u : V) (hu : u∈C) :
    (apexGraph G C z hz).degree u=3 := by
  classical
  let A := apexGraph G C z hz
  have hne : u≠z := fun h=>hz (h ▸ hu)
  have hd := eligible_min_internal_degree_two G he hcubic u hu
  have hinner : (G.neighborFinset u∩C).card=degIn G C u := by
    unfold degIn
    congr 1
    ext v
    simp [and_comm]
  have hsplit := Finset.card_sdiff_add_card_inter (G.neighborFinset u) C
  rw [SimpleGraph.card_neighborFinset_eq_degree,hcubic u] at hsplit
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
theorem apex_preserves_physical_cut (G : SimpleGraph V) {W C S : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3) (hSC : S⊆C)
    (z : V) (hz : z∉C) :
    (orientedCut (apexGraph G C z hz) S).card=(orientedCut G S).card := by
  classical
  let A := apexGraph G C z hz
  have h1 := outgoing_card_eq_sum A S
  have h2 := outgoing_card_eq_sum G S
  rw [Finset.sum_congr rfl (fun v hv=>apex_center_degree G he hcubic z hz v (hSC hv))] at h1
  rw [Finset.sum_congr rfl (fun v _=>hcubic v)] at h2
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

/-- The physical apex graph is supported wholly inside C∪{z}. -/
theorem apex_support (G : SimpleGraph V) (C : Finset V) (z : V) (hz : z∉C)
    {a b : V} (h : (apexGraph G C z hz).Adj a b) :
    a∈insert z C ∧ b∈insert z C := by
  rcases h with ⟨ha,hb,_⟩|⟨ha,hb⟩|⟨hb,ha⟩
  · exact ⟨Finset.mem_insert_of_mem ha,Finset.mem_insert_of_mem hb⟩
  · exact ⟨Finset.mem_insert.mpr (Or.inl ha),Finset.mem_insert_of_mem (port_set_subset G C hb)⟩
  · exact ⟨Finset.mem_insert_of_mem (port_set_subset G C ha),Finset.mem_insert.mpr (Or.inl hb)⟩

#print axioms apex_degree
#print axioms apex_center_degree
#print axioms apex_preserves_physical_cut
end VivianPortFlow
