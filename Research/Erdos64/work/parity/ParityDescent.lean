import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Combinatorics.SimpleGraph.Paths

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
