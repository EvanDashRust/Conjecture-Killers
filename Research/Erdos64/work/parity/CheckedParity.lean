import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Combinatorics.SimpleGraph.Sum
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
import Mathlib.Combinatorics.SimpleGraph.Bipartite

namespace ParityDescent

open scoped symmDiff

private theorem parity_difference {V : Type*} [DecidableEq V] (s t : Finset V)
    (h : s.card % 2 = t.card % 2) : (s ∆ t).card % 2 = 0 := by
  have dis : Disjoint (s \ t) (t \ s) := Finset.disjoint_left.mpr (by
    intro x hx ht
    exact (Finset.mem_sdiff.mp hx).2 (Finset.mem_sdiff.mp ht).1)
  rw [Finset.symmDiff_def, Finset.card_union_of_disjoint dis]
  have hs := Finset.card_sdiff_add_card_inter s t
  have ht := Finset.card_sdiff_add_card_inter t s
  rw [Finset.inter_comm t s] at ht
  omega

/-- Removing a prescribed row from a square binary matrix leaves a nonzero
support with even intersection with every remaining row. -/
theorem parity_support {R V : Type*} [Fintype R] [Fintype V] [DecidableEq V]
    (rows : R → Finset V) (exception : R) (size : Fintype.card R ≤ Fintype.card V) :
    ∃ s : Finset V, s.Nonempty ∧ ∀ r, r ≠ exception → ((rows r) ∩ s).card % 2 = 0 := by
  classical
  let f (s : Finset V) (r : {r : R // r ≠ exception}) : Fin 2 :=
    ⟨(rows r.val ∩ s).card % 2, Nat.mod_lt _ (by decide)⟩
  have hr : Fintype.card {r : R // r ≠ exception} = Fintype.card R - 1 := by
    rw [Fintype.card_subtype_compl (fun r : R => r = exception), Fintype.card_subtype_eq]
  have pos : 0 < Fintype.card R := Fintype.card_pos_iff.mpr ⟨exception⟩
  have bound : Fintype.card ({r : R // r ≠ exception} → Fin 2) < Fintype.card (Finset V) := by
    rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_finset, hr]
    exact Nat.pow_lt_pow_right (by decide : 1 < 2) (by omega)
  obtain ⟨s,t,hst,par⟩ := Fintype.exists_ne_map_eq_of_card_lt f bound
  refine ⟨s ∆ t, Finset.symmDiff_nonempty.mpr hst, ?_⟩
  intro r hne
  have same := congrArg Fin.val (congrFun par ⟨r,hne⟩)
  have dist : rows r ∩ (s ∆ t) = (rows r ∩ s) ∆ (rows r ∩ t) := by
    ext x
    simp only [Finset.mem_inter, Finset.mem_symmDiff]
    tauto
  rw [dist]
  exact parity_difference _ _ same

/-- Keep a pair at every occupied row, discarding one incidence at the
exceptional row if its selected degree is odd. -/
theorem routed_support {R V : Type*} [Fintype R] [Fintype V] [DecidableEq V]
    (rows : R → Finset V) (exception : R) (size : Fintype.card R ≤ Fintype.card V)
    (trivalent : ∀ r, (rows r).card ≤ 3) :
    ∃ (s : Finset V) (pairs : R → Finset V) (dropped : Finset V), s.Nonempty ∧
      dropped.card ≤ 1 ∧
      (∀ r, (pairs r).card = 0 ∨ (pairs r).card = 2) ∧
      (∀ r, pairs r ⊆ rows r ∩ s) ∧
      (∀ r, r ≠ exception → pairs r = rows r ∩ s) ∧
      Disjoint (pairs exception) dropped ∧ pairs exception ∪ dropped = rows exception ∩ s := by
  classical
  obtain ⟨s, nonempty, par⟩ := parity_support rows exception size
  let active (r : R) := rows r ∩ s
  have small (r : R) : (active r).card ≤ 3 :=
    (Finset.card_le_card Finset.inter_subset_left).trans (trivalent r)
  by_cases even : (active exception).card % 2 = 0
  · refine ⟨s,active,∅,nonempty,by simp,?_,fun _ => Finset.Subset.rfl,fun _ _ => rfl,by simp,by simp [active]⟩
    intro r
    have hr : (active r).card % 2 = 0 := by
      by_cases he : r = exception
      · simpa [he] using even
      · exact par r he
    have := small r
    omega
  · have ex : (active exception).Nonempty := Finset.card_pos.mp (by omega)
    obtain ⟨v,hv⟩ := ex
    let pairs (r : R) := if r = exception then (active r).erase v else active r
    refine ⟨s,pairs,{v},nonempty,by simp,?_,?_,?_,?_,?_⟩
    · intro r
      by_cases he : r = exception
      · subst r
        have := small exception
        simp only [pairs, if_pos rfl, Finset.card_erase_of_mem hv]
        omega
      · have := small r
        have hr : (active r).card % 2 = 0 := par r he
        simp only [pairs, if_neg he]
        omega
    · intro r
      unfold pairs
      split
      · exact Finset.erase_subset _ _
      · exact Finset.Subset.rfl
    · intro r he
      simp [pairs, he, active]
    · simp [pairs]
    · change pairs exception ∪ {v} = active exception
      simp [pairs, Finset.insert_erase hv]

end ParityDescent

namespace ParityDescent
open SimpleGraph

/-- Each quotient edge uses one private middle vertex in the other part. -/
structure Routing {V R : Type*} (Q : SimpleGraph V) (G : SimpleGraph (V ⊕ R)) where
  middle : Sym2 V → R
  unique : Set.InjOn middle Q.edgeSet
  left : ∀ {a b}, Q.Adj a b → G.Adj (.inl a) (.inr (middle s(a,b)))
  right : ∀ {a b}, Q.Adj a b → G.Adj (.inr (middle s(a,b))) (.inl b)

namespace Routing
variable {V R : Type*} {Q : SimpleGraph V} {G : SimpleGraph (V ⊕ R)}
variable (F : Routing Q G)

def lift (f : Routing Q G) {a b : V} : Q.Walk a b → G.Walk (.inl a) (.inl b)
  | .nil => .nil
  | .cons h p => .cons (f.left h) (.cons (f.right h) (lift f p))

theorem length_lift {a b : V} (p : Q.Walk a b) : (F.lift p).length = 2*p.length := by
  induction p with
  | nil => rfl
  | cons h p ih => simp only [lift, Walk.length_cons, ih]; omega

private theorem support_head_tail {A : Type*} {H : SimpleGraph A} {a b : A}
    (p : H.Walk a b) : p.support = a :: p.support.tail := by
  cases p <;> rfl

private theorem tail_step {a b c : V} (h : Q.Adj a b) (p : Q.Walk b c) :
    (F.lift (.cons h p)).support.tail =
      .inr (F.middle s(a,b)) :: .inl b :: (F.lift p).support.tail := by
  change _ :: (F.lift p).support = _
  exact congrArg (List.cons _) (support_head_tail (F.lift p))

private theorem branches {a b : V} (p : Q.Walk a b) (v : V) :
    Sum.inl v ∈ (F.lift p).support.tail ↔ v ∈ p.support.tail := by
  induction p with
  | nil => simp [lift]
  | @cons a b c h p ih =>
    rw [F.tail_step]
    change _ ↔ v ∈ p.support
    conv_rhs => rw [support_head_tail p]
    simp only [List.mem_cons, Sum.inl_ne_inr, Sum.inl.injEq, false_or, ih]

private theorem middles {a b : V} (p : Q.Walk a b) (r : R) :
    Sum.inr r ∈ (F.lift p).support.tail ↔ r ∈ p.edges.map F.middle := by
  induction p with
  | nil => simp [lift]
  | cons h p ih =>
    rw [F.tail_step, Walk.edges_cons, List.map_cons]
    simp only [List.mem_cons, Sum.inr_ne_inl, Sum.inr.injEq, false_or, ih]

private theorem distinct_tail {a b : V} (p : Q.Walk a b)
    (hv : p.support.tail.Nodup) (he : p.edges.Nodup) : (F.lift p).support.tail.Nodup := by
  induction p with
  | nil => simp [lift]
  | @cons a b c h p ih =>
    change p.support.Nodup at hv
    rw [support_head_tail p] at hv
    rw [Walk.edges_cons, List.nodup_cons] at he
    rw [List.nodup_cons] at hv
    rw [F.tail_step, List.nodup_cons, List.nodup_cons]
    refine ⟨?_, ⟨?_, ih hv.2 he.2⟩⟩
    · simp only [List.mem_cons, Sum.inr_ne_inl, false_or, F.middles, List.mem_map]
      rintro ⟨e,mem,equal⟩
      have same : e = s(a,b) := F.unique (p.edges_subset_edgeSet mem) h equal
      exact he.1 (same ▸ mem)
    · exact fun mem => hv.1 ((F.branches p b).mp mem)

/-- Exact doubling preserves the Mathlib simple-cycle predicate. -/
theorem cycle_lift {a : V} {p : Q.Walk a a} (hp : p.IsCycle) : (F.lift p).IsCycle := by
  have hlen := F.length_lift p
  have hthree := hp.three_le_length
  have hpos : ¬(F.lift p).Nil := Walk.not_nil_iff_lt_length.mpr (by omega)
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_, by omega⟩
  rw [Walk.isPath_def, Walk.support_tail_of_not_nil _ hpos]
  exact F.distinct_tail p hp.support_nodup hp.edges_nodup

end Routing
end ParityDescent

namespace ParityDescent
open SimpleGraph

variable {V R : Type*} [DecidableEq V]

/-- One edge for every routed two-element row; parallel copies are merged. -/
def pairGraph (P : R → Finset V) : SimpleGraph V where
  Adj a b := a ≠ b ∧ ∃ r, P r = {a,b}
  symm := ⟨fun a b h => ⟨Ne.symm h.1, by simpa [Finset.pair_comm] using h.2⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

private noncomputable def edgeRow (P : R → Finset V) (fallback : R) (e : Sym2 V) : R :=
  open Classical in if h : ∃ r, P r = e.toFinset then h.choose else fallback

private theorem edgeRow_spec (P : R → Finset V) (fallback : R) {e : Sym2 V}
    (he : e ∈ (pairGraph P).edgeSet) : P (edgeRow P fallback e) = e.toFinset := by
  classical
  induction e with
  | h a b =>
    have witness : ∃ r, P r = s(a,b).toFinset := by
      rw [Sym2.toFinset_mk_eq]
      exact ((pairGraph P).mem_edgeSet.mp he).2
    unfold edgeRow
    rw [dif_pos witness]
    exact witness.choose_spec

/-- The physical incidence graph can have additional edges. -/
noncomputable def pairRouting (P : R → Finset V) (fallback : R) (G : SimpleGraph (V ⊕ R))
    (incident : ∀ r v, v ∈ P r → G.Adj (.inl v) (.inr r)) : Routing (pairGraph P) G where
  middle := edgeRow P fallback
  unique := by
    intro e he f hf eq
    have hs := (edgeRow_spec P fallback he).symm.trans
      ((congrArg P eq).trans (edgeRow_spec P fallback hf))
    apply Sym2.ext
    intro v
    simp only [← Sym2.mem_toFinset, hs]
  left := by
    intro a b h
    apply incident
    rw [edgeRow_spec P fallback ((pairGraph P).mem_edgeSet.mpr h), Sym2.toFinset_mk_eq]
    simp
  right := by
    intro a b h
    apply SimpleGraph.adj_symm
    apply incident
    rw [edgeRow_spec P fallback ((pairGraph P).mem_edgeSet.mpr h), Sym2.toFinset_mk_eq]
    simp

/-- If a row has size two and contains v, its other endpoint is unique. -/
private theorem other_endpoint (P : Finset V) (v : V) (hp : P.card = 2) (hv : v ∈ P) :
    ∃ u, v ≠ u ∧ P = {v,u} := by
  obtain ⟨a,b,hab,rfl⟩ := Finset.card_eq_two.mp hp
  simp only [Finset.mem_insert, Finset.mem_singleton] at hv
  rcases hv with rfl | rfl
  · exact ⟨b,hab,rfl⟩
  · exact ⟨a,Ne.symm hab,Finset.pair_comm ..⟩

open Classical in
/-- When no two used rows agree, the new degree of v counts its used rows. -/
theorem neighbor_count [Fintype R] [Fintype V] (P : R → Finset V)
    (sizes : ∀ r, (P r).card = 0 ∨ (P r).card = 2)
    (unique : ∀ r t, (P r).Nonempty → P r = P t → r = t) (v : V) :
    (Finset.univ.filter (fun u => (pairGraph P).Adj v u)).card =
      (Finset.univ.filter (fun r => v ∈ P r)).card := by
  classical
  symm
  let rows := Finset.univ.filter (fun r => v ∈ P r)
  have endpt (r : R) (hr : r ∈ rows) : ∃ u, v ≠ u ∧ P r = {v,u} := by
    have hv : v ∈ P r := (Finset.mem_filter.mp hr).2
    have pos := Finset.card_pos.mpr ⟨v,hv⟩
    exact other_endpoint _ _ (by rcases sizes r with h|h <;> omega) hv
  apply Finset.card_bij (fun r h => (endpt r h).choose)
  · intro r hr
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(endpt r hr).choose_spec.1,
      r,(endpt r hr).choose_spec.2⟩
  · intro r hr t ht he
    apply unique r t ⟨v,(Finset.mem_filter.mp hr).2⟩
    rw [(endpt r hr).choose_spec.2,(endpt t ht).choose_spec.2,he]
  · intro u hu
    obtain ⟨hvu,r,hpr⟩ := (Finset.mem_filter.mp hu).2
    have hr : r ∈ rows := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by rw [hpr]; simp⟩
    refine ⟨r,hr,?_⟩
    have edge := (endpt r hr).choose_spec
    have mem : (endpt r hr).choose ∈ ({v,u} : Finset V) := by
      exact (edge.2.symm.trans hpr) ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self _)
    simpa [Ne.symm edge.1] using mem

end ParityDescent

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

namespace ParityDescent
open SimpleGraph
variable {V : Type*}

/-- Two copies of Q joined by a single edge between the two copies of r. -/
def bridgeDouble (Q : SimpleGraph V) (r : V) : SimpleGraph (V ⊕ V) :=
  (Q ⊕g Q) ⊔ edge (.inl r) (.inr r)

private def sheet {V : Type*} : V ⊕ V → Bool := Sum.elim (fun _ => false) (fun _ => true)

private def foldSheet (Q : SimpleGraph V) (u : V ⊕ V) :
    (Q ⊕g Q).induce {v | sheet v = sheet u} ↪g Q where
  toFun x := Sum.elim id id x.val
  inj' := by
    rintro ⟨a,ha⟩ ⟨b,hb⟩ eq
    apply Subtype.ext
    change sheet a = sheet u at ha
    change sheet b = sheet u at hb
    have same := ha.trans hb.symm
    cases a with
    | inl x =>
      cases b with
      | inl y => exact congrArg Sum.inl eq
      | inr y => exact Bool.noConfusion (show false = true from same)
    | inr x =>
      cases b with
      | inl y => exact Bool.noConfusion (show true = false from same)
      | inr y => exact congrArg Sum.inr eq
  map_rel_iff' := by
    rintro ⟨a,ha⟩ ⟨b,hb⟩
    change sheet a = sheet u at ha
    change sheet b = sheet u at hb
    change Q.Adj (Sum.elim id id a) (Sum.elim id id b) ↔ (Q ⊕g Q).Adj a b
    cases a <;> cases b <;> cases u <;> first | rfl | simp_all [sheet]

/-- Every cycle in the bridge double occurs at the very same length in Q. -/
theorem cycle_of_double {Q : SimpleGraph V} {r : V} {u : V ⊕ V}
    {p : (bridgeDouble Q r).Walk u u} (hp : p.IsCycle) :
    ∃ (v : V) (q : Q.Walk v v), q.IsCycle ∧ q.length = p.length := by
  classical
  have hb : (bridgeDouble Q r).IsBridge s(.inl r,.inr r) :=
    isBridge_sup_edge.mpr (IsBridge.of_not_reachable (not_reachable_sum_inl_inr _ _))
  have edgeOK (e : Sym2 (V ⊕ V)) (he : e ∈ p.edges) : e ∈ (Q ⊕g Q).edgeSet := by
    have all := p.edges_subset_edgeSet he
    change e ∈ ((Q ⊕g Q) ⊔ edge (.inl r) (.inr r)).edgeSet at all
    rw [edgeSet_sup] at all
    rcases all with h | h
    · exact h
    · have eq : e = s(.inl r,.inr r) := edgeSet_edge_subset h
      exact False.elim (hb.notMem_edges_of_isCycle hp (eq ▸ he))
  let w := p.transfer (Q ⊕g Q) edgeOK
  have hw : w.IsCycle := hp.transfer edgeOK
  let S : Set (V ⊕ V) := {v | sheet v = sheet u}
  have supported (z : V ⊕ V) (hz : z ∈ w.support) : z ∈ S := by
    have reach : (Q ⊕g Q).Reachable u z := ⟨w.takeUntil z hz⟩
    change sheet z = sheet u
    cases u <;> cases z
    · rfl
    · exact False.elim (not_reachable_sum_inl_inr _ _ reach)
    · exact False.elim (not_reachable_sum_inl_inr _ _ reach.symm)
    · rfl
  let inside := w.induce S supported
  have back := Walk.map_induce w supported
  have inner : inside.IsCycle := by
    apply Walk.IsCycle.of_map (f := (Embedding.induce S).toHom)
    change @Walk.IsCycle _ _ u ((w.induce S supported).map (Embedding.induce S).toHom)
    rw [back]
    exact hw
  let proj := foldSheet Q u
  refine ⟨_,inside.map proj.toHom, inner.map proj.injective,?_⟩
  have len : inside.length = w.length := by
    have equal := congrArg Walk.length back
    exact (Walk.length_map _ _).symm.trans equal
  exact (Walk.length_map _ _).trans (len.trans (Walk.length_transfer p _))

open Classical in
/-- Neighbor count as a finite cardinal, independent of a decidability choice. -/
noncomputable def degreeCount [Fintype V] (Q : SimpleGraph V) (v : V) : Nat :=
  (Finset.univ.filter (fun u => Q.Adj v u)).card

open Classical in
/-- Joining the two deficient roots restores exact cubic degrees. -/
theorem double_regular [Fintype V] (Q : SimpleGraph V) (r : V)
    (near : ∀ v, degreeCount Q v + (if v = r then 1 else 0) = 3) :
    ∀ z, degreeCount (bridgeDouble Q r) z = 3 := by
  classical
  intro z
  cases z with
  | inl v =>
    have eq : (Finset.univ.filter (fun u => (bridgeDouble Q r).Adj (.inl v) u)) =
        (Finset.univ.filter (fun u => Q.Adj v u)).disjSum
          (if v=r then {r} else ∅) := by
      ext u
      cases u <;> by_cases h : v = r <;> simp [bridgeDouble, edge_adj, h, eq_comm]
      grind
    unfold degreeCount
    rw [eq,Finset.card_disjSum]
    by_cases h : v=r <;> simpa [degreeCount,h] using near v
  | inr v =>
    have eq : (Finset.univ.filter (fun u => (bridgeDouble Q r).Adj (.inr v) u)) =
        (if v=r then {r} else ∅ : Finset V).disjSum
          (Finset.univ.filter (fun u => Q.Adj v u)) := by
      ext u
      cases u <;> by_cases h : v = r <;> simp [bridgeDouble, edge_adj, h, eq_comm]
      grind
    unfold degreeCount
    rw [eq,Finset.card_disjSum]
    by_cases h : v=r <;> simpa [degreeCount,h,Nat.add_comm] using near v

end ParityDescent

namespace ParityDescent
open SimpleGraph
universe u v

/-- The simple-cycle conclusion with exactly the exponents in Erdős #64. -/
def HasDyadic {W : Type*} (G : SimpleGraph W) : Prop :=
  ∃ (z : W) (p : G.Walk z z) (k : Nat), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

private theorem routed_dyadic {V R : Type*} {Q : SimpleGraph V} {G : SimpleGraph (V ⊕ R)}
    (routing : Routing Q G) (h : HasDyadic Q) : HasDyadic G := by
  obtain ⟨v,p,k,hk,hc,hl⟩ := h
  refine ⟨_,routing.lift p,k+1,by omega,routing.cycle_lift hc,?_⟩
  rw [routing.length_lift,hl,pow_succ,Nat.mul_comm]

private theorem dyadic_of_double {W : Type*} {Q : SimpleGraph W} {r : W}
    (h : HasDyadic (bridgeDouble Q r)) : HasDyadic Q := by
  obtain ⟨v,p,k,hk,hc,hl⟩ := h
  obtain ⟨w,q,hq,length⟩ := cycle_of_double hc
  exact ⟨w,q,k,hk,hq,length.trans hl⟩

private theorem dyadic_of_induce {W : Type*} (Q : SimpleGraph W) (s : Finset W)
    (h : HasDyadic (Q.induce (s : Set W))) : HasDyadic Q := by
  obtain ⟨v,p,k,hk,hc,hl⟩ := h
  let emb := Embedding.induce (G := Q) (s : Set W)
  exact ⟨_,p.map emb.toHom,k,hk,hc.map emb.injective,(Walk.length_map _ _).trans hl⟩

private theorem degree_induce [Fintype V] (Q : SimpleGraph V) (s : Finset V)
    (closed : ∀ a b, Q.Adj a b → b ∈ s) (v : s) :
    degreeCount (Q.induce (s : Set V)) v = degreeCount Q v.val := by
  classical
  unfold degreeCount
  apply Finset.card_bij (fun (u : s) _ => u.val)
  · intro u h
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp h).2⟩
  · intro a _ b _ h
    exact Subtype.ext h
  · intro b hb
    have adj := (Finset.mem_filter.mp hb).2
    exact ⟨⟨b,closed _ _ adj⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,adj⟩,rfl⟩

open Classical in
/-- A square cubic bipartite incidence pattern either contains a dyadic
simple cycle, or its conclusion follows from one strictly smaller cubic
graph. Both outcome and order bound refer to actual finite simple graphs. -/
theorem cubic_bipartite_descent {V : Type u} {R : Type v} [Fintype R] [Fintype V]
    [DecidableEq V] (rows : R → Finset V) (exc : R) (G : SimpleGraph (V ⊕ R))
    (edges : ∀ r a, a ∈ rows r → G.Adj (.inl a) (.inr r))
    (size : Fintype.card R = Fintype.card V) (enough : 3 ≤ Fintype.card R)
    (row_degree : ∀ r, (rows r).card ≤ 3)
    (col_degree : ∀ a, (Finset.univ.filter (fun r => a ∈ rows r)).card = 3) :
    HasDyadic G ∨ ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card (V ⊕ R) ∧
      (∀ w, @degreeCount W inst H w = 3) ∧ (HasDyadic H → HasDyadic G) := by
  classical
  rcases incidence_descent rows exc G edges size.le row_degree col_degree with sq|packed
  · obtain ⟨v,p,hc,hl⟩ := sq
    exact Or.inl ⟨v,p,2,by decide,hc,hl⟩
  obtain ⟨s,P,d,hs,bound,small,subset,degrees,⟨routing⟩⟩ := packed
  let Q := (pairGraph P).induce (s : Set V)
  have closed (a b : V) (h : (pairGraph P).Adj a b) : b ∈ s := by
    obtain ⟨_,r,hr⟩ := h
    apply subset r
    simp [hr]
  have deg (v : s) : degreeCount Q v + (if v.val ∈ d then 1 else 0) = 3 := by
    rw [show degreeCount Q v = _ from degree_induce _ s closed v]
    exact degrees _ v.property
  have toHost (h : HasDyadic Q) : HasDyadic G := routed_dyadic routing (dyadic_of_induce _ s h)
  have card : Fintype.card s = s.card := Fintype.card_coe _
  have pos := Finset.card_pos.mpr hs
  have whole := Fintype.card_sum (α := V) (β := R)
  apply Or.inr
  by_cases hasRoot : ∃ w : s, w.val ∈ d
  · obtain ⟨w,hw⟩ := hasRoot
    have eq (v : s) : v.val ∈ d ↔ v = w := by
      constructor
      · intro hv
        exact Subtype.ext (Finset.card_le_one.mp small _ hv _ hw)
      · rintro rfl
        exact hw
    refine ⟨s ⊕ s,inferInstance,bridgeDouble Q w,?_,?_,?_,fun h => toHost (dyadic_of_double h)⟩
    · rw [Fintype.card_sum,card]; omega
    · rw [Fintype.card_sum,card]; omega
    · apply double_regular
      intro v
      simpa only [← eq] using deg v
  · refine ⟨s,inferInstance,Q,by omega,by omega,?_,toHost⟩
    intro v
    have absent : v.val ∉ d := fun hv => hasRoot ⟨v,hv⟩
    simpa only [if_neg absent,Nat.add_zero] using deg v

end ParityDescent

namespace ParityDescent
open SimpleGraph
universe u
variable {X : Type u}

open Classical in
private theorem one_side_count [Fintype X] (G : SimpleGraph X) (W : Set X) (z : X)
    (inside : ∀ q, G.Adj z q → q ∈ W) :
    (Finset.univ.filter (fun q : W => G.Adj z q.val)).card = degreeCount G z := by
  classical
  unfold degreeCount
  apply Finset.card_bij (fun (q : W) _ => q.val)
  · intro q h
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp h).2⟩
  · intro a _ b _ h
    exact Subtype.ext h
  · intro q hq
    have adj := (Finset.mem_filter.mp hq).2
    exact ⟨⟨q,inside _ adj⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,adj⟩,rfl⟩

open Classical in
/-- In ordinary Mathlib terminology, every dyadic-free finite nonempty
cubic bipartite graph gives a smaller dyadic-free cubic graph. -/
theorem smaller_of_cubic_bipartite [Fintype X] [Nonempty X] (G : SimpleGraph X)
    [DecidableRel G.Adj] (bip : G.IsBipartite) (cubic : ∀ z, G.degree z = 3)
    (free : ¬ HasDyadic G) :
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W) (_dec : DecidableRel H.Adj),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card X ∧
      (∀ w, H.degree w = 3) ∧ ¬ HasDyadic H := by
  classical
  obtain ⟨S,T,parts⟩ := bip.exists_isBipartiteWith
  have counted (z : X) : degreeCount G z = 3 := by
    convert cubic z using 1
    rw [← card_neighborFinset_eq_degree,neighborFinset_eq_filter]
    unfold degreeCount
    congr 1
    ext; simp
  let rows (r : T) := Finset.univ.filter (fun a : S => G.Adj r.val a.val)
  have row3 (r : T) : (rows r).card = 3 := by
    convert (one_side_count G S _ (fun _ h =>
      parts.symm.mem_of_mem_adj r.property h)).trans (counted _) using 1
    congr 1
    ext; simp [rows]
  have col3 (a : S) : (Finset.univ.filter (fun r => a ∈ rows r)).card = 3 := by
    have eq : (Finset.univ.filter (fun r => a ∈ rows r)) =
        Finset.univ.filter (fun r : T => G.Adj a.val r.val) := by
      ext; simp [rows,G.adj_comm]
    rw [eq]
    convert (one_side_count G T _ (fun _ h => parts.mem_of_mem_adj a.property h)).trans (counted _) using 1
    congr 1
    ext; simp
  have sizes : Fintype.card T = Fintype.card S := by
    have sums : (∑ r, (rows r).card) = ∑ a : S, (Finset.univ.filter (fun r => a ∈ rows r)).card := by
      simp_rw [Finset.card_eq_sum_ones]
      simp only [rows,Finset.sum_filter,Finset.mem_filter,Finset.mem_univ,true_and]
      exact Finset.sum_comm
    simp only [row3,col3,Finset.sum_const,Finset.card_univ,smul_eq_mul] at sums
    omega
  obtain ⟨z⟩ := ‹Nonempty X›
  have pos : 0 < G.degree z := by
    rw [cubic]; decide
  obtain ⟨z',edge⟩ := (G.degree_pos_iff_exists_adj z).mp pos
  obtain cases := parts.mem_of_adj edge
  have ex : Nonempty T := by
    rcases cases with h|h
    · exact ⟨⟨_,h.2⟩⟩
    · exact ⟨⟨_,h.1⟩⟩
  obtain ⟨r⟩ := ex
  have n3 : 3 ≤ Fintype.card T := by
    have bound := Finset.card_le_univ (rows r)
    rwa [row3,← sizes] at bound
  let f : S ⊕ T → X := Sum.elim Subtype.val Subtype.val
  have inj : Function.Injective f := by
    intro a b eq
    cases a with
    | inl a =>
      cases b with
      | inl b => exact congrArg Sum.inl (Subtype.ext eq)
      | inr b =>
        change a.val = b.val at eq
        exact False.elim (Set.disjoint_left.mp parts.disjoint a.property (eq.symm ▸ b.property))
    | inr a =>
      cases b with
      | inl b =>
        change a.val = b.val at eq
        exact False.elim (Set.disjoint_left.mp parts.disjoint b.property (eq ▸ a.property))
      | inr b => exact congrArg Sum.inr (Subtype.ext eq)
  let G' := G.comap f
  let emb : G' ↪g G := ⟨⟨f,inj⟩,Iff.rfl⟩
  have notIn : ¬HasDyadic G' := by
    rintro ⟨z,p,k,hk,hc,hl⟩
    exact free ⟨_,p.map emb.toHom,k,hk,hc.map emb.injective,(Walk.length_map _ _).trans hl⟩
  have real (r : T) (a : S) (h : a ∈ rows r) : G'.Adj (.inl a) (.inr r) :=
    (Finset.mem_filter.mp h).2.symm
  rcases cubic_bipartite_descent rows r G' real sizes n3 (fun x => (row3 x).le) col3 with yes|smaller
  · exact False.elim (notIn yes)
  obtain ⟨W,inst,H,pos,lt,reg,transfer⟩ := smaller
  let _ : Fintype W := inst
  let _ : DecidableRel H.Adj := Classical.decRel _
  refine ⟨W,inst,H,inferInstance,pos,lt.trans_le (Fintype.card_le_of_injective _ inj),?_,fun h => notIn (transfer h)⟩
  intro w
  rw [← card_neighborFinset_eq_degree,neighborFinset_eq_filter]
  exact reg w

end ParityDescent

#print axioms ParityDescent.smaller_of_cubic_bipartite
#print axioms ParityDescent.cubic_bipartite_descent
#print axioms ParityDescent.Routing.cycle_lift
