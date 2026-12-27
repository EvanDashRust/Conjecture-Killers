import Std

/-!
Arithmetic certificates for CoverEquality.md. The transversal, projections,
route witnesses and combinatorial bounds are external graph arguments.
-/

namespace Eastern.CoverEquality

theorem hitDeficit {b c u L ν X M K s h R J A : Int}
    (deficit : b=2*c+u+L+3*ν-X)
    (pieces : s=3*K+2*u-L+2*A)
    (packet : ν=M-K+X-u)
    (degreeSum : 2*(s-X)-(A+2*c)+J=s+A+3*h-R) :
    b=3*(M-h)+J+R := by omega

theorem clean {C w X d δ r ρ : Int}
    (owners : w=0 ∨ w=1) (cycle : 0≤ρ)
    (charge : 2*(1-C)+2*δ-4*w+X-d ≤ 4*(1+C+2*δ-r))
    (positive : 0≤1+C+2*δ-r)
    (remaining : w=1 → 1+C+2*δ-r=0 →
      C=0 ∧ d=2 ∧ ((δ=0 ∧ X≤2) ∨ (δ=1 ∧ X=0))) :
    4*X ≤ 34*C+18+4*d+10*w+44*δ-26*r+8*ρ := by omega

theorem singleReduction {a X C d P O u ρ v b β : Int}
    (nonneg : 0≤C ∧ 0≤P ∧ 0≤O ∧ 0≤u ∧ 0≤ρ ∧ 0≤v ∧ 0≤b ∧ 0≤β)
    (dual : 0≤d ∧ d≤2 ∧ (d=0 → β=1))
    (tree : X=2+u+P+2*O+3*(C-v)-b)
    (chains : a≤6+8*(C-β)+7*P+15*O+u)
    (alternative : a≤8+4*P+7*O+3*C+3*(C-v)+2*u+3*d)
    (failure : 34*C+18+4*d+26*u+26*(P+2*O)+8*ρ<3*a+4*X) :
    u=0 ∧ v=0 ∧ ρ=0 ∧ 1≤d ∧ b≤1 ∧
      (O=0 ∨ (O=1 ∧ C=0 ∧ b=0 ∧ d=2 ∧ P=0)) := by
  have left : -8+4*d-2*C+12*v+P-O+19*u+8*ρ+4*b+24*β<0 := by omega
  have right : -14-5*d+4*C+21*v+10*P+23*O+16*u+8*ρ+4*b<0 := by omega
  have together : -30+3*d+45*v+12*P+21*O+54*u+24*ρ+12*b+48*β<0 := by omega
  have good : 1≤d := by omega
  have small : 2*ρ+b≤1 := by
    by_cases h : 2*ρ+b≥2
    · have hd : d=1 ∧ P=0 ∧ O=0 := by omega
      omega
    · omega
  omega

theorem singleRoutes {a X C d P O b : Int}
    (nonneg : 0≤C ∧ 0≤P ∧ 0≤b)
    (cases : 1≤d ∧ b≤1 ∧ (O=0 ∨ (O=1 ∧ C=0 ∧ b=0 ∧ d=2 ∧ P=0)))
    (tree : X=2+P+2*O+3*C-b)
    (chains : a≤6+8*C+7*P+15*O)
    (perfect : b=0 → O=0 → a≤6+6*C)
    (emptyZero : b=0 → C=0 → P=0 → O=1 → a≤19)
    (near : b=1 → O=0 → a≤13+6*C ∧ (P=0 → a≤7+6*C))
    (endpoints : d=1 → C=0 → b=0 → O=0 → P=0 → X=2 → a≤4) :
    3*a+4*X≤34*C+18+4*d+26*(P+2*O) := by
  by_cases z : O=0
  · by_cases e : b=0
    · have h := perfect e z
      omega
    · have h := near (by omega) z
      omega
  · omega

theorem bothMixed {a X C d P O u ρ v b β δ : Int}
    (nonneg : 0≤C ∧ 0≤P ∧ 0≤O ∧ 0≤u ∧ 0≤ρ ∧ 0≤v ∧ 0≤b ∧ 0≤β ∧ 0≤δ)
    (dual : 0≤d ∧ d≤2 ∧ (d=0 → β=1))
    (tree : X=4+u+P+2*O+3*(C-v)-b)
    (chains : a≤8+6*(C-β)+5*P+11*O+u)
    (perfect : ρ=0 → u=0 → v=0 → b=0 → O=0 → a≤4*(2+C))
    (endpoints : ρ=0 → u=0 → O=0 → C=0 → P=0 →
      (X=4 → a≤4) ∧ (X=3 → a≤6)) :
    3*a+4*X≤34*C+28+4*d+44*δ+26*u+26*(P+2*O)+8*ρ := by
  by_cases fail : 34*C+28+4*d+44*δ+26*u+26*(P+2*O)+8*ρ<3*a+4*X
  · have h : 4*C-12+4*d+44*δ+7*P+11*O+19*u+8*ρ+4*b+12*v+18*β<0 := by omega
    have z : 1≤d ∧ ρ=0 ∧ u=0 ∧ v=0 ∧ O=0 ∧ C+P+b≤1 := by omega
    by_cases e : C+P=0
    · have h' := endpoints (by omega) (by omega) (by omega) (by omega) (by omega)
      omega
    · have h' := perfect (by omega) (by omega) (by omega) (by omega) (by omega)
      omega
  · omega

