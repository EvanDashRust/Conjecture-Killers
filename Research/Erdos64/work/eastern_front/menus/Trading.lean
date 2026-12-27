import Std

/- Integer steps only for TwoLayers and Separated.
   All packings, cycle lifts, matching and triangle-free arguments are external. -/
namespace Eastern.Trading

theorem deletion {ex ey a i o₁ o₂ l b j p u g : Int}
    (two : ex ≥ 2*u + 2*a - i - o₂ + b - l)
    (four : ey ≥ 2*u + j + 2*a + g - o₁ - b - p) :
    4*a + g - i - o₁ - o₂ + 4*u + j ≤ ex + ey + p + l := by omega

theorem share {o b p p' : Int}
    (out : o ≤ 2)
    (extra : p + b - 1 ≤ p') :
    1 + (2-o) ≤ 4-b-o+p'-p ∧ 1 ≤ 4-b-o+p'-p := by omega

theorem single {ey j u n g o : Int}
    (out : o ≤ 2*n)
    (four : 2*u+j+3*n+g-o ≤ ey) :
    n+g+2*u+j ≤ ey := by omega

theorem expand {k r j : Int} (cover : 2*j ≤ r) (added : 0 ≤ j) :
    8*k - 3*r + 5*j ≤ 8*k ∧ 8*k ≤ 8*k + 8*j := by omega

theorem matching {u m i x odd : Int}
    (barrier : u - 2*m = odd - x)
    (cap : i ≤ 2*x)
    (component : 3*(odd-i) ≤ u-x-i) :
    u ≤ 3*m := by omega

theorem conflict {u e m b c : Int}
    (contraction : e ≤ 2*u-2-b)
    (unmatched : c ≤ e - 2*(u-2*m) - m) :
    c ≤ 3*m-b := by omega

theorem bound {u v e m b c total : Int}
    (matching : u ≤ 3*m)
    (contraction : e ≤ 2*u-2-b)
    (unmatched : c ≤ e - 2*(u-2*m) - m)
    (interpolate : 81770*b ≥ 20000*m + 1941*(6*m-2*c))
    (positive : 0 ≤ m)
    (outside : u ≤ v ∧ total ≤ e + v-u) :
    625*m ≤ 2434*b ∧ m ≤ 4*b ∧ 12*total ≤ 23*v-24 := by omega

theorem mixed {v b n r : Int}
    (active : n-b+r ≤ 2*(v-b)-2) :
    n+r+b ≤ 2*v-2 := by omega

end Eastern.Trading
#print axioms Eastern.Trading.deletion
#print axioms Eastern.Trading.share
#print axioms Eastern.Trading.single
#print axioms Eastern.Trading.expand
#print axioms Eastern.Trading.matching
#print axioms Eastern.Trading.conflict
#print axioms Eastern.Trading.bound
#print axioms Eastern.Trading.mixed
