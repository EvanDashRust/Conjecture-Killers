import Std

/-! Conditional arithmetic for SevenGamma.md. The tree induction and the
    construction of the labels are separate written inputs. -/
namespace Eastern.SevenGamma
set_option maxHeartbeats 2000000

theorem singleClean {T X d r C θ z : Int}
    (signs : 1 ≤ T ∧ 0 ≤ X ∧ 0 ≤ d ∧ d ≤ 2 ∧ 0 ≤ C ∧ r ≤ 2 ∧ r ≥ 0)
    (value : T = 8*C+4+d-6*r-X)
    (forest : X ≤ 3*C+2-r)
    (loss : d = 0 → X ≤ 3*C-1-r)
    (clean : r ≤ 1+C ∧ 2*(1+C-r) ≤ T)
    (cost : θ ≤ 4 ∧ (T = 1 → θ ≤ 1-X))
    (price : z ≤ 2*d+10*C+6-6*r+2*θ) :
    z ≤ 8*T := by
  by_cases one : T = 1
  · have h := cost.2 one
    omega
  by_cases two : T = 2
  · by_cases none : d = 0 <;> omega
  omega

theorem double {T a X d r C k δ β dx p z ρ : Int}
    (signs : 0 ≤ a ∧ 0 ≤ X ∧ 1 ≤ T ∧ 0 ≤ r ∧ r ≤ 4 ∧ 0 ≤ k ∧ 0 ≤ C ∧ 0 ≤ d ∧ d ≤ 2)
    (value : T = 8*C+6+d+10*δ-6*r+6*k-a-X)
    (tree : 32*C+34*k ≤ 7*T+38+17*d-70*δ+34*r)
    (forest : X ≤ 3*C+4-r+k)
    (zero : d = 0 → 1 ≤ C ∧ X ≤ 3*C+1-r+k)
    (defect : 0 ≤ β ∧ 0 ≤ dx ∧ β+dx ≤ δ ∧ δ ≤ 2 ∧ r ≤ 1+2*δ)
    (block : (p = 0 ∨ (1 ≤ δ ∧ p ≤ 2+δ-dx-d)) ∧ (2 ≤ r → p ≤ 2) ∧
        (δ = 1 → 2 ≤ r → 1 ≤ d → p ≤ 1))
    (tiny : 0 < δ → T ≤ 2 → T = 2 ∧ δ = 1 ∧ r = 2 ∧ 1 ≤ d)
    (acyclic : 0 ≤ ρ ∧ (ρ = 0 → a+X-d+4+2*(1+C+2*δ-r+k)+4*β ≤ 7*T))
    (avoid : 0 < β → (r = 4 ∨ (r = 2 ∧ δ = 1 ∧ k = 0 ∧ 0 < a)) → p = 0)
    (clean : 3 ≤ r → a = 0 ∧ k = 0)
    (short : 1 ≤ δ → (r ≤ 1 ∨ (r = 2 ∧ d = 0)) → 5 ≤ T)
    (price : z ≤ -a+2*d+10*C+8*δ+8-6*r+6*k+dx+4*β+8*p) :
    z ≤ 8*T+24*ρ := by
  have ac : a+X-d+4+2*(1+C+2*δ-r+k)+4*β ≤ 7*T ∨ 1 ≤ ρ := by omega
  have rn := acyclic.1
  clear acyclic
  by_cases free : δ = 0
  · have hp : p = 0 := by clear avoid tiny zero; omega
    clear avoid tiny zero block
    rcases ac with ha | ha <;> omega
  by_cases few : T ≤ 2
  · have ht := tiny (by clear avoid tiny zero block; omega) few
    have hb := block.2.2 ht.2.1 (by omega) ht.2.2.2
    clear tiny block zero
    rcases ac with ha | ha <;> omega
  clear tiny
  by_cases long : 2 ≤ r
  · have hb := block.2.1 long
    by_cases dz : d = 0
    · have h := zero dz
      have ht : 3 ≤ r ∨ 5 ≤ T := by omega
      clear zero block
      rcases ac with ha | ha <;> omega
    clear zero
    by_cases one : δ = 1
    · have hp := block.2.2 one long (by omega)
      clear block
      rcases ac with ha | ha <;> omega
    · clear block
      rcases ac with ha | ha <;> omega
  · have hb := block.1
    clear block
    have ht := short (by omega) (by omega)
    by_cases dz : d = 0 <;> rcases ac with ha | ha <;> omega

