import Std

/-!
Arithmetic of independent length choices on the quotient paths.
The graph, turn lists, contiguity, positions and disjointness are
external hypotheses. Only Std is needed.
-/
namespace Erdos64.Clusters

def Power (D : Nat) := ∃ j : Nat, D = 2^j

def Gap (L U : Nat) := ∀ D, Power D → D < L ∨ U < D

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

theorem enough {L U : Nat} (lo : 2 ≤ L) (slack : 2*L ≤ U+2)
    (gap : Gap L U) : False := by
  obtain ⟨_, _, _, _⟩ := bracket lo gap
  omega

theorem narrow {L U : Nat} (lo : 2 ≤ L) (slack : 2*L ≤ U+4)
    (gap : Gap L U) : Power (L-1) := by
  obtain ⟨p, hp, _, _⟩ := bracket lo gap
  rw [show L-1 = p by omega]
  exact hp

/-- The neutral exception has 3 modulo 4 turns of type r. -/
theorem neutral {r u U : Nat} (slack : 2*(8+3*r+4*u) ≤ U+3)
    (gap : Gap (8+3*r+4*u) U) : r % 4 = 3 := by
  have hp := narrow (by omega) (by omega) gap
  obtain ⟨_, _⟩ := multipleFour hp (by omega)
  omega

/-- More than one old diagonal on a good closure. -/
theorem goodMany {r L U : Nat} (old : 2 ≤ r) (lo : 2 ≤ L)
    (charge : 2*L + 3*(r-1) + 1 ≤ U + 2*r + 2)
    (gap : Gap L U) : False := enough lo (by omega) gap

/-- A diagonal exit landing before the last old diagonal.
The terminal increase includes the positive turns before the exit. -/
theorem badOld {r L U pos : Nat} (old : 1 ≤ r) (lo : 2 ≤ L)
    (supply : 3*r ≤ pos) (charge : 2*L + pos ≤ U + 2*r + 4)
    (gap : Gap L U) : r = 1 ∧ pos = 3 ∧ Power (L-1) := by
  have hp := narrow lo (by omega) gap
  by_cases ok : 2*L ≤ U+2
  · exact (enough lo ok gap).elim
  exact ⟨by omega, by omega, hp⟩

theorem shortcut {N L U l u : Nat} (oldL : L = 16+N)
    (slack : 2*L ≤ U+3) (gap : Gap L U)
    (first : l ≤ 12+N) (last : 19+2*N ≤ u)
    (second : Gap l u) : False := by
  have hp := narrow (by omega) (by omega) gap
  have := second _ hp
  omega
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

theorem lastChain {N d k L U l u : Nat}
    (weight : 3 ≤ N) (sites : d ≤ 1)
    (oldL : L = 6+2*d+N) (oldCost : 2*L ≤ U+4) (original : Gap L U)
    (newL : 2 ≤ l ∧ l ≤ N+2*k+10)
    (newU : 2*N+5*k+12 ≤ u)
    (shortest : k = 0 → d = 1 → 2*N+14 ≤ u)
    (noFive : d = 0 → k ≠ 2)
    (newCost : 2*l+k ≤ u+7)
    (rerouted : Gap l u) : False := by
  have h : Power (5+2*d+N) := by
    have := narrow (by omega) oldCost original
    rw [show 5+2*d+N = L-1 by omega]
    exact this
  by_cases huge : k ≥ 5
  · exact enough newL.1 (by omega) rerouted
  have hp : Power (2*(5+2*d+N)) := by
    obtain ⟨j, heq⟩ := h
    exact ⟨j+1, by rw [Nat.pow_succ, ← heq, Nat.mul_comm]⟩
  have tooLow := rerouted _ hp
  by_cases high : 8 < 5+2*d+N
  · have := doubled (d := 8) h ⟨3, rfl⟩ high
    omega
  have := rerouted 32 ⟨5, rfl⟩
  omega

#print axioms enough
#print axioms narrow
#print axioms neutral
#print axioms goodMany
#print axioms badOld
#print axioms shortcut
#print axioms lastChain

end Erdos64.Clusters
