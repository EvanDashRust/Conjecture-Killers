import Lean

-- The final real/integer constants can be rounded upwards before this lemma.
-- Large pieces each cost at least B vertices, and each needs at most two marks.
theorem leaf_mark_absorption
    (n z k a C B large : Nat)
    (hb : 4 * C ≤ B)
    (hlarge : B * large ≤ n)
    (hmark : z ≤ a + 2 * large)
    (hlinear : n ≤ C * (1 + k + z)) :
    n ≤ 2 * (C * (1 + k + a)) := by
  have hcharge : 4 * (C * large) ≤ n := by
    calc
      4 * (C * large) = (4 * C) * large := (Nat.mul_assoc _ _ _).symm
      _ ≤ B * large := Nat.mul_le_mul_right _ hb
      _ ≤ n := hlarge
  have hmono : C * (1 + k + z) ≤ C * (1 + k + (a + 2 * large)) :=
    Nat.mul_le_mul_left C (by omega)
  have hexpand : C * (1 + k + (a + 2 * large)) =
      C * (1 + k + a) + 2 * (C * large) := by
    rw [← Nat.add_assoc, Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm C 2, Nat.mul_assoc]
  omega

theorem counted_small_marks
    (z k D L small exceptional large : Nat)
    (hs : small ≤ 2 * (D * (k * L)))
    (he : exceptional ≤ 2)
    (hz : z ≤ 5 + 2 * (small + exceptional + large)) :
    z ≤ 9 + 4 * (D * (k * L)) + 2 * large := by omega

-- With no internal repeated hub labels, folding adds one site. If the
-- leaf gate has only one edge it can be deleted, charging at most one
-- interior site. The folded hub itself may contribute at most one.
theorem fold_deficit (hub gate inside : Nat)
    (hh : 2 ≤ hub) (hg : 1 ≤ gate)
    (hi : inside ≤ (if gate = 1 then 1 else 0)) :
    (3 - hub) + (if gate = 1 then 0 else 3 - gate) + inside ≤ 2 := by
  split at hi <;> rename_i hg1 <;> simp [hg1] <;> omega

#print axioms leaf_mark_absorption
#print axioms counted_small_marks
#print axioms fold_deficit

theorem damaged_marks
    (Z z small exceptional large D k L : Nat)
    (hs : small ≤ 2 * (D * (k * L)))
    (hz : Z ≤ z + 3 + 2 * (small + exceptional + large + z)) :
    Z ≤ 3 + 3*z + 4*(D*(k*L)) + 2*exceptional + 2*large := by omega

#print axioms damaged_marks
