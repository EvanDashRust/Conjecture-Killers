import Std

/-! Conditional arithmetic for ShortDeficits.md. All graph estimates and
    finite induction results are supplied as hypotheses. The clean and
    double arguments adapt ProtectedSupply and SevenGamma. -/
namespace Eastern.ShortDeficits
set_option maxHeartbeats 2500000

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
    (price : z≤ 2*d+10*C+6-6*r+2*θ) :
    z≤6*t := by
  by_cases low : t=1
  · have := one low
    omega
  clear one
  by_cases few : t≤3
  · rcases show r=0 ∨ r=1 ∨ r=2 by omega with hr|hr|hr <;> by_cases dz : d=0 <;> omega
  · by_cases four : t=4
    · rcases show r=0 ∨ r=1 ∨ r=2 by omega with hr|hr|hr <;> omega
    · omega

theorem mixed
    {T A C k d X ν g θ z ρ : Int}
    (range : 2 ≤ T ∧ 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν ∧ ν ≤ C ∧ 0 ≤ d ∧ d ≤ 2 ∧ 0 ≤ ρ ∧ 0 ≤ g)
    (value : z = T+d+2+2*C+X+2*θ)
    (size : A = 8*C+4+d+6*k-T)
    (forest : X ≤ 3*ν+2+k ∧ (X = 5 ∨ X = 11 → X < 3*ν+2+k))
    (tree : 32*C+34*k ≤ 7*T+36+17*d)
    (promote : θ ≤ 4 ∧ g ≤ C+d-ν ∧ (g = C+d-ν → θ ≤ 0) ∧ (g = C+d-ν-1 → θ ≤ 2))
    (two : T = 2 → g = C+d-ν ∧ ν ≤ 1 ∧ C ≤ 2 ∧ C+k ≤ 2)
    (twoSmall : ρ = 0 → T = 2 → 10*C+8*k+6-T ≤ 7*T)
    (request : ρ = 0 → k = 0 → 3 ≤ X → θ ≤ 3 ∧ (g = C+d-ν → θ ≤ -1) ∧ (g = C+d-ν-1 → θ ≤ 1))
    (three : ρ = 0 → T = 3 → (C = 2 → 2 ≤ g ∧ 1 ≤ ν) ∧
        (A = 13+d ∨ A = 15+d → 3 ≤ g) ∧ (A = 11 → d = 2 → 2-ν ≤ g))
    (four : ρ = 0 → T = 4 → d = 2 → (A = 18 → 2 ≤ g) ∧
        (A = 24 ∨ A = 26 → 4 ≤ g) )
    (five : ρ = 0 → T = 5 → d = 2 → A = 25 → 3 ≤ g) :
    z ≤ 6*T+24*ρ := by
  have hp := promote.1
  have hg := promote.2.1
  have hx := forest.1
  by_cases rank : ρ = 0
  case neg =>
    clear promote request three four five two twoSmall forest
    omega
  have rq := request rank
  clear request
  by_cases small : T = 2
  · have h := two small
    have h' := twoSmall rank small
    have hr := promote.2.2.1 h.1
    clear promote rq three four five two twoSmall
    omega
  clear two twoSmall
  by_cases next : T = 3
  · have h := three rank next
    clear three four five
    have hck : C+k ≤ 2 := by omega
    by_cases c : C = 2
    · have hc := h.1 c
      clear h
      have hν : 1 ≤ ν := by omega
      have heq : g = C+d-ν ∨ g = C+d-ν-1 := by omega
      by_cases pay : g = C+d-ν
      · have hr := promote.2.2.1 pay
        by_cases large : 3 ≤ X
        · have hb := (rq (by omega) large).2.1 pay
          omega
        omega
      · have hr := promote.2.2.2 (by omega)
        by_cases large : 3 ≤ X
        · have hb := (rq (by omega) large).2.2 (by omega)
          omega
        omega
    have hd := h.2.1
    have he := h.2.2
    clear h
    by_cases big : 2 ≤ C+k
    · have hg' := hd (by omega)
      omega
    clear hd
    by_cases large : 3 ≤ X
    · have hk : k = 0 ∨ C = 0 := by omega
      rcases hk with hk|hk
      · have hb := (rq hk large).1
        omega
      · omega
    omega
  clear three
  by_cases next4 : T = 4
  · clear five rq
    by_cases d2 : d = 2
    · have h := four rank next4 d2
      clear four
      by_cases c : C = 3
      · have he : A = 26 := by omega
        have hh := h.2 (Or.inr he)
        clear h
        omega
      by_cases c2 : C = 2
      · have hh : (A = 18 ∧ 2 ≤ g) ∨ (A = 24 ∧ 4 ≤ g) := by omega
        clear h
        rcases hh with hh|hh <;> omega
      omega
    · clear four
      have hck : C+k ≤ 2 := by omega
      omega
  clear four rq
  by_cases next5 : T = 5
  · by_cases d2 : d = 2
    · have h := five rank next5 d2
      clear five
      by_cases c : C = 3
      · have hh := h (by omega)
        omega
      omega
    · clear five promote
      omega
  clear five promote forest
  omega

