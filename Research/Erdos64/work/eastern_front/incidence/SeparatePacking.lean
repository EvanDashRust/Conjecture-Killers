import Std

/-! Conditional consequences of the separate four- and eight-edge tests. -/
namespace Eastern.SeparatePacking

theorem opposite {x y z t : Bool}
    (xy : x ≠ y) (yz : y ≠ z) (xt : x ≠ t) : z ≠ t := by
  have hxz : x = z := by
    cases x <;> cases y <;> cases z <;> first | rfl | exact False.elim (xy rfl) | exact False.elim (yz rfl)
  rw [← hxz]
  exact xt

theorem cutLoss
    {W W₁ W₂ m m₁ m₂ : Int}
    (combine : W₁+W₂ ≤ W) (cut : m ≤ m₁+m₂+1)
    (surplus : m₁+3 ≤ W₁) (other : m₂ ≤ W₂) :
    m+2 ≤ W := by omega

theorem reduction
    {d A C ν p W M g f m : Int}
    (cases : (d = 1 ∧ A = 12 ∧ C = 1) ∨
             (d = 2 ∧ A = 5 ∧ C = 0) ∨
             (d = 2 ∧ A = 13 ∧ C = 1))
    (bounds : 0 ≤ ν ∧ ν ≤ C)
    (paths : 12 ≤ A → 4 ≤ p) (eight : p ≤ g+2)
    (four : M ≤ f+2 ∧ m ≤ f)
    (first : d = 2 → W = f+g)
    (cost : f+g = M+C+d-2-ν)
    (five : A = 5 → 2 ≤ g)
    (twelve : 12 ≤ A → ν = 0 → f+g ≥ M+d) :
    d = 2 ∧ A ≤ 13 ∧ g = 2 ∧ f = M-2 ∧ W = M ∧ W-m ≥ 2 := by omega

theorem legs
    {j l : Int} (nj : 0 ≤ j) (nl : 0 ≤ l) :
    j + min 2 (max 0 (l-1)) ≤ 2 ↔
    j ≤ 2 ∧ (j = 2 → l ≤ 1) ∧ (j = 1 → l ≤ 2) := by omega

theorem mixedBound
    {T k C V d A : Int}
    (strict : 2 ≤ T) (nonneg : 0 ≤ k) (dual : d ≤ 2)
    (charge : T = 8*C+4+d+6*k-A)
    (allMarked : 4*A+10*k ≤ 3*T+52+21*d)
    (value : V = A-d+2*(1+C+k)) :
    V ≤ 12*T := by
  by_cases h : T = 2
  · have q : C+k ≤ 2 := by omega
    omega
  · omega

end Eastern.SeparatePacking

#print axioms Eastern.SeparatePacking.opposite
#print axioms Eastern.SeparatePacking.cutLoss
#print axioms Eastern.SeparatePacking.reduction
#print axioms Eastern.SeparatePacking.legs
#print axioms Eastern.SeparatePacking.mixedBound
