import Mathlib.Algebra.Group.Basic

namespace OddWindingGroup
variable {A : Type*} [AddCommGroup A]

def Initial (t : A) (k : ℤ) : Prop := ∀ i : ℤ, 1 ≤ i → i ≤ k → i • t ≠ 0

/-- This is exactly the axis/rectangle criterion checked against all actual
slot visits in OddWindingGeometry.lean; the first two disjuncts are the two
orientations of the short winding word. -/
def Applicable (t u : A) (k j : ℤ) : Prop :=
  Initial t k ∧ Initial u j ∧
    (k • t = j • u ∨ k • t = -(j • u) ∨
      ((∀ i : ℤ, -k ≤ i → i ≤ k → i • t + j • u ≠ 0) ∧
       (∀ i : ℤ, -j ≤ i → i ≤ j → k • t + i • u ≠ 0)))

private theorem first {t : A} (h : t ≠ 0) : Initial t 1 := by
  intro i hlo hhi
  have : i=1 := by omega
  simpa [this] using h

private theorem second {t : A} (h : t ≠ 0) (h2 : (2:ℤ) • t ≠ 0) : Initial t 2 := by
  intro i hlo hhi
  have q : i=1 ∨ i=2 := by omega
  rcases q with rfl|rfl
  · simpa using h
  · exact h2

private theorem equal_laps {t u : A} {k : ℤ} (it : Initial t k)
    (iu : Initial u k) (eq : t=u ∨ t= -u) : Applicable t u k k := by
  refine ⟨it,iu,?_⟩
  rcases eq with rfl|rfl
  · exact Or.inl rfl
  · exact Or.inr (Or.inl (zsmul_neg _ _))

private theorem long_one {t u : A} {j : ℤ} (ht : t ≠ 0) (hj : 1 ≤ j)
    (axis : Initial u j)
    (avoid : ∀ i : ℤ, -j ≤ i → i ≤ j → t ≠ i • u) : Applicable t u 1 j := by
  refine ⟨first ht,axis,Or.inr (Or.inr ⟨?_,?_⟩)⟩
  · intro i lo hi eq
    have q : i = -1 ∨ i = 0 ∨ i = 1 := by omega
    rcases q with rfl|rfl|rfl
    · exact avoid j (by omega) (by omega) (neg_add_eq_zero.mp (by simpa using eq))
    · exact axis j hj (by omega) (by simpa using eq)
    · apply avoid (-j) (by omega) (by omega)
      rw [neg_zsmul]
      exact eq_neg_of_add_eq_zero_left (by simpa using eq)
  · intro i lo hi eq
    apply avoid (-i) (by omega) (by omega)
    rw [neg_zsmul]
    exact eq_neg_of_add_eq_zero_left (by simpa using eq)

theorem one_one {t u : A} (ht : t ≠ 0) (hu : u ≠ 0) : Applicable t u 1 1 := by
  by_cases h : t=u ∨ t= -u
  · exact equal_laps (first ht) (first hu) h
  apply long_one ht (by omega) (first hu)
  intro i lo hi
  have q : i = -1 ∨ i=0 ∨ i=1 := by omega
  rcases q with rfl|rfl|rfl
  · simpa using (fun e => h (Or.inr e) : t ≠ -u)
  · simpa using ht
  · simpa using (fun e => h (Or.inl e) : t ≠ u)

/-- The u-axis is free of two-torsion at the chosen nonzero element,
as holds automatically in a finite odd-order group. -/
theorem one_two {t u : A} (ht : t ≠ 0) (hu : u ≠ 0) (h2 : (2:ℤ) • u ≠ 0)
    (notSame : t ≠ u) (notOpp : t ≠ -u) : Applicable t u 1 2 := by
  by_cases hh : t=(2:ℤ) • u ∨ t= -((2:ℤ) • u)
  · refine ⟨first ht,second hu h2,?_⟩
    rcases hh with h|h
    · exact Or.inl (by simpa using h)
    · exact Or.inr (Or.inl (by simpa using h))
  apply long_one ht (by omega) (second hu h2)
  intro i lo hi
  have q : i= -2 ∨ i= -1 ∨ i=0 ∨ i=1 ∨ i=2 := by omega
  rcases q with rfl|rfl|rfl|rfl|rfl
  · have ne : t ≠ -((2:ℤ) • u) := fun h => hh (Or.inr h)
    simpa only [neg_zsmul] using ne
  · simpa using notOpp
  · simpa using ht
  · simpa using notSame
  · exact fun e => hh (Or.inl e)

theorem equal_two {t u : A} (ht : t ≠ 0) (hu : u ≠ 0)
    (ht2 : (2:ℤ) • t ≠ 0) (hu2 : (2:ℤ) • u ≠ 0) (same : t=u ∨ t= -u) :
    Applicable t u 2 2 :=
  equal_laps (second ht ht2) (second hu hu2) same

theorem equal_three {t u : A} (ht : t ≠ 0) (hu : u ≠ 0)
    (ht2 : (2:ℤ) • t ≠ 0) (hu2 : (2:ℤ) • u ≠ 0)
    (ht3 : (3:ℤ) • t ≠ 0) (hu3 : (3:ℤ) • u ≠ 0) (same : t=u ∨ t= -u) :
    Applicable t u 3 3 := by
  have axes {x : A} (one : x ≠ 0) (two : (2:ℤ) • x ≠ 0) (three : (3:ℤ) • x ≠ 0) :
      Initial x 3 := by
    intro i lo hi
    by_cases last : i=3
    · simpa [last] using three
    · exact second one two i lo (by omega)
  exact equal_laps (axes ht ht2 ht3) (axes hu hu2 hu3) same

#print axioms one_one
#print axioms one_two
#print axioms equal_two
#print axioms equal_three
end OddWindingGroup
