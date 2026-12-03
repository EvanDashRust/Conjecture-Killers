import H7AData

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7A

theorem walk0 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row008 = 0) : ∃ g ∈ gaps0, φ g = 0 :=
  literalForces 0 [5, 1, 3, 4, 2, 6, 4, 3, 1, 5, 0, 6, 2, 4, 6] row008 gaps0
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk1 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row008 = 0) : ∃ g ∈ gaps1, φ g = 0 :=
  literalForces 0 [5, 1, 3, 5, 0, 6, 2, 4, 3, 1, 5, 3, 4, 2, 6] row008 gaps1
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk2 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row008 = 0) : ∃ g ∈ gaps2, φ g = 0 :=
  literalForces 1 [3, 4, 2, 6, 4, 3, 1, 5, 3, 4, 6, 2, 4, 3, 5] row008 gaps2
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk3 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row010 = 0) : ∃ g ∈ gaps3, φ g = 0 :=
  literalForces 1 [3, 4, 2, 6, 4, 3, 5] row010 gaps3
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

theorem walk4 {A : Type*} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ row012 = 0) : ∃ g ∈ gaps4, φ g = 0 :=
  literalForces 1 [3, 4, 6, 2, 4, 3, 5] row012 gaps4
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z

end AbelianVoltage.H7A
