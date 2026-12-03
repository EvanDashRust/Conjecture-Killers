import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk11 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row267 = 0) : ∃ g ∈ gaps11, φ g = 0 :=
  literalForces 0 [9, 3, 11, 2, 12, 10, 4, 8, 14, 6, 5, 13, 7, 5, 13] row267 gaps11
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk23 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row228 = 0) : ∃ g ∈ gaps23, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 6, 14, 1, 10, 12, 4, 8, 6, 5, 13] row228 gaps23
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk35 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row223 = 0) : ∃ g ∈ gaps35, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 0, 13, 5, 6, 8, 4, 12, 10, 4, 12, 10, 1, 14, 6, 5, 13, 0, 9] row223 gaps35
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk47 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row224 = 0) : ∃ g ∈ gaps47, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 11, 3, 7, 5, 6, 8, 14, 6, 5, 7, 3, 11, 9] row224 gaps47
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk59 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps59, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 8, 6, 5, 7, 3, 9, 0, 13, 7, 3, 11, 2, 12, 10, 4, 12, 2, 11, 3, 7, 13, 0, 9] row153 gaps59
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk71 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row259 = 0) : ∃ g ∈ gaps71, φ g = 0 :=
  literalForces 5 [6, 8, 14, 6, 5, 13, 7] row259 gaps71
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
