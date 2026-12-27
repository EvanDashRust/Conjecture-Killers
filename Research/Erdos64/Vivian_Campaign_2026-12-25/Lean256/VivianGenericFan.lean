import VivianGenericFanFlow
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]
theorem generic_first_contact_path (H : SimpleGraph V) (U Q : Finset V)
    (t : V) (ht : t∉U) (hQ : Q⊆U) (hU : SupportedOn H U)
    {u : V} (p : (genericFanNetwork H Q t (fun h=>ht (hQ h))).Walk u t)
    (hp : p.IsPath) (hu : u∈U) (hsub : ∀v∈p.support,v≠t→v∈U) :
    ∃ w∈Q,∃q : H.Walk u w,q.IsPath ∧
      (∀v∈q.support,v∈U∧v∈p.support) ∧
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
        have htAdj : (genericFanNetwork H Q t (fun h=>ht (hQ h))).Adj u t := hab
        rcases htAdj with h|h|h
        · exact ht ((hU h).2)
        · exact ht (h.1 ▸ ha)
        · exact huQ h.2
      have hbC : b∈U := hsub b (List.mem_cons_of_mem _ rest.start_mem_support) hb
      have habG : H.Adj u b := by
        rcases hab with h|h|h
        · exact h
        · exact (ht (h.1 ▸ ha)).elim
        · exact (hb h.1).elim
      have hrest : ∀v∈rest.support,v≠t→v∈U := fun v hv hn=>hsub v (List.mem_cons_of_mem _ hv) hn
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


/-- A k-fan in any supported graph with no separator of order < k.
The source and target are physical; only t, the common sink, is artificial. -/
theorem generic_physical_fan (H : SimpleGraph V) {C Q : Finset V} {k : Nat} [NeZero k]
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hQ : Q⊆C) (hQcard : k≤Q.card)
    (hU : SupportedOn H (insert z C))
    (hSep : ∀ A B X : Finset V,
      A⊆insert z C→B⊆insert z C→X⊆insert z C→insert z C⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<k→
      ∃a∈A,∃b∈B,H.Adj a b) :
    ∃ (contact : Fin k→V) (stem : ∀i : Fin k,H.Walk z (contact i)),
      (∀i,contact i∈Q) ∧ (∀i,(stem i).IsPath) ∧
      (∀i v,v∈(stem i).support→v∈insert z C) ∧
      (∀i v,v∈(stem i).support→v∈Q→v=contact i) ∧
      (∀i j,i≠j→∀v,v∈(stem i).support→v∈(stem j).support→v=z) ∧
      Function.Injective contact := by
  classical
  obtain ⟨F,_,hval⟩ := generic_fan_full_flow H z t hz ht hzt hQ hQcard hU hSep
  obtain ⟨perm,sPt,tPt,p,hsPt,htPt,hp,hl,hi,hd,_⟩ := F.extract_internally_disjoint_paths hval
    (by intro i;rw [Finset.disjoint_left];intro v hv hc;exact hz (Finset.mem_singleton.mp hv ▸ hc))
    (by intro i;rw [Finset.disjoint_left];intro v hv hc;exact ht (Finset.mem_singleton.mp hv ▸ hc))
    (by intro i j;rw [Finset.disjoint_left];intro v h1 h2;exact hzt ((Finset.mem_singleton.mp h1).symm.trans (Finset.mem_singleton.mp h2)))
  have hZ : sPt=(fun _=>z) := funext (fun i=>Finset.mem_singleton.mp (hsPt i))
  have hT : tPt=(fun _=>t) := funext (fun i=>Finset.mem_singleton.mp (htPt i))
  subst sPt
  subst tPt
  have hBuild : ∀i,∃ w∈Q,∃s : H.Walk z w,
     s.IsPath ∧ (∀v∈s.support,v∈insert z C∧v∈(p i).support) ∧
     (∀v∈s.support,v∈Q→v=w) := by
    intro i
    have htU : t∉insert z C := by simp [hzt.symm,ht]
    apply generic_first_contact_path H (insert z C) Q t htU (hQ.trans (Finset.subset_insert z C)) hU (p i) (hp i)
      (Finset.mem_insert_self _ _)
    intro v hv hnt
    by_cases hn : v=z
    · exact Finset.mem_insert.mpr (Or.inl hn)
    · exact Finset.mem_insert_of_mem (hi i v hv hn hnt)
  choose w hw s hs hsup hq using hBuild
  have hDis : ∀i j,i≠j→∀v,v∈(s i).support→v∈(s j).support→v=z := by
    intro i j hij v hvi hvj
    by_contra hn
    have hvC := (Finset.mem_insert.mp (hsup i v hvi).1).resolve_left hn
    exact hd i j hij v hvC (hsup i v hvi).2 (hsup j v hvj).2
  refine ⟨w,s,hw,hs,fun i v hv=>(hsup i v hv).1,hq,hDis,?_⟩
  intro i j h
  by_contra hij
  have he := hDis i j hij (w i) (s i).end_mem_support (h.symm ▸ (s j).end_mem_support)
  exact hz (he ▸ hQ (hw i))

#print axioms generic_physical_fan
end VivianPortFlow
