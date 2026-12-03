namespace ParityDescent
open SimpleGraph
variable {V R : Type*} [Fintype R] [Fintype V] [DecidableEq V]

omit [Fintype R] [Fintype V] [DecidableEq V] in
private theorem square_of_repeated_pair {G : SimpleGraph (V ⊕ R)}
    {a b : V} {r t : R} (hab : a ≠ b) (hrt : r ≠ t)
    (har : G.Adj (.inl a) (.inr r)) (hbr : G.Adj (.inl b) (.inr r))
    (hat : G.Adj (.inl a) (.inr t)) (hbt : G.Adj (.inl b) (.inr t)) :
    ∃ (v : V ⊕ R) (c : G.Walk v v), c.IsCycle ∧ c.length = 4 := by
  let c := Walk.cons har (Walk.cons hbr.symm (Walk.cons hbt (Walk.cons hat.symm .nil)))
  refine ⟨_,c,Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_,by change 3 ≤ 4; decide⟩,rfl⟩
  simp [c, Walk.tail_cons, Walk.isPath_def, Ne.symm hab, hrt]

omit [Fintype V] in
open Classical in
private theorem kept_column (rows P : R → Finset V) (s dropped : Finset V) (exc : R)
    (normal : ∀ r, r ≠ exc → P r = rows r ∩ s)
    (dis : Disjoint (P exc) dropped) (split : P exc ∪ dropped = rows exc ∩ s)
    (v : V) (hv : v ∈ s) :
    (Finset.univ.filter (fun r => v ∈ P r)).card + (if v ∈ dropped then 1 else 0) =
      (Finset.univ.filter (fun r => v ∈ rows r)).card := by
  classical
  let kept := Finset.univ.filter (fun r => v ∈ P r)
  let old := Finset.univ.filter (fun r => v ∈ rows r)
  have hx : v ∈ P exc ∨ v ∈ dropped ↔ v ∈ rows exc := by
    rw [← Finset.mem_union, split, Finset.mem_inter]
    tauto
  by_cases hd : v ∈ dropped
  · have he : v ∉ P exc := fun m => Finset.disjoint_left.mp dis m hd
    have equality : kept = old.erase exc := by
      ext r
      by_cases hr : r = exc
      · simp [hr,kept,old,he]
      · simp [kept,old,hr,normal r hr,hv]
    change kept.card + (if v ∈ dropped then 1 else 0) = old.card
    have mem : exc ∈ old := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hx.mp (Or.inr hd)⟩
    rw [equality, if_pos hd, Finset.card_erase_of_mem mem]
    have := Finset.card_pos.mpr ⟨exc,mem⟩
    omega
  · have equality : kept = old := by
      ext r
      by_cases hr : r = exc
      · subst r
        simpa [kept,old,hd] using hx
      · simp [kept,old,normal r hr,hv]
    change kept.card + (if v ∈ dropped then 1 else 0) = old.card
    rw [equality, if_neg hd, Nat.add_zero]

