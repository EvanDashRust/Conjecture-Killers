#!/usr/bin/env bash
# Clean single arithmetic only. The graph proofs and finite tests are separate.
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std

namespace Eastern.Review.Short
set_option maxHeartbeats 2500000

theorem clean {t X r C d θ z ν L : Int}
    (signs : 0≤X ∧ 1≤t ∧ 0≤r ∧ r≤2 ∧ 0≤C ∧ 0≤d ∧ d≤2 ∧ 0≤ν ∧ ν≤C ∧ 0≤L)
    (value : t=8*C+4+d-6*r-X)
    (forest : X≤3*ν+2-r)
    (zero : d=0 → ν≤C-1)
    (gap : r≤1+C ∧ 2*(1+C-r)≤t)
    (one : t=1 → θ≤ -X ∧ (L=0 → θ≤ -2-X))
    (two : t=2 → r=2 → θ≤0)
    (six : C=2 → X=6 → r=2 → θ≤2*d-3)
    (promote : C+d-ν≤1 → θ≤2)
    (hole : 0<r → 0<X → C+d-ν≤1 → θ≤1)
    (uniform : θ≤4 ∧ (0<r → 0<X → θ≤3))
    (price : z≤ 2*d+10*C+6-6*r+2*θ) :
    z≤5*t+L := by
  by_cases low : t=1
  · have := one low
    omega
  clear one
  by_cases few : t≤4
  · rcases show r=0 ∨ r=1 ∨ r=2 by omega with hr|hr|hr <;> by_cases dz : d=0 <;> omega
  · omega

theorem previousTotal
    {n e ρ j ε ex ey U F B N L J R : Int}
    (base : 6*(71*n-38*e) ≥ 34*ρ+35*ex+8*ey+34*U+18*F+34*B+34*j)
    (nn : 2*ε ≤ ex ∧ 2*ε ≤ ey ∧ 2*ε ≤ U ∧ 2*ε ≤ B)
    (stars : 2*ε+N+L+J+R ≤ F) :
    3*(71*n-38*e) ≥ 17*ρ+17*j+129*ε+9*(N+L+J+R) := by omega

#print axioms clean
#print axioms previousTotal
end Eastern.Review.Short
LN
