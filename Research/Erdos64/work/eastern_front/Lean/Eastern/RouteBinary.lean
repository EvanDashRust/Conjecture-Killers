import Mathlib.FieldTheory.ChevalleyWarning
import Mathlib.Data.ZMod.Basic

/-!
The polynomial step through theorem select is adapted from AstraBinary.lean,
Research/Erdos64/work/astra63, branch research/erdos64-astra63, revision
eb24e45ba62e5534a2cda34bd20862f3e4b52413. New wrappers specialize the
result to labels of size at most three and a family of finite terminal sets.
No graph hypotheses are needed.
-/
namespace Eastern.RouteBinary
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

end Eastern.RouteBinary

namespace Eastern.RouteBinary
open Finset
open scoped Classical

/- Adapted from AstraSelectPairs.lean at the same revision as above.
   Use finset cardinalities directly in place of its graph wrappers. -/
variable {A B : Type*} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
abbrev Edges (N : B → Finset A) := (b : B) × ↥(N b)

omit [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B] in
theorem sameEdge {N : B → Finset A} {e f : Edges N}
    (l : e.1 = f.1) (r : e.2.val = f.2.val) : e = f := by
  rcases e with ⟨b,⟨a,h⟩⟩
  rcases f with ⟨c,⟨d,g⟩⟩
  change b=c at l
  change a=d at r
  subst c d
  rfl

noncomputable def rowCount (T : A → B → Prop) (b : B) : Nat :=
  (univ.filter (fun a => T a b)).card

noncomputable def terminalCount (T : A → B → Prop) (a : A) : Nat :=
  (univ.filter (fun b => T a b)).card

def selected {N : B → Finset A} (S : Finset (Edges N)) (L : Finset B) (a : A) (b : ↥L) :
    Prop := ∃ i ∈ S, i.1 = b.val ∧ i.2.val = a

/-- Nonempty active row set. Every active row has two contacts.
Every active column except the chosen p has at least three. -/
theorem selectPairs (N : B → Finset A) (p : A) (cap : ∀ b, (N b).card ≤ 3)
    (excess : Fintype.card B + 2*(Fintype.card A-1) < ∑ b, (N b).card) :
    ∃ (L : Finset B) (T : A → ↥L → Prop), L.Nonempty ∧
      (∀ a b, T a b → a ∈ N b.val) ∧
      (∀ b, rowCount T b=2) ∧
      (∀ a, a ≠ p → terminalCount T a ≠ 0 → 3 ≤ terminalCount T a) := by
  classical
  have size : Fintype.card (Edges N) = ∑ b, (N b).card := by
    rw [Fintype.card_sigma]
    simp
  obtain ⟨S,⟨e,he⟩,even,degs⟩ := select (E:=Edges N) Sigma.fst
    (fun i => i.2.val) p (by rw [size]; exact excess)
  let L := S.image Sigma.fst
  let T := selected S L
  refine ⟨L,T,⟨e.1,mem_image_of_mem _ he⟩,?_,?_,?_⟩
  · rintro a b ⟨i,_,h,eq⟩
    rw [←h,←eq]
    exact i.2.property
  · intro b
    let F := S.filter (fun i => i.1=b.val)
    have card : F.card = rowCount T b := by
      unfold rowCount
      apply card_bij (fun i _ => i.2.val)
      · intro i h
        exact mem_filter.mpr ⟨mem_univ _,i,(mem_filter.mp h).1,(mem_filter.mp h).2,rfl⟩
      · intro i hi j hj eq
        exact sameEdge ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm) eq
      · intro a ha
        obtain ⟨i,h,g,f⟩ := (mem_filter.mp ha).2
        exact ⟨i,mem_filter.mpr ⟨h,g⟩,f⟩
    have bound : rowCount T b ≤ 3 := by
      unfold rowCount
      refine (card_le_card ?_).trans (cap b.val)
      intro a ha
      obtain ⟨i,_,g,f⟩ := (mem_filter.mp ha).2
      rw [←g,←f]
      exact i.2.property
    obtain ⟨i,h,eq⟩ := mem_image.mp b.property
    have pos : 0 < F.card := card_pos.mpr ⟨i,mem_filter.mpr ⟨h,eq⟩⟩
    have dv : 2 ∣ F.card := even b.val
    omega
  · intro a h
    have card : (S.filter (fun i => i.2.val=a)).card = terminalCount T a := by
      unfold terminalCount
      apply card_bij (fun i h => (⟨i.1,mem_image_of_mem _ (mem_filter.mp h).1⟩ : ↥L))
      · intro i hi
        exact mem_filter.mpr ⟨mem_univ _,i,(mem_filter.mp hi).1,rfl,(mem_filter.mp hi).2⟩
      · intro i hi j hj eq
        exact sameEdge (congrArg Subtype.val eq)
          ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm)
      · intro b hb
        obtain ⟨i,g,d,f⟩ := (mem_filter.mp hb).2
        exact ⟨i,mem_filter.mpr ⟨g,f⟩,Subtype.ext d⟩
    rw [←card]
    exact degs a h

