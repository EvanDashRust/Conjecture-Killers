#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../Lean"
lean --stdin <<'LN'
import Std

-- Mixed and double calculation adapted from incidence/ShortDeficits.lean.
namespace Eastern.Review.Weighted
set_option maxHeartbeats 5000000

theorem mixed
    {T A C k d X ν g θ z ρ : Int}
    (mixed : X+1 ≤ A)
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
    7*z + 2*C-2*(A-X)+d+θ ≤ 41*T+180*ρ := by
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

theorem double {T a X d r C k δ β dx p z ρ η D : Int}
    (menu : 0 ≤ D ∧ (ρ = 0 → δ = 0 → T = 1 → r = 1 → k = 0 → a = 0 → X = 1 → d = 2 → 1 ≤ η + D))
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
    7*z+2*C-2*a-2*δ+d-2+2*p-η-4*β-dx ≤ 41*T+180*ρ+D := by
  have ac : a+X-d+4+2*(1+C+2*δ-r+k)+4*β ≤ 7*T ∨ 1 ≤ ρ := by omega
  have rn := acyclic.1
  have nn := request.1
  clear acyclic
  by_cases free : δ = 0
  · have hp : p = 0 := by clear avoid tiny zero; omega
    clear avoid tiny block clean short
    rcases ac with ha | ha
    · by_cases r1 : r = 1
      · by_cases k0 : k = 0
        · have he := request.2
          by_cases rank : ρ = 0
          · have hs := he rank free r1 k0
            by_cases small : C ≤ 1
            · by_cases c0 : C = 0 <;> by_cases a0 : a = 0 <;> by_cases d2 : d = 2 <;> omega
            · omega
          · omega
        · omega
      · omega
    · omega
  have dn := menu.1
  clear request menu
  by_cases few : T ≤ 2
  · have ht := tiny (by clear avoid tiny zero block; omega) few
    have hb := block.2.2 ht.2.1 (by omega) ht.2.2.2
    clear tiny block zero
    rcases ac with ha | ha
    · have ck : C = 0 ∧ k = 0 := by omega
      by_cases dz : d = 2 <;> omega
    · omega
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
    7*z+2*C-2*a-2*δ+d-2*w+θ ≤ 180 ∧ (w = 1 → δ = 0 → r = 1 → 7*z+2*C-2*a-2*δ+d-2*w+θ ≤ 42) := by
  rcases types with h | h <;> omega

theorem singles {T C d θ Y L : Int}
    (old : Y ≤ 5*T+L) (nonneg : 1 ≤ T ∧ 0 ≤ L ∧ L ≤ 1)
    (bound : 2*(1+C-2) ≤ T ∧ d ≤ 2 ∧ θ ≤ 4)
    (one : T = 1 → C = 1 ∧ θ ≤ 0 ∧ Y ≤ 6 ∧ (L = 0 → Y ≤ 2)) :
    7*Y + 2*C + d + θ ≤ 41*T + 5*L := by
  by_cases low : T = 1
  · have pay := one low
    omega
  · omega

theorem rankSingles {T C d θ Y ρ : Int}
    (pos : 1 ≤ T ∧ 1 ≤ ρ)
    (small : T ≤ 4 → Y ≤ 6*T)
    (large : 5 ≤ T → Y ≤ 5*T)
    (bound : 2*(1+C-2) ≤ T ∧ d ≤ 2 ∧ θ ≤ 4) :
    7*Y + 2*C + d + θ ≤ 41*T + 180*ρ := by omega

theorem ledger {Λ ρ ex ey U F B x dx β p j S J Z Q Y T X θ L D : Int}
    (base : 42*Λ = 102*ρ+54*(ex+ey)+57*U+72*F+72*B+6*x+30*S+12*J+24*Z+Q)
    (two : x = ex+dx)
    (witness : J+Z ≤ ex+ey+B+β)
    (nonneg : 0 ≤ J)
    (change : 6*S ≤ 18*ex+60*(ey-j)+30*F+6*p+3*(θ+X))
    (definition : Y = Q+6*dx+24*β+30*p+15*(θ+X))
    (cost : Y ≤ 41*T+180*ρ+42*j+5*L+D) :
    42*Λ ≤ 282*ρ+174*ex+378*ey-258*j+57*U+222*F+96*B+41*T+5*L+D := by omega

theorem density {n e ρ ex ey U F B j T ε L D : Int}
    (gap : 2*(43*n-23*e) = 12*ρ+10*(ex+ey)+7*U+8*F+8*B+T)
    (total : 42*(15*n-8*e) ≤ 282*ρ+174*ex+378*ey-258*j+57*U+222*F+96*B+41*T+5*L+D)
    (nn : 2*ε ≤ ex ∧ 2*ε ≤ ey ∧ 2*ε ≤ U ∧ 2*ε+L ≤ F ∧ 2*ε+D ≤ B) :
    2*(1448*n-775*e) ≥ 210*ρ+258*j+1672*ε+101*L+231*D := by omega

#print axioms mixed
#print axioms double
#print axioms zeroCost
#print axioms singles
#print axioms rankSingles
#print axioms ledger
#print axioms density
end Eastern.Review.Weighted
LN
