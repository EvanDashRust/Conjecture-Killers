import VivianInnermostTwoShore
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- In an innermost physical two-shore the two distinct ports are
nonadjacent. Otherwise the apex triangle has outgoing cut two
and its complement is a smaller nontrivial physical two-cut. -/
theorem innermost_ports_nonadjacent (G : SimpleGraph V) {W L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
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
  have he := two_shore_is_eligible G hG hW hL.1 hL.2.1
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
    have hx := apex_center_degree G he hcubic z hz x hxL
    have hy := apex_center_degree G he hcubic z hz y hyL
    have hzD := apex_degree G he hcubic z hz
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
  have hPres := apex_preserves_physical_cut G he hcubic (show S⊆L from Finset.sdiff_subset) z hz
  change (orientedCut H S).card=(orientedCut G S).card at hPres
  have hsize : 4≤L.card := (innermost_two_ports G hG hW hcubic hL).1
  have hxySub : ({x,y}:Finset V)⊆L := by intro v hv;simp only [Finset.mem_insert,Finset.mem_singleton] at hv;rcases hv with rfl|rfl <;> assumption
  have hsCard : S.card=L.card-2 := by
    unfold S
    rw [Finset.card_sdiff_of_subset hxySub,Finset.card_pair hxy]
  have hProperCut := innermost_two_proper_subcut_ge_three G hG hW hcubic hL
    (show S⊆L from Finset.sdiff_subset) (by omega) (by omega)
  omega

#print axioms innermost_ports_nonadjacent
end VivianPortFlow
