import Std

/-!
Two corrections at separated ranks. The inner grid has any integer
price in [lo,hi] of a prescribed residue. Every other option is
independent. This verifies the residue calculation, not the paths.
-/
namespace Erdos64.NeutralResidues

/-- A lower price and two genuine, noncongruent changes at
distinct ranks. We only need neither, the first, or both. -/
def Pick (i j s : Int) : Prop := s = 0 ∨ s = i ∨ s = i+j

theorem three (i j d : Int) (hi : i % 3 ≠ 0)
    (hj : i % 3 = j % 3) :
    ∃ s, Pick i j s ∧ (d-s) % 3 = 0 := by
  by_cases h : d % 3 = 0
  · exact ⟨0, Or.inl rfl, by omega⟩
  by_cases h' : d % 3 = i % 3
  · exact ⟨i, Or.inr (Or.inl rfl), by omega⟩
  refine ⟨i+j, Or.inr (Or.inr rfl), ?_⟩
  have cases : (i%3 = 1 ∧ d%3 = 2) ∨ (i%3 = 2 ∧ d%3 = 1) := by omega
  rw [Int.sub_emod, Int.add_emod, ← hj]
  rcases cases with ⟨e,h₀⟩ | ⟨e,h₀⟩ <;> rw [e,h₀] <;> decide

theorem four (i j d : Int) (hi : i % 4 ≠ 0)
    (hj : i % 4 = j % 4) (hd : d % 2 = 0) :
    ∃ s, Pick i j s ∧ (d-s) % 4 = 0 := by
  by_cases h : d % 4 = 0
  · exact ⟨0, Or.inl rfl, by omega⟩
  by_cases h' : d % 4 = i % 4
  · exact ⟨i, Or.inr (Or.inl rfl), by omega⟩
  refine ⟨i+j, Or.inr (Or.inr rfl), ?_⟩
  have target : d%4 = 2 := by omega
  have cases : i%4 = 1 ∨ i%4 = 3 := by omega
  rw [Int.sub_emod, Int.add_emod, ← hj, target]
  rcases cases with h₀ | h₀ <;> rw [h₀] <;> decide

theorem exact_return (G : Int → Prop) (f lo hi r i j b n : Int)
    (grid : ∀ z, lo ≤ z → z ≤ hi → (z-r) % f = 0 → G z)
    (var : f = 3 ∨ f = 4)
    (pi : 0 ≤ i) (pj : 0 ≤ j) (di : i % f ≠ 0) (same : i % f = j % f)
    (left : lo+i+j+b ≤ n) (right : n ≤ hi+b)
    (par : f = 4 → n % 2 = (r+b) % 2) :
    ∃ z s, G z ∧ Pick i j s ∧ z+s+b = n := by
  have adj : ∃ s, Pick i j s ∧ (n-b-r-s) % f = 0 := by
    rcases var with h | h
    · subst f
      exact three i j _ di same
    · subst f
      exact four i j _ di same (by have := par rfl; omega)
  obtain ⟨s, hs, dv⟩ := adj
  have bounds : 0 ≤ s ∧ s ≤ i+j := by
    unfold Pick at hs
    omega
  have eq : n-b-s-r = n-b-r-s := by omega
  exact ⟨n-b-s,s,grid _ (by omega) (by omega) (by rw [eq]; exact dv),hs,by omega⟩

end Erdos64.NeutralResidues

#print axioms Erdos64.NeutralResidues.three
#print axioms Erdos64.NeutralResidues.four
#print axioms Erdos64.NeutralResidues.exact_return
