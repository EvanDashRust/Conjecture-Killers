import Mathlib.FieldTheory.ChevalleyWarning
import Mathlib.Data.ZMod.Basic

/-! The finite polynomial step. No graph assumptions. -/
namespace Erdos64.BinaryIncidence
open Finset MvPolynomial
open scoped Classical
variable {E : Type*} [DecidableEq E]

noncomputable def lin (S : Finset E) : MvPolynomial E (ZMod 2) :=
  ∑ i ∈ S, X i

noncomputable def test (S : Finset E) : MvPolynomial E (ZMod 2) :=
  lin S + ∑ T ∈ S.powersetCard 2, ∏ i ∈ T, X i

omit [DecidableEq E] in
theorem degLin (S : Finset E) : (lin S).totalDegree ≤ 1 := by
  exact totalDegree_finsetSum_le (fun i _ => by simp)

theorem degTest (S : Finset E) : (test S).totalDegree ≤ 2 := by
  unfold test
  refine (totalDegree_add _ _).trans (max_le ((degLin S).trans (by decide)) ?_)
  apply totalDegree_finsetSum_le
  intro T hT
  obtain ⟨i,j,h,eq⟩ := card_eq_two.mp (mem_powersetCard.mp hT).2
  rw [eq,prod_insert (by simpa),prod_singleton]
  exact (totalDegree_mul _ _).trans (by simp)

theorem binary (u : ZMod 2) (h : u ≠ 0) : u = 1 :=
  (show ∀ t : ZMod 2, t ≠ 0 → t = 1 by decide) u h

def active (x : E → ZMod 2) (S : Finset E) := S.filter (fun i => x i ≠ 0)

omit [DecidableEq E] in
theorem evalLin (x : E → ZMod 2) (S : Finset E) :
    eval x (lin S) = ((active x S).card : ZMod 2) := by
  rw [lin,map_sum]
  unfold active
  rw [Finset.natCast_card_filter]
  apply Finset.sum_congr rfl
  intro i _
  rw [eval_X]
  split
  · exact binary _ ‹_›
  · exact not_ne_iff.mp ‹_›

omit [DecidableEq E] in
theorem evalTest (x : E → ZMod 2) (S : Finset E) :
    eval x (test S) = ((active x S).card : ZMod 2) + ((active x S).card.choose 2 : ZMod 2) := by
  rw [test,map_add,evalLin,map_sum]
  congr 1
  have hf : (S.powersetCard 2).filter (fun T => ∀ i ∈ T, x i ≠ 0) =
      (active x S).powersetCard 2 := by
    ext T
    simp only [mem_filter,mem_powersetCard,active,Finset.subset_iff]
    grind
  rw [← card_powersetCard,← hf,Finset.natCast_card_filter]
  apply Finset.sum_congr rfl
  intro T _
  rw [map_prod]
  split
  · rename_i h
    exact prod_eq_one (fun i hi => by rw [eval_X]; exact binary _ (h i hi))
  · rename_i h
    push Not at h
    obtain ⟨i,hi,hh⟩ := h
    exact prod_eq_zero hi (by rw [eval_X,hh])


variable {A B : Type*} [Fintype E] [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]

theorem select (row : E → B) (col : E → A) (p : A)
    (hE : Fintype.card B + 2*(Fintype.card A - 1) < Fintype.card E) :
    ∃ S : Finset E, S.Nonempty ∧
      (∀ b, 2 ∣ (S.filter (fun i => row i = b)).card) ∧
      (∀ a, a ≠ p → (S.filter (fun i => col i = a)).card ≠ 0 →
        3 ≤ (S.filter (fun i => col i = a)).card) := by
  classical
  let P := (univ : Finset A).erase p
  let F : B ⊕ (↥P) → MvPolynomial E (ZMod 2) :=
    Sum.elim (fun b => lin (univ.filter (fun i => row i=b)))
      (fun a => test (univ.filter (fun i => col i=a.val)))
  have small : (∑ i, (F i).totalDegree) < Fintype.card E := by
    rw [Fintype.sum_sum_type]
    have hn : Fintype.card ↥P = Fintype.card A - 1 := by
      rw [Fintype.card_coe,show P=(univ : Finset A).erase p from rfl,
        card_erase_of_mem (mem_univ _),card_univ]
    have r := sum_le_card_nsmul univ (fun b => (F (.inl b)).totalDegree) 1
      (fun _ _ => degLin _)
    have s := sum_le_card_nsmul univ (fun a => (F (.inr a)).totalDegree) 2
      (fun _ _ => degTest _)
    simp only [card_univ,smul_eq_mul,mul_one,hn] at r s
    omega
  have many := char_dvd_card_solutions_of_fintype_sum_lt (f:=F) 2 small
  have zero : ∀ i, eval (0 : E → ZMod 2) (F i) = 0 := by
    rintro (b|a)
    · change eval (0 : E → ZMod 2) (lin _) = 0
      rw [evalLin]
      simp [active]
    · change eval (0 : E → ZMod 2) (test _) = 0
      rw [evalTest]
      simp [active]
  have other : ∃ x : E → ZMod 2, x ≠ 0 ∧ ∀ i, eval x (F i)=0 := by
    by_contra! neg
    have one : Fintype.card {x : E → ZMod 2 // ∀ i, eval x (F i)=0} = 1 := by
      refine Fintype.card_eq_one_iff.mpr ⟨⟨0,zero⟩,?_⟩
      intro y
      apply Subtype.ext
      by_contra h
      obtain ⟨i,hi⟩ := neg y.val h
      exact hi (y.property i)
    rw [one] at many
    omega
  obtain ⟨x,hx,eq⟩ := other
  refine ⟨active x univ,?_,?_,?_⟩
  · by_contra hempty
    apply hx
    funext i
    by_contra h
    exact hempty ⟨i,mem_filter.mpr ⟨mem_univ _,h⟩⟩
  · intro b
    have r : eval x (lin (univ.filter (fun i => row i=b))) = 0 := eq (.inl b)
    rw [evalLin,ZMod.natCast_eq_zero_iff] at r
    simpa only [active,filter_filter,and_comm] using r
  · intro a ha ne
    let n := (active x (univ.filter (fun i => col i=a))).card
    have r : eval x (test (univ.filter (fun i => col i=a))) = 0 :=
      eq (.inr ⟨a,mem_erase.mpr ⟨ha,mem_univ _⟩⟩)
    rw [evalTest] at r
    have bad : n ≠ 1 ∧ n ≠ 2 := by
      change (n : ZMod 2) + (n.choose 2 : ZMod 2) = 0 at r
      constructor <;> intro h <;> rw [h] at r <;> revert r <;> decide
    have e : ((active x univ).filter (fun i => col i = a)).card = n := by
      simp only [n,active,filter_filter,and_comm]
    omega

#print axioms select
end Erdos64.BinaryIncidence
