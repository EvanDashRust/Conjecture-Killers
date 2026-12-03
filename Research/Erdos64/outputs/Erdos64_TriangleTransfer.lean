import Std

namespace Erdos64.TriangleTransfer

/-- If at least one unit increment is available, ones and twos fill the
entire integer interval through the total of the increments. -/
theorem subset_interval (a b n : Nat) (ha : 1 ≤ a) (hn : n ≤ a + 2*b) :
    ∃ i ≤ a, ∃ j ≤ b, i + 2*j = n := by
  by_cases h : n ≤ 2*b
  · refine ⟨n % 2, by omega, n / 2, by omega, ?_⟩
    omega
  · refine ⟨n - 2*b, by omega, b, by omega, ?_⟩
    omega

/-- Physical paths with increments 2 and 4 realize each in-range target
that has the lower endpoint's parity. -/
theorem physical_interval (a b low target : Nat) (ha : 1 ≤ a)
    (hl : low ≤ target) (hu : target ≤ low + 2*a + 4*b)
    (hp : (target-low)%2 = 0) :
    ∃ i ≤ a, ∃ j ≤ b, low + 2*i + 4*j = target := by
  obtain ⟨i,hi,j,hj,eq⟩ := subset_interval a b ((target-low)/2) ha (by omega)
  exact ⟨i,hi,j,hj,by omega⟩

/-- Local demands, supply capacity and the cubic degree sum give the
induced edge bound used in the pseudoforest theorem. -/
theorem induced_edge_bound (v e boundary internalDemand externalDemand : Nat)
    (hs : 2*v ≤ internalDemand + externalDemand) (hc : internalDemand ≤ v)
    (hb : externalDemand ≤ boundary) (hdeg : 2*e+boundary = 3*v) :
    e ≤ v := by omega

#print axioms subset_interval
#print axioms physical_interval
#print axioms induced_edge_bound

end Erdos64.TriangleTransfer
