import Std

namespace Erdos64.HexagonTurns

/-- Unit and double increments fill every integral offset up to their sum. -/
theorem increments (a b j : Nat) (ha : 1 ≤ a) (hj : j ≤ a + 2*b) :
    ∃ x y, x ≤ a ∧ y ≤ b ∧ j = x + 2*y := by
  by_cases h : j / 2 ≤ b
  · exact ⟨j % 2, j / 2, by omega, h, by omega⟩
  · exact ⟨j - 2*b, b, by omega, Nat.le_refl b, by omega⟩

theorem dyadic_in_double_interval {l u : Nat} (hl : 4 ≤ l) (hu : 2*l ≤ u) :
    ∃ e : Nat, 2 ≤ e ∧ l ≤ 2^e ∧ 2^e ≤ u := by
  have hn : l ≠ 0 := by omega
  have he : 2 ≤ l.log2 := (Nat.le_log2 hn).2 (by simpa using hl)
  have hlow := Nat.lt_log2_self (n := l)
  have hhigh := Nat.log2_self_le hn
  refine ⟨l.log2+1, by omega, Nat.le_of_lt hlow, ?_⟩
  rw [Nat.pow_succ]
  omega

/-- The k−1 prescribed turns alternate: b of them use the two-edge arc.
The arbitrary closing turn has shortest arc c. Bipartiteness makes l even. -/
theorem scheduled_interval (k b c l u : Nat) (hk : 3 ≤ k)
    (hb : 2*b ≤ k) (hb' : k ≤ 2*b+2) (hc : 1 ≤ c) (hc' : c ≤ 3)
    (hl : l = 2*k+b+c-1) (hu : u = 6*k-(b+c-1)) (parity : l%2=0) :
    ∃ e : Nat, 2 ≤ e ∧ l ≤ 2^e ∧ 2^e ≤ u := by
  by_cases small : k ≤ 6
  · exact ⟨4, by decide, show l ≤ 16 by omega, show 16 ≤ u by omega⟩
  by_cases medium : k ≤ 11
  · exact ⟨5, by decide, show l ≤ 32 by omega, show 32 ≤ u by omega⟩
  exact dyadic_in_double_interval (by omega) (by omega)

/-- When both external edges at the closing hexagon use the same site,
its physical contribution is zero with just one available choice. -/
theorem coincident_interval (k b l u : Nat) (hk : 3 ≤ k)
    (hb : 2*b ≤ k) (hb' : k ≤ 2*b+2)
    (hl : l = 2*k+b-1) (hu : u = 6*k-b-5) (parity : l%2=0) :
    ∃ e : Nat, 2 ≤ e ∧ l ≤ 2^e ∧ 2^e ≤ u := by
  exact dyadic_in_double_interval (by omega) (by omega)

#print axioms increments
#print axioms dyadic_in_double_interval
#print axioms scheduled_interval
#print axioms coincident_interval
end Erdos64.HexagonTurns
