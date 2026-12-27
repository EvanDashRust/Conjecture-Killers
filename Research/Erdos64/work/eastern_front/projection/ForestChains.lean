import Std

/-!
Linear arithmetic for ForestChains.md. The junction of the zero chains,
the marked packet construction and the local route choices are hypotheses.
-/

namespace Eastern.ForestChains

theorem unmarkedSites {s X c K u L r a M ν b ρ : Int}
    (rank : b = a+2*c-2*ρ)
    (cover : 2*(s-X)-b ≤ s+a+3*M+2*ρ)
    (pieces : s=3*K+r+2*a+2*u-L)
    (marked : ν=M-K+X-u) :
    X ≤ 2*c-r+u+L+3*ν := by omega

theorem clean {X C d r w δ ρ : Int}
    (owners : w=0 ∨ w=1) (cycle : 0≤ρ)
    (charge : 2*(1-C)+2*δ-4*w+X-d ≤ 4*(1+C+2*δ-r))
    (positive : 0≤1+C+2*δ-r)
    (remaining : w=1 → 1+C+2*δ-r=0 →
      C=0 ∧ d=2 ∧ ((δ=0 ∧ X≤2) ∨ (δ=1 ∧ X=0))) :
    3*X ≤ 26*C+14+3*d+8*w+34*δ-20*r+6*ρ := by omega

theorem mixedSingle {a X C d u P O ρ β : Int}
    (nonneg : 0≤C ∧ 0≤u ∧ 0≤P ∧ 0≤O ∧ 0≤ρ ∧ 0≤β)
    (dual : 0≤d ∧ d≤2 ∧ (d=0 → β=1))
    (tree : X≤2+u+(P+2*O)+3*C)
    (blocks : a≤6+8*(C-β)+7*P+21*O+u)
    (alternative : a≤8+4*(P+2*O)+6*C+2*u+3*d)
    (routes : d=1 → C=0 → u=0 → P=0 → O=0 → ρ=0 → a=6 → X≠2) :
    2*a+3*X ≤ 26*C+14+3*d+20*u+20*(P+2*O)+6*ρ := by
  by_cases h : O≥1
  · omega
  · by_cases hz : d=0
    · omega
    · omega

theorem bothMixed {a X C d u P O ρ β δ : Int}
    (nonneg : 0≤C ∧ 0≤u ∧ 0≤P ∧ 0≤O ∧ 0≤ρ ∧ 0≤β ∧ 0≤δ)
    (dual : 0≤d ∧ d≤2 ∧ (d=0 → β=1))
    (tree : X≤4+u+(P+2*O)+3*C)
    (blocks : a≤8+6*(C-β)+5*P+15*O+u)
    (routes : d=1 → C=0 → u=0 → P=0 → O=0 → ρ=0 → δ=0 → X=4 → a≤4) :
    2*a+3*X ≤ 26*C+22+3*d+34*δ+20*u+20*(P+2*O)+6*ρ := by
  have h : 2*a+3*X ≤ 28+21*C+5*u+13*P+36*O-12*β := by omega
  by_cases hz : d=0
  · omega
  · by_cases z : C+u+P+O+ρ+δ=0
    · have x4 : X≤4 := by omega
      omega
    · omega

theorem lastPair {a X C g l b O J I p : Int}
    (nonneg : 0≤C ∧ 0≤O ∧ 0≤J ∧ 0≤I ∧ 0≤p)
    (remaining : C+O≤1)
    (tree : X≤2+2*O+3*C)
    (legs : l+b≤2 ∧ b≤g ∧ g≤l+C+O-I-J)
    (blocks : p+I+J≤C+O)
    (chain : a≤3*p+2+4*I+5*O+3*J+2*b)
    (routes : C=0 → O=0 → (a≥3 → X≤0) ∧ (a=2 → X≤1)) :
    2*a+3*X ≤ 26*C+8+40*O := by
  have hb : b≤1 := by omega
  have ha : a≤2+4*C+9*O+2*b := by omega
  by_cases h : C+O=0
  · omega
  · omega

theorem mixedClean {a X C d r u P O ρ β δ j nc : Int}
    (nonneg : 0≤C ∧ 0≤u ∧ 0≤P ∧ 0≤O ∧ 0≤ρ ∧ 0≤β ∧ 0≤δ ∧ 0≤j ∧ 0≤nc)
    (dual : 0≤d ∧ d≤2 ∧ (d=0 → β=1) ∧ (d=1 → j=1 → δ=0 → β=1))
    (rem : 0≤r ∧ r≤2 ∧ r≤1+2*δ ∧ (r=1 → nc=0 → j=1))
    (tree : X≤4-r+u+(P+2*O)+3*C-j)
    (blocks : a≤4+6*(C-nc-β)+5*P+15*O+u)
    (last : r=1 → δ=0 → d=2 → j=1 → nc=0 → u=0 → P=0 → ρ=0 → C+O≤1 →
      2*a+3*X ≤ 26*C+8+40*O) :
    2*a+3*X ≤ 26*C+22+3*d+34*δ-20*r+20*u+20*(P+2*O)+6*ρ := by
  have h : 2*a+3*X ≤ 20+21*C-3*r+5*u+13*P+36*O-12*nc-12*β-3*j := by omega
  by_cases gap : r≤2*δ
  · omega
  · have r1 : r=1 := by omega
    have z : δ=0 := by omega
    by_cases e : nc=0
    · have j1 : j=1 := by omega
      by_cases t : d=2
      · omega
      · omega
    · omega

theorem share {a X C d r w δ ρ u L D W S : Int}
    (deficit : D=1+C+2*δ-r)
    (left : W=a+2*(w+D+u+L))
    (right : S=18*C+10+2*d+6*w+24*δ-14*r+14*u+14*L+4*ρ-a-2*X)
    (localBound : 2*a+3*X≤26*C+14+3*d+8*w+34*δ-20*r+20*u+20*L+6*ρ) :
    W≤3*S := by omega

theorem summation {n e q gap x ρ E U F B W S eps : Int}
    (charge : 4*eps≤E ∧ 2*eps≤U ∧ 2*eps≤F ∧ 2*eps≤B)
    (edge : q=2*n-e) (value : gap=8*q-n)
    (first : 2*gap=x+2*ρ+4*E+2*U+2*F+2*B+W)
    (second : 14*gap-4*q=x+22*ρ+24*E+16*U+18*F+18*B+S)
    (groups : W≤3*S) :
    2*(144*n-77*e) ≥ 32*ρ+286*eps+x := by omega

end Eastern.ForestChains

#print axioms Eastern.ForestChains.unmarkedSites
#print axioms Eastern.ForestChains.clean
#print axioms Eastern.ForestChains.mixedSingle
#print axioms Eastern.ForestChains.bothMixed
#print axioms Eastern.ForestChains.lastPair
#print axioms Eastern.ForestChains.mixedClean
#print axioms Eastern.ForestChains.share
#print axioms Eastern.ForestChains.summation
