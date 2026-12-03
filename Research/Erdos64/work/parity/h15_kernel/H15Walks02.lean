import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk2 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row250 = 0) : ∃ g ∈ gaps2, φ g = 0 :=
  literalForces 0 [9, 3, 7, 5, 6, 8, 14, 1, 10, 12, 4, 8, 6, 5, 13] row250 gaps2
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk14 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row234 = 0) : ∃ g ∈ gaps14, φ g = 0 :=
  literalForces 0 [9, 3, 11, 9, 3, 11, 2, 12, 10, 4, 8, 14, 6, 5, 13] row234 gaps14
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk26 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row080 = 0) : ∃ g ∈ gaps26, φ g = 0 :=
  literalForces 1 [10, 4, 8, 6, 5, 7, 3, 9, 11, 2, 12, 4, 8, 6, 14] row080 gaps26
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk38 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row202 = 0) : ∃ g ∈ gaps38, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 0, 13, 7, 5, 6, 8, 14, 1, 10, 4, 8, 6, 5, 7, 13, 0, 9, 11] row202 gaps38
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk50 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row261 = 0) : ∃ g ∈ gaps50, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 7, 5, 13, 0, 9, 11, 2, 12, 4, 10, 1, 14, 6, 5, 7, 13, 0, 9, 3, 11, 9] row261 gaps50
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk62 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row168 = 0) : ∃ g ∈ gaps62, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 10, 1, 14, 6, 5, 7, 13, 0, 9, 3, 11, 2, 12, 4, 8, 6, 14, 1, 10, 12, 2, 11, 9] row168 gaps62
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
