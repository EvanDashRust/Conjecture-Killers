import Std

/-!
Conditional arithmetic for CutClosure.md. This does not formalize the
forest induction, graph projections or construction of physical routes.
-/

namespace Eastern.CutClosure

theorem exposedSites {a w ρ O P L I C u b : Int}
    (zeros : 0≤ρ)
    (rem : L=P+2*O)
    (internal : I≤O+C)
    (pendant : b≤a+2+2*w-2*ρ-(a-O+u-P-I)) :
    b≤2+2*w+C+L-u := by omega

theorem cut {p v i x e μ χ F s j : Int}
    (cross : 2*(p+v+i)-x-e-p-μ≤j)
    (smallDegree : 2*j≤2*(p+v+i)+3*s)
    (weight : s≤F+χ) :
    2*(v+i)≤2*(e+x+μ)+3*(F+χ) := by omega

theorem colored {p v Y eq R2 qy m b t B w1 : Int}
    (empty : 2*v≤2*eq+R2)
    (classes : 2*(3*v+Y)≤6*eq+2*qy+3*R2)
    (degree : 2*eq+qy≤4*v+2*p)
    (sumG : Y+2*(m-b-p-v-Y)-w1≤2*t-B) :
    2*m≤2*b+2*t-B+w1+4*eq+4*p+3*R2 := by omega

theorem cost {w d δ δx C r u L D a X X2 μ z : Int}
    (deficit : D=1+C+2*δ-r)
    (forest : X+X2≤2+2*w-r+u+L+3*C)
    (ends : X2≤X)
    (slots : μ=2+2*w+C+L-u)
    (definition : z=4+8*X2+4*X+6*w-4*d+12*μ+18*(C+d)-10*(D+u+L)+a+13*δx) :
    2*z≤58+82*w+28*d+73*C-40*δ+9*r-33*u+15*L+2*(a+X)+26*δx := by omega

theorem costLarge {w d δ δx C r u L T A z : Int}
    (nonneg : 0≤u ∧ 0≤L ∧ 0≤δ)
    (charge : δx≤δ ∧ δ≤2 ∧ d≤2)
    (components : (w=0 ∧ δ=0 ∧ r≤2) ∨ (w=1 ∧ r≤1+2*δ))
    (large : 2≤T)
    (account : T=8*C+4+d+2*w+10*δ-6*r+6*(u+L)-A)
    (tree : 4*A+10*(u+L)≤3*T+52+10*w+21*d-30*δ+10*r)
    (price : 2*z≤58+82*w+28*d+73*C-40*δ+9*r-33*u+15*L+2*A+26*δx) :
    z≤152*T := by
  have big : 16*z≤172+510*w+151*d-1050*δ+510*r-702*u-318*L+89*A+208*δx+73*T := by omega
  have factor : 510*w-1050*δ+510*r+208*δx≤1376 := by omega
  have blank : 4*A≤3*T+114 := by omega
  omega

theorem costSmallSingle {d C r u L T A z : Int}
    (nonneg : 0≤u ∧ 0≤L ∧ 0≤C ∧ 0≤T)
    (dual : d≤2)
    (small : T≤1)
    (components : (r≤2 ∧ C≤1 ∧ A≤3 ∧ L=0) ∨ r=0)
    (account : T=8*C+4+d-6*r+6*(u+L)-A)
    (tree : 4*A+10*(u+L)≤3*T+52+21*d+10*r)
    (price : 2*z≤58+28*d+73*C+9*r-33*u+15*L+2*A) :
    z≤152 := by
  rcases components with h|h
  · omega
  · have cap : 32*C+34*(u+L)≤77 := by omega
    have cap' : C+u+L≤2 := by omega
    have A22 : A≤22 := by omega
    omega

theorem costSmallDouble {d δ δx C r u L T A z : Int}
    (nonneg : 0≤u ∧ 0≤L ∧ 0≤C ∧ 0≤d)
    (charge : δx≤δ ∧ δ≤2 ∧ d≤2 ∧ r≤1+2*δ)
    (small : T≤1)
    (account : T=8*C+6+d+10*δ-6*r+6*(u+L)-A)
    (blanks : A≤8)
    (price : 2*z≤58+82+28*d+73*C-40*δ+9*r-33*u+15*L+2*A+26*δx) :
    z≤152 := by
  have bound : 8*C+6*L≤13 := by omega
  by_cases h : C=0
  · omega
  · have c1 : C=1 := by omega
    have l0 : L=0 := by omega
    omega

