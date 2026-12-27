import Std

/-!
The finite graph proof supplies the circuit reduction, the price menus,
the transition counts and the independent arrival bounds. These lemmas
check the two uniform tails of the price test and the final count.
-/
namespace Erdos64.PeriodicOverlap

theorem phaseBounds {r j k e initial last marks : Nat} {delta : Int}
    (pivot : e ≤ 1) (hi : initial ≤ 3) (endhi : last ≤ 3)
    (diff : -(k:Int) ≤ delta ∧ delta ≤ k)
    (amount : marks ≤ j ∧ j + e ≤ marks + 1)
    (phase : (last:Int) = initial + ((r:Int) + e - 1) - 4*marks + delta) :
    r ≤ 4*j + k + 4 ∧ 4*j + 3*e ≤ r+k+6 := by omega

theorem manyDiagonal {r j k e : Nat} (h : 4*j + 3*e ≤ r+k+6)
    (t : 5 ≤ j) : 10 ≤ r+k+e ∧ 3*j+e ≤ r+k+2 := by omega

theorem largeMenu {r j e : Nat} (a : j ≤ r) (b : j ≤ 4)
    (c : e ≤ 1) : 3*j+e ≤ r+8+2 := by omega

theorem finiteBox {r j k : Nat} (a : r ≤ 4*j+k+4)
    (b : j ≤ 4) (c : k ≤ 9) : r ≤ 29 := by omega

theorem accounting {p x y z w b m u v loss : Nat}
    (sockets : 2*m+b = 5*p+5*x+6*y+6*z+7*w)
    (short : 3*u+2*v ≤ p+y)
    (choice : 4*loss ≤ 9*u+4*v+2*x)
    (states : 4*m ≤ 9*p+9*x+10*y+10*z+13*w+loss) :
    p+2*x+5*y+8*z+4*w ≤ 8*b ∧ 5*p+7*x+12*y+14*z+17*w ≤ 40*b := by
  omega

theorem noCore {n b : Nat} (pos : 0 < n) (small : n ≤ 40*b)
    (budget : 100*b ≤ n) : False := by omega

theorem remainder {n b z covered loss : Nat}
    (vertices : n = covered+z) (damage : loss ≤ b+3*z)
    (region : covered ≤ 40*loss) : n ≤ 40*b+121*z := by omega

#print axioms phaseBounds
#print axioms manyDiagonal
#print axioms largeMenu
#print axioms finiteBox
#print axioms accounting
#print axioms noCore
#print axioms remainder

end Erdos64.PeriodicOverlap