theorem opposite {b₁ b₃ b₅ s₄ : Bool}
    (first : b₁ ≠ b₃) (last : b₃ ≠ b₅) (across : b₁ ≠ s₄) :
    b₅ ≠ s₄ := by
  have h : b₁ = b₅ := by
    cases b₁ <;> cases b₃ <;> cases b₅ <;>
      first | rfl | exact False.elim (first rfl) | exact False.elim (last rfl)
  rw [← h]
  exact across

theorem twoPromotes
    {C k d A ν g : Int}
    (signs : 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C ∧ 1 ≤ d ∧ d ≤ 2)
    (value : A = 2+d+8*C+6*k)
    (tree : 32*C+34*k ≤ 50+17*d)
    (upper : g ≤ C+d-ν)
    (none : C = 0 → k = 0 ∧ g = d)
    (seven : C = 1 → k = 0 → 1 ≤ g)
    (many : 2 ≤ C+k → 3 ≤ g)
    (test : d = 2 → A ≤ 12 → g ≠ 1)
    (twelve : C = 1 → A = 12 → 1 ≤ ν)
    (nineteen : C = 2 → 1 ≤ ν)
    (eleven : A = 11 → ν = 0 → g ≠ 1) :
    g = C+d-ν ∧ ν ≤ 1 ∧ C ≤ 2 ∧ C+k ≤ 2 := by
  have hc : C+k ≤ 2 := by omega
  have h : C = 0 ∨ C = 1 ∨ C = 2 := by omega
  rcases h with h | h | h
  · have hn := none h
    omega
  · by_cases z : k = 0
    · have hs := seven h z
      rcases show d = 1 ∨ d = 2 by omega with hd | hd
      · have he := eleven (by omega)
        omega
      · have ht := test hd (by omega)
        have hb := twelve h (by omega)
        omega
    · have hm := many (by omega)
      omega
  · have hn := nineteen h
    have hm := many (by omega)
    omega

theorem mixed
    {T C k d X ν g θ z : Int}
    (range : 2 ≤ T ∧ 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C ∧ 0 ≤ d ∧ d ≤ 2)
    (value : z = T+d+2+2*C+X+2*θ)
    (forest : X ≤ 3*ν+2+k)
    (odd : X = 11 → X < 3*ν+2+k)
    (tree : 32*C+34*k ≤ 7*T+36+17*d)
    (promote : θ ≤ 4 ∧ g ≤ C+d-ν ∧ (g = C+d-ν → θ = 0))
    (two : T = 2 → g = C+d-ν ∧ ν ≤ 1 ∧ C ≤ 2 ∧ C+k ≤ 2)
    (three : T = 3 → C = 2 → 2 ≤ g) :
    z ≤ 8*T := by
  by_cases t2 : T = 2
  · have h := two t2
    have eq := promote.2.2 h.1
    omega
  by_cases t3 : T = 3
  · by_cases h : C = 2
    · have hg := three t3 h
      by_cases f : ν = 2
      · have eq := promote.2.2 (by omega)
        omega
      · omega
    · omega
  by_cases t4 : T = 4
  · have hc : C+k ≤ 3 := by omega
    by_cases h : C = 3
    · have hx : X ≤ 10 := by omega
      omega
    · omega
  omega

