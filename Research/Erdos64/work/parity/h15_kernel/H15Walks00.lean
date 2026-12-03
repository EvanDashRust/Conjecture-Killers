import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk0 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row263 = 0) : ∃ g ∈ gaps0, φ g = 0 :=
  literalForces 0 [9, 3, 7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 7, 5, 13] row263 gaps0
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk12 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row235 = 0) : ∃ g ∈ gaps12, φ g = 0 :=
  literalForces 0 [9, 3, 11, 2, 12, 10, 4, 12, 10, 4, 8, 14, 6, 5, 13] row235 gaps12
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk24 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps24, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 13, 7, 3, 11, 9, 0, 13, 5, 7, 13] row153 gaps24
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk36 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row225 = 0) : ∃ g ∈ gaps36, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 0, 13, 5, 6, 8, 14, 1, 10, 12, 4, 8, 14, 6, 5, 13, 0, 9, 11] row225 gaps36
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk48 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row123 = 0) : ∃ g ∈ gaps48, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 8, 6, 5, 7, 13, 0, 9, 3, 11, 2, 12, 10, 4, 8, 6, 14, 1, 10, 4, 12, 2, 11, 9] row123 gaps48
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk60 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row231 = 0) : ∃ g ∈ gaps60, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 8, 6, 5, 7, 3, 9, 11, 2, 12, 10, 4, 12, 10, 1, 14, 6, 5, 13, 0, 9, 3, 11, 9] row231 gaps60
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
