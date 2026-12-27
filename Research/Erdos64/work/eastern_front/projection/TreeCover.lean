import Std

/-!
Arithmetic certificates for TreeCover.md. The forest construction, path
choices, incidence projection and fourteen words are external inputs.
-/

namespace Eastern.TreeCover

/-- The consequence of the forest hitting set for any given packing bound. -/
theorem forest
    {s X a b c rho cover pack : Nat}
    (rank : b + 2*rho = a + 2*c)
    (coverSize : cover ≤ rho + pack)
    (markedDegree : 2*s ≤ 2*X + b + s + a + 3*cover) :
    s ≤ 2*X + 2*a + 2*c + rho + 3*pack := by omega

/-- Local estimate (3) for single nonclean groups and doubles with D positive. -/
theorem generalGroup
    {K k' r R X f g a d c rho L D delta : Nat}
    (forestBound : 3*K+r+R ≤ 2*X+2*a+2*c+rho+3*(f+2))
    (remainder : L+R = 2*a+2*k')
    (balance : D+K+k'+d+r = 3+2*delta+X+f+g)
    (dual : d ≤ 2) (nonzero : 1 ≤ D)
    (caseSplit : (c=1 ∧ delta=0 ∧ r=0) ∨ (c=2 ∧ r≤1+2*delta)) :
    K + 2*delta + 2 ≤ f+g+7*D+3*c+L+rho := by omega

/-- Double with zero local deficit and positive witness charge. -/
theorem doublePositive {K f g d : Nat} (dual : d ≥ 1)
    (balance : K+d = 2+f+g) :
    K ≤ 1+f+g := by omega

/-- Refined companion bound on a zero-deficit, zero-charge double. -/
theorem companion
    {K k' k₀ f g a R X rho L pack : Nat}
    (forestBound : 3*K+R ≤ 3*k₀+2*X+2*a+2+rho+3*pack)
    (packing : pack+k₀ ≤ f+g)
    (balance : K+k' = X+f+g)
    (remainder : L+R = 2*a+2*k') :
    K ≤ 2+f+g+L+rho := by omega

/-- Local estimate for a single clean group with D positive. -/
theorem clean
    {k r M d X f g D P : Nat}
    (path : 3*k+r ≤ 2*X + 3*M + 2)
    (leg : M ≤ f+g+1) (dual : d ≤ 2)
    (strong : d=2 → M ≤ f+g)
    (residue : r ≤ 2) (costP : P=0 ∨ (P=1 ∧ r=1 ∧ d=2))
    (balance : D+k+d+r = 3+X+f+g)
    (positive : 1 ≤ D) :
    k+P ≤ 1+f+g+4*D := by omega

/-- Single clean groups in the zero-deficit case. The only combinatorial
input in remainder two is the upper bound on the unmarked sites. -/
theorem cleanTight
    {k r d X f g P : Nat}
    (balance : k+d+r = 3+X+f+g)
    (cases : (r=1 ∧ P=1 ∧ d=2 ∧ X=0) ∨ (r=2 ∧ P=0 ∧ X≤d)) :
    k+P ≤ 1+f+g := by omega

/-- The arithmetic of the three global estimates and their combination. -/
theorem finalCount
    {n e q h m t w a x y K k' L rho eps E delta omegaD D P F G X d R gap : Nat}
    (degree : 2*q = 2*h+a+x)
    (edge : e+q = 2*n)
    (value : gap+n = 8*q)
    (owners : m+t = h)
    (rank : a+x+2*w = 2*t+2*rho)
    (base : K+k'+y = 2*h)
    (charge : E+delta = x+y)
    (slack : omegaD+delta = 2*w)
    (size : n+L = h+3*a+3*K+2*k'+R)
    (two : X+2*w+2*eps ≤ x+d)
    (four : F+2*eps ≤ 2*t)
    (eight : G+2*eps ≤ 2*t)
    (cost : D+K+k'+d+R = 3*m+2*delta+X+F+G)
    (remainder : 2*m+2*delta ≤ R+w+2*D+P)
    (tree : K+P+delta ≤ m+F+G+7*D+omegaD+L+rho+w) :
    62*e+13*rho+14*E+7*L+7*k'+58*eps+x ≤ 116*n ∧
    4*n ≤ 31*q ∧ 31*e ≤ 58*n := by
  have first : t+2*rho+2*E+6*eps+D+L+k' ≤ gap := by omega
  have second : q+gap+omegaD ≤ 5*t+3*rho+3*E+2*D+L+k'+P := by omega
  have third : q+x+P+4*eps ≤ 4*t+2*rho+7*D+omegaD+L+E+k' := by omega
  have sum : 2*q+gap+4*eps+x ≤ 9*t+5*rho+4*E+9*D+2*L+2*k' := by omega
  have result : 62*e+13*rho+14*E+7*L+7*k'+58*eps+x ≤ 116*n := by omega
  exact ⟨result, by omega, by omega⟩

end Eastern.TreeCover

#print axioms Eastern.TreeCover.forest
#print axioms Eastern.TreeCover.generalGroup
#print axioms Eastern.TreeCover.doublePositive
#print axioms Eastern.TreeCover.companion
#print axioms Eastern.TreeCover.clean
#print axioms Eastern.TreeCover.cleanTight
#print axioms Eastern.TreeCover.finalCount
