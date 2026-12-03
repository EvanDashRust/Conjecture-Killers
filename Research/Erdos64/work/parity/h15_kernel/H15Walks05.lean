import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk5 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row255 = 0) : ∃ g ∈ gaps5, φ g = 0 :=
  literalForces 0 [9, 3, 7, 5, 6, 14, 8, 4, 12, 2, 11, 3, 7, 5, 13] row255 gaps5
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk17 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row204 = 0) : ∃ g ∈ gaps17, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 13] row204 gaps17
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk29 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row071 = 0) : ∃ g ∈ gaps29, φ g = 0 :=
  literalForces 1 [10, 4, 12, 2, 11, 3, 9, 11, 3, 7, 13, 5, 6, 8, 14] row071 gaps29
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk41 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row162 = 0) : ∃ g ∈ gaps41, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 11, 2, 12, 4, 8, 6, 14, 1, 10, 4, 8, 14, 1, 10, 12, 2, 11, 9] row162 gaps41
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk53 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row177 = 0) : ∃ g ∈ gaps53, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 7, 13, 5, 7, 13, 0, 9, 3, 11, 2, 12, 10, 1, 14, 8, 6, 5, 13, 0, 9, 11] row177 gaps53
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk65 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row238 = 0) : ∃ g ∈ gaps65, φ g = 0 :=
  literalForces 3 [7, 5, 13, 7, 3, 11, 9] row238 gaps65
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
