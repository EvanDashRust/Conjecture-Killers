#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std
namespace Eastern.Review.Witness

theorem single (A C D d k W : Nat) (T : Int)
    (strict : 1 ≤ T) (cap : d ≤ 2) (mono : 4*(A:Int)+10*k ≤ 3*T+52+21*d)
    (charge : T+A = 8*(C:Int)+4+d+6*k)
    (cost : W ≤ A+2*(D+k)) (hD : D = 1+C) :
    (W:Int) ≤ 27*T := by
  by_cases h : T = 1
  · have : C+k ≤ 2 := by omega
    omega
  · omega

theorem double (A C D d k W δ r ρ : Nat) (T : Int)
    (cap : d ≤ 2) (range : r ≤ 2)
    (mono : 4*(A:Int)+10*k+30*δ ≤ 3*T+62+21*d+10*r)
    (charge : T+A+6*r = 8*(C:Int)+6+d+10*δ+6*k)
    (cost : W ≤ A+2*(1+D+k)+4*δ) (hD : D+r = 1+C+2*δ)
    (bound : 0 ≤ T+2*ρ) (big : 2 ≤ T ∨ 0 < ρ) :
    (W:Int) ≤ 27*(T+4*ρ) := by omega

theorem smallDouble (A C D d k W δ r : Nat)
    (_range : r ≤ 2) (_hr : r ≤ 1+2*δ)
    (charge : 1+A+6*r = 8*C+6+d+10*δ+6*k)
    (cost : W ≤ A+2*(1+D+k)+4*δ) (hD : D+r = 1+C+2*δ)
    (blank : A ≤ 10) (small : δ ≤ 1) (idle : k = 0) :
    W ≤ 24 := by omega

theorem clean (D W w ρ : Nat) (T : Int)
    (flag : w ≤ 1) (cost : W ≤ 2*(w+D)+8) (_rank : 0 ≤ T+2*ρ)
    (bound : 2*(D:Int) ≤ T+2*w) (strict : 1 ≤ T+4*ρ) :
    (W:Int) ≤ 27*(T+4*ρ) := by omega

theorem deletions (j₁ j₂ J E : Nat)
    (cost : 4*(j₁+j₂) ≤ E+J+(j₁+2*j₂)+2*j₁) :
    j₁+2*j₂ ≤ E+J := by omega

theorem density (n e q Λ Γ W Z ρ U F B E Ex Ey J w tight : Nat)
    (count : q+e = 2*n) (gap : Λ+n = 8*q) (gain : Γ+q = 3*Λ)
    (slack : 2*Γ = 8*ρ+10*E+7*U+8*F+8*B+Z)
    (proj : E = Ex+Ey)
    (id : 2*Λ+4*J = Ex+2*ρ+4*E+2*U+2*F+2*B+W)
    (localCost : W ≤ 27*Z+4*tight)
    (countTight : tight ≤ Ey+B+E+J)
    (excess : J ≤ 2*Z) (other : w ≤ Z+tight) :
    w ≤ 6*Γ ∧ Λ ≤ 27*Γ ∧ 613*e ≤ 1146*n := by omega

#print axioms single
#print axioms double
#print axioms smallDouble
#print axioms clean
#print axioms deletions
#print axioms density
end Eastern.Review.Witness
LN
