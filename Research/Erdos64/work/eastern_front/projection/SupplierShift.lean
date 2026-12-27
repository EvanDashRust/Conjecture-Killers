import Std

/-!
Conditional arithmetic for SupplierShift.md. Graph packings, claims on
the short paths and the classification of groups are written inputs.
-/

namespace Eastern.SupplierShift
set_option maxHeartbeats 1000000

theorem estimate {a X w d C δ r k T p z : Int}
    (cost : T=8*C+4+d+2*w+10*δ-6*r+6*k-a-X)
    (forest : X≤3*C+2+2*w-r+k)
    (price : z≤14-14*w-2*a-4*δ+4*C+X+2*d+18*p) :
    z≤12-12*w+2*T-3*C-24*δ+9*r-9*k+18*p := by omega

theorem estimateZeroDual {a X w C δ r k T p z : Int}
    (cost : T=8*C+4+2*w+10*δ-6*r+6*k-a-X)
    (forest : X≤3*C-1+2*w-r+k)
    (price : z≤14-14*w-2*a-4*δ+4*C+X+18*p) :
    z≤3-12*w+2*T-3*C-24*δ+9*r-9*k+18*p := by omega

theorem oneClean {C d X r : Int}
    (signs : 0≤X ∧ 0≤d ∧ d≤2 ∧ 0≤C ∧ 1≤r ∧ r≤2)
    (remainder : 0≤1+C-r ∧ 2*(1+C-r)≤1)
    (value : 1=8*C+4+d-6*r-X) :
    r=2 ∧ C=1 ∧ X=d-1 ∧ 1≤d ∧ X≤1 := by omega

theorem smallPrice {C d X a r k δ w p z : Int}
    (range : 0≤a ∧ 0≤X ∧ 0≤δ ∧ 0≤C ∧ d≤2 ∧ 0≤w ∧ w≤1)
    (value : 0=8*C+4+d+2*w+10*δ-6*r+6*k-a-X)
    (forest : X≤3*C+2+2*w-r+k)
    (small : C≤1 ∧ p=0 ∧ (w=1 → C=0) ∧ (w=0 → d=0))
    (price : z≤14-14*w-2*a-4*δ+4*C+X+2*d+18*p) :
    z≤20 := by
  by_cases dbl : w=1
  · have := small.2.2.1 dbl
    omega
  · have := small.2.2.2 (by omega)
    omega

theorem singlePrice {a X d C r k T z : Int}
    (signs : 0≤a ∧ 0≤X ∧ 0≤C ∧ 1≤T ∧ 0≤r ∧ r≤2 ∧ 0≤k ∧ 0≤d ∧ d≤2)
    (forest : X≤3*C+2-r+k)
    (improved : d=0 → X≤3*C-1-r+k)
    (value : T=8*C+4+d-6*r+6*k-a-X)
    (clean : 0<r → a=0 ∧ k=0 ∧ r≤1+C)
    (costOne : T=1 → 0<r → C=1 ∧ X=d-1 ∧ z≤2-2*a+4*C+X+2*d+3-3*X)
    (costMixed : T=1 → r=0 → C=0 → k=0 → z≤2-2*a+4*C+X+2*d)
    (price : z≤14-2*a+4*C+X+2*d) :
    z≤11*T := by
  have cap : z≤12+2*T-3*C+9*r-9*k := by omega
  by_cases positive : 0<r
  · rcases clean positive with ⟨za,zk,hc⟩
    by_cases once : T=1
    · have := costOne once positive
      omega
    clear costOne costMixed
    by_cases twice : T=2
    · by_cases dual : d=0
      · have := improved dual
        omega
      · omega
    · omega
  · by_cases once : T=1
    · by_cases ex : C=0 ∧ k=0
      · have := costMixed once (by omega) ex.1 ex.2
        omega
      · omega
    · omega

theorem doublePrice {d C δ r k T p z : Int}
    (signs : 0≤d ∧ 0≤C ∧ 1≤T ∧ 0≤r ∧ 0≤k ∧ 0≤δ ∧ δ≤2 ∧ 0≤p)
    (rem : r≤1+2*δ ∧ r≤4)
    (blockers : (p=0 ∨ (1≤δ ∧ p≤2+δ-d)) ∧
      (2≤r → p≤2) ∧ (δ=1 → 2≤r → 1≤d → p≤1))
    (cap : z≤2*T-3*C-24*δ+9*r-9*k+18*p)
    (zero : d=0 → 1≤C ∧ z≤ -9+2*T-3*C-24*δ+9*r-9*k+18*p)
    (charged : 0<δ → T≤2 → T=2 ∧ δ=1 ∧ r=2 ∧ 1≤d) :
    z≤11*T := by
  by_cases unpaid : δ=0
  · omega
  by_cases small : T≤2
  · rcases charged (by omega) small with ⟨hT,hδ,hr,hd⟩
    have := blockers.2.2 hδ (by omega) hd
    omega
  clear charged
  by_cases dz : d=0
  · have := zero dz
    by_cases long : 2≤r
    · have := blockers.2.1 long
      omega
    · omega
  · by_cases long : 2≤r
    · have := blockers.2.1 long
      by_cases one : δ=1
      · have := blockers.2.2 one long (by omega)
        omega
      · omega
    · omega

theorem combine
    {P L s H N J Z b w X d a δ C p η h A W G R R₀ R₁ M ex ey E x U F B q ρ j z : Int}
    (signs : 0≤R₁ ∧ 0≤W ∧ 0≤M)
    (accounts : E=ex+ey)
    (counts : s=L-P+H+N ∧ R=R₀+R₁)
    (requests : 2*(L+A-R₀)+M≤X-η ∧ M≤W)
    (colors : R≤ex+5*(ey-j)+p)
    (promotion : H+N≤4*F+2*R+M+2*G)
    (weights : h= -2*A+W+4*G)
    (two : U=x+2*P+d-X-2*w)
    (clean : s-J-2*Z+C-a-δ=x+E-U-F-B-2*ρ)
    (order : q=P+s+2*J+4*Z+b+w+a+x-ρ)
    (price : z=2*b-2*w-2*a-4*δ+4*C+X+2*d+3*h-3*η+18*p) :
    2*q≤14*ex+86*ey-90*j+28*F+2*U+4*B+6*ρ+z := by
  have bound : 2*s≤6*R+8*F+x-U+h+d-2*w-η := by omega
  omega

theorem density {n e q ρ ex ey T F U B j ε z : Int}
    (parts : 2*(43*n-23*e)=12*ρ+10*(ex+ey)+7*U+8*F+8*B+T)
    (excess : q=2*n-e)
    (cost : z≤11*T+20*(ρ+j))
    (combined : 2*q≤14*ex+86*ey-90*j+28*F+2*U+4*B+6*ρ+z)
    (slack : 2*ε≤ex ∧ 2*ε≤ey ∧ 2*ε≤F ∧ 2*ε≤U ∧ 2*ε≤B) :
    106*ρ+70*j+678*ε≤6*(157*n-84*e) := by omega

end Eastern.SupplierShift
#print axioms Eastern.SupplierShift.estimate
#print axioms Eastern.SupplierShift.estimateZeroDual
#print axioms Eastern.SupplierShift.oneClean
#print axioms Eastern.SupplierShift.smallPrice
#print axioms Eastern.SupplierShift.singlePrice
#print axioms Eastern.SupplierShift.doublePrice
#print axioms Eastern.SupplierShift.combine
#print axioms Eastern.SupplierShift.density
