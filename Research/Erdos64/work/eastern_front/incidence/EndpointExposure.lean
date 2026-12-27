import Std

/-! Conditional arithmetic for EndpointExposure.md. No general graph proof
or computational search is imported by this file. -/
namespace Eastern.Incidence

/-- Exposing the ends of special paths and adding the four contributions.
`pieces` is the number of whole components in a group. -/
theorem exposed
    {N n₀ nPlus nc L P₁ C₀ τ I₂ Z pieces r zSpecial z₀ zPos zClean : Nat}
    (base : n₀+nPlus+nc ≤ N)
    (rem : L = P₁+2*C₀)
    (offers : I₂+Z+2*(n₀+nc) ≤ C₀+2*N)
    (special : zSpecial ≤ Z+C₀+2*τ+I₂+P₁)
    (zero : z₀ ≤ 5*n₀)
    (positive : zPos ≤ 3*nPlus+P₁)
    (clean : zClean+r+2*τ ≤ 3*nc+2*pieces) :
    zSpecial+z₀+zPos+zClean+r ≤ 5*N+2*L+2*pieces := by omega

/-- Local inequality for a double group. H may be negative. -/
theorem localCharge
    {N H X d δ D r L k : Int}
    (base : k ≤ N) (cap : N ≤ 2-H+k) (noDual : d = 0 → N ≤ 1-H+k)
    (mark : 0 ≤ d)
    (exposedBound : X+r ≤ 5*N+2*L+4) (doubleRem : r ≤ 1+2*δ)
    (balance : D = 3+2*δ-r-H) :
    2*(H-1)+2*δ-4+X-d ≤ 4*D+5*k+2*L := by omega

theorem singleCharge
    {N H X d D r L k : Int}
    (base : k ≤ N) (cap : N ≤ 2-H+k)
    (mark : 0 ≤ d) (slack : 0 ≤ D) (extra : 0 ≤ k) (rem : 0 ≤ L)
    (remainder : 0 ≤ r ∧ r ≤ 2)
    (zero : r = 0 → X ≤ 5*N+2*L+2)
    (positive : 0 < r → X+r ≤ 3*N+2)
    (balance : D = 3-r-H)
    (exceptional : D = 0 → r = 1 → X = 0 ∧ d = 2)
    (tight : D = 0 → r = 2 → X ≤ d) :
    2*(H-1)+X-d ≤ 4*D+5*k+2*L := by omega

/-- All group sums are additive to avoid truncated subtraction. -/
theorem endpointDensity
    {n e q Λ h a x t w ρ E U F B D k L m y δ X d f g r ε : Nat}
    (qdef : q+e = 2*n) (gap : Λ+n = 8*q)
    (degree : 2*q = 2*h+a+x) (owners : m+t = h)
    (rank : 2*t+2*ρ = a+x+2*w)
    (vertices : n+3*y+k+L = 7*h+3*a+r)
    (incidences : E+δ = x+y)
    (used : U+X+2*w = x+d)
    (four : F+f = 2*t) (eight : B+g = 2*t)
    (localSum : D+2*h+d+r = 3*m+2*δ+y+X+f+g)
    (transfer : 2*(2*h+d)+2*δ+X ≤
      2*(y+X+f+g+m)+4*w+d+4*D+5*k+2*L)
    (epE : 4*ε ≤ E) (epU : 2*ε ≤ U)
    (epF : 2*ε ≤ F) (epB : 2*ε ≤ B) :
    62*e+14*ρ+114*ε+x+4*D+3*k+6*L ≤ 116*n := by
  have exactGap : Λ = t+2*ρ+2*E+U+F+B+D+k+L := by omega
  have charge : 2*q+U+2*F+2*B+x ≤ 8*t+2*ρ+2*E+4*D+5*k+2*L := by omega
  omega

end Eastern.Incidence
#print axioms Eastern.Incidence.exposed
#print axioms Eastern.Incidence.localCharge
#print axioms Eastern.Incidence.singleCharge
#print axioms Eastern.Incidence.endpointDensity
