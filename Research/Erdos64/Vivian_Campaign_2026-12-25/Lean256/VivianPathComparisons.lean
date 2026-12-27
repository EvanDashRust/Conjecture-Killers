import VivianFanReroute
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Ordered prefix and suffix of a simple path have disjoint supports. -/
theorem ordered_prefix_suffix_disjoint (G : SimpleGraph V)
    {x y a b : V} (p : G.Walk x y) (hp : p.IsPath)
    (ha : a∈p.support) (hb : b∈p.support)
    (hab : p.support.idxOf a<p.support.idxOf b) :
    ∀w∈(p.takeUntil a ha).support,w∉(p.dropUntil b hb).support := by
  intro w hw hwb
  obtain ⟨i,hi,hile⟩ := SimpleGraph.Walk.mem_support_iff_exists_getVert.mp hw
  obtain ⟨j,hj,hjle⟩ := SimpleGraph.Walk.mem_support_iff_exists_getVert.mp hwb
  have h1 : i≤p.support.idxOf a := by simpa [SimpleGraph.Walk.length_takeUntil] using hile
  have h2 : j≤p.length-p.support.idxOf b := by simpa [SimpleGraph.Walk.length_dropUntil] using hjle
  have hidx : p.support.idxOf b≤p.length := by
    have h := p.length_takeUntil_le_length hb
    simpa [SimpleGraph.Walk.length_takeUntil] using h
  rw [SimpleGraph.Walk.getVert_takeUntil ha hile] at hi
  rw [SimpleGraph.Walk.dropUntil_eq_drop,SimpleGraph.Walk.getVert_copy,SimpleGraph.Walk.drop_getVert] at hj
  have hEq := hp.getVert_injOn (show i≤p.length by omega)
    (show p.support.idxOf b+j≤p.length by omega) (hi.trans hj.symm)
  omega

/-- Replacing a segment of a simple path by a physically disjoint detour
preserves simplicity and yields the exact signed edge-count difference. -/
theorem replace_ordered_segment (G : SimpleGraph V)
    {x y a b : V} (p : G.Walk x y) (hp : p.IsPath)
    (ha : a∈p.support) (hb : b∈p.support)
    (hab : p.support.idxOf a<p.support.idxOf b)
    (r : G.Walk a b) (hr : r.IsPath)
    (hdis : ∀w∈r.support,w∈p.support→w=a∨w=b) :
    ∃ q : G.Walk x y,q.IsPath ∧
      (q.length:Int)-(p.length:Int)=(r.length:Int)-((p.support.idxOf b:Int)-(p.support.idxOf a:Int)) ∧
      (∀v∈q.support,v∈p.support∨v∈r.support) := by
  let pre := p.takeUntil a ha
  let post := p.dropUntil b hb
  have hP : pre.IsPath := hp.takeUntil ha
  have hS : post.IsPath := hp.dropUntil hb
  have hsep : ∀w∈pre.support,w∉post.support := ordered_prefix_suffix_disjoint G p hp ha hb hab
  have preSub : ∀w∈pre.support,w∈p.support := p.support_takeUntil_subset_support ha
  have postSub : ∀w∈post.support,w∈p.support := p.support_dropUntil_subset_support hb
  have hpre : (pre.append r).IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hP hr
    intro w hwp hwr
    rcases hdis w hwr (preSub w hwp) with he|he
    · exact he
    · exact (hsep w hwp (he.symm ▸ post.start_mem_support)).elim
  have hfull : ((pre.append r).append post).IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hpre hS
    intro w hw hws
    rcases walk_support_append_mem _ _ hw with hwp|hwr
    · exact (hsep w hwp hws).elim
    · rcases hdis w hwr (postSub w hws) with he|he
      · exact (hsep w (he.symm ▸ pre.end_mem_support) hws).elim
      · exact he
  refine ⟨(pre.append r).append post,hfull,?_,?_⟩
  · have hpreLen : pre.length=p.support.idxOf a := p.length_takeUntil ha
    have hpostLen : post.length=p.length-p.support.idxOf b := p.length_dropUntil hb
    have hidx : p.support.idxOf b≤p.length := by simpa [SimpleGraph.Walk.length_takeUntil] using p.length_takeUntil_le_length hb
    simp only [SimpleGraph.Walk.length_append,hpreLen,hpostLen,Nat.cast_add]
    omega
  · intro v hv
    rcases walk_support_append_mem _ _ hv with h|h
    · rcases walk_support_append_mem _ _ h with h|h
      · exact Or.inl (preSub v h)
      · exact Or.inr h
    · exact Or.inl (postSub v h)

