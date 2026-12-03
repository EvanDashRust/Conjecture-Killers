import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk4 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row126 = 0) : ∃ g ∈ gaps4, φ g = 0 :=
  literalForces 0 [9, 3, 7, 5, 6, 14, 1, 10, 12, 4, 8, 6, 5, 7, 13] row126 gaps4
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk16 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row230 = 0) : ∃ g ∈ gaps16, φ g = 0 :=
  literalForces 0 [9, 11, 2, 12, 10, 1, 14, 8, 4, 10, 1, 14, 6, 5, 13] row230 gaps16
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk28 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row229 = 0) : ∃ g ∈ gaps28, φ g = 0 :=
  literalForces 1 [10, 4, 8, 14, 6, 5, 13, 7, 3, 11, 2, 12, 4, 8, 14] row229 gaps28
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk40 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row119 = 0) : ∃ g ∈ gaps40, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 11, 2, 12, 4, 8, 6, 14, 1, 10, 4, 8, 6, 14, 1, 10, 12, 2, 11] row119 gaps40
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk52 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row268 = 0) : ∃ g ∈ gaps52, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 7, 5, 13, 7, 3, 11, 2, 12, 10, 1, 14, 6, 5, 13, 0, 9, 3, 7, 13, 0, 9] row268 gaps52
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk64 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps64, φ g = 0 :=
  literalForces 3 [7, 5, 13, 7, 3, 9, 11, 3, 7, 13, 5, 7, 3, 11, 9] row153 gaps64
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
