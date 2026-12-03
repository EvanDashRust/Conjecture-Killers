import Std

namespace CubicModuloSix

/-- Suppressing all degree-two vertices gives b cubic vertices and k core
    edges. Phi gives the series-class budget. Each original series class has
    at least three edges. -/
theorem block_density (n e b k m phi : Nat)
    (core : 2*k = 3*b) (rank : 2*e = 2*n+b)
    (cost : k ≤ m+phi) (budget : 2*phi+3 ≤ m)
    (classes : 3*m ≤ e) : 5*e+3 ≤ 6*n := by omega

theorem component_surplus (n e : Nat)
    (order : 8 ≤ n) (density : 5*e+3 ≤ 6*n) :
    4*e+4 ≤ 5*n := by omega

theorem bridge_accounting (n e blocks localEdges : Nat)
    (tree : e+1 = localEdges+blocks)
    (localBound : 4*localEdges+4*blocks ≤ 5*n) :
    4*e+4 ≤ 5*n := by omega

theorem bipartite_exterior_impossible (n e deficient : Nat)
    (order : 3 ≤ n) (degrees : 2*e+deficient = 3*n)
    (ports : deficient ≤ 3) (density : 4*e+4 ≤ 5*n) :
    False := by omega

/-- d is the number of virtual-edge subdivisions used only to encode length
    modulo three in the selected cut. -/
theorem ordinary_cut_impossible (n h d : Nat)
    (cutLower : 6*n ≤ 5*h) (subdivisions : d ≤ 2)
    (blockBound : 5*(h+d)+3 ≤ 6*(n+d)) : False := by omega

/-- The physical once-subdivided torso has a cut one larger than the signed
    cut on the original cubic graph. -/
theorem signed_cut_impossible (n h d : Nat)
    (cutLower : 6*n+4 ≤ 5*(h+1)) (subdivisions : d ≤ 1)
    (blockBound : 5*(h+d)+3 ≤ 6*(n+d)) : False := by omega

#print axioms block_density
#print axioms component_surplus
#print axioms bridge_accounting
#print axioms bipartite_exterior_impossible
#print axioms ordinary_cut_impossible
#print axioms signed_cut_impossible

end CubicModuloSix
