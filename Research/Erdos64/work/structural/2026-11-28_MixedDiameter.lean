import Std

namespace MixedDiameter

def bin (P a b : Int) : Nat := if 2*a ≤ P then 0 else if 2*b ≤ P then 2 else 1

def early (P L t r a b c : Int) : Prop :=
  1 ≤ c ∧ c ≤ r ∧ a+b=L+2*c ∧ 3*a ≤ 2*P+2*t-1 ∧ 3*b ≤ 2*P+2*t-1 ∧
  (2*a ≤ P → 3*a ≤ P+2*t-1) ∧ (2*b ≤ P → 3*b ≤ P+2*t-1)

theorem width {P L t r a b c a' b' c' : Int}
    (g1 : P < L) (g2 : L < P+2*t)
    (h : early P L t r a b c) (h' : early P L t r a' b' c')
    (same : bin P a b = bin P a' b') :
    -(2*t+2*r) ≤ a'-a ∧ a'-a ≤ 2*t+2*r := by
  unfold early at h h'
  unfold bin at same
  split at same <;> split at same <;> (try split at same) <;> (try split at same) <;> omega

/-- Carve one missing color from an interval of length 16m. This is applied
three times, at 16m = P/4, P/64, P/1024; q = 32m is dyadic. -/
theorem two_subarcs {P L t r m x y a b c a' b' c' : Int}
    (_rad : 1 ≤ r) (sparse : t ≤ r) (g1 : P < L) (g2 : L < P+2*t)
    (scaleLo : 8*r ≤ m) (scaleHi : 64*m ≤ P)
    (xin : 0 ≤ x ∧ x < m) (yin : 13*m ≤ y ∧ y < 14*m)
    (h : early P L t r a b c) (h' : early P L t r a' b' c')
    (same : bin P a b = bin P a' b') :
    let d := y-x
    let s := a-c
    let u := a'-c'
    let len := 2*d+u-s+c+c'
    2*r < d ∧ d < s ∧ s < d+u ∧ d+u < L ∧
    2*P+2*t-1 < 3*(L-d+1) ∧ len ≤ 32*m ∧ 64*m ≤ 3*len-2*t := by
  have bandWidth := width g1 g2 h h' same
  unfold early at h h'
  dsimp
  omega

def late (P L t s c : Int) : Prop :=
  P/2+1 ≤ s+c ∧ s+c ≤ (2*P+2*t-1)/3 ∧
  P/2+1 ≤ L-s+c ∧ L-s+c ≤ (2*P+2*t-1)/3

def spread (P L t : Int) : Int := min (3*(L-P)) (P-3*(L-P)+4*t)

theorem relative_offset {P L t r s c : Int} (long : P < L) (h : late P L t s c)
    (er : 1 ≤ c ∧ c ≤ r) :
    0 ≤ spread P L t ∧ -(spread P L t+6*r) ≤ 3*(2*s-L) ∧
    3*(2*s-L) ≤ spread P L t+6*r := by
  unfold late at h
  unfold spread
  simp only [Int.min_def]
  split <;> omega

/-- The window of forbidden separations supports a consecutive interval
of length 8r for every late-gap case in the stated radius regime. -/
theorem wide_window {P L t r k : Int} (_rad : 1 ≤ r) (scale : 131072*r = P)
    (few : 0 ≤ t ∧ t ≤ r) (long : P < L) (pos : 0 ≤ spread P L t)
    (index : 0 ≤ k ∧ k < 8*r) :
    let B := (2*P+2*t-1)/3
    let Z := spread P L t
    let x := (3*B+3+Z+6*r+5)/6 + k
    3*B+3+Z+6*r ≤ 6*x ∧ 6*x ≤ 3*L-3-Z-12*r ∧
    Z+6*r < 3*x ∧ 2*r < x ∧ x+2*r < L := by
  unfold spread at *
  simp only [Int.min_def] at *
  split at pos <;> rename_i cmp <;> simp [cmp] <;> omega

theorem wide_window_geometry {P L t r s u c d x : Int}
    (long : P < L) (h : late P L t s c) (h' : late P L t u d)
    (er : 1 ≤ c ∧ c ≤ r) (er' : 1 ≤ d ∧ d ≤ r)
    (small : 3*((2*P+2*t-1)/3)+3+spread P L t+6*r ≤ 6*x)
    (big : 6*x ≤ 3*L-3-spread P L t-12*r)
    (apart : spread P L t+6*r < 3*x) :
    let len := 2*x+u-s+c+d
    x < s ∧ s < x+u ∧ x+u < L ∧
    spread P L t+12*r < 3*(L-2*x) ∧
    (2*P+2*t-1)/3 < len ∧ len < L := by
  have hs := relative_offset long h er
  have hu := relative_offset long h' er'
  dsimp
  omega

#print axioms width
#print axioms two_subarcs
#print axioms relative_offset
#print axioms wide_window
#print axioms wide_window_geometry
end MixedDiameter
