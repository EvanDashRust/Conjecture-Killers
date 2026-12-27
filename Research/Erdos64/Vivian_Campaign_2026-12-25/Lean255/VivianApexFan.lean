import VivianApexFanFlow
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Stop a simple network path at its first target contact. Every edge
before that contact is a real edge of the physical module. -/
theorem first_contact_real_path (G : SimpleGraph V) (C Q : Finset V)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t) (hQ : Q⊆C)
    {u : V} (p : (fanNetwork G C Q z t hz ht hzt hQ).Walk u t)
    (hp : p.IsPath) (hu : u∈C) (hsub : ∀v∈p.support,v≠t→v∈C) :
    ∃ w∈Q,∃q : G.Walk u w,q.IsPath ∧
      (∀v∈q.support,v∈C∧v∈p.support) ∧
      (∀v∈q.support,v∈Q→v=w) := by
  generalize he : p.length=n
  induction n using Nat.strong_induction_on generalizing u with
  | ind n ih =>
    by_cases huQ : u∈Q
    · exact ⟨u,huQ,.nil,SimpleGraph.Walk.IsPath.nil,by simp [hu,p.start_mem_support],
        by simp⟩
    cases p with
    | nil => exact (ht hu).elim
    | @cons u b _ hab rest =>
      have ha := hu
      have hb : b≠t := by
        intro he
        subst b
        have htAdj : (fanNetwork G C Q z t hz ht hzt hQ).Adj u t := hab
        rcases htAdj with h|h|h
        · have htU := (apex_support G C z hz h).2
          rcases Finset.mem_insert.mp htU with he|he
          · exact hzt he.symm
          · exact ht he
        · exact ht (h.1 ▸ ha)
        · exact huQ h.2
      have hbC : b∈C := hsub b (List.mem_cons_of_mem _ rest.start_mem_support) hb
      have habG : G.Adj u b := by
        rcases hab with h|h|h
        · exact (apex_adj_center G C z hz hu hbC).mp h
        · exact (ht (h.1 ▸ ha)).elim
        · exact (hb h.1).elim
      have hrest : ∀v∈rest.support,v≠t→v∈C := fun v hv hn=>hsub v (List.mem_cons_of_mem _ hv) hn
      have hlt : rest.length<n := by simp at he;omega
      obtain ⟨w,hw,q,hq,hqs,hqQ⟩ :=
        ih rest.length hlt rest hp.of_cons hbC hrest rfl
      have haNot : u∉q.support := fun h=>(List.nodup_cons.mp hp.support_nodup).1 (hqs u h).2
      refine ⟨w,hw,.cons habG q,SimpleGraph.Walk.IsPath.cons hq haNot,?_,?_⟩
      · intro v hv
        rcases List.mem_cons.mp hv with rfl|hv
        · exact ⟨ha,List.mem_cons_self⟩
        · exact ⟨(hqs v hv).1,List.mem_cons_of_mem _ (hqs v hv).2⟩
      · intro v hv hvQ
        rcases List.mem_cons.mp hv with rfl|hv
        · exact (huQ hvQ).elim
        · exact hqQ v hv hvQ

