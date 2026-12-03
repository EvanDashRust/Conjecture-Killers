import Mathlib.Data.Fintype.Pigeonhole

namespace TriangleExpansion

/-- Two shorter one-ear cycles must belong to the narrow integer band.
The hypotheses give the two forbidden intervals after minimality is used. -/
theorem shorter_band {P L a b c : Int} (hL : P < L) (hc : 0 < c)
    (sum : a+b = L+2*c) (aP : a ≤ P) (bP : b ≤ P)
    (badA : ¬ (2*P ≤ 3*a ∧ a ≤ P)) (badB : ¬ (2*P ≤ 3*b ∧ b ≤ P))
    (badA' : ¬ (P ≤ 3*a ∧ 2*a ≤ P)) (badB' : ¬ (P ≤ 3*b ∧ 2*b ≤ P)) :
    P/2+1 ≤ a ∧ a ≤ (2*P-1)/3 ∧ P/2+1 ≤ b ∧ b ≤ (2*P-1)/3 := by
  omega

/-- The complete integral two-ear calculation, including cyclic order
of the contacts, and exclusion of a shared internal vertex when it would
itself give a proper ear across displacement x. -/
theorem two_ear_geometry {P L s t c d : Int} (_pos : 8 ≤ P) (hL : P < L)
    (h1 : P/2+1 ≤ s+c) (h2 : s+c ≤ (2*P-1)/3)
    (h3 : P/2+1 ≤ L-s+c) (h4 : L-s+c ≤ (2*P-1)/3)
    (h5 : P/2+1 ≤ t+d) (h6 : t+d ≤ (2*P-1)/3)
    (h7 : P/2+1 ≤ L-t+d) (h8 : L-t+d ≤ (2*P-1)/3) :
    let A := P/2+1
    let B := (2*P-1)/3
    let x := (P+L-2*B)/2
    0 < x ∧ x < s ∧ s < x+t ∧ x+t < L ∧
    B-A < L-2*x ∧
    2*P ≤ 3*(2*x+t-s+c+d) ∧ 2*x+t-s+c+d ≤ P := by
  dsimp
  omega

/-- A strict majority intersects any permutation of itself. -/
theorem pair_under_permutation {V : Type*} [Fintype V] [DecidableEq V]
    (active : Finset V) (f : V ≃ V) (many : Fintype.card V < 2 * active.card) :
    ∃ i ∈ active, f i ∈ active := by
  classical
  by_contra! none
  have dis : Disjoint active (active.map f.toEmbedding) := Finset.disjoint_left.mpr (by
    intro j hj h
    obtain ⟨i,hi,rfl⟩ := Finset.mem_map.mp h
    exact none i hi hj)
  have hcard := Finset.card_union_of_disjoint dis
  have hle := Finset.card_le_card (Finset.subset_univ (active ∪ active.map f.toEmbedding))
  simp only [Finset.card_map,Finset.card_univ] at hcard hle
  omega

end TriangleExpansion

namespace TriangleExpansion

/-- Sharp two-shift obstruction for leaving one triangle unexpanded,
at the unique boundary L=P+1, P=6d+4. The same first summand cannot
simultaneously realize the lower and upper escape lengths. -/
theorem mixed_boundary {q u v v' : Int} (positive : 1 ≤ q)
    (u1 : 3*q+3 ≤ u) (u2 : u ≤ 4*q+3)
    (v1 : 3*q+3 ≤ v) (v2 : v ≤ 4*q+3)
    (v1' : 3*q+3 ≤ v') (v2' : v' ≤ 4*q+3) :
    let P := 6*q+4
    let L := P+1
    let B := 4*q+3
    let x := (P+L-2*B)/2
    (B < 2*x-L+u+v ∧ 2*x-L+u+v < L) ∨
    (B < 2*(x+1)-L+u+v' ∧ 2*(x+1)-L+u+v' < L) := by
  dsimp
  omega

end TriangleExpansion
