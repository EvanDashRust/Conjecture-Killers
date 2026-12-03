import Std

namespace MixedTriangleExpansion

/-- When the shortest cycle above P exceeds it by at least twice the total
number of omitted triangles, its proper ear daughters cannot occupy the
lower robust gap. -/
theorem large_gap_daughters {P L t a b c : Int} (ht : 0 ≤ t) (hc : 0 < c)
    (hD : P + 2*t ≤ L) (sum : a+b = L+2*c) (aP : a ≤ P) (bP : b ≤ P)
    (badA : ¬ (2*P ≤ 3*a-2*t ∧ a ≤ P))
    (badB : ¬ (2*P ≤ 3*b-2*t ∧ b ≤ P))
    (badA' : ¬ (P ≤ 3*a-2*t ∧ 2*a ≤ P))
    (badB' : ¬ (P ≤ 3*b-2*t ∧ 2*b ≤ P)) :
    P/2+1 ≤ a ∧ a ≤ (2*P+2*t-1)/3 ∧
      P/2+1 ≤ b ∧ b ≤ (2*P+2*t-1)/3 := by omega

/-- The smallest shift whose two-ear sum stays above B also preserves the
cyclic order of the four contacts, including when L is close to 4P/3. -/
theorem large_gap_order_and_length {P L t s u c d : Int}
    (positive : 16 ≤ P) (evenP : P%2 = 0) (t0 : 0 ≤ t) (few : 9*t ≤ P)
    (hD : P+2*t ≤ L)
    (hs : P/2+1 ≤ s+c ∧ s+c ≤ (2*P+2*t-1)/3)
    (hs' : P/2+1 ≤ L-s+c ∧ L-s+c ≤ (2*P+2*t-1)/3)
    (hu : P/2+1 ≤ u+d ∧ u+d ≤ (2*P+2*t-1)/3)
    (hu' : P/2+1 ≤ L-u+d ∧ L-u+d ≤ (2*P+2*t-1)/3) :
    let A := P/2+1
    let B := (2*P+2*t-1)/3
    let x := (L+B+2-2*A)/2
    2 < x ∧ x < s ∧ s < x+u ∧ x+u < L ∧
      B-A < L-2*x ∧ B < 2*x+u-s+c+d ∧ 2*x+u-s+c+d < L := by
  dsimp
  omega

#print axioms large_gap_daughters
#print axioms large_gap_order_and_length
end MixedTriangleExpansion
