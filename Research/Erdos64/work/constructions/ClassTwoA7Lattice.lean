import ClassTwoLattice
import ClassTwoA7Data
namespace ClassTwoData.A7
open ClassTwoLattice ClassTwoTheta
set_option maxHeartbeats 10000000
set_option maxRecDepth 100000
def t0 : List (Nat × ℤ) := [(0,-1),(2,1)]
theorem span0 : (combine wedges t0 : Vec 3) = (1 : ℤ) • basis 0 := by
  funext u; revert u; decide
def t1 : List (Nat × ℤ) := [(0,-1)]
theorem span1 : (combine wedges t1 : Vec 3) = (1 : ℤ) • basis 1 := by
  funext u; revert u; decide
def t2 : List (Nat × ℤ) := [(0,-1),(2,1),(3,1)]
theorem span2 : (combine wedges t2 : Vec 3) = (1 : ℤ) • basis 2 := by
  funext u; revert u; decide
theorem basis_multiple (j : Fin 3) : ∃ terms : List (Nat × ℤ),
    (combine wedges terms : Vec 3) = (1 : ℤ) • basis j := by
  obtain ⟨j,hj⟩ := j
  have h : j=0 ∨ j=1 ∨ j=2 := by omega
  rcases h with rfl|rfl|rfl
  · exact ⟨t0,span0⟩
  · exact ⟨t1,span1⟩
  · exact ⟨t2,span2⟩
theorem every_geometry : ∀ r ∈ rows, geometry r=true := by decide
theorem commutators_killed {B : Type*} [AddCommGroup B] (f : Vec 3 →+ B)
    (kill : ∀ i : Nat, f (vector (rows.map (wedge chords)) i)=0)
    (j : Fin 3) : f (basis j)=0 := by
  obtain ⟨terms, h⟩ := basis_multiple j
  rw [computed_wedges] at kill
  have z := killed f wedges kill terms
  rw [h, map_zsmul] at z
  simpa using z
#print axioms basis_multiple
#print axioms commutators_killed
end ClassTwoData.A7
