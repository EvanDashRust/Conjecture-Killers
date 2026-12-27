#!/usr/bin/env bash
# Integer consequences in ZeroChains.md. The graph inputs are assumptions.
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std
namespace Eastern.Review.ZeroChains

theorem exposure (N n₀ np nₑ K L P u c r τ X : Nat)
    (gas : n₀+np+nₑ ≤ N)
    (special : K+2*(n₀+nₑ)+u ≤ L+2*τ+2*N)
    (rest : X+r+2*τ ≤ K+5*n₀+3*np+P+3*nₑ+2*c) :
    X+r+u ≤ 5*N+L+P+2*c := by omega

theorem seven (a C J I₀ I₂ P T n Z u X : Nat)
    (bound : a ≤ 7*Z+6+8*(I₀+I₂)+7*P+13*T+u+7*J)
    (credit : Z+I₀+I₂+J+n ≤ C+T)
    (exposure : X ≤ 5*C+4*u+2*P+2*T+2) :
    a+2*X ≤ 18*C+10+11*u+14*(P+2*T) := by omega

theorem five (a C J I₀ I₂ P T n Z u X τ r j : Nat)
    (bound : a ≤ 5*Z+4*τ+6*(I₀+I₂)+5*P+9*T+u+5*J)
    (credit : Z+I₀+I₂+J+n+j ≤ C+T)
    (exposure : X+r ≤ 5*C+4*u+2*P+2*T+4) :
    a+2*X+2*r+6*n+6*j ≤ 16*C+4*τ+8+9*P+19*T+9*u := by omega

theorem doubles (a C P T n u X τ r j d δ ρ : Nat)
    (case1 : τ = 2 ∧ r = 0 ∨ τ = 1 ∧ r ≤ 2)
    (charge : r ≤ 1+2*δ)
    (mark : 1 ≤ C+d)
    (dual : δ = 0 → r = 1 → n = 0 → d ≤ 1 → 1 ≤ j)
    (bound : a+2*X+2*r+6*n+6*j ≤ 16*C+4*τ+8+9*P+19*T+9*u)
    (clean : δ = 0 → r = 1 → n = 0 →
       a+2*X+2*r+6*j+2 ≤ 16*C+4*τ+8+9*P+19*T+9*u)
    (last : C+P+T+u+ρ = 0 → δ = 0 → r = 1 → 2 ≤ d → a+2*X ≤ 6) :
    a+2*X+14*r ≤ 18*C+16+2*d+24*δ+11*u+14*(P+2*T)+4*ρ := by omega

theorem cleans (C X w d δ D r : Nat)
    (double : w = 0 ∧ δ = 0 ∨ w = 1)
    (gap : D+r = 1+C+2*δ)
    (exp : 2+2*δ+X ≤ 4*D+2*C+4*w+d)
    (residual : w = 1 → D = 0 →
      C = 0 ∧ 1 ≤ d ∧ (δ = 0 ∧ X ≤ 2 ∨ δ = 1 ∧ X = 0)) :
    2*X+4+4*δ ≤ 14*D+2*d+4*C+6*w := by omega

-- S denotes the sum of H_i-1 in (1).
theorem global (n e q Λ t a x w ρ U F B E D L u ε X d δ : Nat) (S : Int)
    (count : q+e = 2*n) (gap : Λ+n = 8*q)
    (comp : 2*t+2*ρ = a+x+2*w)
    (cap : x+d = U+2*w+X)
    (id1 : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (id2 : (q : Int)+U+F+B+3*w = 4*(t : Int)+ρ+E+S+δ)
    (sum : (a : Int)+2*X+4*S+4*δ ≤
             14*(D : Int)+11*u+14*L+4*ρ+2*d+6*w)
    (hU : 2*ε ≤ U) (hF : 2*ε ≤ F) (hB : 2*ε ≤ B) (hE : 4*ε ≤ E) :
    108*e+22*ρ+200*ε+x+3*u ≤ 202*n := by omega

#print axioms exposure
#print axioms seven
#print axioms five
#print axioms doubles
#print axioms cleans
#print axioms global
end Eastern.Review.ZeroChains
LN
