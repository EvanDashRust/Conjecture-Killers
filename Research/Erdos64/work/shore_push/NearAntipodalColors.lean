import Lean.Elab.Tactic.Omega

namespace Erdos64.NearAntipodalColors

private theorem shift_twice {α : Type} {f : Nat → α} {k : Nat}
    (h : ∀ n, f (n+k) = f n) (n : Nat) : f (n+2*k) = f n := by
  rw [show n+2*k = (n+k)+k by omega, h (n+k), h n]

theorem odd_rim {α : Type} (h : Nat) (f : Nat → α)
    (per : ∀ n, f (n+(2*h+1)) = f n) (diverse : ∃ i j, f i ≠ f j) :
    ∃ i, f (i+h) ≠ f i := by
  apply Classical.byContradiction
  intro never
  have same (n : Nat) : f (n+h) = f n :=
    Classical.byContradiction (fun bad => never ⟨n,bad⟩)
  have step (n : Nat) : f (n+1) = f n := by
    rw [← shift_twice same (n+1), show n+1+2*h = n+(2*h+1) by omega, per]
  have constant (n : Nat) : f n = f 0 := by
    induction n with
    | zero => rfl
    | succ n ih => exact (step n).trans ih
  obtain ⟨i,j,ne⟩ := diverse
  exact ne ((constant i).trans (constant j).symm)

theorem even_rim {α : Type} (h : Nat) (f : Nat → α)
    (per : ∀ n, f (n+(2*h+2)) = f n)
    (three : ∀ a b : α, ∃ i, f i ≠ a ∧ f i ≠ b) : ∃ i, f (i+h) ≠ f i := by
  apply Classical.byContradiction
  intro never
  have same (n : Nat) : f (n+h) = f n :=
    Classical.byContradiction (fun bad => never ⟨n,bad⟩)
  have step (n : Nat) : f (n+2) = f n := by
    rw [← shift_twice same (n+2), show n+2+2*h = n+(2*h+2) by omega, per]
  have pair (n : Nat) : f n = f 0 ∨ f n = f 1 := by
    induction n using Nat.strongRecOn with
    | ind n ih =>
      cases n with
      | zero => exact Or.inl rfl
      | succ n =>
        cases n with
        | zero => exact Or.inr rfl
        | succ n => exact (step n).symm ▸ ih n (by omega)
  obtain ⟨i,ne0,ne1⟩ := three (f 0) (f 1)
  exact (pair i).elim ne0 ne1

/-- At a contact used by two connectors in turn, at least one new turn is good. -/
theorem colored_contact {α : Type} {left right : α} (good : left ≠ right)
    (connector : α) : connector ≠ left ∨ connector ≠ right := by
  by_cases h : connector = left
  · exact Or.inr (h ▸ good)
  · exact Or.inl h

end Erdos64.NearAntipodalColors

#print axioms Erdos64.NearAntipodalColors.odd_rim
#print axioms Erdos64.NearAntipodalColors.even_rim
#print axioms Erdos64.NearAntipodalColors.colored_contact
