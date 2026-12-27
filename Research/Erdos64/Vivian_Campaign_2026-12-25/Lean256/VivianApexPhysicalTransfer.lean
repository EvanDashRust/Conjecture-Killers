import VivianApexComparisons
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- An auxiliary apex walk supported entirely on the module is a
physical walk of identical support and length. -/
theorem apex_lift_real_walk (G : SimpleGraph V) (C : Finset V)
    (z : V) (hz : z∉C) {u v : V}
    (p : (apexGraph G C z hz).Walk u v) (h : ∀w∈p.support,w∈C) :
    ∃q : G.Walk u v,q.support=p.support∧q.length=p.length∧(p.IsPath→q.IsPath) := by
  induction p with
  | nil => exact ⟨.nil,rfl,rfl,fun _=>SimpleGraph.Walk.IsPath.nil⟩
  | @cons a b c ha r ih =>
    have haC := h a List.mem_cons_self
    have hbC := h b (List.mem_cons_of_mem _ r.start_mem_support)
    obtain ⟨q,hqs,hql,hqp⟩ := ih (fun w hw=>h w (List.mem_cons_of_mem _ hw))
    have hab := (apex_adj_center G C z hz haC hbC).mp ha
    refine ⟨.cons hab q,by simp [hqs],by simp [hql],?_⟩
    intro hp
    apply SimpleGraph.Walk.IsPath.mk'
    rw [SimpleGraph.Walk.support_cons,hqs]
    exact hp.support_nodup

/-- Conversely, a physical walk contained in C is an apex walk with the
same physical edges and supports. -/
theorem real_lift_apex_walk (G : SimpleGraph V) (C : Finset V)
    (z : V) (hz : z∉C) {u v : V}
    (p : G.Walk u v) (h : ∀w∈p.support,w∈C) :
    ∃q : (apexGraph G C z hz).Walk u v,
      q.support=p.support∧q.length=p.length∧(p.IsPath→q.IsPath) := by
  induction p with
  | nil => exact ⟨.nil,rfl,rfl,fun _=>SimpleGraph.Walk.IsPath.nil⟩
  | @cons a b c ha r ih =>
    have haC := h a List.mem_cons_self
    have hbC := h b (List.mem_cons_of_mem _ r.start_mem_support)
    obtain ⟨q,hqs,hql,hqp⟩ := ih (fun w hw=>h w (List.mem_cons_of_mem _ hw))
    have hab := (apex_adj_center G C z hz haC hbC).mpr ha
    refine ⟨.cons hab q,by simp [hqs],by simp [hql],?_⟩
    intro hp
    apply SimpleGraph.Walk.IsPath.mk'
    rw [SimpleGraph.Walk.support_cons,hqs]
    exact hp.support_nodup

/-- Delete the final apex edge of an apex arm, exposing its physical
port q. The entire returned path stays in the real module and has
the same support as the arm minus its final apex. -/
theorem apex_arm_to_physical_port (G : SimpleGraph V) (C : Finset V)
    (z : V) (hz : z∉C) {w : V} (p : (apexGraph G C z hz).Walk w z)
    (hp : p.IsPath) (hwC : w∈C)
    (hC : ∀v∈p.support,v≠z→v∈C) :
    ∃q∈portSet G C,∃s : G.Walk q w,s.IsPath ∧
       (∀v∈s.support,v∈C∧v∈p.support) := by
  have hne : w≠z := fun h=>hz (h ▸ hwC)
  have hnil : ¬p.Nil := SimpleGraph.Walk.not_nil_of_ne hne
  let r := p.dropLast
  have hrSub : ∀v∈r.support,v∈p.support := by
    intro v hv
    have hEq := p.support_dropLast_concat hnil
    rw [←hEq]
    exact List.mem_append_left _ hv
  have hrNot : z∉r.support := by
    intro hzmem
    obtain ⟨i,hi,hil⟩ := SimpleGraph.Walk.mem_support_iff_exists_getVert.mp hzmem
    have hlen : r.length=p.length-1 := p.length_dropLast
    have hpPos : 0<p.length := by
      by_contra h
      exact hnil (SimpleGraph.Walk.length_eq_zero_iff.mp (by omega))
    have hi' : p.getVert i=z := by
      have h := SimpleGraph.Walk.getVert_dropLast (p:=p) (n:=i) (by omega)
      exact h.symm.trans hi
    have he := (hp.getVert_eq_end_iff (by omega : i≤p.length)).mp hi'
    omega
  have hrC : ∀v∈r.support,v∈C := fun v hv=>hC v (hrSub v hv) (fun h=>hrNot (h ▸ hv))
  have hrP : r.IsPath := by
    -- dropLast is a prefix of the original path
    apply SimpleGraph.Walk.IsPath.mk'
    have hs := hp.support_nodup
    rw [←p.support_dropLast_concat hnil] at hs
    exact (List.nodup_append.mp hs).1
  have hqC := hrC _ r.end_mem_support
  have hAdj := SimpleGraph.Walk.adj_penultimate hnil
  have hqP : p.penultimate∈portSet G C := by
    rcases hAdj with ⟨_,hzC,_⟩|⟨hEq,_⟩|⟨_,hP⟩
    · exact (hz hzC).elim
    · exact (hz (hEq ▸ hqC)).elim
    · exact hP
  obtain ⟨s,hs,_,hsp⟩ := apex_lift_real_walk G C z hz r hrC
  refine ⟨p.penultimate,hqP,s.reverse,(hsp hrP).reverse,?_⟩
  intro v hv
  rw [SimpleGraph.Walk.support_reverse,List.mem_reverse,hs] at hv
  exact ⟨hrC v hv,hrSub v hv⟩

lemma reverse_idxOf_path (G : SimpleGraph V) {u v w : V}
    (p : G.Walk u v) (hp : p.IsPath) (hw : w∈p.support) :
    p.reverse.support.idxOf w=p.length-p.support.idxOf w := by
  have hwR : w∈p.reverse.support := by simpa using hw
  have h1 := p.reverse.getVert_support_idxOf hwR
  rw [SimpleGraph.Walk.getVert_reverse] at h1
  have h2 := p.getVert_support_idxOf hw
  have hi := p.length_takeUntil_le_length hw
  rw [SimpleGraph.Walk.length_takeUntil] at hi
  have hj := p.reverse.length_takeUntil_le_length hwR
  rw [SimpleGraph.Walk.length_takeUntil,SimpleGraph.Walk.length_reverse] at hj
  have he := hp.getVert_injOn (show p.length-p.reverse.support.idxOf w≤p.length by omega) hi (h1.trans h2.symm)
  omega

#print axioms apex_arm_to_physical_port
#print axioms reverse_idxOf_path
end VivianPortFlow
