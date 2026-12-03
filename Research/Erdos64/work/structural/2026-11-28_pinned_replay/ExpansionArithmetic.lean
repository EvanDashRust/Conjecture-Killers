import Std

namespace IndependentExpansion

/-- Three nonzero binary two-bit labels adding to zero give a rainbow triple. -/
theorem rainbow : ∀ a b c : Fin 4, 0 < a.val → 0 < b.val → 0 < c.val →
    a.val ^^^ b.val ^^^ c.val = 0 → a ≠ b ∧ a ≠ c ∧ b ≠ c := by decide +kernel

/-- Possible sorted deficiency triples after a binary incidence matrix with
n columns and n+2 rows gives a three-color partition of the rows. Each
column has one neighbor in each color class, of sizes a,b,c. -/
theorem deficit_patterns (n a b c : Nat) (size : a+b+c=n+2)
    (sorted₁ : a≤b) (sorted₂ : b≤c) (capacity : n≤3*a) :
    (3*a-n=0 ∧ 3*b-n=0 ∧ 3*c-n=6) ∨
    (3*a-n=0 ∧ 3*b-n=3 ∧ 3*c-n=3) ∨
    (3*a-n=1 ∧ 3*b-n=1 ∧ 3*c-n=4) ∨
    (3*a-n=2 ∧ 3*b-n=2 ∧ 3*c-n=2) := by
  have h : b = a ∨ b = a+1 := by omega
  rcases h with hb | hb
  · have h : c = a ∨ c = a+1 ∨ c = a+2 := by omega
    rcases h with hc | hc | hc <;> omega
  · have h : c = a+1 := by omega
    omega

/-- In the only recursive case, the next balanced bipartite graph has
strictly smaller parts. A part of size s has two distinct degree-two
vertices and contributes s-2 cubic columns. The new parts have size t. -/
theorem strict_descent (s t : Nat) (initial : 4≤s)
    (capacity : s-2≤3*t) (deficit : 3*t-(s-2)=2) :
    3*t=s ∧ 2≤t ∧ t<s := by omega

/-- Deficiencies on two sides of a cubic bipartite region of cut size
between two and five. Orient the bipartition by increasing size. -/
theorem small_cut (s t x y e : Nat) (sizes : s≤t)
    (left : 3*s=e+x) (right : 3*t=e+y)
    (small : 2≤x+y ∧ x+y≤5) :
    (x=1 ∧ y=1 ∧ s=t) ∨
    (x=0 ∧ y=3 ∧ t=s+1) ∨
    (x=2 ∧ y=2 ∧ s=t) ∨
    (x=1 ∧ y=4 ∧ t=s+1) := by
  have h : t = s ∨ t = s+1 := by omega
  rcases h with rfl | rfl <;> omega

/-- A balanced graph of minimum degree three with independence number at
least half its order minus one violates the proven expansion inequality. -/
theorem near_half (order columns rows : Nat) (even : order%2=0)
    (large : order/2≤columns+1) (disjoint : columns+rows≤order) :
    rows≤columns+2 := by omega

end IndependentExpansion

#print axioms IndependentExpansion.rainbow
#print axioms IndependentExpansion.deficit_patterns
#print axioms IndependentExpansion.strict_descent
#print axioms IndependentExpansion.small_cut
#print axioms IndependentExpansion.near_half
