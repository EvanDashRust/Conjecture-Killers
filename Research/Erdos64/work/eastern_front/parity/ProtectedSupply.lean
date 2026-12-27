import Std

/-! Conditional arithmetic for ProtectedSupply.md. The tree recurrences, independent
    sets of requests, double witnesses and graph facts are written inputs. -/

set_option maxHeartbeats 2000000
namespace Eastern.ProtectedSupply

/- Mixed-single inequalities adapted from incidence/MixedPromotion.lean. -/
theorem owner
    {d C ν g f M θ : Int}
    (cap : f+g = M+C+d-2-ν) (ordinary : M ≤ f+2)
    (promote : f = M-2 → θ = 0) :
    g ≤ d+C-ν ∧ (g = d+C-ν → θ = 0) := by omega

theorem charge
    {z A C d k T a X θ : Int}
    (price : z = -2*a+3*d+14*C+8+8*k+3*θ)
    (blank : A = a+X)
    (value : A = 8*C+4+d+6*k-T) :
    z = 2*T+d-2*C-4*k+2*X+3*θ := by omega

theorem two
    {z A C d k X θ ν p g : Int}
    (signs : 1 ≤ d ∧ d ≤ 2 ∧ 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C)
    (price : z = 4+d-2*C-4*k+2*X+3*θ)
    (blank : A = 8*C+2+d+6*k)
    (exposure : X ≤ 3*ν+2+k)
    (tree : 32*C+34*k ≤ 50+17*d)
    (score : (C = 1 → k = 0 → 3 ≤ p) ∧ (2 ≤ C+k → 5 ≤ p))
    (small : C = 0 → k = 0 ∧ 1 ≤ g)
    (legs : p ≤ g+2 ∧ g ≤ d+C-ν)
    (promote : θ ≤ 4 ∧ (g = d+C-ν → θ ≤ 0) ∧ (g = d+C-ν-1 → θ ≤ 2))
    (packing : d = 2 → A ≤ 12 → g ≠ 1)
    (intervals : A = 12 → ν ≠ 0) :
    z ≤ 18 := by
  have hc : C = 0 ∨ C = 1 ∨ C = 2 := by omega
  rcases hc with h | h | h
  · have hx := small h
    omega
  · by_cases hk : k = 0
    · have hp := score.1 h hk
      rcases show d = 1 ∨ d = 2 by omega with hd | hd
      · omega
      · have hn := intervals (by omega)
        have hg := packing hd (by omega)
        omega
    · have hp := score.2 (by omega)
      omega
  · have hp := score.2 (by omega)
    omega

theorem three
    {z C d k X θ ν p g : Int}
    (signs : 0 ≤ d ∧ d ≤ 2 ∧ 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C)
    (price : z = 6+d-2*C-4*k+2*X+3*θ)
    (exposure : X ≤ 3*ν+2+k)
    (tree : 32*C+34*k ≤ 57+17*d)
    (parity : C = 1 → k = 0 → X ≠ 5)
    (score : C = 2 → 4 ≤ p)
    (legs : p ≤ g+2 ∧ g ≤ d+C-ν)
    (promote : θ ≤ 4 ∧ (g = d+C-ν → θ ≤ 0) ∧ (g = d+C-ν-1 → θ ≤ 2)) :
    z ≤ 27 := by
  by_cases h : C = 2
  · have hp := score h
    omega
  · omega

theorem more
    {z C d k X θ T : Int}
    (signs : d ≤ 2 ∧ 0 ≤ k ∧ 4 ≤ T ∧ θ ≤ 4)
    (price : z = 2*T+d-2*C-4*k+2*X+3*θ)
    (exposure : X ≤ 3*C+2+k)
    (tree : 32*C+34*k ≤ 7*T+36+17*d)
    (parity : C = 3 → k = 0 → X ≠ 11) :
    z ≤ 9*T := by
  by_cases h : T = 4
  · have hc : C ≤ 3 := by omega
    omega
  · omega

