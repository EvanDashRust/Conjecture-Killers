import ClassTwoTheta
namespace ClassTwoData.A7
open ClassTwoTheta
set_option maxRecDepth 100000
set_option maxHeartbeats 5000000
def edges : List Edge := [(1,3),(2,4),(3,4),(0,5),(1,5),(3,5),(0,6),(2,6),(4,6)]
def chords : List Edge := [(1,3),(2,4),(3,4)]
theorem spanning : treeOK 7 edges chords = true := by decide
def r0 : Row := ⟨[[3,5],[3,1,5],[3,4,6,0,5]],[0,1,0,1,2,0,1,2,1,2,1,0,2,1],32⟩
def w0 : List ℤ := [0,-1,0]
def r1 : Row := ⟨[[4,6],[4,2,6],[4,3,5,0,6]],[0,1,0,1,2,0,1,2,1,2,1,0,2,1],32⟩
def w1 : List ℤ := [0,0,1]
def r2 : Row := ⟨[[3,5],[3,1,5],[3,4,2,6,0,5]],[0,1,0,2,1,0,2,1,2,0,1,2],32⟩
def w2 : List ℤ := [1,-1,0]
def r3 : Row := ⟨[[4,6],[4,2,6],[4,3,1,5,0,6]],[0,1,0,2,1,0,2,1,2,0,1,2],32⟩
def w3 : List ℤ := [-1,0,1]
def rows : List Row := [r0,r1,r2,r3]
def wedges : List (List ℤ) := [w0,w1,w2,w3]
theorem g0 : supported edges r0 = true ∧ wedge chords r0 = w0 := by decide
theorem g1 : supported edges r1 = true ∧ wedge chords r1 = w1 := by decide
theorem g2 : supported edges r2 = true ∧ wedge chords r2 = w2 := by decide
theorem g3 : supported edges r3 = true ∧ wedge chords r3 = w3 := by decide
theorem computed_wedges : rows.map (wedge chords) = wedges := by
  simp only [rows, wedges, List.map_cons, List.map_nil, g0.2,g1.2,g2.2,g3.2]
end ClassTwoData.A7
