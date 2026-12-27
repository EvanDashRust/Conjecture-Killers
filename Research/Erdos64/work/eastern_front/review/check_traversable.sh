#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std

namespace Eastern.Review.Traversable

theorem forest (a τ I J O P b p ν u ρ g : Nat)
    (gain : I+J ≤ O+ν) (blocked : b ≤ 2*O+P+J+u+ρ)
    (hit : a ≤ 2*(τ+I+P)+2*b+O+3*p) (promote : p ≤ g+2) :
    a ≤ 2*τ+6+2*ν+7*O+4*P+2*u+2*ρ+3*g := by omega

theorem single (a X C ν d P O u ρ g : Nat)
    (sites : X ≤ 3*ν+2+u+P+2*O)
    (forest : a ≤ 8+2*ν+7*O+4*P+2*u+2*ρ+3*g)
    (weight : g+ν ≤ d+C)
    (capacity : ν ≤ C) :
    4*a+5*X ≤ 42+23*C+12*d+38*O+21*P+13*u+8*ρ := by omega

theorem five (a X C τ P O u ρ d r δ n j l : Nat) (Q : Int)
    (defQ : Q+4*a+5*X+32*r =
         42*(C : Int)+34+5*d+54*δ+32*P+64*O+32*u+44*ρ)
    (sites : X+j+r ≤ 3*C+4+u+P+2*O)
    (chain : a+6*n+6*l ≤ 4*τ+6*C+5*P+11*O+u) :
    3*(C : Int)+14+5*d+54*δ+7*P+10*O+23*u+24*n+44*ρ+5*j+24*l ≤
      Q+16*τ+27*r := by omega

theorem three (a X C τ P O u ρ d r δ n j b : Nat) (Q : Int)
    (defQ : Q+4*a+5*X+32*r =
         42*(C : Int)+34+5*d+54*δ+32*P+64*O+32*u+44*ρ)
    (sites : X+j+r ≤ 3*C+4+u+P+2*O)
    (chain : a+4*n ≤ 2*τ+4*C+3*P+7*O+u+2*b) :
    11*(C : Int)+14+5*d+54*δ+15*P+26*O+23*u+16*n+44*ρ+5*j ≤
      Q+8*τ+27*r+8*b := by omega

theorem clean (X d D C w δ : Nat)
    (cases : w ≤ 1) (cost : 2+2*δ+X ≤ 4*D+2*C+4*w+d)
    (residual : w = 1 → D = 0 →
      d = 2 ∧ ((δ = 0 ∧ X ≤ 2) ∨ (δ = 1 ∧ X = 0))) :
    5*X+10+10*δ ≤ 32*D+5*d+10*C+12*w := by omega

theorem global (n e q Λ t a x w ρ U F B E D L u ε X d δ : Nat) (S : Int)
    (count : q+e = 2*n) (gap : Λ+n = 8*q)
    (comp : 2*t+2*ρ = a+x+2*w)
    (cap : x+d = U+2*w+X)
    (id1 : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (id2 : (q : Int)+U+F+B+3*w = 4*(t : Int)+ρ+E+S+δ)
    (sum : 4*(a : Int)+5*X+10*S+10*δ ≤
             32*(D : Int)+32*u+32*L+44*ρ+5*d+12*w)
    (hU : 2*ε ≤ U) (hF : 2*ε ≤ F) (hB : 2*ε ≤ B) (hE : 4*ε ≤ E) :
    246*e+18*ρ+458*ε+x ≤ 460*n := by omega

#print axioms forest
#print axioms single
#print axioms five
#print axioms three
#print axioms clean
#print axioms global
end Eastern.Review.Traversable
LN
