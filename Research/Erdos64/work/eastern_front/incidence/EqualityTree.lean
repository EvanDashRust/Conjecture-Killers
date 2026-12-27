import Std

/-! Conditional arithmetic for EqualityTree.md. Physical labels and the
    tree certificate have independent proofs. -/
namespace Eastern.EqualityTree

theorem root
    {T R d loss : Int}
    (hd : 0 ≤ d ∧ d ≤ 2)
    (defeat : T = 0)
    (hl : (d < 2 ∧ loss = 1) ∨ (d = 2 ∧ loss = 0))
    (score : 60 - 21*d - 24*loss - R ≤ 3*T)
    (tree : R ≤ 18 ∧ (d = 1 → R ≤ 15)) :
    (d = 1 ∧ R = 15) ∨ (d = 2 ∧ R = 18) := by omega

theorem independent
    {T A C u L K M X f g p : Int}
    (nn : 0 ≤ C ∧ 0 ≤ u ∧ 0 ≤ L)
    (defeat : T = 0)
    (charge : T = 8*C+6+6*(u+L)-A)
    (cost : C = -K-u+X+f+g)
    (pack : K+u-X ≤ M)
    (four : M ≤ f+2)
    (eight : p ≤ g+2) :
    A-8*p ≥ -26 ∧ p ≤ C+4 ∧ A ≥ 6 := by omega

theorem residual
    {T A C u L M K f g X p : Int}
    (nn : 0 ≤ C ∧ 0 ≤ u ∧ 0 ≤ L)
    (defeat : T = 0)
    (charge : T = 8*C+6+6*(u+L)-A)
    (cost : C = -K-u+X+f+g)
    (pack : K+u-X ≤ M)
    (legs : M ≤ f+g)
    (indep : A-8*p ≥ -26)
    (table : A ≥ 7 → A-8*p ≤ -50) :
    A = 6 ∧ C = 0 ∧ u = 0 ∧ L = 0 ∧ M = K-X ∧ M = f+g := by omega

theorem fourLegs
    {M f g j : Int}
    (nn : 0 ≤ j)
    (total : M = f+g)
    (owner : M ≤ f+2)
    (free : M-j ≤ f)
    (both : 1 ≤ g)
    (third : 1 ≤ j → 2 ≤ g) :
    4 ≤ 2+j ∧ g = 2 := by omega

theorem endpoints
    {b2 b4 b6 s3 : Bool}
    (h24 : b2 ≠ b4)
    (h46 : b4 ≠ b6)
    (h36 : s3 ≠ b6) :
    b2 ≠ s3 := by
  cases b2 <;> cases b4 <;> cases b6 <;> cases s3 <;> simp_all

theorem density
    {n e ρ E U F B T ε m : Int}
    (eq : 2*(43*n-23*e) = 12*ρ+10*E+7*U+8*F+8*B+T)
    (transfer : m ≤ T)
    (base : 4*ε ≤ E) (outside : 2*ε ≤ U) (four : 2*ε ≤ F) (eight : 2*ε ≤ B) :
    12*ρ+86*ε+m ≤ 2*(43*n-23*e) := by omega

end Eastern.EqualityTree

#print axioms Eastern.EqualityTree.root
#print axioms Eastern.EqualityTree.independent
#print axioms Eastern.EqualityTree.residual
#print axioms Eastern.EqualityTree.fourLegs
#print axioms Eastern.EqualityTree.endpoints
#print axioms Eastern.EqualityTree.density
