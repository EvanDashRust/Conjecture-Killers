import VivianGenericFan
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Truncate a simple walk at its first visit to a specified set. -/
theorem first_hit_path (G : SimpleGraph V) (A : Set V) {u v : V}
    (p : G.Walk u v) (hp : p.IsPath) (hv : v∈A) :
    ∃ w∈A,∃q : G.Walk u w,q.IsPath ∧
      (∀x∈q.support,x∈p.support) ∧ (∀x∈q.support,x∈A→x=w) := by
  induction p with
  | nil => exact ⟨_,hv,.nil,SimpleGraph.Walk.IsPath.nil,by simp,by simp⟩
  | @cons a b c hab r ih =>
    by_cases ha : a∈A
    · exact ⟨a,ha,.nil,SimpleGraph.Walk.IsPath.nil,by simp,by simp⟩
    · obtain ⟨w,hw,q,hq,hqSub,hqHit⟩ := ih hp.of_cons hv
      have hn : a∉q.support := fun h=>(List.nodup_cons.mp hp.support_nodup).1 (hqSub a h)
      refine ⟨w,hw,.cons hab q,SimpleGraph.Walk.IsPath.cons hq hn,?_,?_⟩
      · intro x hx
        rcases List.mem_cons.mp hx with rfl|hx
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (hqSub x hx)
      · intro x hx hxA
        rcases List.mem_cons.mp hx with rfl|hx
        · exact (ha hxA).elim
        · exact hqHit x hx hxA

/-- Two arms from w to distinct targets, meeting only at w. -/
def TwoArms (G : SimpleGraph V) (U Q : Set V) (w a b : V)
    (p : G.Walk w a) (q : G.Walk w b) : Prop :=
    p.IsPath ∧ q.IsPath ∧ a∈Q ∧ b∈Q ∧ a≠b ∧
    (∀v∈p.support,v=a∨v∈U) ∧ (∀v∈q.support,v=b∨v∈U) ∧
    (∀v∈p.support,v∈q.support→v=w)

/-- Reroute a two-arm fan so that it contacts d, preserving one of
the original contacts. The new segment from d toward w stops at its
first intersection with the union of the old arms. -/
theorem reroute_two_arms (G : SimpleGraph V) (U Q : Set V) (w a b d : V)
    (hUQ : Disjoint U Q) (hQd : d∈Q) (hda : d≠a) (hdb : d≠b)
    (p : G.Walk w a) (q : G.Walk w b) (h : TwoArms G U Q w a b p q)
    (r : G.Walk d w) (hr : r.IsPath) (hrU : ∀v∈r.support,v=d∨v∈U) :
    (∃ s : G.Walk w d,TwoArms G U Q w d b s q) ∨
    (∃ s : G.Walk w d,TwoArms G U Q w a d p s) := by
  let A : Set V := {v | v∈p.support∨v∈q.support}
  have hwA : w∈A := Or.inl p.start_mem_support
  obtain ⟨c,hc,s,hs,hsSub,hsHit⟩ := first_hit_path G A r hr hwA
  obtain ⟨hp,hq,haQ,hbQ,hab,hpU,hqU,hDis⟩ := h
  have hnotA : a∉s.support := by
    intro hh
    rcases hrU a (hsSub a hh) with he|he
    · exact hda he.symm
    · exact Set.disjoint_left.mp hUQ he haQ
  have hnotB : b∉s.support := by
    intro hh
    rcases hrU b (hsSub b hh) with he|he
    · exact hdb he.symm
    · exact Set.disjoint_left.mp hUQ he hbQ
  rcases hc with hcP|hcQ
  · let k := (p.takeUntil c hcP).append s.reverse
    have hk : k.IsPath := by
      apply Erdos64VivianAssembly.isPath_append_of_disj (hp.takeUntil hcP) hs.reverse
      intro v hv hvs
      rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvs
      exact hsHit v hvs (Or.inl (p.support_takeUntil_subset_support hcP hv))
    have hkU : ∀v∈k.support,v=d∨v∈U := by
      intro v hv
      rcases walk_support_append_mem _ _ hv with hvp|hvs
      · rcases hpU v (p.support_takeUntil_subset_support hcP hvp) with he|he
        · have hca : c≠a := fun e=>hnotA (e ▸ s.end_mem_support)
          exact ((SimpleGraph.Walk.endpoint_notMem_support_takeUntil hp hcP hca.symm) (he ▸ hvp)).elim
        · exact Or.inr he
      · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvs
        exact hrU v (hsSub v hvs)
    refine Or.inl ⟨k,hk,hq,hQd,hbQ,hdb,hkU,hqU,?_⟩
    intro v hv hvq
    rcases walk_support_append_mem _ _ hv with hvp|hvs
    · exact hDis _ (p.support_takeUntil_subset_support hcP hvp) hvq
    · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvs
      have hvc := hsHit v hvs (Or.inr hvq)
      exact hDis v (hvc.symm ▸ hcP) hvq
  · let k := (q.takeUntil c hcQ).append s.reverse
    have hk : k.IsPath := by
      apply Erdos64VivianAssembly.isPath_append_of_disj (hq.takeUntil hcQ) hs.reverse
      intro v hv hvs
      rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvs
      exact hsHit v hvs (Or.inr (q.support_takeUntil_subset_support hcQ hv))
    have hkU : ∀v∈k.support,v=d∨v∈U := by
      intro v hv
      rcases walk_support_append_mem _ _ hv with hvp|hvs
      · rcases hqU v (q.support_takeUntil_subset_support hcQ hvp) with he|he
        · have hcb : c≠b := fun e=>hnotB (e ▸ s.end_mem_support)
          exact ((SimpleGraph.Walk.endpoint_notMem_support_takeUntil hq hcQ hcb.symm) (he ▸ hvp)).elim
        · exact Or.inr he
      · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvs
        exact hrU v (hsSub v hvs)
    refine Or.inr ⟨k,hp,hk,haQ,hQd,hda.symm,hpU,hkU,?_⟩
    intro v hvp hv
    rcases walk_support_append_mem _ _ hv with hvq|hvs
    · exact hDis v hvp (q.support_takeUntil_subset_support hcQ hvq)
    · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvs
      have hvc := hsHit v hvs (Or.inl hvp)
      exact hDis v hvp (hvc.symm ▸ hcQ)

