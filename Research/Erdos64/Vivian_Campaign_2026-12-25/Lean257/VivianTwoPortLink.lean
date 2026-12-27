import VivianInnermostSignedThree
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The outer two-port apex graph has no separator of size below two.
Every nontrivial edge cut has size at least two and every vertex
has degree at most three. -/
theorem two_apex_no_separator (G : SimpleGraph V) {W C : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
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
    · have hzd := apex_degree G he hcubic v hz
      rw [h2] at hzd
      change (apexGraph G C v hz).degree v≤3
      omega
    · exact le_of_eq (apex_center_degree G he hcubic z hz v h)
  have hcut : ∀S⊆U,S.Nonempty→(U\S).Nonempty→2≤(orientedCut H S).card := by
    intro S hS hn hcomp
    by_cases hzS : z∈S
    · let D := U\S
      have hDC : D⊆C := by
        intro v hv
        rcases Finset.mem_insert.mp (Finset.mem_sdiff.mp hv).1 with rfl|he
        · exact ((Finset.mem_sdiff.mp hv).2 hzS).elim
        · exact he
      have h := module_nonempty_cut_ge_two G hG hW he.1 hDC hcomp
      have heq := apex_preserves_physical_cut G he hcubic hDC z hz
      have heq' := cut_complement_in_support H U S hU hS
      change (orientedCut H D).card=(orientedCut G D).card at heq
      change (orientedCut H D).card=(orientedCut H S).card at heq'
      omega
    · have hSC : S⊆C := by
        intro v hv
        exact (Finset.mem_insert.mp (hS hv)).resolve_left (fun e=>hzS (e ▸ hv))
      have h := module_nonempty_cut_ge_two G hG hW he.1 hSC hn
      exact (apex_preserves_physical_cut G he hcubic hSC z hz).symm ▸ h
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
theorem nested_two_shore_stems (G : SimpleGraph V) {W C L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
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
      (two_apex_no_separator G hG hW hcubic he h2 z hz)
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

#print axioms two_apex_no_separator
#print axioms nested_two_shore_stems
end VivianPortFlow