theorem double {t a X r C k d δ j dx p z ρ : Int}
    (signs : 0≤a ∧ 0≤X ∧ 1≤t ∧ 0≤r ∧ r≤4 ∧ 0≤k ∧ 0≤C ∧ 0≤d ∧ d≤2)
    (value : t=8*C+6+d+10*δ-6*r+6*k-a-X)
    (tree : 32*C+34*k ≤ 7*t+38+17*d-70*δ+34*r)
    (forest : X≤3*C+4-r+k)
    (zero : d=0 → 1≤C ∧ X≤3*C+1-r+k)
    (defect : 0≤j ∧ 0≤dx ∧ j+dx≤δ ∧ δ≤2 ∧ r≤1+2*δ)
    (block : (p=0 ∨ (1≤δ ∧ p≤2+δ-dx-d)) ∧ (2≤r → p≤2) ∧
             (δ=1 → 2≤r → 1≤d → p≤1))
    (tiny : 0<δ → t≤2 → t=2 ∧ δ=1 ∧ r=2 ∧ 1≤d)
    (acyclic : 0≤ρ ∧ (ρ=0 → a+X-d+4+2*(1+C+2*δ-r+k)+4*j≤7*t))
    (price : z≤ -2*a+3*d+14*C+10*δ+10-8*r+8*k+dx+4*j+6*p) :
    z≤9*t+18*ρ := by
  have ac : a+X-d+4+2*(1+C+2*δ-r+k)+4*j≤7*t ∨ 1≤ρ := by omega
  have r0 := acyclic.1
  clear acyclic
  by_cases unpaid : δ=0
  · have : p=0 := by clear tiny zero; omega
    clear tiny block zero
    rcases ac with h|h
    · by_cases lo : t≤2
      · rcases show C=0 ∨ C=1 by omega with emp|emp <;> omega
      · omega
    · omega
  by_cases few : t≤2
  · have h := tiny (by clear tiny zero block; omega) few
    have := block.2.2 h.2.1 (by omega) h.2.2.2
    clear tiny zero block
    omega
  clear tiny
  by_cases long : 2≤r
  · have hp := block.2.1 long
    by_cases dz : d=0
    · have := zero dz
      clear zero block
      omega
    clear zero
    by_cases charged : δ=1
    · have := block.2.2 charged long (by omega)
      omega
    · clear block
      omega
  · have := block.1
    clear block
    by_cases dz : d=0 <;> omega

end Eastern.ProtectedSupply
#print axioms Eastern.ProtectedSupply.two
#print axioms Eastern.ProtectedSupply.three
#print axioms Eastern.ProtectedSupply.more
#print axioms Eastern.ProtectedSupply.double

namespace Eastern.ProtectedSupply

theorem atZero {a X r C k d w δ p j dx θ z : Int}
    (signs : 0≤a ∧ 0≤X ∧ 0≤r ∧ 0≤k ∧ 0≤C ∧ 0≤d ∧ d≤2 ∧ 0≤w ∧ w≤1)
    (value : 0=8*C+4+d+2*w+10*δ-6*r+6*k-a-X)
    (forest : X≤3*C+2+2*w-r+k)
    (tight : C≤1 ∧ p=0 ∧ j=0 ∧ dx=0 ∧ (w=1 → C=0) ∧ (w=0 → d=0 ∧ a=0))
    (sizes : r≤2-w+2*δ ∧ 0≤δ ∧ δ≤2*w ∧ k=0 ∧ θ≤4-4*w)
    (price : z≤ -2*a+3*d+2*w+14*C+10*δ+8-8*r+8*k+dx+4*j+6*p+3*θ) :
    z≤18 ∧ (w=1 → δ=0 → r=1 → z≤8) := by
  by_cases wo : w=0 <;> omega

theorem changes {R₀ L A h X η H N m G₁ G₂ F ex ey p j e₀ b s : Int}
    (counts : 0≤m ∧ h= -2*A+2*G₁+4*G₂)
    (requests : 2*(L+A-R₀)≤X-η)
    (contacts : H+N≤5*F+s+m+G₁+2*G₂)
    (colors : R₀+s≤3*e₀+b+10*(ey-j) ∧ b≤p ∧ e₀+m≤ex) :
    6*(L+H+N)≤18*ex+60*(ey-j)+6*p+30*F+3*(h+X-η) := by omega

