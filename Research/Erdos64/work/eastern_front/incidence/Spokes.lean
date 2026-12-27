import Std

/-! Arithmetic certificates corresponding to Spokes.md.
The graph facts are hypotheses. No graph formalization is claimed here. -/

namespace Eastern.Incidence

/-- Local slack at an L₀ vertex pays for the touching paths' used L₂ sites. -/
theorem usedTouching {m m₁ u slack : Nat}
    (load : m ≤ 3) (_ones : m₁ ≤ m)
    (balance : slack + 2*m = 3 + 3*(if m ≥ 2 then 1 else 0) + m₁)
    (used : u + m ≤ 3 + (if m ≥ 2 then m₁ else 0)) :
    u ≤ 2*slack := by
  split at balance <;> split at used <;> omega

/-- A double witness has two units of slack, minus one for a zero remainder,
    minus one for an exceptional case. In the 22/11 case star combines
    the added spoke (remainder two) or the exceptional flag (remainder one). -/
theorem witness {i j f g star : Nat} {positive : Bool}
    (hi : i ≤ 2) (hj : j ≤ 2)
    (hiF : f ≤ if i = 0 then 1 else 0)
    (hjF : g ≤ if positive then (if j = 0 then 1 else 0) else 2-j)
    (hstar : ((i = 2 ∧ j = 0) ∨ (positive = true ∧ i = 0 ∧ j = 2)) → 1 ≤ star) :
    1 + (if positive then 1 else 0) ≤
      (2 - (i+j)) + (2 - (f+g)) + star := by
  cases positive <;> simp_all <;> split at hiF <;> try split at hjF
  all_goals omega

/-- The summation at (6), with one row for each color class.
    The variables loᵢ count vertices of E₀ degree below two. -/
theorem colors {x U y δ d₁ d₂ d₃ lo₁ lo₂ lo₃ : Nat}
    (row₁ : d₁ ≤ y + lo₁) (row₂ : d₂ ≤ y + lo₂) (row₃ : d₃ ≤ y + lo₃)
    (deficit : lo₁ + lo₂ + lo₃ ≤ x + U)
    (sumδ : δ = d₁ + d₂ + d₃) :
    δ ≤ x + U + 3*y := by omega

/-- The lossless spoke replacement at (7), including every missing spoke. -/
theorem short {s y hits deficit : Nat}
    (cost : s ≤ hits + deficit) (gain : hits + deficit ≤ y) :
    s ≤ y := by omega

/-- The final accounting, with the graph estimates as hypotheses.
    An additive inequality is retained alongside the homogeneous one. -/
theorem density
    {n e h a b p x y J j z w₁ w₂ c r B h' y' t U δ S₂ g α f : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (_hE : b + x = 2*h) (hF : p + y = 2*h)
    (pack : n+j+z = h+4*a+3*p+2*J)
    (assignment : J+r+B = h+w₂)
    (double₁ : 2*w₂ ≤ x+2*y)
    (double₂ : w₁+2*w₂ ≤ x+y+c)
    (remaining : h = h'+c)
    (repack : y'+c ≤ y+j+B)
    (used : U ≤ 2*(w₁+w₂+B)+2*z)
    (owners : h' = t+r)
    (low : δ ≤ x+U+3*y')
    (shortest : S₂ ≤ y')
    (third : α ≤ 4*r+g+S₂+B)
    (exterior : f+2*h'+g ≤ 2*t+x+2*r+α)
    (sumdeg : 3*t+y' ≤ 2*h'+f+δ) :
    122*e + 5*a + 35*x + 2*y + 4*B + 2*j + 6*z ≤ 230*n ∧ 61*e ≤ 115*n := by
  have hf : f ≤ x+4*r+y'+B := by omega
  have hh' : h' ≤ x+7*r+δ+B := by omega
  have hh : h+2*w₂ ≤ 4*x+7*r+6*B+2*z+5*y+3*j := by omega
  have sharpened : 122*e + 5*a + 35*x + 2*y + 4*B + 2*j + 6*z ≤ 230*n := by omega
  exact ⟨sharpened, by omega⟩

end Eastern.Incidence

#print axioms Eastern.Incidence.usedTouching
#print axioms Eastern.Incidence.witness
#print axioms Eastern.Incidence.colors
#print axioms Eastern.Incidence.short
#print axioms Eastern.Incidence.density

namespace Eastern.Incidence

/-- The second deletion in Section 5, including (9) and (10). -/
theorem bothEnds
    {n e h a p x y J j z w₁ w₂ c r B h' y' t U S₂ g α f m d k I y'' δ'' : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (hF : p + y = 2*h)
    (pack : n+j+z = h+4*a+3*p+2*J)
    (assignment : J+r+B = h+w₂)
    (double₁ : 2*w₂ ≤ x+2*y)
    (double₂ : w₁+2*w₂ ≤ x+y+c)
    (remaining : h = h'+c)
    (repack : y'+c ≤ y+j+B)
    (used : U ≤ 2*(w₁+w₂+B)+2*z)
    (owners : h' = t+r)
    (shortest : S₂ ≤ y')
    (third : α ≤ 2*r+g+S₂+B+m)
    (exterior : f+2*h'+g+k ≤ 2*t+x+2*r+α)
    (shortCost : m ≤ d+k+I)
    (added : y''+d ≤ y')
    (low : δ'' ≤ x+U+d+3*y'')
    (sumdeg : 3*t+y''+I ≤ 2*h'+f+δ'') :
    26*e + a + 7*x + r + z ≤ 49*n := by
  have hf : f+k ≤ x+2*r+y'+B+m := by omega
  have hh' : h' ≤ 2*x+5*r+U+3*y'+B := by omega
  have hh : h+2*w₂ ≤ 4*x+5*r+6*B+2*z+5*y+3*j := by omega
  omega
end Eastern.Incidence
#print axioms Eastern.Incidence.bothEnds