theorem double {T a X d r C k δ β dx p z ρ η : Int}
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
    (request : 0 ≤ η ∧ (ρ = 0 → δ = 0 → r = 1 → k = 0 → 0 < a → 3 ≤ X → 1 ≤ η))
    (price : z ≤ T+d+2+2*C+X-2*δ+dx+4*β+4*p-2*η) :
    z ≤ 6*T+24*ρ := by
  have ac : a+X-d+4+2*(1+C+2*δ-r+k)+4*β ≤ 7*T ∨ 1 ≤ ρ := by omega
  have rn := acyclic.1
  have nn := request.1
  clear acyclic
  by_cases free : δ = 0
  · have hp : p = 0 := by clear avoid tiny zero; omega
    clear avoid tiny zero block clean short
    rcases ac with ha | ha
    · by_cases r1 : r = 1
      · by_cases k0 : k = 0
        · have he := request.2
          by_cases rank : ρ = 0
          · have hs := he rank free r1 k0
            omega
          · omega
        · omega
      · omega
    · omega
  clear request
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

theorem highCost
    {T W M f g p ν d C mF : Int}
    (range : T = 3 ∧ d = 2 ∧ C = 2 ∧ ν = 1)
    (score : W = f+g)
    (value : f+g = M+C+d-2-ν)
    (marked : 4 ≤ p ∧ p ≤ g+2 ∧ M-2 ≤ f)
    (free : mF ≤ f)
    (test : p ≤ 4 → W-mF ≥ 2 → 2 < g) :
    g = C+d-ν := by omega

theorem total
    {Λ ρ ex ey U F B x dx β p j S J Z Q z T X θ : Int}
    (ledger : 6*Λ = 14*ρ+8*(ex+ey)+8*U+10*F+10*B+x+4*S+2*J+4*Z+Q)
    (two : x = ex+dx)
    (witness : J+Z ≤ ex+ey+B+β)
    (nonneg : 0 ≤ J)
    (change : 6*S ≤ 18*ex+60*(ey-j)+30*F+6*p+3*(θ+X))
    (definition : z = Q+dx+4*β+4*p+2*(θ+X))
    (cost : z ≤ 6*T+24*ρ+6*j) :
    6*Λ ≤ 38*ρ+25*ex+52*ey-34*j+8*U+30*F+14*B+6*T := by omega

theorem density
    {n e ρ ex ey U F B j T ε : Int}
    (gap : 2*(43*n-23*e) = 12*ρ+10*(ex+ey)+7*U+8*F+8*B+T)
    (total : 6*(15*n-8*e) ≤ 38*ρ+25*ex+52*ey-34*j+8*U+30*F+14*B+6*T)
    (nn : 2*ε ≤ ex ∧ 2*ε ≤ ey ∧ 2*ε ≤ U ∧ 2*ε ≤ F ∧ 2*ε ≤ B) :
    17*ρ+17*j+129*ε ≤ 3*(71*n-38*e) := by omega

end Eastern.ShortDeficits
#print axioms Eastern.ShortDeficits.clean
#print axioms Eastern.ShortDeficits.mixed
#print axioms Eastern.ShortDeficits.double
#print axioms Eastern.ShortDeficits.zeroCost
#print axioms Eastern.ShortDeficits.highCost
#print axioms Eastern.ShortDeficits.total
#print axioms Eastern.ShortDeficits.density
