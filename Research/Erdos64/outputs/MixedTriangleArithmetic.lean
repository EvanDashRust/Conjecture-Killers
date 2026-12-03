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

namespace MixedTriangleSmallGap

/-- Daughters are separated into short, middle, and long bands. -/
def band (P a b : Int) : Nat := if 2*a ≤ P then 0 else if 2*b ≤ P then 2 else 1

/-- A proper ear has daughters a,b below the next cycle minimum and
outside the two guaranteed dyadic expansion intervals at scales P and 2P. -/
def bounds (P L t a b c : Int) : Prop :=
  1 ≤ c ∧ c ≤ 2 ∧ a+b=L+2*c ∧ 3*a ≤ 2*P+2*t-1 ∧ 3*b ≤ 2*P+2*t-1 ∧
  (2*a ≤ P → 3*a ≤ P+2*t-1) ∧ (2*b ≤ P → 3*b ≤ P+2*t-1)

theorem one_band_width {P L t a b c a' b' c' : Int}
    (gap1 : P < L) (gap2 : L < P+2*t)
    (left : bounds P L t a b c) (right : bounds P L t a' b' c')
    (same : band P a b = band P a' b') :
    -(2*t+3) ≤ a'-a ∧ a'-a ≤ 2*t+3 := by
  unfold bounds at left right
  unfold band at same
  split at same <;> split at same <;> (try split at same) <;> (try split at same) <;> omega

/-- Every positive difference h between displayed offsets gives a scale q
with 2q/3+4 ≤ 2h ≤ q−4. -/
def offsets : List Nat := [0,13,26,114,202,215]
def scales : List Nat := [32,64,128,256,512]
theorem six_separated_offsets :
    offsets.all (fun i => offsets.all (fun j => j ≤ i ||
      scales.any (fun q => 2*q+12 ≤ 6*(j-i) && 2*(j-i)+4 ≤ q))) = true := by
  decide +kernel

/-- The real separation x=hM and its dyadic Q=qM satisfy the scaled
offset checks. The four contacts are in strict cyclic order, a shared
neighbor between the starts violates its second daughter upper bound,
and the new cycle has a robust dyadic lift at target 2Q. -/
theorem two_ear_geometry {P L t a b c a' b' c' M x Q : Int}
    (gap1 : P < L) (gap2 : L < P+2*t)
    (large : 1300*(t+5) ≤ P)
    (left : bounds P L t a b c) (right : bounds P L t a' b' c')
    (same : band P a b = band P a' b')
    (scale1 : t+4 ≤ M) (scale2 : M < 2*(t+4))
    (low : 13*M ≤ x) (high : x ≤ 215*M)
    (margin1 : 2*Q+12*M ≤ 6*x) (margin2 : 2*x+4*M ≤ Q) :
    let s := a-c
    let u := a'-c'
    let len := 2*x+u-s+c+c'
    2 < x ∧ x < s ∧ s < x+u ∧ x+u < L ∧
    2*P+2*t-1 < 3*(L-x+2) ∧ len ≤ Q ∧ 2*Q ≤ 3*len-2*t := by
  have width := one_band_width gap1 gap2 left right same
  unfold bounds at left right
  dsimp
  omega

/-- The 90% circumference condition implies both numerical branch hypotheses
and enough active starts for the six translates. -/
theorem circumference_and_density {n h P L t inactive active : Int}
    (t0 : 0 ≤ t) (order : 3000*(t+5) ≤ n) (circ : 9*n ≤ 10*h)
    (nextPower : h < 2*P) (shortest : P < L)
    (robustFailure : 3*h ≤ 4*P+2*t-1)
    (privateNeighbors : inactive ≤ n-L+10*t) (counts : active+inactive=L) :
    1300*(t+5) ≤ P ∧ 16 ≤ P ∧ 9*t ≤ P ∧ L < 2*active := by omega

/-- At least one of the three bins can support a collision after six
translations. The same strict inequality covers both small-D and large-D
arguments at the active-set level. -/
theorem a_dense_bin {L a b c : Int} (many : L < 2*(a+b+c)) :
    L < 6*a ∨ L < 6*b ∨ L < 6*c := by omega

#print axioms one_band_width
#print axioms six_separated_offsets
#print axioms two_ear_geometry
#print axioms circumference_and_density
#print axioms a_dense_bin
end MixedTriangleSmallGap
