import Std

/-! Conditional arithmetic for DualRoot.md. The finite tree transition
    certificate and interpretation as physical packings are separate. -/
namespace Eastern.DualRoot

theorem packing
    {m z p f g loss : Int}
    (hl : 0 ≤ loss) (owner : m ≤ f+2)
    (remove : p ≤ 2 → m+1 ≤ f+p+loss)
    (few : p ≤ 2 → z+p ≤ g+1) (many : 3 ≤ p → z+2 ≤ g) :
    m+z ≤ f+g+loss := by omega

/-- Equation (2). The charge δ is zero on singles. -/
theorem score
    {a X d A P K C W u L r w δ f g loss R T : Int}
    (blank : A = a+X)
    (pieces : P+X+L = 3*K+2*a+2*u+r)
    (cost : C = 2-K-u+X+f+g-d)
    (routes : W ≤ f+g+loss)
    (packingScore : R = 66*P-108*A-3*a-198*W)
    (groupCharge : T = 66*C+34+8*d+18*w+84*δ-50*r+50*(u+L)-7*a-8*X) :
    498-174*d-198*loss+54*w+252*δ-84*r+84*(u+L)-R ≤ 3*T := by omega

theorem mixed
    {T w δ δx R : Int} (hw : w = 0 ∨ w = 1)
    (charge : 0 ≤ δx ∧ δx ≤ δ)
    (score : 126+54*w+252*δ-R ≤ 3*T)
    (single : w = 0 → R ≤ 126) (double : w = 1 → R ≤ 180) :
    4*δx ≤ T := by omega

theorem clean
    {T w D d δ δx X H : Int}
    (hw : w = 0 ∨ w = 1) (cap : 0 ≤ δx ∧ δx ≤ 2) (nonneg : 0 ≤ D)
    (single : w = 0 → δx = 0)
    (two : δx = 2 → 2 ≤ D) (endpoints : 2*(H-1)+2*δ-4*w+X-d ≤ 4*D)
    (defn : T = 50*D-8*(2*(H-1)+2*δ-4*w+X-d)-14*w)
    (tight : w = 1 → D = 0 → H = 2 ∧ d = 2 ∧ δx = 0 ∧
      ((δ = 0 ∧ X ≤ 2) ∨ (δ = 1 ∧ X = 0))) :
    4*δx ≤ T := by omega

theorem companion
    {Rc r X K M gain : Int} (n : gain = M-K+X)
    (nonneg : 0 ≤ gain)
    (exposure : X ≤ 3*gain+2-r) (protectedSite : 0 < r → gain = 0 → X = 0)
    (value : Rc = 66*(3*K+r-X)-108*X-198*M) :
    Rc ≤ 48+42*r-126*gain ∧
      (r = 0 → Rc ≤ 48) ∧ (r = 1 → Rc ≤ 66) ∧ (r = 2 → Rc ≤ 132) := by omega

theorem mixedClean
    {T δ δx r Rc Rm : Int}
    (charge : 0 ≤ δx ∧ δx ≤ δ) (rem : 0 ≤ r ∧ r ≤ 2)
    (score : 180+252*δ-84*r-Rm-Rc ≤ 3*T)
    (mixedPart : Rm ≤ 90)
    (cleanPart : (r = 0 → Rc ≤ 48) ∧ (r = 1 → Rc ≤ 66) ∧ (r = 2 → Rc ≤ 132))
    (cases : r = 0 ∨ 1 ≤ δ) :
    4*δx ≤ T := by omega

theorem residual
    {T Rm a X A C u L ρ j : Int}
    (nonneg : 0 ≤ u ∧ 0 ≤ L ∧ 0 ≤ C ∧ 0 ≤ ρ ∧ 0 ≤ j)
    (positive : 1 ≤ a) (blank : A = a+X)
    (score : 54+84*(u+L)-Rm ≤ 3*T)
    (tree : Rm ≤ 90 ∧ (5 ≤ A → Rm ≤ 42))
    (defn : T = 66*C+18+50*(u+L)-7*a-8*X)
    (chain : u+L+ρ+C = 0 → A ≤ 4 → A ≤ 2 ∨ (A = 3 ∧ a = 1 ∧ j = 1)) :
    -12*ρ-5*j ≤ T := by omega

theorem identity
    {n e q Λ x t w a d X C D m δ r u L T ρ E U F B : Int}
    (edges : q = 2*n-e) (gap : Λ = 8*q-n)
    (rank : 2*t = a+x+2*w-2*ρ)
    (incidence : U = x+d-X-2*w)
    (first : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (second : q = 4*t+ρ+E-U-F-B+m-C+δ-3*w)
    (rem : D = m+C+2*δ-r)
    (total : T = 66*C+34*m+8*d+18*w+84*δ-50*r+50*(u+L)-7*a-8*X) :
    2*(359*n-192*e) = x+98*ρ+84*E+58*U+66*F+66*B+T := by omega

theorem density
    {n e ρ x E U F B T δx j ε : Int}
    (eq : 2*(359*n-192*e) = x+98*ρ+84*E+58*U+66*F+66*B+T)
    (transfer : 4*δx-12*ρ-5*j ≤ T) (isolated : j+2 ≤ x) (high : x ≤ E+δx)
    (base : 4*ε ≤ E) (outside : 2*ε ≤ U) (four : 2*ε ≤ F) (eight : 2*ε ≤ B) :
    43*ρ+350*ε+5 ≤ 359*n-192*e := by omega

end Eastern.DualRoot
#print axioms Eastern.DualRoot.packing
#print axioms Eastern.DualRoot.score
#print axioms Eastern.DualRoot.mixed
#print axioms Eastern.DualRoot.clean
#print axioms Eastern.DualRoot.companion
#print axioms Eastern.DualRoot.mixedClean
#print axioms Eastern.DualRoot.residual
#print axioms Eastern.DualRoot.identity
#print axioms Eastern.DualRoot.density
