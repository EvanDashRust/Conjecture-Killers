import VivianApexSignedThree
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- An innermost physical cyclic two-cut inside a given two-port
module: no strictly smaller cyclic two-cut is contained in it.
This is minimization of the actual finite sets, not of a menu. -/
def InnermostTwoShore (G : SimpleGraph V) (W L : Finset V) : Prop :=
  SmallShore G W L ∧ (orientedCut G L).card=2 ∧
  ∀S⊆L,SmallShore G W S→(orientedCut G S).card=2→L.card≤S.card

theorem innermost_two_shore_exists {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS) (h2 : M.ports=2) :
    ∃ L⊆M.C,InnermostTwoShore G W L := by
  classical
  have hex : ∃n : Nat,∃ L⊆M.C,SmallShore G W L ∧ (orientedCut G L).card=2∧L.card=n :=
    ⟨M.C.card,M.C,Finset.Subset.refl _,M.eligible.1,M.cut_eq.trans h2,rfl⟩
  obtain ⟨L,hLC,hL,hcut,hsize⟩ := Nat.find_spec hex
  refine ⟨L,hLC,hL,hcut,?_⟩
  intro S hSL hs hc
  have hmin := Nat.find_min' hex ⟨S,hSL.trans hLC,hs,hc,rfl⟩
  omega

/-- Every nonempty set inside a fixed small module has cut at least
two in a large two-edge-connected host. -/
lemma module_nonempty_cut_ge_two (G : SimpleGraph V) {W L S : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hL : SmallShore G W L)
    (hS : S⊆L) (hne : S.Nonempty) :
    2≤(orientedCut G S).card := by
  have hc := Finset.card_le_card hS
  have hw := Finset.card_le_univ W
  exact two_edge_connected_cut_ge_two G hG S hne (by have := hL.2.1;omega)

/-- Every proper nontrivial subset of the innermost two-shore has at
least three physical outgoing edges. A smaller two-cut would contain a
cyclic connected component, contradicting choice of the innermost shore. -/
theorem innermost_two_proper_subcut_ge_three (G : SimpleGraph V) {W L S : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (hL : InnermostTwoShore G W L) (hS : S⊆L) (hs2 : 2≤S.card) (hproper : S.card<L.card) :
    3≤(orientedCut G S).card := by
  by_contra hn
  have hmin := module_nonempty_cut_ge_two G hG hW hL.1 hS (Finset.card_pos.mp (by omega))
  have hcut : (orientedCut G S).card=2 := by omega
  have hs3 : 3≤S.card := by
    by_contra h
    have h2 : S.card=2 := by omega
    have hds := cubic_shore_degree_sum G S (fun u _=>hcubic u)
    have hE := (G.induce (↑S : Set V)).card_edgeFinset_le_card_choose_two
    change _≤(Fintype.card ↥S).choose 2 at hE
    rw [Fintype.card_coe,h2] at hE
    norm_num at hE
    omega
  obtain ⟨v,p,hp⟩ := cubic_small_edge_cut_has_cycle G S hs3 (fun v _=>hcubic v) (by omega)
  obtain ⟨D,hDS,hroot,hcut',hcyc⟩ := cyclic_component_cut_subset G S p hp
  have hDcard := Finset.card_le_card hDS
  have hSL := Finset.card_le_card hS
  have hdcut := Finset.card_le_card hcut'
  have hDcut := module_nonempty_cut_ge_two G hG hW hL.1 (hDS.trans hS) ⟨v.val,hroot.1⟩
  have hD2 : (orientedCut G D).card=2 := by omega
  have hD : SmallShore G W D :=
    ⟨(hDS.trans hS).trans hL.1.1,hDcard.trans (hSL.trans hL.1.2.1),by omega,⟨v.val,hroot⟩,hcyc⟩
  exact (Nat.not_lt_of_ge (hL.2.2 D (hDS.trans hS) hD hD2)) (hDcard.trans_lt hproper)

/-- All small shores of cut two are eligible when the host is
two-edge-connected and has a sufficiently large W. -/
theorem two_shore_is_eligible (G : SimpleGraph V) {W L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hL : SmallShore G W L)
    (h2 : (orientedCut G L).card=2) : EligibleShore G W L := by
  refine ⟨hL,?_⟩
  intro D hD hlt
  have hmin := no_low_shore_two_edge_connected G W hG hW D hD
  omega

/-- The innermost two-shore has at least four vertices and exactly two
distinct physical ports. -/
theorem innermost_two_ports (G : SimpleGraph V) {W L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (hL : InnermostTwoShore G W L) :
    4≤L.card∧∃x y,x≠y∧portSet G L={x,y} := by
  have hsize := smallShore_card_ge_three G hL.1
  have hEq := cubic_shore_degree_sum G L (fun v _=>hcubic v)
  rw [hL.2.1] at hEq
  have h4 : 4≤L.card := by omega
  have he := two_shore_is_eligible G hG hW hL.1 hL.2.1
  have hpc : (portSet G L).card=2 := (eligible_port_card G he hcubic).trans hL.2.1
  obtain ⟨x,y,hxy,hp⟩ := Finset.card_eq_two.mp hpc
  exact ⟨h4,x,y,hxy,hp⟩

#print axioms innermost_two_shore_exists
#print axioms innermost_two_proper_subcut_ge_three
#print axioms innermost_two_ports
end VivianPortFlow
