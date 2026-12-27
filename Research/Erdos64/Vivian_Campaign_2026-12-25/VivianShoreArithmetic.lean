import Lean

/-! Pass 249/250: formal arithmetic obligations from the shore and switch proofs.
    This file does NOT formalize the reservoir, path/disjointness or small-core theorems. -/
namespace Erdos64Vivian

theorem forest_cut_at_least_five (s e b : Nat)
    (hs : 3 ≤ s) (he : e + 1 ≤ s) (hc : 3*s = 2*e+b) :
    5 ≤ b := by omega

theorem forest_cut_general (s e b : Nat)
    (hs : 1 ≤ s) (he : e + 1 ≤ s) (hc : 3*s = 2*e+b) :
    s+2 ≤ b := by omega

-- Four-part cut counts: direct edge incidence counting.
theorem cut_uncross_identity (xy xz xt yz yt zt : Nat) :
    (xz+xt+yz+yt)+(xy+xt+yz+zt) =
      (xy+xz+xt)+(xt+yt+zt)+2*yz := by omega

theorem cut_uncross_identity_wings (xy xz xt yz yt zt : Nat) :
    (xz+xt+yz+yt)+(xy+xt+yz+zt) =
      (xy+yz+yt)+(xz+yz+zt)+2*xt := by omega

theorem three_cuts_cannot_cross
    (xy xz xt yz yt zt : Nat)
    (hx : 3 ≤ xy+xz+xt) (hy : 3 ≤ xy+yz+yt)
    (hz : 3 ≤ xz+yz+zt) (ht : 3 ≤ xt+yt+zt)
    (ha : xz+xt+yz+yt = 3) (hb : xy+xt+yz+zt = 3) :
    False := by omega

theorem crossing_four_cut_smaller_wing
    (xy xz xt yz yt zt : Nat)
    (hx : 3 ≤ xy+xz+xt) (hy : 3 ≤ xy+yz+yt)
    (hz : 3 ≤ xz+yz+zt) (ht : 5 ≤ xt+yt+zt)
    (ha : xz+xt+yz+yt = 4) (hb : xy+xt+yz+zt = 4)
    (hxy : 1 ≤ xy) (hxz : 1 ≤ xz) :
    xt+yt+zt = 5 ∧ xy+xz+xt = 3 ∧ yz = 0 ∧
      (xy+yz+yt=3 ∨ xz+yz+zt=3) := by omega

-- A three-fan gives three within-port-pair arc differences.
theorem three_contact_cycle_divisibility
    (g l a b c : Int) (hs : l=a+b+c)
    (ha : g ∣ l-2*a) (hb : g ∣ l-2*b) (hc : g ∣ l-2*c) :
    g ∣ l := by
  obtain ⟨x,hx⟩ := ha
  obtain ⟨y,hy⟩ := hb
  obtain ⟨z,hz⟩ := hc
  refine ⟨x+y+z, ?_⟩
  simp only [Int.mul_add]
  omega

theorem theta_chord_divisibility (g l1 l2 l w : Int)
    (hs : l1+l2-l=2*w)
    (ha : g ∣ l1) (hb : g ∣ l2) (hc : g ∣ l) : g ∣ 2*w := by
  obtain ⟨x,hx⟩ := ha
  obtain ⟨y,hy⟩ := hb
  obtain ⟨z,hz⟩ := hc
  refine ⟨x+y-z, ?_⟩
  simp only [Int.mul_sub, Int.mul_add]
  omega

theorem two_cycle_switch (l : Nat) (hl : 3 ≤ l) :
    (l-2)+1+2 = 2+(l-1) := by omega

theorem switch_pair_same_endpoints (base gap : Nat) (hgap : gap=1 ∨ gap=2) :
    ∃ copies : Nat, 1 ≤ copies ∧ copies ≤ 2 ∧
      copies*(base+gap)=copies*base+2 := by
  rcases hgap with h | h
  · exact ⟨2, by omega, by omega, by simp [h]; omega⟩
  · exact ⟨1, by omega, by omega, by simp [h]⟩

-- Three pairwise route closures: tree distances have even total on each side.
theorem three_route_parity
    (b0 b1 b2 t01 t12 t20 u01 u12 u20 : Nat)
    (ht : (t01+t12+t20)%2=0) (hu : (u01+u12+u20)%2=0) :
    (b0+b1+t01+u01)%2=0 ∨ (b1+b2+t12+u12)%2=0 ∨
      (b2+b0+t20+u20)%2=0 := by omega

theorem exact_even_target (base target switches : Nat)
    (hp : base%2=target%2) (hle : base≤target)
    (hcap : target≤base+2*switches) :
    ∃ k, k≤switches ∧ base+2*k=target := by
  refine ⟨(target-base)/2, ?_, ?_⟩ <;> omega

-- The small-shore high-vertex forest count in Pass 249.
theorem chordless_high_count (m k e cross : Nat)
    (hm : 2 ≤ m) (he : e+2 ≤ m) (hcross : cross≤2*k)
    (hsum : 3*m=2*e+cross) : m+4≤2*k := by omega

#print axioms forest_cut_at_least_five
#print axioms crossing_four_cut_smaller_wing
#print axioms three_contact_cycle_divisibility
#print axioms theta_chord_divisibility
#print axioms switch_pair_same_endpoints
#print axioms three_route_parity
#print axioms exact_even_target
end Erdos64Vivian
