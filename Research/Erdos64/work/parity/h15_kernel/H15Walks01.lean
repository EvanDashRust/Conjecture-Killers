import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem walk1 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row241 = 0) : ∃ g ∈ gaps1, φ g = 0 :=
  literalForces 0 [9, 3, 7, 5, 6, 8, 4, 12, 10, 1, 14, 8, 6, 5, 13] row241 gaps1
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk13 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row153 = 0) : ∃ g ∈ gaps13, φ g = 0 :=
  literalForces 0 [9, 3, 11, 9, 0, 13, 5, 7, 3, 9, 11, 3, 7, 5, 13] row153 gaps13
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk25 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row226 = 0) : ∃ g ∈ gaps25, φ g = 0 :=
  literalForces 0 [9, 11, 3, 9, 11, 2, 12, 4, 10, 1, 14, 8, 6, 5, 13] row226 gaps25
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk37 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row027 = 0) : ∃ g ∈ gaps37, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 1, 14, 6, 5, 7, 3, 9, 0, 13, 5, 7, 3, 11, 2, 12, 4, 8, 6, 14, 1, 10, 12, 2, 11, 9] row027 gaps37
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk49 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row254 = 0) : ∃ g ∈ gaps49, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 2, 11, 3, 7, 5, 13, 0, 9, 3, 7, 13, 0, 9, 11, 2, 12, 4, 8, 6, 5, 7, 3, 9, 11] row254 gaps49
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk61 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row115 = 0) : ∃ g ∈ gaps61, φ g = 0 :=
  literalForces 3 [7, 5, 6, 8, 4, 10, 12, 4, 8, 6, 14, 1, 10, 12, 4, 8, 6, 5, 7, 3, 11, 2, 12, 10, 4, 12, 10, 4, 12, 2, 11] row115 gaps61
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H15
