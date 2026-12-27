#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std
namespace Eastern.Review.Intervals

theorem mixedTwo (A C k d p ν : Nat)
    (cap : d=1 ∨ d=2)
    (site : A = 2+d+8*C+6*k)
    (mono : 32*C+34*k ≤ 14+36+17*d)
    (seven : p+ν ≤ C+d+2)
    (check1 : d=1 → A≤20 → (A=3 ∨ A=11 ∨ (A=19 ∧ A+21≤8*p)))
    (check2 : d=2 → A≤20 → (A=4 ∨ A=12 ∨ (A=18 ∧ A+22≤8*p) ∨ (A=20 ∧ A+20≤8*p))) :
    10*C+8*k+4 ≤ 14 ∨
    (d=1 ∧ A=19 ∧ C=2 ∧ k=0 ∧ ν=0) ∨
    (d=2 ∧ A=20 ∧ C=2 ∧ k=0 ∧ ν≤1) ∨
    (d=2 ∧ A=18 ∧ C=1 ∧ k=1 ∧ ν=0) := by
  have count : C+k ≤ 2 := by omega
  have n : A ≤ 20 := by omega
  by_cases h : C+k ≤ 1
  · left
    omega
  have cases : C=2 ∧ k=0 ∨ C=1 ∧ k=1 ∨ C=0 ∧ k=2 := by omega
  rcases cap with a|a <;> rcases cases with u|u|u <;> omega

theorem mixedLarge (C k T V : Nat)
    (large : 3 ≤ T)
    (price : V+T = 10*C+8*k+6)
    (mono : 32*C+34*k ≤ 7*T+70) :
    V ≤ 8*T := by
  by_cases h : T=3
  · have : C+k ≤ 2 := by omega
    omega
  by_cases h' : T=4
  · have : C+k ≤ 3 := by omega
    omega
  omega

theorem clean (D V T : Nat)
    (pos : 1 ≤ T) (bound : 5*D ≤ T+3) (price : V+T ≤ 10*D+6) :
    V ≤ 7*T := by omega

theorem doubleTwo (A C k d δ r V : Nat)
    (blank : A ≤ 8) (posD : 1 ≤ d)
    (rangeR : r ≤ 2 ∧ r ≤ 1+2*δ)
    (charged : δ > 0 → δ=1 ∧ r=2)
    (eq : A+6*r+2=8*C+6+d+10*δ+6*k)
    (price : V+8*r+2 ≤ 10*C+8*k+12+18*δ) :
    V ≤ 14 := by
  by_cases h : δ=0
  · by_cases hb : r=0
    · have : C+k=0 := by omega
      omega
    · have : C+k ≤ 1 := by omega
      omega
  · have : C+k=0 := by omega
    omega

theorem doubleLarge (V d r T : Nat)
    (big : 7 ≤ T) (cap : d ≤ 2 ∧ r ≤ 2)
    (mono : 16*V ≤ 19*T+382+85*d+42*r) :
    V ≤ 7*T := by omega

theorem oneMixed (V C k δ r T : Nat)
    (window : 3 ≤ T ∧ T ≤ 6)
    (rangeR : r ≤ 2 ∧ r ≤ 1+2*δ)
    (price : V+8*r+T ≤ 10*C+8*k+12+18*δ)
    (score : 32*C+34*k+70*δ ≤ 7*T+31+34*r) :
    V ≤ 7*T := by
  have t : T=3 ∨ T=4 ∨ T=5 ∨ T=6 := by omega
  have a : 32*(C+k)+70*δ ≤ 7*T+31+34*r := by omega
  have b : V+8*r+T ≤ 10*(C+k)+12+18*δ := by omega
  generalize C+k = n at a b
  clear price score
  by_cases large : 2 ≤ δ
  · have : n=0 := by omega
    omega
  have : δ=0 ∨ δ=1 := by omega
  rcases this with h|h <;> rcases t with t|t|t|t <;> by_cases hr : r=1 <;> omega

theorem twoMixed (A V C k d T : Nat)
    (window : 3 ≤ T ∧ T ≤ 6)
    (price : V+T ≤ 10*C+8*k+12)
    (eq : A+T = 8*C+6+d+6*k)
    (score : 8 < A → 4 ≤ T ∧ 1 ≤ d ∧ 4*A ≤ 3*T+71) :
    V ≤ 7*T := by
  by_cases h : 8 < A
  · have hs := score h
    by_cases ht : T=4
    · have : C+k ≤ 2 := by omega
      omega
    · omega
  · omega

theorem density (n e q Λ Γ Z ρ E Ey U F B J V N tight : Nat)
    (count : q+e=2*n) (gap : Λ+n=8*q) (gain : Γ+q=3*Λ)
    (slack : 2*Γ=8*ρ+10*E+7*U+8*F+8*B+Z)
    (project : Ey ≤ E)
    (eq : 2*Λ+4*J=2*ρ+4*E+3*U+2*F+2*B+V)
    (localPrice : V ≤ 8*Z+4*tight+7*N)
    (witness : tight ≤ Ey+B+E+J) :
    352*e ≤ 658*n+7*N := by omega

#print axioms mixedTwo
#print axioms mixedLarge
#print axioms clean
#print axioms doubleTwo
#print axioms doubleLarge
#print axioms oneMixed
#print axioms twoMixed
#print axioms density
end Eastern.Review.Intervals
LN
