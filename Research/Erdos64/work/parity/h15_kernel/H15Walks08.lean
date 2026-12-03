import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk8 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row258 = 0) : ∃ g ∈ gaps8, φ g = 0 :=
  literalForces 0 [9, 3, 11, 2, 12, 4, 10, 1, 14, 6, 8, 14, 6, 5, 13] row258 gaps8
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk20 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row264 = 0) : ∃ g ∈ gaps20, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 6, 8, 4, 12, 2, 11, 3, 7, 5, 13] row264 gaps20
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk32 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps32, φ g = 0 :=
  literalForces 1 [10, 4, 12, 10, 1, 14, 6, 8, 4, 10, 12, 4, 8, 6, 14] row153 gaps32
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk44 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row166 = 0) : ∃ g ∈ gaps44, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 13, 0, 9, 3, 11, 2, 12, 4, 10, 1, 14, 8, 6, 14, 1, 10, 4, 12, 2, 11] row166 gaps44
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk56 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row214 = 0) : ∃ g ∈ gaps56, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 8, 6, 5, 7, 3, 9, 0, 13, 5, 6, 8, 4, 12, 2, 11, 9, 3, 7, 5, 13, 0, 9, 11] row214 gaps56
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk68 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row108 = 0) : ∃ g ∈ gaps68, φ g = 0 :=
  literalForces 4 [8, 6, 14, 8, 4, 12, 10] row108 gaps68
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
