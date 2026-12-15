import Std

namespace PhysicalThetaPrices

/-- A dyadic of size at least two below a positive integer. -/
private theorem bracket (n : Nat) : ∃ k : Nat, 2^k ≤ n+1 ∧ n+1 < 2^(k+1) := by
  induction n with
  | zero => exact ⟨0, by decide, by decide⟩
  | succ n ih =>
    obtain ⟨k, lo, hi⟩ := ih
    by_cases small : n+2 < 2^(k+1)
    · exact ⟨k, by omega, small⟩
    · have eqn : 2^(k+1) = n+2 := by omega
      refine ⟨k+1, by omega, ?_⟩
      rw [Nat.pow_succ, eqn]
      omega

/-- Missing a dyadic on a nearly doubled physical interval pins its left end. -/
theorem pinned {a b : Nat} (low : 4 ≤ a) (wide : 2*a ≤ b+4)
    (miss : ∀ k : Nat, 2 ≤ k → a ≤ 2^k → 2^k ≤ b → False) :
    ∃ k : Nat, a = 2^k + 1 := by
  by_cases small : a=4
  · subst a
    exact False.elim (miss 2 (by decide) (by decide) (by change 4 ≤ b; omega))
  obtain ⟨k, lo, hi⟩ := bracket (a-2)
  have hpred : a-2+1 = a-1 := by omega
  rw [hpred] at lo hi
  have kh : 2 ≤ k+1 := by
    by_cases h : 2 ≤ k+1
    · exact h
    have : k=0 := by omega
    subst k
    simp at hi
    omega
  have above : b < 2^(k+1) := by
    by_cases h : b < 2^(k+1)
    · exact h
    exact False.elim (miss (k+1) kh (by omega) (by omega))
  rw [Nat.pow_succ] at above
  exact ⟨k, by omega⟩

private theorem twice_le_of_pow_lt {i j : Nat} (h : 2^i < 2^j) :
    2*(2^i) ≤ 2^j := by
  have hle : i+1 ≤ j := by
    by_cases hh : i+1 ≤ j
    · exact hh
    have hij : j ≤ i := by omega
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hij
    omega
  have h' := Nat.pow_le_pow_right (by decide : 0 < 2) hle
  rw [Nat.pow_succ] at h'
  omega

/-- Baselines from three positive half-integer arms, in units of one physical
edge. A unique shortest arm rules out three simultaneously pinned baselines. -/
theorem unique_shortest {x y z a b c : Nat}
    (positive : 2 ≤ x) (xy : x < y) (xz : x < z)
    (pa : 2*a=x+y) (pb : 2*b=x+z) (pc : 2*c=y+z)
    (ha : ∃ i : Nat, a=2^i+1) (hb : ∃ j : Nat, b=2^j+1)
    (hc : ∃ k : Nat, c=2^k+1) : False := by
  obtain ⟨i, rfl⟩ := ha
  obtain ⟨j, rfl⟩ := hb
  obtain ⟨k, rfl⟩ := hc
  have ai : 2^i < 2^k := by omega
  have bj : 2^j < 2^k := by omega
  have := twice_le_of_pow_lt ai
  have := twice_le_of_pow_lt bj
  omega

/-- A dyadic lies in one of the three physical cost intervals. -/
theorem theta_interval_hit {x y z a b c A B C : Nat}
    (positive : 2 ≤ x) (xy : x < y) (xz : x < z)
    (pa : 2*a=x+y) (pb : 2*b=x+z) (pc : 2*c=y+z)
    (la : 4 ≤ a) (lb : 4 ≤ b) (lc : 4 ≤ c)
    (wa : 2*a ≤ A+4) (wb : 2*b ≤ B+4) (wc : 2*c ≤ C+4) :
    ∃ k : Nat, 2 ≤ k ∧ ((a ≤ 2^k ∧ 2^k ≤ A) ∨
      (b ≤ 2^k ∧ 2^k ≤ B) ∨ (c ≤ 2^k ∧ 2^k ≤ C)) := by
  classical
  apply Classical.byContradiction
  intro miss
  apply unique_shortest positive xy xz pa pb pc
  · exact pinned la wa (fun k hk lo hi => miss ⟨k, hk, Or.inl ⟨lo,hi⟩⟩)
  · exact pinned lb wb (fun k hk lo hi => miss ⟨k, hk, Or.inr (Or.inl ⟨lo,hi⟩)⟩)
  · exact pinned lc wc (fun k hk lo hi => miss ⟨k, hk, Or.inr (Or.inr ⟨lo,hi⟩)⟩)

end PhysicalThetaPrices
#print axioms PhysicalThetaPrices.pinned
#print axioms PhysicalThetaPrices.unique_shortest

#print axioms PhysicalThetaPrices.theta_interval_hit
