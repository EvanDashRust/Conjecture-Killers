import H7BData

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7B

theorem walk0 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row009 = 0) : ∃ g ∈ gaps0, φ g = 0 :=
  literalForces 0 [3, 4, 1, 6, 2, 5, 3, 0, 6, 1, 4, 3, 5, 2, 6] row009 gaps0
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk1 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row009 = 0) : ∃ g ∈ gaps1, φ g = 0 :=
  literalForces 0 [3, 4, 1, 6, 2, 5, 4, 3, 0, 6, 1, 4, 5, 2, 6] row009 gaps1
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk2 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row018 = 0) : ∃ g ∈ gaps2, φ g = 0 :=
  literalForces 0 [3, 4, 5, 3, 4, 1, 6] row018 gaps2
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk3 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row009 = 0) : ∃ g ∈ gaps3, φ g = 0 :=
  literalForces 0 [3, 5, 2, 6, 1, 4, 5, 3, 0, 6, 2, 5, 4, 1, 6] row009 gaps3
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H7B
