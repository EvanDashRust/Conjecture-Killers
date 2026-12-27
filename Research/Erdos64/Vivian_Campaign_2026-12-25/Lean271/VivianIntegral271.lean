import Std.Tactic

namespace Vivian271

/-- With two fixed cap vertices, cubic three-edge connectivity bounds
the number of odd components by the Tutte budget. -/
theorem one_fixed_edge_tutte (k q : Nat)
    (hcount : 3*q ≤ 3*k+4)
    (hpar : q%2=k%2) : q≤k := by omega

/-- With four fixed cap vertices, an obstruction to perfect matching
has exactly two more odd components than the Tutte set. -/
theorem two_fixed_edges_tutte (k q : Nat)
    (hcount : 3*q≤3*k+8)
    (hpar : q%2=k%2) (hbad : k<q) :
    q=k+2 := by omega

/-- Exact cap degree count, no discarded charge. Even components need
at least four exit edges; odd component excesses above three are even. -/
theorem barrier_normalization (k q internal excess evenBoundary evenCount : Nat)
    (hq : q=k+2)
    (hinternal : 2≤internal)
    (hpar : excess%2=0)
    (heven : 4*evenCount≤evenBoundary)
    (hcount : 3*(k+4)=2*internal+3*q+excess+evenBoundary) :
    evenCount=0 ∧
    ((internal=3∧excess=0∧evenBoundary=0)∨
      (internal=2∧excess=2∧evenBoundary=0)∨
      (internal=2∧excess=0∧evenBoundary=2)) := by omega

/-- Every odd component has odd cut size, so a charge budget of two
allows exactly the two alternatives in the written Tutte normalization. -/
theorem barrier_exact (k q internal excess evenBoundary evenCount : Nat)
    (hq : q=k+2)
    (hinternal : 2≤internal)
    (hpar : excess%2=0)
    (heven : 4*evenCount≤evenBoundary)
    (hzero : evenCount=0→evenBoundary=0)
    (hcount : 3*(k+4)=2*internal+3*q+excess+evenBoundary) :
    evenCount=0∧evenBoundary=0∧
    ((internal=3∧excess=0)∨(internal=2∧excess=2)) := by
  obtain ⟨h0,h⟩ := barrier_normalization k q internal excess evenBoundary evenCount
    hq hinternal hpar heven hcount
  have := hzero h0
  rcases h with h|h|h <;> omega

theorem odd_cut_parity (s edges boundary : Nat)
    (h : 3*s=2*edges+boundary) :
    boundary%2=s%2 := by omega

theorem single_five_cut (n3 n5 n7 excess : Nat)
    (h : 2*n5+4*n7≤excess) (he : excess=2)
    (hpos : n5+n7>0) :
    n5=1∧n7=0 := by omega

/-- A cubic cyclic shore in C is still cyclic after st is removed
from its complement, except for the five-vertex complement case. -/
theorem three_cut_shore_cyclic (n edges : Nat)
    (hn : 3≤n) (h : 3*n=2*edges+3) : n≤edges := by omega

theorem five_cut_shore_cyclic (n edges : Nat)
    (hn : 5≤n) (h : 3*n=2*edges+5) : n≤edges := by omega

theorem three_cut_complement_cyclic (n edges : Nat)
    (hn : 5≤n) (h : 3*n=2*(edges+1)+3) : n≤edges := by omega

theorem five_cut_complement_exception (n edges : Nat)
    (hn : 5≤n) (htree : edges<n)
    (h : 3*n=2*(edges+1)+5) :
    n=5∧edges=4 := by omega

theorem five_cut_small_tree (n edges : Nat)
    (hn : 1≤n) (hodd : n%2=1)
    (hcut : 3*n=2*edges+5) (htree : edges<n) :
    n=3∧edges=2 := by omega

/-- In the all-singleton case B has exactly two more vertices;
all deficits of the W crossing relation are on B. Pass 270's strict
capacity on the smaller branch side makes this impossible. -/
theorem singleton_barrier_impossible (a b e : Nat)
    (ha : 2≤a) (hb : b=a+2)
    (hcross : e=3*a)
    (hcap : e+1≤b+2*(a-1)) : False := by omega

/-- Adding a three-vertex path shore to the all-singleton portion
puts its two ends on the singleton side and its middle on B.
The same difference of two persists in the resulting partition. -/
theorem path_three_barrier_impossible (k a b e : Nat)
    (ha : a=k+3) (hb : b=k+5)
    (hcross : e=3*a)
    (hcap : e+1≤b+2*(a-1)) : False := by omega

