import Std

/- Arithmetic of lifts of a simple cycle through vertex-disjoint heptagons.
   At a heptagon whose attachment points have cyclic distance 1, 2, or 3,
   the two arc lengths, including the outgoing link, are respectively
   {2,7}, {3,6}, and {4,5}. -/
namespace SevenCycleLift

def Residue (m : Nat) : Prop := m % 15 = 1 ∨ m % 15 = 2 ∨ m % 15 = 4 ∨ m % 15 = 8

def Exceptional (a b c : Nat) : Prop :=
  (a = 0 ∧ c = 0) ∨
    ((a+b+c) % 3 = 1 ∧ ((b = 0 ∧ c = 2) ∨ (b = 1 ∧ c = 0))) ∨
    ((a+b+c) % 3 = 2 ∧ ((b = 2 ∧ c = 0) ∨ (b = 0 ∧ c = 1)))

def Four (a b c : Nat) : Prop :=
  ∃ i : Fin (a+1), ∃ j : Fin (b+1),
    5*i.val + 3*j.val ≤ 2*a+b ∧ 2*a+b ≤ 5*i.val + 3*j.val+c

def Reaches (a b c : Nat) : Prop := (b = 0 ∧ c = 0) ∨ Four a b c

instance (m : Nat) : Decidable (Residue m) := by unfold Residue; infer_instance
instance (a b c : Nat) : Decidable (Exceptional a b c) := by unfold Exceptional; infer_instance
instance (a b c : Nat) : Decidable (Four a b c) := by unfold Four; infer_instance
instance (a b c : Nat) : Decidable (Reaches a b c) := by unfold Reaches; infer_instance

set_option maxRecDepth 20000 in
set_option maxHeartbeats 8000000 in
private theorem small : ∀ a b c : Fin 18, 4 ≤ a.val+b.val+c.val →
    Residue (a.val+b.val+c.val) → ¬ Exceptional a.val b.val c.val →
    Reaches a.val b.val c.val := by decide +kernel

private theorem addA (a b c : Nat) (hr : Reaches a b c) : Reaches (a+15) b c := by
  rcases hr with h | ⟨i,j,h₁,h₂⟩
  · exact Or.inl h
  · exact Or.inr ⟨⟨i.val+6, by have := i.isLt; omega⟩, j, by dsimp; omega, by dsimp; omega⟩

private theorem addB (a b c : Nat) (hb : 3 ≤ b) (hr : Reaches a b c) : Reaches a (b+15) c := by
  rcases hr with h | ⟨i,j,h₁,h₂⟩
  · omega
  · exact Or.inr ⟨i, ⟨j.val+5, by have := j.isLt; omega⟩, by dsimp; omega, by dsimp; omega⟩

private theorem addC (a b c : Nat) (hc : 3 ≤ c) (hr : Reaches a b c) : Reaches a b (c+15) := by
  rcases hr with h | ⟨i,j,h₁,h₂⟩
  · omega
  · exact Or.inr ⟨i, j, h₁, by omega⟩

private theorem forward (a b c : Nat) (hm : 4 ≤ a+b+c) (hp : Residue (a+b+c))
    (he : ¬ Exceptional a b c) : Reaches a b c := by
  by_cases ha : 18 ≤ a
  · obtain ⟨x,rfl⟩ : ∃ x, a = x+15 := ⟨a-15, by omega⟩
    apply addA
    apply forward
    · unfold Residue at hp; omega
    · unfold Residue at *; omega
    · unfold Exceptional at *; omega
  by_cases hb : 18 ≤ b
  · obtain ⟨x,rfl⟩ : ∃ x, b = x+15 := ⟨b-15, by omega⟩
    apply addB _ _ _ (by omega)
    apply forward
    · unfold Residue at hp; omega
    · unfold Residue at *; omega
    · unfold Exceptional at *; omega
  by_cases hc : 18 ≤ c
  · obtain ⟨x,rfl⟩ : ∃ x, c = x+15 := ⟨c-15, by omega⟩
    apply addC _ _ _ (by omega)
    apply forward
    · unfold Residue at hp; omega
    · unfold Residue at *; omega
    · unfold Exceptional at *; omega
  exact small ⟨a, by omega⟩ ⟨b, by omega⟩ ⟨c, by omega⟩ hm hp he
termination_by a+b+c
decreasing_by all_goals omega

private theorem backward (a b c : Nat) (hm : 4 ≤ a+b+c) (hp : Residue (a+b+c))
    (hr : Reaches a b c) : ¬ Exceptional a b c := by
  unfold Residue at hp
  unfold Exceptional
  rcases hr with ⟨rfl,rfl⟩ | ⟨i, j, h₁, h₂⟩
  · omega
  · have hi := i.isLt
    have hj := j.isLt
    intro he
    rcases he with ⟨rfl,rfl⟩ | ⟨h,h'|h'⟩ | ⟨h,h'|h'⟩
    all_goals try rcases h' with ⟨rfl,rfl⟩
    all_goals omega

theorem classify (a b c : Nat) (hm : 4 ≤ a+b+c) (hp : Residue (a+b+c)) :
    Reaches a b c ↔ ¬ Exceptional a b c :=
  ⟨backward a b c hm hp, forward a b c hm hp⟩

theorem pow_residue (k : Nat) : Residue (2^k) := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ]
    unfold Residue at *
    omega

def LiftLength (a b c n : Nat) : Prop :=
  ∃ i j h : Nat, i ≤ a ∧ j ≤ b ∧ h ≤ c ∧ n = 2*a+3*b+4*c+5*i+3*j+h

theorem reaches_iff (a b c : Nat) : Reaches a b c ↔
    LiftLength a b c (2*(a+b+c)) ∨ LiftLength a b c (4*(a+b+c)) := by
  constructor
  · intro hr
    rcases hr with ⟨rfl,rfl⟩ | ⟨i,j,h₁,h₂⟩
    · exact Or.inl ⟨0,0,0,by omega,by omega,by omega,by omega⟩
    · exact Or.inr ⟨i.val,j.val,2*a+b-(5*i.val+3*j.val),
        by have := i.isLt; omega, by have := j.isLt; omega, by omega, by omega⟩
  · intro hr
    rcases hr with ⟨i,j,h,hi,hj,hh,he⟩ | ⟨i,j,h,hi,hj,hh,he⟩
    · exact Or.inl ⟨by omega, by omega⟩
    · exact Or.inr ⟨⟨i, by omega⟩, ⟨j, by omega⟩, by dsimp; omega, by dsimp; omega⟩

theorem dyadic_lift (a b c k : Nat) (hk : 2 ≤ k) (hm : a+b+c = 2^k) :
    (LiftLength a b c (2*(2^k)) ∨ LiftLength a b c (4*(2^k))) ↔ ¬ Exceptional a b c := by
  have hp := pow_residue k
  have hm' : 4 ≤ a+b+c := by
    rw [hm]
    exact Nat.pow_le_pow_right (by decide : 0 < 2) hk
  rw [← hm, ← reaches_iff]
  apply classify _ _ _ hm'
  rwa [hm]

end SevenCycleLift
