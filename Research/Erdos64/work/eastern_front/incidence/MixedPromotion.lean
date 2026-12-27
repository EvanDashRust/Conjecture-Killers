import Std

/-! Conditional arithmetic for MixedPromotion.md. -/
namespace Eastern.MixedPromotion
set_option maxHeartbeats 500000

theorem owner
    {d C ν g f M θ : Int}
    (cap : f+g = M+C+d-2-ν) (ordinary : M ≤ f+2)
    (promote : f = M-2 → θ = 0) :
    g ≤ d+C-ν ∧ (g = d+C-ν → θ = 0) := by omega

theorem charge
    {z A C d k T a X θ : Int}
    (price : z = -2*a+3*d+14*C+8+8*k+3*θ)
    (blank : A = a+X)
    (value : A = 8*C+4+d+6*k-T) :
    z = 2*T+d-2*C-4*k+2*X+3*θ := by omega

theorem two
    {z A C d k X θ ν p g : Int}
    (signs : 1 ≤ d ∧ d ≤ 2 ∧ 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C)
    (price : z = 4+d-2*C-4*k+2*X+3*θ)
    (blank : A = 8*C+2+d+6*k)
    (exposure : X ≤ 3*ν+2+k)
    (tree : 32*C+34*k ≤ 50+17*d)
    (score : (C = 1 → k = 0 → 3 ≤ p) ∧ (2 ≤ C+k → 5 ≤ p))
    (small : C = 0 → k = 0 ∧ 1 ≤ g)
    (legs : p ≤ g+2 ∧ g ≤ d+C-ν)
    (promote : θ ≤ 4 ∧ (g = d+C-ν → θ = 0))
    (packing : d = 2 → A ≤ 12 → g ≠ 1)
    (intervals : A = 12 → ν ≠ 0) :
    z ≤ 19 := by
  have hc : C = 0 ∨ C = 1 ∨ C = 2 := by omega
  rcases hc with h | h | h
  · have hx := small h
    omega
  · by_cases hk : k = 0
    · have hp := score.1 h hk
      rcases show d = 1 ∨ d = 2 by omega with hd | hd
      · omega
      · have hn := intervals (by omega)
        have hg := packing hd (by omega)
        omega
    · have hp := score.2 (by omega)
      omega
  · have hp := score.2 (by omega)
    omega

theorem three
    {z C d k X θ ν p g : Int}
    (signs : 0 ≤ d ∧ d ≤ 2 ∧ 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C)
    (price : z = 6+d-2*C-4*k+2*X+3*θ)
    (exposure : X ≤ 3*ν+2+k)
    (tree : 32*C+34*k ≤ 57+17*d)
    (score : C = 2 → 4 ≤ p)
    (legs : p ≤ g+2 ∧ g ≤ d+C-ν)
    (promote : θ ≤ 4 ∧ (g = d+C-ν → θ = 0)) :
    z ≤ 28 := by
  by_cases h : C = 2
  · have hp := score h
    omega
  · omega

theorem more
    {z C d k X θ T : Int}
    (signs : d ≤ 2 ∧ 0 ≤ k ∧ 4 ≤ T ∧ θ ≤ 4)
    (price : z = 2*T+d-2*C-4*k+2*X+3*θ)
    (exposure : X ≤ 3*C+2+k)
    (tree : 32*C+34*k ≤ 7*T+36+17*d) :
    2*z ≤ 19*T := by
  by_cases h : T = 4
  · have hc : C ≤ 3 := by omega
    omega
  · omega

end Eastern.MixedPromotion
#print axioms Eastern.MixedPromotion.owner
#print axioms Eastern.MixedPromotion.charge
#print axioms Eastern.MixedPromotion.two
#print axioms Eastern.MixedPromotion.three
#print axioms Eastern.MixedPromotion.more
