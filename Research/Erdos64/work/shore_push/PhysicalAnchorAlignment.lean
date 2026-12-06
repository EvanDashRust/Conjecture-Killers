import Lean.Elab.Tactic.Omega

namespace Erdos64.PhysicalAnchorAlignment

/-- Rounding a requested position up by at most B still permits an equal-phase
pair at every large requested separation, with additive error at most 2B+1.
Only observations through time 2(A+B)+1 are used. -/
theorem same_phase_in_band (A B : Nat) (p : Nat → Nat) (phase : Nat → Bool)
    (bounds : ∀ t, t ≤ 2*(A+B)+1 → t ≤ p t ∧ p t ≤ t+B) :
    ∃ i j, i ≤ A+B ∧ j ≤ 2*(A+B)+1 ∧
      p i + A ≤ p j ∧ p j ≤ p i + A + 2*B+1 ∧ phase i = phase j := by
  apply Classical.byContradiction
  intro absent
  have diff {i j : Nat} (hi : i ≤ A+B) (hj : j ≤ 2*(A+B)+1)
      (low : p i + A ≤ p j) (high : p j ≤ p i+A+2*B+1) : phase i ≠ phase j :=
    fun eq ↦ absent ⟨i, j, hi, hj, low, high, eq⟩
  have step (i : Nat) (hi : i < A+B) : phase i = phase (i+1) := by
    let j := i+A+B+1
    have hj : j ≤ 2*(A+B)+1 := by dsimp [j]; omega
    have bi := bounds i (by omega)
    have bn := bounds (i+1) (by omega)
    have bj := bounds j hj
    have d1 : phase i ≠ phase j := diff (by omega) hj (by dsimp [j] at *; omega)
      (by dsimp [j] at *; omega)
    have d2 : phase (i+1) ≠ phase j := diff (by omega) hj (by dsimp [j] at *; omega)
      (by dsimp [j] at *; omega)
    cases h1 : phase i <;> cases h2 : phase (i+1) <;> cases h3 : phase j <;> simp_all
  have chain (i : Nat) (hi : i ≤ A+B) : phase 0 = phase i := by
    induction i with
    | zero => rfl
    | succ i ih => exact (ih (by omega)).trans (step i (by omega))
  have b0 := bounds 0 (by omega)
  have be := bounds (A+B) (by omega)
  exact (diff (i := 0) (j := A+B) (by omega) (by omega) (by omega) (by omega))
    (chain (A+B) (by omega))

#print axioms same_phase_in_band

end Erdos64.PhysicalAnchorAlignment
