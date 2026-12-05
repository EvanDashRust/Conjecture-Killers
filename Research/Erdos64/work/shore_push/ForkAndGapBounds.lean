import Lean.Elab.Tactic.Omega

namespace Erdos64Shore

/-- Minima and maxima here are physical arm lengths including their joins. -/
theorem diamond_metrics (a b c e w A B C E : Int)
    (hw : 1 ≤ w) (hA : 2*a-1 ≤ A) (hB : 2*b-1 ≤ B)
    (hC : 2*c-1 ≤ C) (hE : 2*e-1 ≤ E)
    (h₁ : A+w+E ≤ 2*(a+c)) (h₂ : A+w+E ≤ 2*(b+e))
    (h₃ : B+w+C ≤ 2*(a+c)) (h₄ : B+w+C ≤ 2*(b+e)) :
    w ≤ 2 ∧ a=b ∧ c=e ∧
      (A-2*a+1)+(E-2*e+1) ≤ 1 ∧ (B-2*b+1)+(C-2*c+1) ≤ 1 := by
  omega

/-- The predicate is the set of sums of two physical arm lengths on one side.
The index is true only for a type-I side. -/
inductive SidePhase (D : Nat) (S : Nat → Prop) : Bool → Prop where
  | first (low : S (2*D)) (plus : S (2*D+2)) (high : S (4*D-2)) :
      SidePhase D S true
  | second (low : S (2*D)) (plus : S (2*D+2)) (high : S (4*D)) :
      SidePhase D S false
  | third (low : S (2*D+2)) (near : S (4*D+2)) (highChoice : S (4*D)) :
      SidePhase D S false

def Reaches (S T : Nat → Prop) (n : Nat) := ∃ a b, S a ∧ T b ∧ a+b=n

theorem equal_scale {D : Nat} (hd : D≥4) {S T : Nat → Prop} {i j : Bool}
    (a : SidePhase D S i) (b : SidePhase D T j) (tight : i=true ∨ j=true) :
    Reaches S T (4*D) ∨ Reaches S T (8*D) := by
  cases a <;> cases b <;> try simp at tight
  case first.first l p h l' p' h' => exact Or.inl ⟨_, _, l, l', by omega⟩
  case first.second l p h l' p' h' => exact Or.inl ⟨_, _, l, l', by omega⟩
  case second.first l p h l' p' h' => exact Or.inl ⟨_, _, l, l', by omega⟩
  case first.third l p h l' n' h' => exact Or.inr ⟨_, _, h, n', by omega⟩
  case third.first l n h l' p' h' => exact Or.inr ⟨_, _, n, h', by omega⟩

theorem adjacent_scale {D : Nat} (hd : D≥4) {S T : Nat → Prop} {i j : Bool}
    (a : SidePhase D S i) (b : SidePhase (2*D) T j) (tight : i=true ∨ j=true) :
    Reaches S T (8*D) := by
  cases a <;> cases b <;> try simp at tight
  case first.first l p h l' p' h' => exact ⟨_, _, h, p', by omega⟩
  case first.second l p h l' p' h' => exact ⟨_, _, h, p', by omega⟩
  case first.third l p h l' n' h' => exact ⟨_, _, h, l', by omega⟩
  case second.first l p h l' p' h' => exact ⟨_, _, h, l', by omega⟩
  case third.first l n h l' p' h' => exact ⟨_, _, h, l', by omega⟩

/-- Doubled accounting uses only integers, including half-unit block excesses. -/
theorem mixed_rung_count (rungs excess clean leaks : Int)
    (budget : excess+2*clean ≤ 2*leaks+2)
    (hclean : clean ≥ 0)
    (count : 2*rungs ≤ 13*excess+2+2*clean+2*leaks) :
    rungs ≤ 14*(leaks+1) := by omega

end Erdos64Shore

#print axioms Erdos64Shore.diamond_metrics
#print axioms Erdos64Shore.equal_scale
#print axioms Erdos64Shore.adjacent_scale
#print axioms Erdos64Shore.mixed_rung_count