/-- A prescribed unit arm wb can always replace one of three
first-contact arms. The two other arms stay disjoint from that edge
except at w, because their contacts differ from b. -/
theorem force_unit_arm (G : SimpleGraph V) (U Q : Set V) {w b : V}
    (hUQ : Disjoint U Q) (hw : w∈U) (hb : b∈Q) (hwb : G.Adj w b)
    (ct : Fin 3→V) (s : ∀i : Fin 3,G.Walk w (ct i))
    (hct : ∀i,ct i∈Q) (hInj : Function.Injective ct)
    (hp : ∀i,(s i).IsPath)
    (hU : ∀i v,v∈(s i).support→v=ct i∨v∈U)
    (hD : ∀i j,i≠j→∀v,v∈(s i).support→v∈(s j).support→v=w) :
    ∃ a c, a≠b ∧ c≠b ∧ ∃ p : G.Walk w a,∃q : G.Walk w c,
      TwoArms G U Q w a c p q ∧ b∉p.support ∧ b∉q.support := by
  classical
  let I := (Finset.univ : Finset (Fin 3)).filter (fun i=>ct i≠b)
  have hcard : 2≤I.card := by
    have he : ((Finset.univ : Finset (Fin 3)).filter (fun i=>ct i=b)).card≤1 := by
      by_cases hex : ∃i,ct i=b
      · obtain ⟨i,hi⟩ := hex
        have hs : (Finset.univ.filter (fun j=>ct j=b))⊆({i}:Finset (Fin 3)) := by
          intro j hj;exact Finset.mem_singleton.mpr (hInj ((Finset.mem_filter.mp hj).2.trans hi.symm))
        exact (Finset.card_le_card hs).trans (by simp)
      · have h0 : (Finset.univ.filter (fun j=>ct j=b))=∅ :=
          Finset.filter_false_of_mem (fun j _ h=>hex ⟨j,h⟩)
        simp [h0]
    have hsum := Finset.card_filter_add_card_filter_not (s:=(Finset.univ : Finset (Fin 3))) (p:=fun i=>ct i=b)
    rw [Finset.card_univ,Fintype.card_fin] at hsum
    change ((Finset.univ.filter (fun i=>ct i=b))).card+I.card=3 at hsum
    omega
  obtain ⟨i,hi⟩ := Finset.card_pos.mp (by omega : 0<I.card)
  obtain ⟨j,hj,hji⟩ := Finset.exists_mem_ne (by omega : 1<I.card) i
  have hib := (Finset.mem_filter.mp hi).2
  have hjb := (Finset.mem_filter.mp hj).2
  have hban : ∀i : Fin 3,ct i≠b→b∉(s i).support := by
    intro i hn hb'
    rcases hU i b hb' with he|he
    · exact hn he.symm
    · exact Set.disjoint_left.mp hUQ he hb
  exact ⟨ct i,ct j,hib,hjb,s i,s j,
    ⟨hp i,hp j,hct i,hct j,fun h=>hji (hInj h).symm,hU i,hU j,hD i j hji.symm⟩,hban i hib,hban j hjb⟩

#print axioms reroute_two_arms
#print axioms force_unit_arm
end VivianPortFlow
