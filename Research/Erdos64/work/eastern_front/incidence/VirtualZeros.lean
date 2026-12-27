import Std

/-! Conditional arithmetic for VirtualZeros.md. The finite tree transition
    certificate and interpretation as physical packings are separate. -/
namespace Eastern.VirtualZeros

theorem packing
    {m z p f g loss : Int}
    (hl : 0 ≤ loss) (owner : m ≤ f+2)
    (remove : p ≤ 2 → m+1 ≤ f+p+loss)
    (few : p ≤ 2 → z+p ≤ g+1) (many : 3 ≤ p → z+2 ≤ g) :
    m+z ≤ f+g+loss := by omega

/-- Equation (4). The charge δ is zero on singles. -/
theorem score
    {a X d A P K C W u L r w δ f g loss R T : Int}
    (blank : A = a+X)
    (pieces : P+X+L = 3*K+2*a+2*u+r)
    (cost : C = 2-K-u+X+f+g-d)
    (routes : W ≤ f+g+loss)
    (packingScore : R = 50*P-82*A-3*a-150*W)
    (groupCharge : T = 50*C+26+6*d+14*w+64*δ-38*r+38*(u+L)-5*a-6*X) :
    378-132*d-150*loss+42*w+192*δ-64*r+64*(u+L)-R ≤ 3*T := by omega

theorem mixed
    {T w δ δx R : Int} (hw : w = 0 ∨ w = 1)
    (charge : 0 ≤ δx ∧ δx ≤ δ)
    (score : 96+42*w+192*δ-R ≤ 3*T)
    (single : w = 0 → R ≤ 96) (double : w = 1 → R ≤ 132) :
    2*δx ≤ T := by omega

theorem clean
    {T w D d δ δx X H : Int}
    (hw : w = 0 ∨ w = 1) (cap : 0 ≤ δx ∧ δx ≤ 2) (nonneg : 0 ≤ D)
    (single : w = 0 → δx = 0)
    (endpoints : 2*(H-1)+2*δ-4*w+X-d ≤ 4*D)
    (defn : T = 38*D-6*(2*(H-1)+2*δ-4*w+X-d)-10*w)
    (tight : w = 1 → D = 0 → H = 2 ∧ d = 2 ∧ δx = 0 ∧
      ((δ = 0 ∧ X ≤ 2) ∨ (δ = 1 ∧ X = 0))) :
    2*δx ≤ T := by omega

theorem companion
    {Rc r X K M gain : Int} (n : gain = M-K+X)
    (nonneg : 0 ≤ gain)
    (exposure : X ≤ 3*gain+2-r) (protectedSite : 0 < r → gain = 0 → X = 0)
    (value : Rc = 50*(3*K+r-X)-82*X-150*M) :
    Rc ≤ 36+32*r-96*gain ∧
      (r = 0 → Rc ≤ 36) ∧ (r = 1 → Rc ≤ 50) ∧ (r = 2 → Rc ≤ 100) := by omega

theorem mixedClean
    {T δ δx r Rc Rm : Int}
    (charge : 0 ≤ δx ∧ δx ≤ δ) (rem : 0 ≤ r ∧ r ≤ 2)
    (score : 138+192*δ-64*r-Rm-Rc ≤ 3*T)
    (mixedPart : Rm ≤ 66)
    (cleanPart : (r = 0 → Rc ≤ 36) ∧ (r = 1 → Rc ≤ 50) ∧ (r = 2 → Rc ≤ 100))
    (cases : r = 0 ∨ 1 ≤ δ) :
    2*δx ≤ T := by omega

theorem residual
    {T Rm a X A C u L ρ j : Int}
    (nonneg : 0 ≤ u ∧ 0 ≤ L ∧ 0 ≤ C ∧ 0 ≤ ρ ∧ 0 ≤ j)
    (positive : 1 ≤ a) (blank : A = a+X)
    (score : 42+64*(u+L)-Rm ≤ 3*T)
    (tree : Rm ≤ 66 ∧ (5 ≤ A → Rm ≤ 28))
    (defn : T = 50*C+14+38*(u+L)-5*a-6*X)
    (chain : u+L+ρ+C = 0 → A ≤ 4 → A ≤ 2 ∨ (A = 3 ∧ a = 1 ∧ j = 1)) :
    -8*ρ-3*j ≤ T := by omega

theorem identity
    {n e q Λ x t w a d X C D m δ r u L T ρ E U F B : Int}
    (edges : q = 2*n-e) (gap : Λ = 8*q-n)
    (rank : 2*t = a+x+2*w-2*ρ)
    (incidence : U = x+d-X-2*w)
    (first : Λ = t+2*ρ+2*E+U+F+B+D+u+L)
    (second : q = 4*t+ρ+E-U-F-B+m-C+δ-3*w)
    (rem : D = m+C+2*δ-r)
    (total : T = 50*C+26*m+6*d+14*w+64*δ-38*r+38*(u+L)-5*a-6*X) :
    2*(273*n-146*e) = x+74*ρ+64*E+44*U+50*F+50*B+T := by omega

theorem density
    {n e ρ x E U F B T δx j ε : Int}
    (eq : 2*(273*n-146*e) = x+74*ρ+64*E+44*U+50*F+50*B+T)
    (transfer : 2*δx-8*ρ-3*j ≤ T) (isolated : j+2 ≤ x) (high : x ≤ E+δx)
    (base : 4*ε ≤ E) (outside : 2*ε ≤ U) (four : 2*ε ≤ F) (eight : 2*ε ≤ B) :
    33*ρ+268*ε+3 ≤ 273*n-146*e := by omega

end Eastern.VirtualZeros
#print axioms Eastern.VirtualZeros.packing
#print axioms Eastern.VirtualZeros.score
#print axioms Eastern.VirtualZeros.mixed
#print axioms Eastern.VirtualZeros.clean
#print axioms Eastern.VirtualZeros.companion
#print axioms Eastern.VirtualZeros.mixedClean
#print axioms Eastern.VirtualZeros.residual
#print axioms Eastern.VirtualZeros.identity
#print axioms Eastern.VirtualZeros.density
