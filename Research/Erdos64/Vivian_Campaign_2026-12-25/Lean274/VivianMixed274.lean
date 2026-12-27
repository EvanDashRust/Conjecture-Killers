import Std.Tactic

namespace Vivian274

/-- The Tutte component boundary after fixing r disjoint matching
edges and forbidding z intercomponent edges. delta is q-k. -/
theorem mixed_odd_cut (k q r z c : Nat)
    (hq : k+2≤q) (h : c+3*(q-1)≤3*k+4*r+2*z) :
    c+3≤4*r+2*z := by omega

theorem mixed_even_cut (k q r z c : Nat)
    (hq : k+2≤q) (h : c+3*q≤3*k+4*r+2*z) :
    c+6≤4*r+2*z := by omega

theorem component_surplus (k q delta r z h even : Nat)
    (hd : q=k+delta)
    (hbudget : 3*q+2*h+4*even≤3*k+4*r+2*z) :
    3*delta+2*h+4*even≤4*r+2*z := by omega

/-- Order license for the actual subcubic two-defect projection.
Each retained projected edge has its own real middle. -/
theorem projection_order_license (j b M3 : Nat)
    (hedges : 3*j≤2*b+2) (h : 2*b+2<3*M3) : j<M3 := by omega

/-- Putting the larger side of every original tree component in A
makes the retained ordinary B-A difference small. Cyclic odd
components, at most h, need not contribute the extra A vertex. -/
theorem retained_partition (n a b omitted r delta h : Nat)
    (hn : n=a+b+omitted)
    (hsize : h≤omitted)
    (hd : 2≤delta)
    (himbalance : b+delta≤a+2*r+h) :
    2*b+2≤n+2*r := by omega

theorem retained_projection_license (n a b omitted r delta h M3 : Nat)
    (hn : n=a+b+omitted) (hsize : h≤omitted) (hd : 2≤delta)
    (himbalance : b+delta≤a+2*r+h) (horder : n+2*r<3*M3) :
    2*b+2<3*M3 := by
  have := retained_partition n a b omitted r delta h hn hsize hd himbalance
  omega

/-- Under no defect-free cyclic 3-shore, each ignored cyclic odd
component uses two additional cut incidences. Formal losses are
at most twice the number of forbidden edges between components. -/
theorem padded_dimension_bound (r f z delta h a b l d : Nat)
    (hz : z≤f) (hdelta : 2≤delta)
    (himbalance : b+delta≤a+2*r+h)
    (hpad : l≤2*z) (hbudget : 3*delta+2*h≤4*r+2*z)
    (hdim : a+d=b+l) :
    d≤4*r+3*f-5 := by omega

def labelBound (d : Nat) := 2^(d+1)-(d+2)

theorem power_room (d : Nat) : d+2≤2^(d+1) := by
  induction d with
  | zero => decide
  | succ d ih =>
    rw [Nat.pow_succ]
    omega

theorem label_bound_step (d : Nat) : labelBound d≤labelBound (d+1) := by
  unfold labelBound
  have h := power_room d
  rw [Nat.pow_succ]
  omega

theorem label_bound_mono (d k : Nat) (h : d≤k) :
    labelBound d≤labelBound k := by
  induction k with
  | zero =>
    have he : d=0 := by omega
    rw [he]
    exact Nat.le_refl _
  | succ k ih =>
    by_cases he : d=k+1
    · subst d; exact Nat.le_refl _
    · have hk : d≤k := by omega
      exact Nat.le_trans (ih hk) (label_bound_step k)

/-- Injective nonzero boundary labels include the distinct formal
loss positions. Counting them prices their cost in the order bound. -/
theorem padded_label_order (a b l d n : Nat)
    (hD : a+d=b+l) (hn : n=a+b)
    (hlabel : b+l+1≤2^d) :
    n+l≤labelBound d := by
  unfold labelBound
  rw [Nat.pow_succ]
  omega

def mixedThreshold (r l : Nat) := 2^(2*r-1+l)-(2*r+2*l)

theorem power_at_least_two (s : Nat) (hs : 1≤s) : 2≤2^s := by
  cases s with
  | zero => omega
  | succ s =>
    rw [Nat.pow_succ]
    have h : 0<2^s := Nat.pow_pos (by decide)
    omega

