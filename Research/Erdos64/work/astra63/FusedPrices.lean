import Std

/-!
Numerical part of the proof with fused triangle and pentagon pieces.
The caller supplies a filled interval and the true site counts.
-/
namespace Erdos64.Fused

def Power (D : Nat) := ∃ j : Nat, D = 2^j

def Gap (L U : Nat) := ∀ D, Power D → D < L ∨ U < D

def Miss (h a b e g : Nat) :=
  Gap (2*h+e+b) (4*h+(h-2*a)+3*e+2*g-b)

theorem nextPower (x : Nat) (pos : 0 < x) :
    ∃ d : Nat, Power d ∧ x ≤ d ∧ d ≤ 2*x := by
  induction x with
  | zero => omega
  | succ x ih =>
    by_cases hx : x = 0
    · exact ⟨1, ⟨0, rfl⟩, by omega, by omega⟩
    obtain ⟨d, ⟨j, hd⟩, _, _⟩ := ih (by omega)
    by_cases eq : d = x
    · exact ⟨2*d, ⟨j+1, by rw [Nat.pow_succ, ← hd, Nat.mul_comm]⟩, by omega, by omega⟩
    exact ⟨d, ⟨j, hd⟩, by omega, by omega⟩

theorem bracket {L U : Nat} (h : 2 ≤ L) (no : Gap L U) :
    ∃ p, Power p ∧ p < L ∧ U < 2*p := by
  obtain ⟨d, pd, hd, hi⟩ := nextPower (L-1) (by omega)
  by_cases eq : d = L-1
  · have twice : Power (2*d) := by
      obtain ⟨j, w⟩ := pd
      exact ⟨j+1, by rw [Nat.pow_succ, ← w, Nat.mul_comm]⟩
    have := no (2*d) twice
    exact ⟨d, pd, by omega, by omega⟩
  have := no d pd
  obtain ⟨j, w⟩ := pd
  cases j with
  | zero => simp at w; omega
  | succ j =>
    rw [Nat.pow_succ] at w
    exact ⟨2^j, ⟨j, rfl⟩, by omega, by omega⟩

theorem multipleFour {p : Nat} (power : Power p) (big : p ≥ 4) :
    ∃ k, p = 4*k := by
  obtain ⟨j, w⟩ := power
  cases j with
  | zero => simp at w; omega
  | succ i =>
    cases i with
    | zero => change p = 2 at w; omega
    | succ t =>
      rw [Nat.pow_succ, Nat.pow_succ] at w
      exact ⟨2^t, by omega⟩

theorem margin {h a b e g : Nat} (len : h ≥ 3)
    (miss : Miss h a b e g) : (h-2*a)+e+2*g+2 < 3*b := by
  unfold Miss at miss
  obtain ⟨_, _, _, _⟩ := bracket (by omega) miss
  omega

theorem oneBad {h a e g : Nat} (len : h ≥ 3) (cap : 2*a ≤ h)
    (miss : Miss h a 1 e g) :
    Power (2*h) ∧ h = 2*a ∧ e = 0 ∧ g = 0 := by
  unfold Miss at miss
  obtain ⟨p, hp, _, _⟩ := bracket (by omega) miss
  rw [show 2*h = p by omega]
  exact ⟨hp, by omega, by omega, by omega⟩

/-- When there is a thin–thin seam, the two-bad exception has just
one such seam and one E. -/
theorem twoBad {h a e g : Nat} (len : h ≥ 3) (thin : 2*a < h)
    (miss : Miss h a 2 e g) :
    Power (2*h+2) ∧ h = 2*a+1 ∧ e = 1 ∧ g = 0 := by
  unfold Miss at miss
  obtain ⟨p, hp, _, _⟩ := bracket (by omega) miss
  obtain ⟨t, _⟩ := multipleFour hp (by omega)
  have : 2*h+2 = p := by omega
  rw [this]
  exact ⟨hp, by omega, by omega, by omega⟩

theorem doubled {D d : Nat} (x : Power D) (y : Power d) (h : d < D) :
    2*d ≤ D := by
  obtain ⟨p, rfl⟩ := x
  obtain ⟨q, rfl⟩ := y
  have lt : q < p := by
    apply Classical.byContradiction
    intro ge
    have := Nat.pow_le_pow_right (show 0 < 2 by decide) (show p ≤ q by omega)
    omega
  have := Nat.pow_le_pow_right (show 0 < 2 by decide) (show q+1 ≤ p by omega)
  rw [Nat.pow_succ] at this
  omega

/-- Intervals for the triangle-ending middle cycle after a Z suffix. -/
theorem middleZ {D d h a b e g : Nat}
    (big : Power D) (small : Power d) (lt : d < D) (floor : d ≥ 8)
    (price : 2*h+e = D-d+3) (turns : b ≤ 3)
    (miss : Miss h a b e g) : False := by
  have := doubled big small lt
  have := miss D big
  omega

/-- Intervals for two alternating misses at a terminal triangle. -/
theorem middleAlt {D d h a b e g : Nat}
    (big : Power D) (small : Power d) (lt : d < D) (floor : d ≥ 8)
    (price : 2*h+e = D-d+4) (turns : b ≤ 2)
    (miss : Miss h a b e g) : False := by
  have := doubled big small lt
  have := miss D big
  omega

#print axioms bracket
#print axioms margin
#print axioms oneBad
#print axioms twoBad
#print axioms middleZ
#print axioms middleAlt

end Erdos64.Fused
