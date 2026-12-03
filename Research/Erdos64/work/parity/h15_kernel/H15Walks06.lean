import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk6 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row237 = 0) : ∃ g ∈ gaps6, φ g = 0 :=
  literalForces 0 [9, 3, 7, 13, 0, 9, 11, 2, 12, 10, 1, 14, 6, 5, 13] row237 gaps6
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk18 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row243 = 0) : ∃ g ∈ gaps18, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 6, 8, 4, 10, 1, 14, 8, 6, 5, 13] row243 gaps18
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk30 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row262 = 0) : ∃ g ∈ gaps30, φ g = 0 :=
  literalForces 1 [10, 4, 12, 2, 11, 9, 3, 7, 5, 13, 7, 5, 6, 8, 14] row262 gaps30
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk42 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row259 = 0) : ∃ g ∈ gaps42, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 11, 3, 7, 5, 6, 8, 14, 1, 10, 4, 8, 6, 5, 13, 7, 3, 11, 9] row259 gaps42
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk54 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row060 = 0) : ∃ g ∈ gaps54, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 9, 0, 13, 5, 7, 3, 9, 11, 2, 12, 4, 10, 1, 14, 6, 5, 7, 13, 0, 9, 11] row060 gaps54
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk66 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row110 = 0) : ∃ g ∈ gaps66, φ g = 0 :=
  literalForces 4 [8, 6, 14, 8, 4, 10, 12] row110 gaps66
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
