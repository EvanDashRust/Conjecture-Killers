#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std

namespace Eastern.Review.TwoScores

theorem score (A P C d r k z f g V W ℓ : Nat) (T : Int)
    (identity : 3*C+3*d+P+k = 6+2*A+r+3*(f+g))
    (target : T+A+6*r = 8*(C : Int)+4+d+2*z+6*k)
    (free : W ≤ f+g+ℓ) (marked : V ≤ f+g+4) :
    60+6*(z : Int)+10*k+13*A+24*W ≤ 3*T+21*d+24*ℓ+10*r+8*P ∧
    60+6*(z : Int)+10*k+13*A+24*V ≤ 3*T+21*d+96+10*r+8*P := by omega

theorem singles (A C d k : Nat) (T : Int)
    (cap : d ≤ 2) (defT : T+A = 8*(C : Int)+4+d+6*k)
    (large : 4*(A : Int) ≤ 3*T+52+21*d)
    (d0 : d = 0 → A ≤ 12 → 36 ≤ 3*T+22)
    (d1 : d = 1 → A ≤ 18 → 15 ≤ 3*T+15)
    (d2 : d = 2 → A ≤ 22 → 18 ≤ 3*T+22 ∧ (A%2=1 → 18 ≤ 3*T+20)) :
    0 ≤ T := by
  by_cases h : d = 2
  · by_cases ha : A % 2 = 1 <;> omega
  · by_cases h0 : d = 0 <;> omega

theorem twoMixed (d : Nat) (T R : Int)
    (cases : d = 0 ∧ 42 ≤ 3*T+R ∨ d = 1 ∧ 21 ≤ 3*T+R ∨ d = 2 ∧ 24 ≤ 3*T+R)
    (raw : R ≤ 24) (bonus : d = 1 → R ≤ 21) :
    0 ≤ T := by omega

theorem oneMixed (A C d r δ n k ρ : Nat) (T Rm Rc : Int)
    (range : r ≤ 2) (c : r ≤ 1+2*δ)
    (mixed : Rm ≤ 12) (small : A ≥ 5 → Rm ≤ 7)
    (bound : 21+30*(δ : Int)+10*k ≤ 3*T+10*r+Rm+Rc)
    (clean : Rc+15*n ≤ 6+5*(r : Int))
    (clean0 : n = 0 → 0 < r → Rc ≤ 8*(r : Int))
    (cap : d ≤ 2)
    (last : δ = 0 → r = 1 → n = 0 →
      (d ≤ 1 → 35+10*(k : Int) ≤ 3*T+10*r+Rm+Rc) ∧
      (d = 2 → 24+10*(k : Int) ≤ 3*T+10*r+Rm+Rc ∧
       T+A = 8*(C : Int)+2+6*k ∧
       (ρ+C+k = 0 → A ≤ 4 → A ≤ 2))) :
    0 ≤ T+2*ρ := by
  by_cases hd : δ = 0
  · by_cases hr : r = 1
    · by_cases hn : n = 0
      · by_cases ha : A ≥ 5 <;> omega
      · omega
    · omega
  · by_cases hr : r = 2 <;> omega

theorem global (n e q Λ t a x w ρ U F B E D L u ε X d δ : Nat) (S T : Int)
    (count : q+e = 2*n) (gap : Λ+n = 8*q)
    (comp : 2*t+2*ρ = a+x+2*w)
    (cap : x+d = U+2*w+X)
    (id1 : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (id2 : (q : Int)+U+F+B+3*w = 4*(t : Int)+ρ+E+S+δ)
    (sum : T+a+X+2*S+2*δ = 6*(D : Int)+6*u+6*L+d+2*w)
    (localT : 0 ≤ T+2*ρ)
    (hU : 2*ε ≤ U) (hF : 2*ε ≤ F) (hB : 2*ε ≤ B) (hE : 4*ε ≤ E) :
    23*e+5*ρ+43*ε ≤ 43*n := by omega

#print axioms score
#print axioms singles
#print axioms twoMixed
#print axioms oneMixed
#print axioms global
end Eastern.Review.TwoScores
LN
