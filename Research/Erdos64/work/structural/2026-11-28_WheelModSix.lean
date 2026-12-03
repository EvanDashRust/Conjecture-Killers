import Std

namespace WheelModSix

def allowed (n : Nat) : Bool :=
  n % 6 != 2 && n % 6 != 4

/-- The rim and the six cycles formed by two unit spokes and a rim arc. -/
def threeWheel (a b c : Fin 6) : Bool :=
  [a.val+b.val+c.val, a.val+2, b.val+2, c.val+2,
   a.val+b.val+2, b.val+c.val+2, c.val+a.val+2].all allowed

theorem three_unit_spokes :
    ∀ a b c : Fin 6, threeWheel a b c → a = 5 ∧ b = 5 ∧ c = 5 := by decide

/-- A fourth spoke of length t ends r edges from one end of a rim arc
    of length 5 modulo 6. The other two rim arcs also have length 5 modulo 6. -/
def extraSpoke (r t : Fin 6) : Bool :=
  let s := 5-r.val
  let k := t.val+1
  [k+r.val, k+s+10, k+s, k+r.val+10, k+r.val+5, k+s+5].all allowed

theorem no_fourth_spoke : ∀ r t : Fin 6, extraSpoke r t = false := by decide

/-- The wheel residue contradiction has a parallel three-port formulation.
    The middle spoke of a physical path through three ports has length one. -/
theorem no_triangle_transit :
    ∀ i j : Fin 6, (i = 4 ∨ i = 5) → (j = 4 ∨ j = 5) →
      let h := (i.val+j.val+4)%6
      h ≠ 4 ∧ h ≠ 5 := by decide

#print axioms three_unit_spokes
#print axioms no_fourth_spoke
#print axioms no_triangle_transit

end WheelModSix
