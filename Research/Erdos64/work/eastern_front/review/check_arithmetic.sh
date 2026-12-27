#!/usr/bin/env bash
# Check the arithmetic consequences in FortySeven.md, not the graph statements.
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std
namespace Eastern.Review

theorem localCost (d l : Nat)
    (table : (d = 0 ∧ l ≤ 3) ∨ (d = 1 ∧ l ≤ 2) ∨
      (d = 2 ∧ l ≤ 1) ∨ (d = 3 ∧ l ≤ 1) ∨ (d = 4 ∧ l = 0)) :
    2 + 3*d + 5*l ≤ 6 + 10 + 1 := by omega

theorem localAddedPair (d l : Nat) (hd : d = 2) (hl : l ≤ 3) :
    2 + 3*d + 5*l ≤ 6 + 10 + 5 + 2 + 1 := by omega

theorem localBothPositive (d l : Nat)
    (table : (d = 0 ∧ l ≤ 2) ∨ (d = 1 ∧ l ≤ 1) ∨
      (d = 2 ∧ l ≤ 1) ∨ (d = 3 ∧ l = 0) ∨ (d = 4 ∧ l = 0)) :
    2 + 3*d + 5*l + 2 ≤ 6 + 10 := by omega

theorem sumBudget (q h h' t r a B x x' y y' w w₁ w₂ c j ζ U f δ P d l : Nat)
    (hq : 2*q = 2*h+a+x) (hw : w = w₁+w₂)
    (hh : h = h'+w) (ht : h'=t+r)
    (hx : x'+2*w = x+d) (hy : y'+2*w+P = y+l)
    (cost : 2*w+3*d+5*l+2*w₂ ≤ 6*w+10*w+7*P+w₁)
    (used : 2*U+2*c ≤ 2*j+6*B+ζ)
    (low : δ ≤ x'+U+3*y') (fee : f+P+c ≤ x'+2*r+y'+j)
    (cross : 3*t ≤ δ+2*f+t+2*r) :
    4*q+6*c+4*w₂ ≤ 2*a+8*x+16*r+6*B+ζ+10*y+6*j+2*w₁ := by omega

theorem density (n e q Δ a B x r y w w₁ w₂ c j ζ N : Nat)
    (defq : q+e=2*n) (defΔ : Δ+n=9*q)
    (hw : w = w₁+w₂) (hc : c ≤ w)
    (count : 2*Δ+4*w₂ = a+9*x+6*y+4*r+4*B+2*j+2*ζ)
    (touch : a ≤ ζ+N)
    (path : 2*r ≤ 2*B+2*w+x+3*a)
    (labels : w+w₂+N ≤ x+y+c)
    (budget : 4*q+6*c+4*w₂ ≤ 2*a+8*x+16*r+6*B+ζ+10*y+6*j+2*w₁) :
    50*e + 9*x + 2*B + 2*w₂ + 3*N ≤ 94*n := by omega

#print axioms localCost
#print axioms localAddedPair
#print axioms localBothPositive
#print axioms sumBudget
#print axioms density
end Eastern.Review
LN