/-- If the size-five exceptional complement occurs, the Tutte set
must be empty and there is just one other odd component. -/
theorem five_complement_size (k others rest : Nat)
    (h : rest=k+4+others) (hopp : k+1≤others) (hr : rest=5) :
    k=0∧others=1 := by omega

/-- Each singleton of the small complement touches three different
vertices of the two fixed edges. If it misses either of the fixed
edge endpoints u,v, it touches both bivalents s,t. Otherwise the
triangle with uv stays as an actual cycle after st is removed.
The four Boolean bits record the four possible contacts. -/
def bitNat (b : Bool) : Nat := if b then 1 else 0

theorem five_complement_link (s t u v : Bool)
    (h : bitNat s+bitNat t+bitNat u+bitNat v=3) :
    (u=true∧v=true)∨(s=true∧t=true∧(u=true∨v=true)) := by
  cases s <;> cases t <;> cases u <;> cases v <;> simp [bitNat] at *

/-- Proof interface: given exact Tutte normal form (encoded by
counts), whichever obstruction alternative remains is a cyclic
small shore, not an unlicensed matching assertion. -/
theorem residual_small_shore_certificate (k q internal excess evenBoundary evenCount : Nat)
    (hcount0 : 3*q ≤ 3*k+8)
    (hpar0 : q%2=k%2) (hbad : k<q)
    (hi : 2≤internal) (hp : excess%2=0)
    (he : 4*evenCount≤evenBoundary)
    (hz : evenCount=0→evenBoundary=0)
    (hc : 3*(k+4)=2*internal+3*q+excess+evenBoundary) :
    q=k+2∧evenCount=0∧evenBoundary=0∧
    ((internal=3∧excess=0)∨(internal=2∧excess=2)) := by
  have hq := two_fixed_edges_tutte k q hcount0 hpar0 hbad
  exact ⟨hq,barrier_exact k q internal excess evenBoundary evenCount hq hi hp he hz hc⟩

/-- General fixed matching: every odd obstruction component has
at most 4r-3 exits; even components have at most 4r-6. -/
theorem general_odd_component_cut (k q r c : Nat)
    (hq : k+2≤q) (h : c+3*(q-1)≤3*k+4*r) :
    c+3≤4*r := by omega

theorem general_even_component_cut (k q r c : Nat)
    (hq : k+2≤q) (h : c+3*q≤3*k+4*r) :
    c+6≤4*r := by omega

theorem forest_partition_deficit (k q r a b : Nat)
    (hq : k+2≤q) (h : b+q≤a+k+2*r) (hd : a≤b) :
    b-a≤2*r-2 := by omega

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

theorem quotient_order_bound (a b d n : Nat)
    (hd : b=a+d) (hn : n=a+b) (hlabel : b+1≤2^d) :
    n≤labelBound d := by
  unfold labelBound
  rw [Nat.pow_succ]
  omega

theorem general_matching_order_bound (a b d n r : Nat)
    (hr : 1≤r) (hd : b=a+d) (hn : n=a+b)
    (hlabel : b+1≤2^d) (hsmall : d≤2*r-2) :
    n≤2^(2*r-1)-2*r := by
  have h := Nat.le_trans (quotient_order_bound a b d n hd hn hlabel)
    (label_bound_mono d (2*r-2) hsmall)
  unfold labelBound at h
  have e1 : 2*r-2+1=2*r-1 := by omega
  have e2 : 2*r-2+2=2*r := by omega
  rwa [e1,e2] at h

theorem three_fixed_bound (a b d n : Nat)
    (hd : b=a+d) (hn : n=a+b) (hlabel : b+1≤2^d) (hsmall : d≤4) :
    n≤26 := by
  have h := general_matching_order_bound a b d n 3 (by decide) hd hn hlabel (by omega)
  exact h

/-- Two physical parity losses cannot make any selected cubic branch
isolated. If one becomes a leaf, every other branch has lost nothing. -/
theorem parity_loss_leaf (loss here out : Nat)
    (hb : loss≤2) (hl : here+out=loss)
    (hone : 3-here=1) :
    here=2∧out=0 := by omega

end Vivian271

#print axioms Vivian271.residual_small_shore_certificate
#print axioms Vivian271.five_complement_link
#print axioms Vivian271.singleton_barrier_impossible
#print axioms Vivian271.path_three_barrier_impossible

#print axioms Vivian271.general_matching_order_bound
#print axioms Vivian271.three_fixed_bound
#print axioms Vivian271.parity_loss_leaf

#print axioms Vivian271.power_room
#print axioms Vivian271.label_bound_mono
#print axioms Vivian271.general_odd_component_cut
#print axioms Vivian271.general_even_component_cut
#print axioms Vivian271.forest_partition_deficit
