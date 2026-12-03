import AbelianVoltageWalk
import Mathlib.Algebra.Module.NatInt

namespace AbelianVoltage.H7A

variable {A : Type*} [AddCommGroup A]

abbrev ℤRow := Row

def row (a b c : ℤ) (i : Fin 3) : ℤ :=
  match i.val with
  | 0 => a | 1 => b | _ => c

def sameRow (x y : Row) : Bool := decide (∀ i, x i = y i)

theorem eq_of_same {x y : Row} (h : sameRow x y = true) : x = y :=
  funext (of_decide_eq_true h)

def Kills (φ : Row →+ A) (rs : List Row) : Prop := ∀ r ∈ rs, φ r = 0

theorem killsSnoc {φ : Row →+ A} {rs : List Row} {r : Row}
    (h : Kills φ rs) (hr : φ r = 0) : Kills φ (rs ++ [r]) := by
  intro a ha
  rcases List.mem_append.mp ha with h₁|h₂
  · exact h a h₁
  · simpa only [List.mem_singleton.mp h₂] using hr

def combination : List Row → List ℤ → Row
  | r::rs, c::cs => c • r + combination rs cs
  | _, _ => 0

theorem killsCombination (φ : Row →+ A) {rs : List Row} (cs : List ℤ)
    (h : Kills φ rs) : φ (combination rs cs) = 0 := by
  induction rs generalizing cs with
  | nil => simp [combination]
  | cons r rs ih =>
    cases cs with
    | nil => simp [combination]
    | cons c cs =>
      have hr := h r (by simp)
      have ht : Kills φ rs := fun x hx => h x (List.mem_cons_of_mem _ hx)
      simp [combination, map_add, map_zsmul, hr, ih cs ht]

def matrixChecks (source : List Row) : List Row → List (List ℤ) → Bool
  | [], [] => true
  | t::ts, c::cs => sameRow t (combination source c) && matrixChecks source ts cs
  | _, _ => false

theorem killsMatrix (φ : Row →+ A) (src : List Row) (h : Kills φ src)
    {tgt : List Row} (cs : List (List ℤ)) (ok : matrixChecks src tgt cs = true) :
    Kills φ tgt := by
  induction tgt generalizing cs with
  | nil => simp [Kills]
  | cons t ts ih =>
    cases cs with
    | nil => cases ok
    | cons c cs =>
      obtain ⟨he,hs⟩ := Bool.and_eq_true_iff.mp ok
      intro a ha
      rcases List.mem_cons.mp ha with rfl|ha
      · rw [eq_of_same he]
        exact killsCombination φ c h
      · exact ih cs hs a ha

def HasDyadic (φ : Row →+ A) : Prop :=
  ∃ (x : Fin 7 × A) (c : (graph φ).Walk x x), c.IsCycle ∧
    (c.length = 8 ∨ c.length = 16 ∨ c.length = 32)

def checksGaps (start : Fin 7) (tail : List (Fin 7)) (normalized : List Row) : Bool :=
  (gapRows (cotreeLabel chord) start tail).all fun x =>
    normalized.any fun y => sameRow x y || sameRow x (-y)

def checksEdges (start : Fin 7) (tail : List (Fin 7)) : Bool :=
  (List.range (tail.length+1)).all fun i =>
    decide (base.Adj (readWalk start tail i) (readWalk start tail (i+1)))

theorem literalForces (start : Fin 7) (tail : List (Fin 7)) (t : Row) (gs : List Row)
    (lengthOK : tail.length+1 = 8 ∨ tail.length+1 = 16 ∨ tail.length+1 = 32)
    (edgeOK : checksEdges start tail = true)
    (sumOK : sameRow (totalRow (cotreeLabel chord) start tail) t = true)
    (gapOK : checksGaps start tail gs = true)
    (φ : Row →+ A) (none : ¬HasDyadic φ) (zero : φ t = 0) :
    ∃ g ∈ gs, φ g = 0 := by
  classical
  by_contra! miss
  apply none
  have hedges i (hi : i < tail.length+1) :
      base.Adj (readWalk start tail i) (readWalk start tail (i+1)) :=
    of_decide_eq_true ((List.all_eq_true.mp edgeOK) i (List.mem_range.mpr hi))
  have hgap d (hd : d ∈ gapRows (cotreeLabel chord) start tail) : φ d ≠ 0 := by
    obtain ⟨y,hy,hxy⟩ := List.any_eq_true.mp ((List.all_eq_true.mp gapOK) d hd)
    rcases Bool.or_eq_true_iff.mp hxy with yes|neg
    · rw [eq_of_same yes]
      exact miss _ hy
    · rw [eq_of_same neg, map_neg]
      exact neg_ne_zero.mpr (miss _ hy)
  obtain ⟨v,c,hc,hl⟩ := cycle_of_literal base (cotreeLabel chord) (cotreeLabel_antisym chord)
    φ start tail (by omega) hedges ((eq_of_same sumOK).symm ▸ zero) hgap
  exact ⟨v,c,hc,hl.symm ▸ lengthOK⟩

structure Pattern where
  edge : Nat × Nat
  weights : Row
  pivot : Fin 3

def unitRow (i j : Fin 3) : ℤ := if i=j then 1 else 0

def generators (p : Pattern) : List Row :=
  ((List.finRange 3).filter fun i => decide (i≠p.pivot)).map
    fun i => unitRow i - (p.weights i * p.weights p.pivot) • unitRow p.pivot

def Coedge (φ : Row →+ A) (ps : List Pattern) : Prop := ∃ p ∈ ps, Kills φ (generators p)

theorem factors_chords (φ : Row →+ A) (p : Pattern) (h : Kills φ (generators p))
    (pivotOK : p.weights p.pivot * p.weights p.pivot = 1) :
    ∃ a : A, ∀ i, φ (unitRow i) = p.weights i • a := by
  refine ⟨p.weights p.pivot • φ (unitRow p.pivot), fun i => ?_⟩
  rw [← mul_smul]
  by_cases same : i = p.pivot
  · subst i
    rw [pivotOK, one_smul]
  · have mem : unitRow i - (p.weights i * p.weights p.pivot) • unitRow p.pivot ∈ generators p := by
      apply List.mem_map.mpr
      exact ⟨i, List.mem_filter.mpr ⟨List.mem_finRange i, decide_eq_true same⟩, rfl⟩
    exact sub_eq_zero.mp (by simpa only [map_sub, map_zsmul] using h _ mem)

end AbelianVoltage.H7A
