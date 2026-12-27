import Std

/-! Conditional count identities from ZeroLayer.md, using integers so that
signed local differences are represented directly. -/
namespace Eastern.ZeroCount

theorem exposure {X Xs X₀ Xp Xc nv k n₀ np nc Z I₂ L P C t c r j : Int}
    (total : X = Xs+X₀+Xp+Xc) (alloc : n₀+np+nc ≤ nv+k)
    (offer : I₂+Z+n₀+nc ≤ C+nv)
    (rem : L=P+2*C) (pmax : P ≤ L)
    (special : Xs ≤ Z+C+2*t+I₂+P) (zero : X₀ ≤ 5*n₀)
    (pos : Xp ≤ 3*np+P) (clean : Xc ≤ 3*nc+2*(c-t)-r)
    (save : j ≤ 1) (exc : j > 0 → nc = 0 → Xc < 2*(c-t)-r)
    (nonneg : 0 ≤ nc) :
    X ≤ 5*nv+4*k-np+2*L+2*c-r-j := by omega

theorem forest {a c b C p t I j g L nv P np : Int}
    (components : c ≤ t+I) (link : I ≤ C+nv+P)
    (bad : b ≤ L+nv+np+2*j) (rem : L=P+2*C)
    (empty : 0 ≤ C) (mark : a ≤ 2*c+2*b+C+3*p)
    (route : p ≤ g+2-2*j) :
    a ≤ 2*t+4*L+4*nv+2*np+3*g+6-2*j := by omega

theorem mixed {a w D k L T X d s C g nv eta delta t r j np : Int}
    (nw : 0 ≤ np) (dom : nv ≤ eta) (wdelta : w*delta = delta)
    (gap : D=1+2*delta-r+eta)
    (route : g ≤ d+eta-nv)
    (forest : a ≤ 2*t+4*L+4*nv+2*np+3*g+6-2*j)
    (exposed : X ≤ 5*nv+4*k-np+2*L+2*(1+w)-r-j)
    (loss : T = 2*(1-eta)+2*(w*delta)-4*w+X-d)
    (payment : s=8*(D+k+L)-T) (bill : C=a+2*(w+D+k+L)) :
    4-2*t+4*w+38*delta-19*r+9*eta+10*k+12*L+5*j ≤ 3*s-C := by omega

theorem mixedSign {w t delta r eta k L : Int}
    (owner : w = 0 ∨ w = 1) (mixed : 1 ≤ t) (components : t ≤ 1+w)
    (rem : r ≤ 2*(1+w-t)) (dbl : w=1 → r ≤ 1+2*delta)
    (a : 0 ≤ delta) (b : 0 ≤ eta) (c : 0 ≤ k) (d : 0 ≤ L) :
    let j := if w=1 ∧ t=1 ∧ delta=0 ∧ r=1 then (1:Int) else 0
    0 ≤ 4-2*t+4*w+38*delta-19*r+9*eta+10*k+12*L+5*j ∨
    (j=1 ∧ eta=0 ∧ k=0 ∧ L=0) := by
  dsimp only
  split <;> omega

theorem special {a X d f g K l : Int}
    (dual : d ≤ 2) (legs : f ≥ K-X-l) (eight : g ≥ l)
    (tight : 2=K-X-f-g+d) (head : a ≤ 3) (holes : X ≤ 2) :
    d=2 ∧ g=l ∧ a+2 ≤ 3*(2-X+d) := by omega

theorem final {n e q x eps rho E U F B C s Λ Z : Int}
    (value : q=2*n-e) (first : Λ=8*q-n) (second : Z=4*Λ-q)
    (count : 2*Λ=x+2*rho+4*E+2*U+2*F+2*B+C)
    (charge : 2*Z=x+14*rho+14*E+9*U+10*F+10*B+s)
    (localBound : C ≤ 3*s)
    (ei : 4*eps ≤ E) (ui : 2*eps ≤ U)
    (fi : 2*eps ≤ F) (bi : 2*eps ≤ B) :
    20*rho+x+157*eps ≤ 159*n-85*e := by omega

end Eastern.ZeroCount
