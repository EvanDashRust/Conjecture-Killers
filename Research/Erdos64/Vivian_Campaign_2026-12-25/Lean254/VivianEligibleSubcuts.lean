import VivianModuleSupply
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- A subset with a cycle has a connected cyclic component whose physical
outgoing cut is contained in the outgoing cut of the original subset. -/
theorem cyclic_component_cut_subset (G : SimpleGraph V) (S : Finset V)
    {v : ↥(↑S : Set V)} (p : (G.induce (↑S : Set V)).Walk v v) (hp : p.IsCycle) :
    ∃ C : Finset V, C⊆S ∧ RootedConnected G C v.val ∧
      orientedCut G C⊆orientedCut G S ∧
      ∃ (w : ↥(↑C : Set V)) (q : (G.induce (↑C : Set V)).Walk w w),q.IsCycle := by
  classical
  let H := G.induce (↑S : Set V)
  let C := S.filter (fun w=>∃h : w∈S,H.Reachable v ⟨w,h⟩)
  have hvC : v.val∈C := Finset.mem_filter.mpr ⟨v.property,v.property,SimpleGraph.Reachable.rfl⟩
  have hCS : C⊆S := Finset.filter_subset _ _
  let f : H→g G := ⟨Subtype.val,fun h=>h⟩
  have hf : Function.Injective f := Subtype.val_injective
  have hwalk : ∀{w : ↥(↑S : Set V)} (q : H.Walk v w),∀z∈(q.map f).support,z∈C := by
    intro w q z hz
    rw [SimpleGraph.Walk.support_map] at hz
    obtain ⟨x,hx,hxz⟩ := List.mem_map.mp hz
    subst z
    exact Finset.mem_filter.mpr ⟨x.property,x.property,q.reachable_of_mem_support q.start_mem_support hx⟩
  have hroot : RootedConnected G C v.val := by
    refine ⟨hvC,?_⟩
    intro w hw
    obtain ⟨_,hs,⟨q⟩⟩ := Finset.mem_filter.mp hw
    exact ⟨q.map f,hwalk q⟩
  have hcut : orientedCut G C⊆orientedCut G S := by
    intro e he
    obtain ⟨a,b⟩ := e
    obtain ⟨ha,hnb,hab⟩ := mem_orientedCut.mp he
    have haS := hCS ha
    refine mem_orientedCut.mpr ⟨haS,?_,hab⟩
    intro hbS
    obtain ⟨_,hasa,har⟩ := Finset.mem_filter.mp ha
    have habS : H.Adj ⟨a,hasa⟩ ⟨b,hbS⟩ := hab
    exact hnb (Finset.mem_filter.mpr ⟨hbS,hbS,har.trans habS.reachable⟩)
  let q := p.map f
  have hq : q.IsCycle := hp.map hf
  let qC := q.induce (↑C : Set V) (hwalk p)
  exact ⟨C,hCS,hroot,hcut,⟨⟨v.val,hvC⟩,qC,SimpleGraph.Walk.isCycle_induce.mpr hq⟩⟩

/-- Any subset of an eligible module with at least two vertices has at
least as many physical cut edges as the whole module. Otherwise a
connected cyclic component gives a forbidden strictly smaller shore. -/
theorem eligible_subcut_ge_ports (G : SimpleGraph V) {W C S : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (hSC : S⊆C) (hS : 2≤S.card) :
    (orientedCut G C).card≤(orientedCut G S).card := by
  by_contra hn
  have hlt : (orientedCut G S).card<(orientedCut G C).card := by omega
  have hcutC := he.1.2.2.1
  have hcutS : (orientedCut G S).card≤3 := by omega
  have hs3 : 3≤S.card := by
    by_contra h
    have hs2 : S.card=2 := by omega
    have hs := cubic_shore_degree_sum G S (fun v _=>hcubic v)
    have hE := (G.induce (↑S : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥S).choose 2 at hE
    rw [Fintype.card_coe,hs2] at hE
    norm_num at hE
    omega
  obtain ⟨v,p,hp⟩ := cubic_small_edge_cut_has_cycle G S hs3 (fun v _=>hcubic v) (by omega)
  obtain ⟨D,hDS,hroot,hcut,hcyc⟩ := cyclic_component_cut_subset G S p hp
  have hcard := Finset.card_le_card (hDS.trans hSC)
  have hdcut := Finset.card_le_card hcut
  have hd : SmallShore G W D :=
    ⟨(hDS.trans hSC).trans he.1.1,hcard.trans he.1.2.1,by omega,⟨v.val,hroot⟩,hcyc⟩
  exact (Finset.disjoint_left.mp (he.2 D hd (by omega)) (hSC (hDS hroot.1)) hroot.1).elim

#print axioms cyclic_component_cut_subset
#print axioms eligible_subcut_ge_ports
end VivianPortFlow