theorem zeroCost
    {a X d r C w δ θ z : Int}
    (range : 0 ≤ a ∧ 0 ≤ X ∧ 0 ≤ d ∧ d ≤ 2 ∧ 0 ≤ r ∧ r ≤ 4 ∧ 0 ≤ δ ∧ δ ≤ 2*w)
    (types : (w = 0 ∧ d = 0 ∧ C ≤ 1) ∨ (w = 1 ∧ C = 0))
    (value : 0 = 8*C+4+d+2*w+10*δ-6*r-a-X)
    (exposure : X ≤ 3*C+2+2*w-r)
    (upper : θ ≤ 4-4*w)
    (price : z ≤ -a+2*d+2*w+10*C+8*δ+6-6*r+2*θ) :
    z ≤ 24 ∧ (w = 1 → δ = 0 → r = 1 → z ≤ 6) := by
  rcases types with h | h <;> omega

theorem blockers
    {T C d X r k δ : Int}
    (range : 0 ≤ C ∧ 0 ≤ d ∧ 0 ≤ r ∧ 1 ≤ δ)
    (clean : k = 0 ∧ T = 8*C+6+d+10*δ-6*r-X ∧ X ≤ 3*C+4-r)
    (test : r ≤ 1 ∨ (r = 2 ∧ d = 0))
    (zero : d = 0 → 1 ≤ C ∧ X ≤ 3*C+1-r+k) :
    5 ≤ T := by omega

theorem accounts
    {Λ ρ E U F B m a X d w C δ D k r x : Int}
    (base : 2*Λ = 2*ρ+4*E+3*U+2*F+2*B+a+X-d+4*w+2*(D+k))
    (charge : C-a-δ = x+E-U-F-B-2*ρ)
    (incidence : U = x+d-X-2*w)
    (parts : D+r = m+C+2*δ) :
    6*Λ = 14*ρ+8*E+8*U+10*F+10*B+x+
      (-a-2*X+2*d+2*w+10*C+8*δ+6*m-6*r+6*k) := by omega

theorem total
    {Λ ρ ex ey U F B x dx β p j S J Z Q z T X θ : Int}
    (ledger : 6*Λ = 14*ρ+8*(ex+ey)+8*U+10*F+10*B+x+4*S+2*J+4*Z+Q)
    (two : x = ex+dx)
    (witness : J+Z ≤ ex+ey+B+β)
    (nonneg : 0 ≤ J)
    (change : 6*S ≤ 18*ex+90*(ey-j)+24*F+12*p+3*(θ+X))
    (definition : z = Q+dx+4*β+8*p+2*(θ+X))
    (cost : z ≤ 8*T+24*ρ+6*j) :
    6*Λ ≤ 38*ρ+25*ex+72*ey-54*j+8*U+26*F+14*B+8*T := by omega

theorem density
    {n e ρ ex ey U F B j T ε : Int}
    (gap : 2*(43*n-23*e) = 12*ρ+10*(ex+ey)+7*U+8*F+8*B+T)
    (total : 6*(15*n-8*e) ≤ 38*ρ+25*ex+72*ey-54*j+8*U+26*F+14*B+8*T)
    (nn : 2*ε ≤ ex ∧ 2*ε ≤ ey ∧ 2*ε ≤ U ∧ 2*ε ≤ F ∧ 2*ε ≤ B) :
    29*ρ+27*j+199*ε ≤ 299*n-160*e := by omega

end Eastern.SevenGamma
#print axioms Eastern.SevenGamma.singleClean
#print axioms Eastern.SevenGamma.double
#print axioms Eastern.SevenGamma.opposite
#print axioms Eastern.SevenGamma.twoPromotes
#print axioms Eastern.SevenGamma.mixed
#print axioms Eastern.SevenGamma.zeroCost
#print axioms Eastern.SevenGamma.blockers
#print axioms Eastern.SevenGamma.accounts
#print axioms Eastern.SevenGamma.total
#print axioms Eastern.SevenGamma.density
