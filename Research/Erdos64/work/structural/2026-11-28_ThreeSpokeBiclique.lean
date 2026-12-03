import Std

namespace ThreeSpokeBiclique

set_option maxHeartbeats 0
set_option maxRecDepth 200000

def good (n : Nat) : Bool := n % 6 != 2 && n % 6 != 4

/-- Compare each of the three column pairs with the unit row. -/
def rowCycles (a b c : Nat) : Bool :=
  good (2+a+b) && good (2+b+c) && good (2+c+a)

/-- The three rectangles avoiding the unit row, then the six Hamiltonian
cycles through all three rows. Letter pairs (a,d), (b,e), (c,f) are columns. -/
def crossCycles (a b c d e f : Nat) : Bool :=
  [a+d+b+e, b+e+c+f, c+f+a+d,
   2+a+b+e+f, 2+a+c+f+e, 2+b+a+d+f,
   2+b+c+f+d, 2+c+a+d+e, 2+c+b+e+d].all good

/-- No residues on the six other paths of K3,3 can avoid both 2 and 4
modulo six when the three edges at the remaining row vertex are real. -/
theorem three_actual_spokes :
    ∀ a b c d e f : Fin 6,
      (rowCycles a b c && rowCycles d e f && crossCycles a b c d e f) = false := by
  decide

#print axioms three_actual_spokes
end ThreeSpokeBiclique
