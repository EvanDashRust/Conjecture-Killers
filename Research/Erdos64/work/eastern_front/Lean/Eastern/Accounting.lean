import Std

/-!
The counting end of the Eastern Front argument. All numbers are natural.
Equalities with a possible subtraction are written additively.
-/
namespace Eastern

/-- Total number of missing edge units in the two projections after removing
    the double witnesses. The nonnegative remainder is called lambda in the note. -/
theorem doubleBudget {h w b p x y : Nat}
    (hE : b + x = 2*h) (hF : p + y = 2*h)
    (hw : w ≤ h) (bound : b + 2*p ≤ 6*(h-w) + 4*w) :
    2*w ≤ x + 2*y := by omega

/-- The entire slack is accounted for. In particular each unassigned high
    vertex and each unused unit of remainder costs something. -/
theorem aliceIdentity {n e h a x y p w J r z t l : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (hF : p + y = 2*h)
    (pack : n+r+z = h + 4*a + 3*p + 2*J)
    (assign : J + t = h + w)
    (cut : 2*w + l = x + 2*y) :
    34*n = 18*e + a + 7*x + 2*(y+l+2*t+r+z) := by omega

/-- Version needing only the weak inequalities, suitable for a graph proof. -/
theorem aliceBound {n e h a x y p w J : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (hF : p + y = 2*h)
    (pack : n ≤ h + 4*a + 3*p + 2*J)
    (assign : J ≤ h + w)
    (cut : 2*w ≤ x + 2*y) :
    18*e + a + 7*x + 2*y ≤ 34*n := by omega

theorem finiteSaving {n e h a x y p w J : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (hF : p + y = 2*h)
    (pack : n ≤ h + 4*a + 3*p + 2*J)
    (assign : J ≤ h + w)
    (cut : 2*w + 9 ≤ x + 2*y)
    (hx : 3 ≤ x) (_hy : 3 ≤ y) :
    9*e + 23 ≤ 17*n := by omega

theorem witnessCapacity {d m : Nat} (hd : 4 ≤ d) (hc : m*(d-2) ≤ d) :
    m ≤ 2 ∧ (m = 2 → d = 4) := by
  constructor
  · by_cases gt : m ≤ 2
    · exact gt
    have := Nat.mul_le_mul_right (d-2) (show 3 ≤ m by omega)
    omega
  · intro h
    subst m
    omega

theorem loadBudget {load rem : Nat} (hd : load ≤ 3) (hr : rem ≤ 2*load) :
    rem ≤ 3 + 3 * (if load ≥ 2 then 1 else 0) := by split <;> omega

end Eastern

namespace Eastern

/-- Accounting for the projection with two four-edge legs through an owner. -/
theorem markedBound {n e h a x y b p t w J m mp mc S z P d T B M C : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (hE : b + x = 2*h) (hF : p + y = 2*h)
    (pack : n ≤ h + 4*a + 3*p + 2*J)
    (assign : J + t = h + w) (cut : 2*w ≤ x + 2*y)
    (orders : n = h+a+S) (own : m+t = h) (parts : mp+mc=m)
    (cost : T ≤ 2*m) (count : S+b=B+d+T) (endpoints : 2*P=b+z)
    (boundary : z ≤ 3*a) (twice : d ≤ mp+4*t)
    (hit : 2*B ≤ S+3*M+2*P+2*C) (legs : M ≤ m+4*t)
    (cycles : C ≤ mc+2*t) :
    n ≤ 8*h + 4*a + x + 15*t ∧ 151*e ≤ 285*n := by
  have : n ≤ 8*h + 4*a + x + 15*t := by omega
  constructor
  · exact this
  · have : 17*n + 15*y ≤ 151*h + 68*a + 17*x := by omega
    omega
end Eastern
