import Std

/-! Arithmetic of the transfer from witnesses to simultaneous projections.
Graph inequalities are hypotheses. See AllOwners.md for their proofs. -/

namespace Eastern.Incidence

theorem unassigned {m R z : Nat} (hm : m ≤ 3) (hR : R ≤ 2*m)
    (balance : z + R = 3 + 3*(if m ≥ 2 then 1 else 0)) :
    3 ≤ m + 2*z := by split at balance <;> omega

/-- The proof counts ordinary and concatenated routes in separate graphs. -/
theorem allOwners
    {n e h a b x y p J j z r t B w₀ w₁ w₂ P K β p' X M α g S T f legs singles u : Nat}
    (degree : 2*e + 2*h + a + x = 4*n)
    (hE : b+x = 2*h) (hF : p+y = 2*h)
    (pack : n+j+z = h+4*a+3*p+2*J)
    (own : t+r = h) (assigned : J+B = t+w₂)
    (zero : w₀ ≤ B) (double₁ : 2*w₂ ≤ x+2*y) (double₂ : w₁+w₂ ≤ x+y+j)
    (components : b ≤ a+2*(t+w₀+w₁+w₂))
    (parts : P+K ≤ B) (cost : β ≤ 2*K+2*z)
    (repack : p ≤ p'+j+P) (splitpack : p' ≤ X+M)
    (third : α ≤ 2*r+g+S+T+β)
    (exterior : X+b+g ≤ 2*t+2*r+α)
    (eight : u ≤ 2*r) (four : f+legs+T ≤ 2*(r+u))
    (one : singles+u+S ≤ t) (count : M = f+legs+singles) :
    17*e + 4*x + B ≤ 32*n := by
  have hr : 2*r ≤ a+3*x+2*(B+y+j) := by omega
  have hX : X ≤ x+2*r+S+T+β := by omega
  have hM : M+S+T ≤ t+4*r := by omega
  have hh : h ≤ x+y+j+5*r+2*B+2*z := by omega
  omega

end Eastern.Incidence

#print axioms Eastern.Incidence.unassigned
#print axioms Eastern.Incidence.allOwners
