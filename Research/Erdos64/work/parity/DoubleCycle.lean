import Mathlib.Combinatorics.SimpleGraph.Paths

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
