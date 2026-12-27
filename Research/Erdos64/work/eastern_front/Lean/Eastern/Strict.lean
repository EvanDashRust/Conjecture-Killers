module
public import Std
public import Mathlib.Tactic.Linarith

public section

/-! Arithmetic in StrictGap.md. Local packet choices and the projection
theorem are assumptions here. The aggregate count is independent of the
size of the graph. -/
namespace Eastern.Strict

theorem doubleCap {i j r s : Nat} (hi : i ≤ 2) (hj : j ≤ 2)
    :
    let b := i+j
    let a := (if r ≠ 0 ∧ i < 2 then 1 else 0) + (if s ≠ 0 ∧ j < 2 then 1 else 0)
    let z := if b=2 ∧ ((r=2 ∧ i=2) ∨ (s=2 ∧ j=2)) then 1 else 0
    (2-b)+(b+a-2)+z ≤ 2 := by
  dsimp only
  split <;> split <;> split <;> omega

theorem packets {K k X M f g d : Nat} (cap : d ≤ 2)
    (base : K+k ≤ M+X) (terminal : M ≤ f+2)
    (legs : g ≤ 1 → M ≤ f+1+g)
    (two : d=2 → g ≤ 1 → M ≤ f+g) :
    K+k+d ≤ X+f+g+2 := by omega

theorem positive {K X M f g d : Nat} (cap : d ≤ 2)
    (base : K ≤ M+X) (hole : 0<X → K+1 ≤ M+X)
    (terminal : M ≤ f+2)
    (legs : g ≤ 1 → M ≤ f+1+g)
    (two : d=2 → g ≤ 1 → M ≤ f+g)
    (oneEnd : X=0 → d=1 → g ≤ 1 → K ≤ f+g)
    (bothEnds : X=0 → d=2 → g ≤ 1 → K+1 ≤ f+g)
    (intervals : X=0 → d=2 → g=2 → K ≤ f+1) :
    K+d ≤ X+f+g+1 := by omega

set_option maxHeartbeats 600000 in
theorem density {n e h a x S m w t rho y K k r X F G d A u E D L P : Nat}
    (deg : 2*e+2*h+a+x=4*n)
    (order : n=h+a+S) (hi : m+t=h)
    (groups : 2*t+2*rho=a+x+2*w)
    (pack : S+L=3*K+2*a+2*k+r)
    (base : y+K+k=2*h)
    (charge : A+E=x+y) (saving : 4*u ≤ E) (cap : A ≤ 2*w)
    (mark : X+2*w+2*u ≤ x+d)
    (four : F+2*u ≤ 2*t) (eight : G+2*u ≤ 2*t)
    (cost : K+k+d+r+D = X+F+G+3*m+2*A)
    (second : 2*m+2*A ≤ r+w+2*D+P) (star : P ≤ F) :
    8*e+t+2*rho+2*E+6*u+D+k+L ≤ 15*n ∧
    47*e+11*rho+11*E+5*D+6*(k+L)+44*u ≤ 88*n ∧
    47*e+11*rho+88*u ≤ 88*n := by
  have first : 8*e+t+2*rho+2*E+6*u+D+k+L ≤ 15*n := by linarith
  have hnext : 17*n+2*u ≤ 9*e+7*t+3*rho+3*E+2*D+k+L := by linarith
  have secondBound : 47*e+11*rho+11*E+5*D+6*(k+L)+44*u ≤ 88*n := by linarith only [first, hnext]
  exact ⟨first, secondBound, by omega⟩

end Eastern.Strict
