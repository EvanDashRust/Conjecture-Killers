import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk10 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row233 = 0) : ∃ g ∈ gaps10, φ g = 0 :=
  literalForces 0 [9, 3, 11, 2, 12, 4, 10, 12, 4, 10, 1, 14, 6, 5, 13] row233 gaps10
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk22 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row251 = 0) : ∃ g ∈ gaps22, φ g = 0 :=
  literalForces 0 [9, 11, 3, 7, 5, 6, 8, 14, 1, 10, 4, 8, 6, 5, 13] row251 gaps22
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk34 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps34, φ g = 0 :=
  literalForces 1 [10, 12, 4, 8, 6, 14, 8, 4, 12, 10, 1, 14, 6, 8, 14] row153 gaps34
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk46 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row199 = 0) : ∃ g ∈ gaps46, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 11, 2, 12, 4, 8, 14, 1, 10, 4, 12, 2, 11, 9] row199 gaps46
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk58 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row149 = 0) : ∃ g ∈ gaps58, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 8, 6, 5, 7, 3, 9, 0, 13, 5, 6, 8, 4, 12, 10, 1, 14, 8, 6, 5, 13, 0, 9, 11] row149 gaps58
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk70 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps70, φ g = 0 :=
  literalForces 5 [6, 8, 14, 6, 5, 7, 13, 5, 6, 14, 8, 6, 5, 13, 7] row153 gaps70
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
