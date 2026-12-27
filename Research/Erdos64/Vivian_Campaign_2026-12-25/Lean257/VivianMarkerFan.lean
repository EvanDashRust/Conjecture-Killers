import VivianRestoredMarker
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem shore_shortest_path_outside_neighbor (G : SimpleGraph V) {W L : Finset V}
    (he : EligibleShore G W L) (hcubic : ∀v,G.degree v=3)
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
  have hdeg : 2≤degIn G L (x) := eligible_min_internal_degree_two G he hcubic _ hx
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

theorem three_fan_from_anywhere (H : SimpleGraph V) (U Q : Finset V) (t w : V)
    (htU : t∉U) (hw : w∈U) (hwQ : w∉Q) (hQ : Q⊆U) (hQcard : 3≤Q.card)
    (hSupp : SupportedOn H U)
    (hSep0 : ∀A B X : Finset V,A⊆U→B⊆U→X⊆U→U⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<3→
      ∃a∈A,∃b∈B,H.Adj a b) :
    ∃ (ct : Fin 3→V) (s : ∀i : Fin 3,H.Walk w (ct i)),
      (∀i,ct i∈Q) ∧ (∀i,(s i).IsPath) ∧
      (∀i v,v∈(s i).support→v=ct i∨v∈(U\Q)) ∧
      (∀i j,i≠j→∀v,v∈(s i).support→v∈(s j).support→v=w) ∧ Function.Injective ct := by
  classical
  let D := U.erase w
  have hEq : insert w D=U := by rw [Finset.insert_erase hw]
  have hD : w∉D := Finset.notMem_erase _ _
  have htw : w≠t := fun h=>htU (h ▸ hw)
  have hQ' : Q⊆D := by
    intro v hv
    exact Finset.mem_erase.mpr ⟨fun h=>hwQ (h ▸ hv),hQ hv⟩
  have hSupport : SupportedOn H (insert w D) := by rw [hEq];exact hSupp
  have hSep : ∀ A B X : Finset V,A⊆insert w D→B⊆insert w D→X⊆insert w D→insert w D⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<3→
      ∃a∈A,∃b∈B,H.Adj a b := by
    intro A B X hA hB hX hCov hAB hAX hBX hAn hBn hXc
    rw [hEq] at hA hB hX hCov
    exact hSep0 A B X hA hB hX hCov hAB hAX hBX hAn hBn hXc
  obtain ⟨ct,s,hct,hs,hsub,hcontact,hDis,hInj⟩ :=
    generic_physical_fan H w t hD (fun h=>htU (Finset.mem_of_mem_erase h)) htw hQ' hQcard hSupport hSep
  exact ⟨ct,s,hct,hs,fun i v hv=>by
    by_cases h : v=ct i
    · exact Or.inl h
    · exact Or.inr (Finset.mem_sdiff.mpr ⟨(show v∈U from hEq ▸ hsub i v hv),fun hvQ=>h (hcontact i v hv hvQ)⟩),
    hDis,hInj⟩

/-- Only real edges occur on a first-contact marker-graph arm, since
both marker endpoints belong to Q. -/
theorem marker_arm_to_physical (G : SimpleGraph V) (L Q : Finset V) (x y : V)
    (hxy : x≠y) (hx : x∈L) (hy : y∈L) (hxQ : x∈Q) (hyQ : y∈Q)
    {u v : V} (p : (markerGraph G L x y hxy hx hy).Walk u v)
    (hp : p.IsPath) (hQ : ∀a∈p.support,a∈Q→a=v) :
    ∃q : G.Walk u v,q.support=p.support∧q.length=p.length∧q.IsPath := by
  induction p with
  | nil => exact ⟨.nil,rfl,rfl,SimpleGraph.Walk.IsPath.nil⟩
  | @cons a b c ha r ih =>
    have hNot : a∉Q := by
      intro h
      have he := hQ a List.mem_cons_self h
      exact (List.nodup_cons.mp hp.support_nodup).1 (he ▸ r.end_mem_support)
    have hab : G.Adj a b := by
      rcases ha with ⟨_,_,h⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
      · exact h
      · exact (hNot hxQ).elim
      · exact (hNot hyQ).elim
    obtain ⟨q,hqs,hql,hqp⟩ := ih hp.of_cons (fun v hv=>hQ v (List.mem_cons_of_mem _ hv))
    exact ⟨.cons hab q,by simp [hqs],by simp [hql],
      SimpleGraph.Walk.IsPath.cons hqp (fun h=>(List.nodup_cons.mp hp.support_nodup).1 (hqs ▸ h))⟩

#print axioms shore_shortest_path_outside_neighbor
#print axioms three_fan_from_anywhere
#print axioms marker_arm_to_physical
end VivianPortFlow