/-- Three arms with the middle arm one actual physical edge yield at
most three ordered path comparisons summing exactly to +2. Each path
uses only vertices of the base path and the two non-unit arms. -/
theorem three_arm_comparisons (G : SimpleGraph V)
    {x y a b c w : V} (P : G.Walk x y) (hP : P.IsPath)
    (ha : a∈P.support) (hb : b∈P.support) (hc : c∈P.support)
    (hab : P.support.idxOf a<P.support.idxOf b)
    (hbc : P.support.idxOf b<P.support.idxOf c)
    (hwb : G.Adj w b) (hwn : w∉P.support)
    (l : G.Walk w a) (r : G.Walk w c) (hl : l.IsPath) (hr : r.IsPath)
    (hlQ : ∀v∈l.support,v∈P.support→v=a)
    (hrQ : ∀v∈r.support,v∈P.support→v=c)
    (hd : ∀v∈l.support,v∈r.support→v=w) :
    ∃ p₁ p₂ p₃ : G.Walk x y,
      p₁.IsPath∧p₂.IsPath∧p₃.IsPath∧
      ((p₁.length:Int)-(P.length:Int))+((p₂.length:Int)-(P.length:Int))+
        ((P.length:Int)-(p₃.length:Int))=2 ∧
      (∀v∈p₁.support,v∈P.support∨v∈l.support∨v∈r.support) ∧
      (∀v∈p₂.support,v∈P.support∨v∈l.support∨v∈r.support) ∧
      (∀v∈p₃.support,v∈P.support∨v∈l.support∨v∈r.support) := by
  have habne : a≠b := fun h=>by subst b;omega
  have hbcne : b≠c := fun h=>by subst c;omega
  have hbL : b∉l.support := fun h=>habne (hlQ b h hb).symm
  have hbR : b∉r.support := fun h=>hbcne (hrQ b h hb)
  let L : G.Walk a b := l.reverse.concat hwb
  let R : G.Walk b c := .cons (G.symm.1 _ _ hwb) r
  let M : G.Walk a c := l.reverse.append r
  have hL : L.IsPath := by
    apply SimpleGraph.Walk.IsPath.concat hl.reverse
    rw [SimpleGraph.Walk.support_reverse,List.mem_reverse]
    exact hbL
  have hR : R.IsPath := SimpleGraph.Walk.IsPath.cons hr hbR
  have hM : M.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hl.reverse hr
    intro v hv1 hv2;rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hv1
    exact hd v hv1 hv2
  have hsL : ∀v∈L.support,v∈P.support→v=a∨v=b := by
    intro v hv hpv
    change v∈(l.reverse.concat hwb).support at hv
    rw [SimpleGraph.Walk.support_concat,List.mem_append,List.mem_singleton] at hv
    rcases hv with hv|he
    · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hv
      exact Or.inl (hlQ v hv hpv)
    · exact Or.inr he
  have hsR : ∀v∈R.support,v∈P.support→v=b∨v=c := by
    intro v hv hpv
    rcases List.mem_cons.mp hv with rfl|hv
    · exact Or.inl rfl
    · exact Or.inr (hrQ v hv hpv)
  have hsM : ∀v∈M.support,v∈P.support→v=a∨v=c := by
    intro v hv hpv
    rcases walk_support_append_mem _ _ hv with hl'|hr'
    · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hl'
      exact Or.inl (hlQ v hl' hpv)
    · exact Or.inr (hrQ v hr' hpv)
  obtain ⟨p₁,hp₁,hd₁,hp₁S⟩ := replace_ordered_segment G P hP ha hb hab L hL hsL
  obtain ⟨p₂,hp₂,hd₂,hp₂S⟩ := replace_ordered_segment G P hP hb hc hbc R hR hsR
  obtain ⟨p₃,hp₃,hd₃,hp₃S⟩ := replace_ordered_segment G P hP ha hc (by omega) M hM hsM
  have hLL : L.length=l.length+1 := by simp [L]
  have hRL : R.length=r.length+1 := by simp [R]
  have hML : M.length=l.length+r.length := by simp [M,SimpleGraph.Walk.length_append]
  refine ⟨p₁,p₂,p₃,hp₁,hp₂,hp₃,by omega,?_,?_,?_⟩
  · intro v hv
    rcases hp₁S v hv with h|h
    · exact Or.inl h
    · change v∈(l.reverse.concat hwb).support at h
      rw [SimpleGraph.Walk.support_concat,List.mem_append,List.mem_singleton] at h
      rcases h with h|he
      · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at h
        exact Or.inr (Or.inl h)
      · exact Or.inl (he ▸ hb)
  · intro v hv
    rcases hp₂S v hv with h|h
    · exact Or.inl h
    · rcases List.mem_cons.mp h with he|h
      · exact Or.inl (he ▸ hb)
      · exact Or.inr (Or.inr h)
  · intro v hv
    rcases hp₃S v hv with h|h
    · exact Or.inl h
    · rcases walk_support_append_mem _ _ h with h|h
      · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at h
        exact Or.inr (Or.inl h)
      · exact Or.inr (Or.inr h)

#print axioms replace_ordered_segment
#print axioms three_arm_comparisons
end VivianPortFlow
