import Std

namespace Erdos64.TerminalSpectra

/-- The two-menu seed and the spent connector lengths in a port cycle. -/
theorem port_cycle_budget (r C L H : Nat) (hr : 2 ≤ r)
    (h : 2*L + 26 + 13*(r-2) ≤ H+C) (hc : C ≤ 13*r+4) :
    2*L ≤ H+4 := by omega

/-- The crossing boundary after summing the disjoint tree footprints. -/
theorem footprint_boundary (s I c m : Nat) (hs : 1 ≤ s)
    (hports : c+m+2*(s-1)+2*I=20*s) (hflip : m≤c) (hd : I≤s) :
    8*s+1≤c := by omega

/-- Optimal cap assembly classifies the joining and opposite-terminal defects. -/
theorem ring_parity (r s j : Nat) (hgap : s+j≤r%2)
    (hpar : (s+j)%2=r%2) : s+j=r%2 := by omega

/-- Three signs which XOR to zero cannot all be odd permutation signs. -/
theorem three_signs (a b c : Bool) (h : xor (xor a b) c = false) :
    a = false ∨ b = false ∨ c = false := by
  cases a <;> cases b <;> cases c <;> simp_all

/-- In the two-copy construction any positive excess to a multiple of 2D
    spans at least one entire period. -/
theorem mixed_period (D a m excess : Nat) (hs : 0 < excess)
    (heq : 2*D*a + excess = 2*D*m) : 2*D ≤ excess := by
  have hnot : ¬ m ≤ a := by
    intro hle
    have hm := Nat.mul_le_mul_left (2*D) hle
    omega
  have hma : a < m := by omega
  have hinc := Nat.mul_le_mul_left (2*D) (show a+1≤m by omega)
  rw [Nat.mul_succ] at hinc
  omega

/-- Each positive detour pays at least one cap mate; a rooted even cycle
    has at least one additional core mate. -/
theorem six_root_mates (delta caps total : Nat) (hgap : 118 ≤ delta)
    (hcharge : delta ≤ 39*caps) (hroot : caps+1 ≤ total)
    (heven : total%2=0) : 6 ≤ total := by omega

/-- Exterior tree edge capacity and the patch-union cut. -/
theorem exterior_bare (p k x a q n b : Nat) (hk : 1 ≤ k)
    (hx : 8*p+k ≤ x) (hn : 6*x+a+q ≤ n+18*(k-1))
    (hb : n ≤ 2*x+b) : 32*p+18+a+q ≤ b+14*k := by omega

/-- The port incidence bound uses one distinct bare neighbor per special double. -/
theorem minimum_auxiliaries (aux doubles bare direct singles : Nat)
    (hclass : doubles+bare+singles=aux) (hm : direct≤6)
    (hspecial : doubles≤8+bare) (hports : 40≤2*direct+2*doubles+singles) :
    20 ≤ aux := by omega

/-- Equality with the sole dyadic in the winding interval forces every block mate. -/
theorem all_blocks_used (r t : Nat) (h : 7*r+t = 8*r) : t=r := by omega

/-- Every non-Hamilton traversal of B spends at least one vertex of the chain deficit. -/
theorem long_chain_cost (D length outside skipped s budget mates : Nat)
    (hcycle : length+outside=D) (hskip : length+skipped≤D+1)
    (hscale : budget+outside+1<s) (hm : s≤mates+skipped) :
    budget<mates := by omega

/-- With D=32q, t=5q padding modules place the whole cycle inside the dyadic gap. -/
theorem absolute_chain_gap (q E length outside : Nat) (h : E+41 < 2*q)
    (hmin : 20*q+1 ≤ length) (hmax : length ≤ 30*q+41) (hout : outside ≤ E) :
    16*q < length+outside ∧ length+outside < 32*q := by omega

/-- The only power of two strictly above 4 times a dyadic r and at most 8r is 8r. -/
theorem sole_winding_power (j k : Nat)
    (hlo : 2^(j+2) < (2:Nat)^k) (hhi : (2:Nat)^k ≤ 2^(j+3)) : k=j+3 := by
  have step (a b : Nat) (h : a ≤ b) : (2:Nat)^a ≤ 2^b := by
    obtain ⟨w, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.pow_add]
    exact Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _)
  have hx : ¬ k ≤ j+2 := fun h => (Nat.not_lt_of_ge (step _ _ h)) hlo
  have hy : ¬ j+4 ≤ k := by
    intro h
    have hh := step _ _ h
    have hh' : 2^(j+4) = (2:Nat)^(j+3)*2 := by rw [Nat.pow_succ]
    have hp := Nat.two_pow_pos (j+3)
    omega
  omega

#print axioms port_cycle_budget
#print axioms footprint_boundary
#print axioms ring_parity
#print axioms three_signs
#print axioms mixed_period
#print axioms six_root_mates
#print axioms exterior_bare
#print axioms minimum_auxiliaries
#print axioms all_blocks_used
#print axioms long_chain_cost
#print axioms absolute_chain_gap
#print axioms sole_winding_power

end Erdos64.TerminalSpectra
