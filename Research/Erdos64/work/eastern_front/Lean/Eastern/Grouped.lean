import Std

/-! Exact arithmetic of WholeComponents.md. These theorems work on counts.
The graph and path hypotheses are separate obligations. -/
namespace Eastern.Grouped

/-- Equation (2), with the usual cycle rank of the cubic subgraph. -/
theorem rank {a b h x m w t rho : Nat}
    (components : b+2*rho = a+2*(m+w))
    (high : m+t=h) (proj : x+b=2*h) :
    2*t+2*rho=a+x+2*w := by omega

/-- Check all types of the two assignments at once. Here r=0 includes
    all components meeting the zero layer. -/
theorem doubleCost {i j r s : Nat} (hi : i ≤ 2) (hj : j ≤ 2)
    (hr : r ≤ 2) (hs : s ≤ 2) :
    let b := i+j
    let a := (if r ≠ 0 ∧ i < 2 then 1 else 0) + (if s ≠ 0 ∧ j < 2 then 1 else 0)
    let z := if b=2 ∧ ((r=2 ∧ i=2) ∨ (s=2 ∧ j=2)) then 1 else 0
    r+s ≤ 1+2*((2-b)+(b+a-2)+z) := by
  dsimp only
  split <;> split <;> split <;> omega

/-- Four-edge label losses when a double witness is erased. -/
theorem spokeGain {b a e s : Nat}
    (avoid : e+b+a ≤ 4) (center : s ≠ 0 → b=2) :
    (b+a-2)+s ≤ 2+s-e := by
  by_cases h : s = 0
  · omega
  · have := center h
    omega

/-- The free-or-owner marking bound (6). -/
theorem marks {S b X d D o T m w h t x u : Nat}
    (inc : S+b+X=S+d+o+T)
    (ext : T+2*w ≤ 2*m)
    (proj : o+d+2*u ≤ 2*t+D)
    (hi : h=m+t) (slack : b+x=2*h) :
    X+2*w+2*u ≤ x+D := by omega

/-- Base case of (9). The cost H is bounded without subtracting naturals. -/
theorem localCost {K X M f g d : Nat} (cap : d ≤ 2)
    (basic : K ≤ X+M)
    (f2 : M ≤ f+2)
    (leg0 : g=0 → M ≤ f+1)
    (two : d=2 → g ≤ 1 → M ≤ f+g) :
    2*(K+d) ≤ 2*(X+f+2)+3*g ∧
    (d=0 ∨ 2 ≤ g → 2*(K+d) ≤ 2*(X+f+1)+3*g) := by omega

/-- The only case of (9) needing a protected unmarked site. The other
    hypotheses use the two end triples on an entirely marked path. -/
theorem twoRemainder {K X M f g d : Nat} (cap : d ≤ 2)
    (basic : K ≤ X+M) (hole : 0<X → K+1 ≤ X+M)
    (f2 : M ≤ f+2)
    (leg0 : g=0 → M ≤ f+1)
    (two : d=2 → g ≤ 1 → M ≤ f+g)
    (end1 : X=0 → d=1 → g ≤ 1 → K ≤ f+g)
    (end2 : X=0 → d=2 → g ≤ 1 → K+1 ≤ f+g) :
    2*(K+d) ≤ 2*(X+f+1)+3*g := by omega

/-- Sum using groups, including the rank correction and the 15-unit reserve.
    The local hypothesis is the sum of twice (10). -/
theorem density {n e h a x S m w t rho y K k R X F G D A u : Nat}
    (deg : 2*e+2*h+a+x=4*n)
    (order : n=h+a+S) (hi : m+t=h)
    (groups : 2*t+2*rho=a+x+2*w)
    (pack : S ≤ 3*K+2*a+2*k+R)
    (base : y+K+k=2*h)
    (doubles : A+4*u ≤ x+y)
    (mark : X+2*w+2*u ≤ x+D)
    (four : F+2*u ≤ 2*t) (eight : G+2*u ≤ 2*t)
    (cost : 2*(K+D+R) ≤ 2*(X+F+3*m+2*A)+3*G) :
    8*e+2*rho+15*u ≤ 15*n := by omega

end Eastern.Grouped
