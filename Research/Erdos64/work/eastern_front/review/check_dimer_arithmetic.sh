#!/usr/bin/env bash
# Arithmetic checks accompanying DimerGap.md. No graph or search formalization.
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std

namespace Eastern.Review.Dimers

theorem initial (h n l a x e t N m m' r b : Nat)
    (order : n = h + l + a + t)
    (inc : 4*h + e = 2*t + l)
    (projection : 2*h = t + x)
    (vertices : N ≤ h)
    (deleted : t ≤ m + 2*l + 3*a + 5*e)
    (oriented : m + m ≤ m' + 2*N)
    (split : r + b + m' = 2*N) :
    l = 2*x + e ∧ n = 3*h + x + e + a ∧ r + b ≤ 14*(x + e + a) := by
  omega

theorem lift (k s L U : Nat) (pairs : 2*s ≤ k)
    (short : L + s = 2*k) (long : U + 2*s = 3*k) :
    3*k ≤ 2*L ∧ L ≤ 2*k ∧ 2*L + k ≤ 2*U ∧ 4*L ≤ 3*U ∧ 2*k ≤ U := by
  omega

theorem pairGap (t L U a : Nat)
    (segments : t ≤ L) (cost : L ≤ t+6)
    (stretch : 4*L ≤ 3*U)
    (gap : a < L ∧ U < 2*a) :
    a < t+6 ∧ 2*t < 3*a := by
  omega

theorem longClosed (m k : Nat) (hm : 1000 ≤ m)
    (path : 100*k ≤ 40*m + 2*m + m + 300) :
    20*k ≤ 9*m := by omega

theorem longCross (m k k' L L' U' D : Nat)
    (_hm : 100 ≤ m)
    (cross : L' ≤ D ∧ D < L) (dyadic : m ≤ D)
    (upper : L ≤ 2*k)
    (move : 100*k ≤ 100*k'+m)
    (change : 100*L ≤ 100*L'+3*m+100)
    (width : 2*L'+k' ≤ 2*U') : L' ≤ D ∧ D ≤ U' := by
  omega

theorem runCross (R L U L' : Nat) (hR : 2 ≤ R)
    (cross : L ≤ 32*R ∧ 32*R < L')
    (change : L' ≤ L+4*R+6) (width : 4*L ≤ 3*U) :
    L ≤ 32*R ∧ 32*R ≤ U := by omega

-- Dk, Wk denote D*k, W*k for the chosen projected cycle.
theorem projected (k Dk Wk T L U : Nat) (width : 5*k ≤ Wk)
    (low : 3*Dk ≤ 4*T) (high : T + 3*Wk ≤ Dk)
    (physical : T ≤ L ∧ L ≤ T + 5*k + 2*Wk) (stretch : 4*L ≤ 3*U) :
    L ≤ Dk ∧ Dk ≤ U := by omega

theorem exponents :
    192 < (2:Nat)^8 ∧ 408*98 < 400*100 ∧
    769^2*4 < (2:Nat)^22 ∧
    1000^2*2^22 < (2:Nat)^42 ∧
    12000 = 200*(42+18) ∧
    (64:Nat)*401 < 2^20 ∧
    (12021:Nat) + 14 < 12064 ∧ (769:Nat)*12 < 2^14 ∧ 24129 ≤ (2:Nat)^16 ∧
    (9750000:Nat) > 200*(24128 + 2*12021 + 25 + 2 + 10 + 16) ∧
    (9750000:Nat) + 24128 + 4 ≤ 10000000 := by decide

#print axioms initial
#print axioms lift
#print axioms pairGap
#print axioms longClosed
#print axioms longCross
#print axioms runCross
#print axioms projected
#print axioms exponents
end Eastern.Review.Dimers
LN
