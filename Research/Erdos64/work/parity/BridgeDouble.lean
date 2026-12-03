import Mathlib.Combinatorics.SimpleGraph.Sum
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected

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
