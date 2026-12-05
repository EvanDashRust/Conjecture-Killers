import Lean.Elab.Tactic.Omega

namespace Erdos64Shore

/-- Cost of physically marked sites in the torso induction. -/
def markCost (k : Int) : Int := (3*k)/2

theorem sum_mark_cost (i j : Int) :
    markCost i + markCost j ≤ markCost (i+j) := by
  unfold markCost
  omega

theorem parallel_mark_saving (i j : Int) (hi : 0 ≤ i) (hj : 0 ≤ j)
    (hk : 2 ≤ i+j) (hij : i ≤ j) :
    markCost i + 2 ≤ markCost (i+j) := by
  unfold markCost
  by_cases h : j ≤ 1
  · have ei : i=1 := by omega
    have ej : j=1 := by omega
    subst i
    subst j
    decide
  · omega

theorem round_marked_track (k delta : Int) (hk : 2 ≤ k)
    (track : -2-markCost k ≤ 2*delta) : 1-markCost k ≤ delta := by
  unfold markCost at *
  omega

theorem marked_cell_count (r p n l a c costs delta : Int)
    (rungs : r-p ≤ p+1+n+l) (positive : 2*p ≤ a+c/2)
    (budget : a+2*n ≤ 2*delta+2+costs) :
    r ≤ 2*delta+3-n+c/2+costs+l := by omega

theorem positive_mark_stage (k : Int) (hk : 1 ≤ k) :
    markCost k + 1 ≤ 2*k := by
  unfold markCost
  omega

end Erdos64Shore

#print axioms Erdos64Shore.sum_mark_cost
#print axioms Erdos64Shore.parallel_mark_saving
#print axioms Erdos64Shore.round_marked_track
#print axioms Erdos64Shore.marked_cell_count
#print axioms Erdos64Shore.positive_mark_stage