theorem combine {n e q Z Λ t m ρ w w1 wb ab d X X2 T x E U F B b p eq R2 μ χ H dx price N : Int}
    (nonneg : 0≤ρ ∧ 0≤E ∧ 0≤U ∧ 0≤F ∧ 0≤B)
    (order : q=2*n-e)
    (base : Λ=8*q-n)
    (gap : Z=3*Λ-q)
    (components : q=m+2*t+ρ-w)
    (layer : 2*t=4*w-2*w1-2*wb+ab+x-2*ρ)
    (two : x≤E+dx)
    (sums : Λ=t+2*ρ+2*E+U+F+B+H)
    (slack : 2*Z=12*ρ+10*E+7*U+8*F+8*B+T)
    (mixed : eq≤5*B+X2)
    (short : 2*p≤U+X+2*wb-d)
    (cutValue : R2=2*(x+μ)+3*(F+χ))
    (ownerCount : 2*m≤2*b+2*t-B+w1+4*eq+4*p+3*R2)
    (localCosts : price=4*b+8*X2+4*X+6*wb-4*d+12*μ+18*χ-10*H+ab+13*dx)
    (priceCap : price≤152*(T+ρ+E+N)) :
    Λ≤154*Z+76*N ∧ 3534*e≤6607*n+76*N := by
  have h1 : 2*w-w1≤2*Z-10*ρ-12*E-4*U+3*F+13*B+6*x+
      2*b+4*X2+2*X+4*wb-2*d+6*μ+9*χ-6*H := by omega
  have h2 : 2*Λ≤4*Z-18*ρ-7*E-6*U+8*F+28*B+price := by omega
  have h3 : Λ≤154*Z+76*N := by omega
  exact ⟨h3, by omega⟩

theorem residual {n e Z Λ ρ T E U F B price N ε : Int}
    (gap : Z=43*n-23*e)
    (base : Λ=15*n-8*e)
    (slack : 2*Z=12*ρ+10*E+7*U+8*F+8*B+T)
    (cap : price≤152*(T+ρ+E+N))
    (counts : 4*ε≤E ∧ 2*ε≤U ∧ 2*ε≤F ∧ 2*ε≤B)
    (estimate : 2*Λ≤4*Z-18*ρ-7*E-6*U+8*F+28*B+price) :
    845*ρ+6216*ε≤6607*n-3534*e+76*N := by
  have sharp : 2*(154*Z-Λ+76*N)≥1690*ρ+1375*E+1070*U+1208*F+1188*B := by omega
  omega

theorem mixedCandidates {A C d u L : Int}
    (nonneg : 0≤C ∧ 0≤u ∧ 0≤L)
    (dual : d=1 ∨ d=2)
    (value : A=8*C+4+d+6*(u+L))
    (tree : 32*C+34*(u+L)≤36+17*d)
    (ordinary : d=2 → A≤22 → 18+10*(u+L)≤22)
    (bonus : d=1 → A≤18 → 15+10*(u+L)≤15)
    (five : d=1 → A≠5)
    (six : d=2 → A≠6) :
    u=0 ∧ L=0 ∧ ((d=1 ∧ C=1 ∧ A=13) ∨ (d=2 ∧ C=1 ∧ A=14) ∨
      (d=2 ∧ C=2 ∧ A=22)) := by
  have small : C+u+L≤2 := by omega
  have count : 0≤u+L := by omega
  have noloss : u=0 ∧ L=0 := by
    rcases dual with h|h
    · have cap : C+u+L≤1 := by omega
      have root := bonus h (by omega)
      omega
    · have root := ordinary h (by omega)
      omega
  have positive : C≥1 := by
    by_cases c : C=0
    · omega
    · omega
  have split : C=1 ∨ C=2 := by omega
  rcases split with e|e <;> rcases dual with h|h <;> omega

end Eastern.CutClosure

#print axioms Eastern.CutClosure.exposedSites
#print axioms Eastern.CutClosure.cut
#print axioms Eastern.CutClosure.colored
#print axioms Eastern.CutClosure.cost
#print axioms Eastern.CutClosure.costLarge
#print axioms Eastern.CutClosure.costSmallSingle
#print axioms Eastern.CutClosure.costSmallDouble
#print axioms Eastern.CutClosure.combine
#print axioms Eastern.CutClosure.residual
#print axioms Eastern.CutClosure.mixedCandidates