theorem mixed_threshold_step (r l : Nat) (hr : 1≤r) :
    mixedThreshold r l≤mixedThreshold r (l+1) := by
  unfold mixedThreshold
  have hex : 2*r-1+(l+1)=2*r-1+l+1 := by omega
  rw [hex,Nat.pow_succ]
  have hp := power_at_least_two (2*r-1+l) (by omega)
  omega

theorem mixed_threshold_mono (r l f : Nat) (hr : 1≤r) (hl : l≤f) :
    mixedThreshold r l≤mixedThreshold r f := by
  induction f with
  | zero =>
    have he : l=0 := by omega
    rw [he]
    exact Nat.le_refl _
  | succ f ih =>
    by_cases he : l=f+1
    · subst l; exact Nat.le_refl _
    · have h : l≤f := by omega
      exact Nat.le_trans (ih h) (mixed_threshold_step r f hr)

theorem tree_only_order (r f delta a b l d n : Nat)
    (hr : 1≤r) (hdelta : 2≤delta)
    (himbalance : b+delta≤a+2*r)
    (hpad : l≤2*f) (hdim : a+d=b+l)
    (hn : n=a+b) (hlabel : b+l+1≤2^d) :
    n≤2^(2*r+2*f-1)-2*r-4*f := by
  have hd : d≤2*r-2+l := by omega
  have h0 := padded_label_order a b l d n hdim hn hlabel
  have h1 := Nat.le_trans h0 (label_bound_mono d (2*r-2+l) hd)
  have h2 : n≤mixedThreshold r l := by
    unfold labelBound at h1
    unfold mixedThreshold
    have he : 2*r-2+l+1=2*r-1+l := by omega
    rw [he] at h1
    omega
  have h3 := Nat.le_trans h2 (mixed_threshold_mono r l (2*f) hr hpad)
  unfold mixedThreshold at h3
  have he : 2*r-1+2*f=2*r+2*f-1 := by omega
  rw [he] at h3
  omega

theorem two_forbidden_threshold (delta a b l d n : Nat)
    (hdelta : 2≤delta) (himbalance : b+delta≤a+2)
    (hpad : l≤4) (hdim : a+d=b+l) (hn : n=a+b)
    (hlabel : b+l+1≤2^d) : n≤22 := by
  exact tree_only_order 1 2 delta a b l d n (by decide) hdelta himbalance hpad hdim hn hlabel

theorem mixed_pair_threshold (delta a b l d n : Nat)
    (hdelta : 2≤delta) (himbalance : b+delta≤a+4)
    (hpad : l≤2) (hdim : a+d=b+l) (hn : n=a+b)
    (hlabel : b+l+1≤2^d) : n≤24 := by
  exact tree_only_order 2 1 delta a b l d n (by decide) hdelta himbalance hpad hdim hn hlabel

theorem two_additional_required_threshold (delta a b l d n : Nat)
    (hdelta : 2≤delta) (himbalance : b+delta≤a+6)
    (hpad : l≤0) (hdim : a+d=b+l) (hn : n=a+b)
    (hlabel : b+l+1≤2^d) : n≤26 := by
  exact tree_only_order 3 0 delta a b l d n (by decide) hdelta himbalance hpad hdim hn hlabel

/-- When st is the only required edge and two cover edges are
forbidden from the matching, there is no even component in a
violating test and exactly k+2 odd ones. The spare budget is two. -/
theorem two_forbidden_normal_form (k q z internal extra evenBound evenCount : Nat)
    (hbad : k+2≤q) (hpar : q%2=k%2)
    (hz : z≤2) (hi : 1≤internal)
    (hc : 3*(k+2)+2*z=2*internal+3*q+extra+evenBound)
    (he : 4*evenCount≤evenBound) (he0 : evenCount=0→evenBound=0)
    (hx : extra%2=0) :
    q=k+2∧evenCount=0∧evenBound=0∧
    ((internal=1∧z=1∧extra=0)∨(internal=1∧z=2∧extra=2)∨
      (internal=2∧z=2∧extra=0)) := by
  have h0 : evenCount=0 := by omega
  have h1 := he0 h0
  omega

end Vivian274

#print axioms Vivian274.mixed_odd_cut
#print axioms Vivian274.retained_projection_license
#print axioms Vivian274.padded_dimension_bound
#print axioms Vivian274.tree_only_order
#print axioms Vivian274.two_forbidden_threshold
#print axioms Vivian274.mixed_pair_threshold
#print axioms Vivian274.two_additional_required_threshold
#print axioms Vivian274.two_forbidden_normal_form
