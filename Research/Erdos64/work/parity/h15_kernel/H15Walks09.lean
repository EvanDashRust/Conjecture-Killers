import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk9 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row140 = 0) : ∃ g ∈ gaps9, φ g = 0 :=
  literalForces 0 [9, 3, 11, 2, 12, 4, 10, 12, 4, 8, 14, 6, 5, 7, 13] row140 gaps9
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk21 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row260 = 0) : ∃ g ∈ gaps21, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 6, 8, 4, 12, 10, 1, 14, 6, 5, 13] row260 gaps21
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk33 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row048 = 0) : ∃ g ∈ gaps33, φ g = 0 :=
  literalForces 1 [10, 4, 12, 10, 4, 12, 2, 11, 9, 3, 7, 13, 5, 6, 14] row048 gaps33
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk45 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row076 = 0) : ∃ g ∈ gaps45, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 0, 13, 5, 6, 8, 14, 6, 5, 7, 13, 0, 9, 11] row076 gaps45
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk57 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row195 = 0) : ∃ g ∈ gaps57, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 8, 6, 5, 7, 3, 9, 0, 13, 5, 6, 8, 4, 12, 10, 1, 14, 6, 5, 13, 7, 3, 11, 9] row195 gaps57
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk69 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row061 = 0) : ∃ g ∈ gaps69, φ g = 0 :=
  literalForces 5 [6, 8, 14, 6, 5, 7, 13] row061 gaps69
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
