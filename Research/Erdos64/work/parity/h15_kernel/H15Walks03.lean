import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk3 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row257 = 0) : ∃ g ∈ gaps3, φ g = 0 :=
  literalForces 0 [9, 3, 7, 5, 6, 14, 1, 10, 12, 2, 11, 3, 7, 5, 13] row257 gaps3
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk15 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row236 = 0) : ∃ g ∈ gaps15, φ g = 0 :=
  literalForces 0 [9, 11, 2, 12, 4, 8, 14, 1, 10, 4, 8, 14, 6, 5, 13] row236 gaps15
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk27 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row050 = 0) : ∃ g ∈ gaps27, φ g = 0 :=
  literalForces 1 [10, 4, 8, 14, 1, 10, 12, 2, 11, 3, 7, 13, 5, 6, 14] row050 gaps27
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk39 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row159 = 0) : ∃ g ∈ gaps39, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 0, 13, 7, 5, 6, 14, 1, 10, 12, 4, 8, 6, 5, 7, 13, 0, 9, 11] row159 gaps39
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk51 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row252 = 0) : ∃ g ∈ gaps51, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 7, 5, 13, 0, 9, 11, 2, 12, 10, 1, 14, 8, 6, 5, 7, 13, 0, 9, 3, 11, 9] row252 gaps51
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk63 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row240 = 0) : ∃ g ∈ gaps63, φ g = 0 :=
  literalForces 3 [7, 5, 13, 7, 3, 9, 11] row240 gaps63
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