/-- Three disjoint real fan stems from distinct ports to distinct
contacts on any target set Q of at least three vertices in an eligible
3/4-port module. The artificial apex and target have been removed. -/
theorem eligible_three_fan (G : SimpleGraph V) {W C Q : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hQ : Q⊆C) (hQcard : 3≤Q.card) (hports : 3≤(orientedCut G C).card) :
    ∃ (source contact : Fin 3→V) (stem : ∀i : Fin 3,G.Walk (source i) (contact i)),
      (∀i,source i∈portSet G C) ∧ (∀i,contact i∈Q) ∧
      (∀i,(stem i).IsPath) ∧ (∀i v,v∈(stem i).support→v∈C) ∧
      (∀i v,v∈(stem i).support→v∈Q→v=contact i) ∧
      (∀i j,i≠j→∀v,v∈(stem i).support→v∉(stem j).support) ∧
      Function.Injective source ∧ Function.Injective contact := by
  classical
  let N := fanNetwork G C Q z t hz ht hzt hQ
  obtain ⟨F,_,hval⟩ := three_fan_full_flow G he hcubic z t hz ht hzt hQ hQcard hports
  obtain ⟨perm,sPt,tPt,p,hsPt,htPt,hp,hl,hi,hd,_⟩ := F.extract_internally_disjoint_paths hval
    (by intro i;rw [Finset.disjoint_left];intro v hv hc;exact hz (Finset.mem_singleton.mp hv ▸ hc))
    (by intro i;rw [Finset.disjoint_left];intro v hv hc;exact ht (Finset.mem_singleton.mp hv ▸ hc))
    (by intro i j;rw [Finset.disjoint_left];intro v h1 h2;exact hzt ((Finset.mem_singleton.mp h1).symm.trans (Finset.mem_singleton.mp h2)))
  have hZ : sPt=(fun _=>z) := funext (fun i=>Finset.mem_singleton.mp (hsPt i))
  have hT : tPt=(fun _=>t) := funext (fun i=>Finset.mem_singleton.mp (htPt i))
  subst sPt
  subst tPt
  have hBuild : ∀i,∃ a∈portSet G C,∃ w∈Q,∃s : G.Walk a w,
    s.IsPath ∧ (∀v∈s.support,v∈C∧v∈(p i).support) ∧
      (∀v∈s.support,v∈Q→v=w) := by
    intro i
    have hpath := hp i
    have hlen := hl i
    have hint := hi i
    cases hpi : p i with
    | nil => simp [hpi] at hlen
    | @cons _ x _ hzx r =>
      rw [hpi] at hpath hlen hint
      have hxz : x≠z := fun h=>(List.nodup_cons.mp hpath.support_nodup).1 (h ▸ r.start_mem_support)
      have hxt : x≠t := by
        intro h
        subst x
        have hl0 : r.length≥1 := by simp at hlen;omega
        cases r with
        | nil => simp at hl0
        | cons h rest =>
          have hn := (List.nodup_cons.mp hpath.of_cons.support_nodup).1
          exact hn rest.end_mem_support
      have hxC : x∈C := hint x (List.mem_cons_of_mem _ r.start_mem_support) hxz hxt
      have hxPort : x∈portSet G C := by
        rcases hzx with h|h|h
        · rcases h with ⟨h,_,_⟩|⟨_,h⟩|⟨h,_⟩
          · exact (hz h).elim
          · exact h
          · exact (hxz h).elim
        · exact (hzt h.1).elim
        · exact (hxt h.1).elim
      have hrest : ∀v∈r.support,v≠t→v∈C := by
        intro v hv hn
        have hvz : v≠z := fun h=>(List.nodup_cons.mp hpath.support_nodup).1 (h ▸ hv)
        exact hint v (List.mem_cons_of_mem _ hv) hvz hn
      obtain ⟨w,hw,s,hs,hss,hsQ⟩ := first_contact_real_path G C Q z t hz ht hzt hQ r hpath.of_cons hxC hrest
      exact ⟨x,hxPort,w,hw,s,hs,fun v hv=>⟨(hss v hv).1,by exact List.mem_cons_of_mem _ (hss v hv).2⟩,hsQ⟩
  choose a ha w hw s hs hsup hq using hBuild
  have hDis : ∀i j,i≠j→∀v,v∈(s i).support→v∉(s j).support := by
    intro i j hij v hvi hvj
    exact hd i j hij v (hsup i v hvi).1 (hsup i v hvi).2 (hsup j v hvj).2
  refine ⟨a,w,s,ha,hw,hs,fun i v hv=>(hsup i v hv).1,hq,hDis,?_,?_⟩
  · intro i j h
    by_contra hij
    exact hDis i j hij (a i) (s i).start_mem_support (h.symm ▸ (s j).start_mem_support)
  · intro i j h
    by_contra hij
    exact hDis i j hij (w i) (s i).end_mem_support (h.symm ▸ (s j).end_mem_support)

#print axioms eligible_three_fan
end VivianPortFlow