theorem oneMixedReduction {a X C d r P O u ρ v b β δ j nc : Int}
    (nonneg : 0≤C ∧ 0≤P ∧ 0≤O ∧ 0≤u ∧ 0≤ρ ∧ 0≤v ∧ 0≤b ∧ 0≤β ∧ 0≤δ ∧ 0≤j ∧ 0≤nc)
    (dual : 0≤d ∧ d≤2 ∧ (d=0 → β=1) ∧ (d=1 → j=1 → δ=0 → β=1))
    (rem : 0≤r ∧ r≤2 ∧ r≤1+2*δ ∧ (r=1 → nc=0 → j=1))
    (tree : X=4-r+u+P+2*O+3*(C-v)-b-j)
    (chains : a≤4+6*(C-nc-β)+5*P+11*O+u)
    (failure : 34*C+28+4*d+44*δ-26*r+26*u+26*(P+2*O)+8*ρ<3*a+4*X) :
    r=1 ∧ δ=0 ∧ nc=0 ∧ j=1 ∧ d=2 ∧ O=0 ∧ u=0 ∧ v=0 ∧ 4*C+7*P+8*ρ+4*b<10 := by
  have h : 4*C+4*d+44*δ-22*r+7*P+11*O+19*u+8*ρ+4*b+12*v+18*nc+18*β+4*j<0 := by omega
  have h1 : r=1 ∧ δ=0 := by omega
  have h2 : nc=0 ∧ j=1 := by omega
  omega

theorem lastPair {a X C P ρ b stars : Int}
    (nonneg : 0≤C ∧ 0≤P ∧ 0≤ρ ∧ 0≤b)
    (small : 4*C+7*P+8*ρ+4*b<10)
    (tree : X=2+P+3*C-b)
    (chains : a≤4+6*C+5*P)
    (routes : ρ=0 → a≤2+4*C+3*P+2*stars ∧ 2*stars≤2+C ∧ stars≤2)
    (rank : 0<ρ → C=0 → P=0 → X=0)
    (ends : ρ=0 → C=0 → P=0 → (a≥3 → X≤0) ∧ (a=2 → X≤1) ∧ a≠4)
    (pair : ρ=0 → C=0 → P=0 → a=1 → X≠2) :
    3*a+4*X≤34*C+10+26*P+8*ρ := by
  by_cases z : ρ=0
  · have h := routes z
    by_cases e : C+P=0
    · have h' := ends z (by omega) (by omega)
      omega
    · omega
  · omega

theorem share {a X C d r w δ ρ u L D W S : Int}
    (deficit : D=1+C+2*δ-r)
    (left : W=a+2*(w+D+u+L))
    (right : S=18*C+10+2*d+6*w+24*δ-14*r+14*u+14*L+4*ρ-a-2*X)
    (localBound : 3*a+4*X≤34*C+18+4*d+10*w+44*δ-26*r+26*u+26*L+8*ρ) :
    W≤2*S := by omega

theorem summation {n e q gap x ρ E U F B W S eps : Int}
    (charge : 4*eps≤E ∧ 2*eps≤U ∧ 2*eps≤F ∧ 2*eps≤B)
    (edge : q=2*n-e) (value : gap=8*q-n)
    (first : 2*gap=x+2*ρ+4*E+2*U+2*F+2*B+W)
    (second : 14*gap-4*q=x+22*ρ+24*E+16*U+18*F+18*B+S)
    (groups : W≤2*S) :
    2*(187*n-100*e)≥42*ρ+372*eps+x := by omega

end Eastern.CoverEquality

#print axioms Eastern.CoverEquality.hitDeficit
#print axioms Eastern.CoverEquality.clean
#print axioms Eastern.CoverEquality.singleReduction
#print axioms Eastern.CoverEquality.singleRoutes
#print axioms Eastern.CoverEquality.bothMixed
#print axioms Eastern.CoverEquality.oneMixedReduction
#print axioms Eastern.CoverEquality.lastPair
#print axioms Eastern.CoverEquality.share
#print axioms Eastern.CoverEquality.summation
