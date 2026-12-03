import Std

namespace MixedTriangleExpansion

/-- The oriented span belongs to one of three narrow bands.  Each band
has diameter at most four times the omission budget plus four. -/
theorem small_gap_span {P L t s c : Int} (t0 : 0 ≤ t) (scale : 128*(t+1) ≤ P)
    (ev : P%2=0) (ld : P < L ∧ L < P+2*t) (cs : 1 ≤ c ∧ c ≤ 2)
    (amax : s+c ≤ (2*P+2*t-1)/3) (bmax : L-s+c ≤ (2*P+2*t-1)/3)
    (alow : 2*(s+c) ≤ P → s+c ≤ (P+2*t-1)/3)
    (blow : 2*(L-s+c) ≤ P → L-s+c ≤ (P+2*t-1)/3) :
    4*s ≥ P ∧ 4*(L-s) ≥ P ∧
      ((P/2-1 ≤ s ∧ s ≤ P/2+2*t+3) ∨
       (P-2*t ≤ 3*s ∧ 3*s ≤ P+2*t) ∨
       (P-2*t ≤ 3*(L-s) ∧ 3*(L-s) ≤ P+2*t)) := by omega

/-- Two starts of one type furnish alternating contacts and a robust
dyadic window when their displacement is one of the permitted scales. -/
theorem small_gap_pair {P L t s u x c d q : Int} (t0 : 0 ≤ t)
    (phase : 512*(t+1) ≤ q) (short : 8*x < P)
    (middle : 39*q ≤ 112*x ∧ 28*x ≤ 13*q)
    (positions : P ≤ 4*s ∧ P ≤ 4*(L-u)) (width : -(4*(t+1)) ≤ u-s ∧ u-s ≤ 4*(t+1))
    (cs : 1 ≤ c ∧ c ≤ 2) (ds : 1 ≤ d ∧ d ≤ 2) :
    2 < x ∧ x < s ∧ s < x+u ∧ x+u < L ∧
    2*x+u-s+c+d ≤ q ∧ 2*q ≤ 3*(2*x+u-s+c+d)-2*t := by
  omega

/-- Normalized eight subset sums of the digits 1, 8 and 64. Scaling all
eight by 13Q/32 makes each positive difference obey the preceding band
at q=Q,8Q or 64Q. -/
def ticks : List Nat := [0,1,8,9,64,65,72,73]

theorem eight_offsets : ticks.Nodup ∧ ticks.length=8 ∧
    (ticks.all fun a => ticks.all fun b => a ≥ b ||
      [1,8,64].any fun k => (39*k*32 ≤ 112*13*(b-a)) && (28*13*(b-a) ≤ 13*k*32)) = true := by decide +kernel

#print axioms small_gap_span
#print axioms small_gap_pair
#print axioms eight_offsets
end MixedTriangleExpansion
