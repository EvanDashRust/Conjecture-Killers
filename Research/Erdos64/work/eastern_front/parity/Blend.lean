import Std

/-! Conditional arithmetic for Blend.md. The tree recurrences, independent
    sets of requests, double witnesses and graph facts are written inputs. -/

set_option maxHeartbeats 2000000
namespace Eastern.Blend

theorem depthSix {t C d k A p ν X : Int}
    (small : t=2 ∧ C=2) (range : 1≤d ∧ d≤2 ∧ 0≤k)
    (tree : 32*C+34*k ≤ 7*t+36+17*d)
    (defA : A = 8*C+4+d+6*k-t)
    (table : (d=1 → A=19 → A-8*p≤ -21) ∧
             (d=2 → A=20 → A-8*p≤ -20))
    (legs : p≤C+d+2-ν) (exposure : X≤3*ν+2+k) :
    ν≤d-1 ∧ X≤3*d-1 := by
  by_cases one : d=1
  · have := table.1 one (by clear table; omega)
    omega
  · have := table.2 (by clear table; omega) (by clear table; omega)
    omega

theorem single {t a X r C k d θ z ρ : Int}
    (signs : 0≤a ∧ 0≤X ∧ 1≤t ∧ 0≤r ∧ r≤2 ∧ 0≤k ∧ 0≤C ∧ 0≤d ∧ d≤2)
    (value : t=8*C+4+d-6*r+6*k-a-X)
    (tree : 32*C+34*k ≤ 7*t+36+17*d+34*r)
    (forest : X≤3*C+2-r+k)
    (zero : d=0 → X≤3*C-1-r+k)
    (clean : 0<r → a=0 ∧ k=0 ∧ r≤1+C)
    (one : t=1 → 0<r ∧ C=1 ∧ r=2 ∧ θ≤1-X)
    (depth : t=2 → r=0 → C=2 → X≤3*d-1)
    (odd : t=2 → r=0 → C=1 → k=0 → X≠5 ∨ 1≤ρ) (rank : 0≤ρ)
    (uniform : θ≤4)
    (price : z≤ -2*a+3*d+14*C+8-8*r+8*k+3*θ) :
    z≤12*t+18*ρ := by
  by_cases low : t=1
  · have := one low
    omega
  clear one
  by_cases two : t=2
  · by_cases pos : 0<r
    · have := clean pos
      clear clean depth odd
      by_cases dz : d=0 <;> omega
    · clear clean zero
      by_cases cc : C=2
      · have := depth two (by clear depth odd; omega) cc
        omega
      · clear depth
        by_cases small : C=1 ∧ k=0
        · have := odd two (by clear odd; omega) small.1 small.2
          omega
        · clear odd
          omega
  clear depth odd zero
  by_cases pos : 0<r
  · have := clean pos
    omega
  · clear clean
    omega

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
    (price : z≤ -2*a+3*d+14*C+10*δ+10-8*r+8*k+dx+4*j+12*p) :
    z≤12*t+18*ρ := by
  have ac : a+X-d+4+2*(1+C+2*δ-r+k)+4*j≤7*t ∨ 1≤ρ := by omega
  have r0 := acyclic.1
  clear acyclic
  by_cases unpaid : δ=0
  · have : p=0 := by clear tiny zero; omega
    clear tiny block zero
    rcases ac with h|h <;> omega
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

end Eastern.Blend
#print axioms Eastern.Blend.depthSix
#print axioms Eastern.Blend.single
#print axioms Eastern.Blend.double

namespace Eastern.Blend

theorem atZero {a X r C k d w δ p j dx θ z : Int}
    (signs : 0≤a ∧ 0≤X ∧ 0≤r ∧ 0≤k ∧ 0≤C ∧ 0≤d ∧ d≤2 ∧ 0≤w ∧ w≤1)
    (value : 0=8*C+4+d+2*w+10*δ-6*r+6*k-a-X)
    (forest : X≤3*C+2+2*w-r+k)
    (tight : C≤1 ∧ p=0 ∧ j=0 ∧ dx=0 ∧ (w=1 → C=0) ∧ (w=0 → d=0 ∧ a=0))
    (sizes : r≤2-w+2*δ ∧ 0≤δ ∧ δ≤2*w ∧ k=0 ∧ θ≤4-4*w)
    (price : z≤ -2*a+3*d+2*w+14*C+10*δ+8-8*r+8*k+dx+4*j+12*p+3*θ) :
    z≤18 ∧ (w=1 → δ=0 → r=1 → z≤8) := by
  by_cases wo : w=0 <;> omega

theorem changes {R R₀ R₁ L A W h X η H N B m G F ex ey p j : Int}
    (counts : R=R₀+R₁ ∧ 0≤R₁ ∧ h= -2*A+W+4*G)
    (requests : 2*(L+A-R₀)+m≤X-η ∧ m≤W)
    (contacts : H+N≤4*F+2*R+m+2*G-B)
    (colors : R≤ex+5*(ey-j)+B ∧ B≤p) :
    6*(L+H+N)≤18*ex+90*(ey-j)+12*p+24*F+3*(h+X-η) := by omega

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
    (transfer : 6*L≤18*ex+90*(ey-j)+12*p+24*F+3*(h+X-η))
    (prices : z=q+dx+4*b+12*p+3*(h+X-η))
    (localBound : z≤12*t+18*ρ+8*j) :
    8*Λ≤38*ρ+33*ex+104*ey-82*j+11*U+38*F+18*B+12*t := by omega

theorem density {n e ρ ex ey U F B j t ε : Int}
    (ledger : 2*(43*n-23*e)=12*ρ+10*(ex+ey)+7*U+8*F+8*B+t)
    (estimate : 8*(15*n-8*e)≤38*ρ+33*ex+104*ey-82*j+11*U+38*F+18*B+12*t)
    (slack : 2*ε≤ex ∧ 2*ε≤ey ∧ 2*ε≤U ∧ 2*ε≤F ∧ 2*ε≤B) :
    106*ρ+82*j+624*ε≤8*(114*n-61*e) := by omega

end Eastern.Blend
#print axioms Eastern.Blend.atZero
#print axioms Eastern.Blend.changes
#print axioms Eastern.Blend.accounts
#print axioms Eastern.Blend.aggregate
#print axioms Eastern.Blend.density
