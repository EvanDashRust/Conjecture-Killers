#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std

namespace Eastern.Review.Deficit

theorem trim (s m z j l e β : Nat)
    (sites : β+s = 3*m+2+2*z) (reserved : l ≤ 2) (raw : e ≤ β)
    (residual : s+2*e+3*j ≤ 3*m+2+2*z+l) :
    j+e ≤ β := by omega

theorem exposure (N C T J X u c P r E τ p i₁ i₂ offer : Nat)
    (cost : X+J+r+2*τ ≤ 3*T+offer+p+P+2*c)
    (budget : T+offer+u+i₂ ≤ N+E+J)
    (finite : T ≤ N) (pend : p+u ≤ 2*τ+E+i₁+i₂)
    (internal : i₁ ≤ P) (reserved : N ≤ C+u) :
    X+r ≤ 3*C+2*c+2*P+2*E+u := by omega

theorem chains7 (a Z τ I P E u J W C n T S : Nat)
    (count : a+S ≤ 7*Z+6*τ+8*I+7*P+13*E+u+7*J)
    (saving : 6*T ≤ S+8*W) (active : T ≤ E)
    (pack : Z+I+J+n+W ≤ C+T) :
    a+8*n ≤ 6*τ+8*C+7*P+15*E+u := by omega

theorem chains5 (a Z τ I P E u J W C n T S : Nat)
    (count : a+S ≤ 5*Z+4*τ+6*I+5*P+9*E+u+5*J)
    (saving : 4*T ≤ S+6*W) (active : T ≤ E)
    (pack : Z+I+J+n+W ≤ C+T) :
    a+6*n ≤ 4*τ+6*C+5*P+11*E+u := by omega

theorem single (a X C P E u ρ d : Nat)
    (cost : X ≤ 3*C+2+2*P+2*E+u)
    (chains : a ≤ 6+8*C+7*P+15*E+u)
    (extra : d = 0 → a+8 ≤ 6+8*C+7*P+15*E+u)
    (residual : d = 1 → C+E+u+ρ = 0 → X ≤ 2 ∧ (a = 6 → P = 0 → X < 2)) :
    2*a+3*X ≤ 26*C+14+3*d+20*(P+2*E)+11*u+6*ρ := by omega

theorem both (a X C P E u ρ d δ : Nat)
    (cost : X ≤ 3*C+4+2*P+2*E+u)
    (chains : a ≤ 8+6*C+5*P+11*E+u)
    (extra : d = 0 → a+6 ≤ 8+6*C+5*P+11*E+u)
    (residual : d = 1 → C+P+E+u+ρ+δ = 0 → X = 4 → a ≤ 6) :
    2*a+3*X ≤ 26*C+22+3*d+34*δ+20*(P+2*E)+11*u+6*ρ := by
  by_cases h : C+P+E+u+ρ+δ = 0
  · omega
  · omega

theorem mixed (a X C P E u ρ d δ n r : Nat)
    (cases : r ≤ 2) (charge : r ≤ 1+2*δ) (mark : 1 ≤ C+d)
    (cost : X+r ≤ 3*C+4+2*P+2*E+u)
    (chains : a+6*n ≤ 4+6*C+5*P+11*E+u)
    (extra : δ = 0 → r = 1 → n = 0 →
       X+r+1 ≤ 3*C+4+2*P+2*E+u ∧ (d ≤ 1 → a+6 ≤ 4+6*C+5*P+11*E+u))
    (residual : δ = 0 → r = 1 → n = 0 → 2 ≤ d → E+u+ρ = 0 → C+P ≤ 1 →
       (C = 1 → a < 10) ∧ (P = 1 → a < 9) ∧ (C+P = 0 → 2*a+3*X ≤ 8)) :
    2*a+3*X+20*r ≤ 26*C+22+3*d+34*δ+20*(P+2*E)+11*u+6*ρ := by
  by_cases h : δ = 0
  · by_cases hf : C+P ≤ 1
    · by_cases h1 : C = 1
      · omega
      · by_cases h2 : P = 1 <;> omega
    · omega
  · omega

theorem clean (X d D C w δ : Nat)
    (cases : w ≤ 1) (cost : 2+2*δ+X ≤ 4*D+2*C+4*w+d)
    (residual : w = 1 → D = 0 →
      d = 2 ∧ ((δ = 0 ∧ X ≤ 2) ∨ (δ = 1 ∧ X = 0))) :
    3*X+6+6*δ ≤ 20*D+3*d+6*C+8*w := by omega

theorem global (n e q Λ t a x w ρ U F B E D L u ε X d δ : Nat) (S : Int)
    (count : q+e = 2*n) (gap : Λ+n = 8*q)
    (comp : 2*t+2*ρ = a+x+2*w)
    (cap : x+d = U+2*w+X)
    (id1 : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (id2 : (q : Int)+U+F+B+3*w = 4*(t : Int)+ρ+E+S+δ)
    (sum : 2*(a : Int)+3*X+6*S+6*δ ≤
             20*(D : Int)+11*u+20*L+6*ρ+3*d+8*w)
    (hU : 2*ε ≤ U) (hF : 2*ε ≤ F) (hB : 2*ε ≤ B) (hE : 4*ε ≤ E) :
    154*e+32*ρ+286*ε+x+9*u ≤ 288*n := by omega

#print axioms trim
#print axioms exposure
#print axioms chains7
#print axioms chains5
#print axioms single
#print axioms both
#print axioms mixed
#print axioms clean
#print axioms global
end Eastern.Review.Deficit
LN