theorem accounts {Λ ρ E U F B m a X d w C δ D k r x : Int}
    (lambda : 2*Λ=2*ρ+4*E+3*U+2*F+2*B+(a+X-d+4*w+2*(D+k)))
    (sites : U=x+d-X-2*w)
    (double : C-a-δ=x+E-U-F-B-2*ρ)
    (relation : D+r=m+C+2*δ) :
    8*Λ=20*ρ+10*E+11*U+14*F+14*B+x+
      (-2*a-3*X+3*d+2*w+14*C+10*δ+8*m-8*r+8*k) := by omega

theorem aggregate {Λ ρ ex ey U F B L J Z j q p x dx h X η b z t : Int}
    (signJ : 0≤J)
    (account : 8*Λ=20*ρ+10*(ex+ey)+11*U+14*F+14*B+x+6*L+2*J+4*Z+q)
    (first : x=ex+dx)
    (second : J+Z≤ex+ey+B+b)
    (transfer : 6*L≤18*ex+60*(ey-j)+6*p+30*F+3*(h+X-η))
    (prices : z=q+dx+4*b+6*p+3*(h+X-η))
    (localBound : z≤9*t+18*ρ+8*j) :
    8*Λ≤38*ρ+33*ex+74*ey-52*j+11*U+44*F+18*B+9*t := by omega

theorem density {n e ρ ex ey U F B j t ε : Int}
    (ledger : 2*(43*n-23*e)=12*ρ+10*(ex+ey)+7*U+8*F+8*B+t)
    (estimate : 8*(15*n-8*e)≤38*ρ+33*ex+74*ey-52*j+11*U+44*F+18*B+9*t)
    (slack : 2*ε≤ex ∧ 2*ε≤ey ∧ 2*ε≤U ∧ 2*ε≤F ∧ 2*ε≤B) :
    70*ρ+52*j+414*ε≤2*(327*n-175*e) := by omega

end Eastern.ProtectedSupply
#print axioms Eastern.ProtectedSupply.atZero
#print axioms Eastern.ProtectedSupply.changes
#print axioms Eastern.ProtectedSupply.accounts
#print axioms Eastern.ProtectedSupply.aggregate
#print axioms Eastern.ProtectedSupply.density

namespace Eastern.ProtectedSupply

theorem clean {t X r C d θ z ν : Int}
    (signs : 0≤X ∧ 1≤t ∧ 0≤r ∧ r≤2 ∧ 0≤C ∧ 0≤d ∧ d≤2 ∧ 0≤ν ∧ ν≤C)
    (value : t=8*C+4+d-6*r-X)
    (forest : X≤3*ν+2-r)
    (zero : d=0 → ν≤C-1)
    (gap : r≤1+C ∧ 2*(1+C-r)≤t)
    (one : t=1 → θ≤ -X)
    (two : t=2 → r=2 → θ≤2)
    (promote : C+d-ν≤1 → θ≤2)
    (hole : 0<r → 0<X → C+d-ν≤1 → θ≤1)
    (uniform : θ≤4 ∧ (0<r → 0<X → θ≤3))
    (price : z≤ 3*d+14*C+8-8*r+3*θ) :
    z≤9*t := by
  by_cases low : t=1
  · have := one low
    omega
  clear one
  by_cases few : t≤3
  · rcases show r=0 ∨ r=1 ∨ r=2 by omega with hr|hr|hr <;> by_cases dz : d=0 <;> omega
  · by_cases four : t=4
    · rcases show r=0 ∨ r=1 ∨ r=2 by omega with hr|hr|hr <;> omega
    · omega

end Eastern.ProtectedSupply
#print axioms Eastern.ProtectedSupply.clean
#print axioms Eastern.ProtectedSupply.owner
#print axioms Eastern.ProtectedSupply.charge