omit [Fintype V] in
open Classical in
private theorem support_bound (rows P : R → Finset V) (s : Finset V) (exc : R)
    (sizes : ∀ r, (P r).card = 0 ∨ (P r).card = 2)
    (normal : ∀ r, r ≠ exc → P r = rows r ∩ s)
    (row_degree : ∀ r, (rows r).card ≤ 3)
    (col_degree : ∀ v, (Finset.univ.filter (fun r => v ∈ rows r)).card = 3) :
    3 * s.card ≤ 2 * Fintype.card R + 1 := by
  classical
  have double :
      (∑ v ∈ s, (Finset.univ.filter (fun r => v ∈ rows r)).card) =
      ∑ r, (s.filter (fun v => v ∈ rows r)).card := by
    simp_rw [Finset.card_eq_sum_ones, Finset.sum_filter]
    exact Finset.sum_comm
  have small (r : R) : (s.filter (fun v => v ∈ rows r)).card ≤
      2 + (if r = exc then 1 else 0) := by
    have eq : s.filter (fun v => v ∈ rows r) = rows r ∩ s := by ext; simp [and_comm]
    rw [eq]
    by_cases h : r = exc
    · rw [if_pos h]
      exact (Finset.card_le_card Finset.inter_subset_left).trans (row_degree r)
    · rw [if_neg h, ← normal r h]
      rcases sizes r with he|he <;> omega
  have le_sum (A : Finset R) : (∑ r ∈ A, (s.filter (fun v => v ∈ rows r)).card) ≤
      ∑ r ∈ A, (2 + (if r = exc then 1 else 0)) := by
    induction A using Finset.induction_on with
    | empty => simp
    | insert x t hx ih => simpa only [Finset.sum_insert hx] using Nat.add_le_add (small x) ih
  calc
    3 * s.card = ∑ v ∈ s, (Finset.univ.filter (fun r => v ∈ rows r)).card := by
      simp [col_degree, Nat.mul_comm]
    _ = _ := double
    _ ≤ ∑ r, (2 + (if r = exc then 1 else 0)) := le_sum _
    _ = _ := by simp [Finset.sum_add_distrib, Nat.mul_comm]

open Classical in
/-- A square or a smaller routed incidence pattern. Only one active column
can lose one of its three incidences. All quotient cycles lift simply. -/
theorem incidence_descent (rows : R → Finset V) (exc : R)
    (G : SimpleGraph (V ⊕ R)) (edges : ∀ r v, v ∈ rows r → G.Adj (.inl v) (.inr r))
    (size : Fintype.card R ≤ Fintype.card V) (row_degree : ∀ r, (rows r).card ≤ 3)
    (col_degree : ∀ v, (Finset.univ.filter (fun r => v ∈ rows r)).card = 3) :
    (∃ (v : V ⊕ R) (c : G.Walk v v), c.IsCycle ∧ c.length = 4) ∨
      ∃ (s : Finset V) (P : R → Finset V) (dropped : Finset V),
        s.Nonempty ∧ 3 * s.card ≤ 2 * Fintype.card R + 1 ∧ dropped.card ≤ 1 ∧
        (∀ r, P r ⊆ s) ∧
        (∀ v ∈ s, (Finset.univ.filter (fun u => (pairGraph P).Adj v u)).card +
          (if v ∈ dropped then 1 else 0) = 3) ∧
        Nonempty (Routing (pairGraph P) G) := by
  classical
  obtain ⟨s,P,d,hs,hd,sizes,subset,normal,dis,split⟩ :=
    routed_support rows exc size row_degree
  have physical (r : R) (v : V) (mem : v ∈ P r) := edges r v (Finset.mem_inter.mp (subset r mem)).1
  by_cases distinct : ∀ r t, (P r).Nonempty → P r = P t → r = t
  · refine Or.inr ⟨s,P,d,hs,support_bound rows P s exc sizes normal row_degree col_degree,
      hd,fun r v h => (Finset.mem_inter.mp (subset r h)).2,?_,
      ⟨pairRouting P exc G physical⟩⟩
    intro v hv
    rw [neighbor_count P sizes distinct v, kept_column rows P s d exc normal dis split v hv]
    exact col_degree v
  · push Not at distinct
    obtain ⟨r,t,nonempty,same,diff⟩ := distinct
    have pos := Finset.card_pos.mpr nonempty
    have two : (P r).card = 2 := by rcases sizes r with h|h <;> omega
    obtain ⟨a,b,hab,pair⟩ := Finset.card_eq_two.mp two
    apply Or.inl
    apply square_of_repeated_pair hab diff
    · apply physical r; simp [pair]
    · apply physical r; simp [pair]
    · apply physical t; simp [← same, pair]
    · apply physical t; simp [← same, pair]

end ParityDescent