/-- On a nonempty subfamily the labels can actually choose one pair each,
    and every used terminal has at least three chosen incidences except
    possibly p. This uses the natural sum of label weights. -/
theorem chooseEndpoints (N : B → Finset A) (p : A)
    (sizes : ∀ b, 2 ≤ (N b).card ∧ (N b).card ≤ 3)
    (excess : 2*(Fintype.card A-1) < ∑ b, ((N b).card-1)) :
    ∃ (L : Finset B) (x y : ↥L → A), L.Nonempty ∧
      (∀ i, x i ∈ N i.val ∧ y i ∈ N i.val ∧ x i ≠ y i) ∧
      ∀ a, a ≠ p →
        let d := (univ.filter (fun i => a = x i ∨ a = y i)).card
        d = 0 ∨ 3 ≤ d := by
  have count : (∑ b, (N b).card) = (∑ b, ((N b).card-1)) + Fintype.card B := by
    calc
      _ = ∑ b, ((N b).card-1+1) := by
        refine sum_congr rfl ?_
        intro b _
        have := (sizes b).1
        omega
      _ = _ := by simp [sum_add_distrib]
  obtain ⟨L, T, hL, sub, hrow, hcol⟩ :=
    selectPairs N p (fun b => (sizes b).2) (by omega)
  have pairs (i : ↥L) : ∃ x y, x ≠ y ∧ ∀ a, T a i ↔ a = x ∨ a = y := by
    have h := hrow i
    unfold rowCount at h
    obtain ⟨x, y, hxy, eq⟩ := Finset.card_eq_two.mp h
    refine ⟨x, y, hxy, ?_⟩
    intro a
    have hm := congrArg (fun S : Finset A => a ∈ S) eq
    simpa using hm
  choose x y h using pairs
  refine ⟨L, x, y, hL, ?_, ?_⟩
  · intro i
    exact ⟨sub _ _ ((h i).2 _ |>.mpr (Or.inl rfl)),
      sub _ _ ((h i).2 _ |>.mpr (Or.inr rfl)), (h i).1⟩
  · intro a ha
    dsimp only
    have eq : terminalCount T a = (univ.filter (fun i => a = x i ∨ a = y i)).card := by
      unfold terminalCount
      congr 1
      ext i
      simp only [mem_filter, mem_univ, true_and]
      exact (h i).2 a
    rw [← eq]
    exact or_iff_not_imp_left.mpr (hcol a ha)

/-- The combinatorial part of the flexible projection principle. A graph
    argument need only exclude the displayed nonempty pair selection. -/
theorem labelBudget (N : B → Finset A)
    (sizes : ∀ b, 2 ≤ (N b).card ∧ (N b).card ≤ 3)
    (exclude : ∀ (p : A) (L : Finset B) (x y : ↥L → A), L.Nonempty →
      (∀ i, x i ∈ N i.val ∧ y i ∈ N i.val ∧ x i ≠ y i) →
      (∀ a, a ≠ p →
        let d := (univ.filter (fun i => a = x i ∨ a = y i)).card
        d = 0 ∨ 3 ≤ d) → False) :
    (∑ b, ((N b).card-1)) ≤ 2*(Fintype.card A-1) := by
  by_contra! excess
  obtain ⟨b, _, _⟩ := Finset.exists_ne_zero_of_sum_ne_zero (Nat.ne_of_gt
    (show 0 < ∑ b, ((N b).card-1) by omega))
  obtain ⟨p, _⟩ := Finset.card_pos.mp (show 0 < (N b).card from
    Nat.lt_of_lt_of_le (by decide : 0 < 2) (sizes b).1)
  obtain ⟨L, x, y, hL, hxy, deg⟩ := chooseEndpoints N p sizes excess
  exact exclude p L x y hL hxy deg

end Eastern.RouteBinary
