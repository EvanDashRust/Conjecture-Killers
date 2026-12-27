import Std

/-! Conditional arithmetic for PhaseTree.md. The physical interpretation
    and finite induction table are separate. -/
namespace Eastern.PhaseTree

theorem score
    {a X d A P K C W u L r w δ f g loss R T : Int}
    (blank : A = a+X)
    (pieces : P+X+L = 3*K+2*a+2*u+r)
    (cost : C = 2-K-u+X+f+g-d)
    (routes : W ≤ f+g+loss)
    (packingScore : R = 8*P-13*A-24*W-10*(u+L))
    (groupCharge : T = 8*C+4+d+2*w+10*δ-6*r+6*(u+L)-A) :
    60-21*d-24*loss+6*w+30*δ-10*r-R ≤ 3*T := by omega

theorem mixed
    {T w δ R d loss : Int} (hw : w = 0 ∨ w = 1)
    (charge : 0 ≤ δ) (dual : 0 ≤ d ∧ d ≤ 2)
    (leg : (d = 2 ∧ loss = 0) ∨ (d < 2 ∧ loss = 1))
    (score : 60-21*d-24*loss+6*w+30*δ-R ≤ 3*T)
    (single : w = 0 → R ≤ 18 ∧ (d = 1 → R ≤ 15))
    (double : w = 1 → R ≤ 24 ∧ (d = 1 → R ≤ 21)) :
    0 ≤ T := by omega

theorem clean
    {T w D d δ X H : Int}
    (hw : w = 0 ∨ w = 1) (nonneg : 0 ≤ D)
    (endpoints : 2*(H-1)+2*δ-4*w+X-d ≤ 4*D)
    (defn : T = 6*D-(2*(H-1)+2*δ-4*w+X-d)-2*w)
    (tight : w = 1 → D = 0 → H = 2 ∧ d = 2 ∧
      ((δ = 0 ∧ X ≤ 2) ∨ (δ = 1 ∧ X = 0))) :
    0 ≤ T := by omega

theorem companion
    {Rc r X K M gain : Int} (n : gain = M-K+X)
    (nonneg : 0 ≤ gain)
    (exposure : X ≤ 3*gain+2-r) (protectedSite : 0 < r → gain = 0 → X = 0)
    (value : Rc = 8*(3*K+r-X)-13*X-24*M) :
    Rc ≤ 6+5*r-15*gain ∧
      (r = 0 → Rc ≤ 6) ∧ (r = 1 → Rc ≤ 8) ∧ (r = 2 → Rc ≤ 16) := by omega

theorem mixedClean
    {T δ r Rc Rm : Int}
    (charge : 0 ≤ δ) (rem : 0 ≤ r ∧ r ≤ 2)
    (score : 21+30*δ-10*r-Rm-Rc ≤ 3*T)
    (mixedPart : Rm ≤ 12)
    (cleanPart : (r = 0 → Rc ≤ 6) ∧ (r = 1 → Rc ≤ 8) ∧ (r = 2 → Rc ≤ 16))
    (cases : r = 0 ∨ 1 ≤ δ) :
    0 ≤ T := by omega

theorem residual
    {T Rm A C u L : Int}
    (nonneg : 0 ≤ u ∧ 0 ≤ L ∧ 0 ≤ C)
    (score : 6-Rm ≤ 3*T)
    (tree : 5 ≤ A → Rm ≤ -3)
    (defn : T = 8*C+2+6*(u+L)-A)
    (chain : u+L+C = 0 → A ≤ 4 → A ≤ 2) :
    0 ≤ T := by omega

theorem identity
    {n e q Λ x t w a d X C D m δ r u L T ρ E U F B : Int}
    (edges : q = 2*n-e) (gap : Λ = 8*q-n)
    (rank : 2*t = a+x+2*w-2*ρ)
    (incidence : U = x+d-X-2*w)
    (first : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (second : q = 4*t+ρ+E-U-F-B+m-C+δ-3*w)
    (rem : D = m+C+2*δ-r)
    (total : T = 8*C+4*m+d+2*w+10*δ-6*r+6*(u+L)-a-X) :
    2*(43*n-23*e) = 12*ρ+10*E+7*U+8*F+8*B+T := by omega

theorem density
    {n e ρ E U F B T ε : Int}
    (eq : 2*(43*n-23*e) = 12*ρ+10*E+7*U+8*F+8*B+T)
    (transfer : 0 ≤ T)
    (base : 4*ε ≤ E) (outside : 2*ε ≤ U) (four : 2*ε ≤ F) (eight : 2*ε ≤ B) :
    6*ρ+43*ε ≤ 43*n-23*e := by omega

end Eastern.PhaseTree
#print axioms Eastern.PhaseTree.score
#print axioms Eastern.PhaseTree.mixed
#print axioms Eastern.PhaseTree.clean
#print axioms Eastern.PhaseTree.companion
#print axioms Eastern.PhaseTree.mixedClean
#print axioms Eastern.PhaseTree.residual
#print axioms Eastern.PhaseTree.identity
#print axioms Eastern.PhaseTree.density
