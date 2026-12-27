import Std

/- Integer implications in MenuQuotient.md.  The forest, private paths,
   noncrossing decomposition and dyadic hits on intervals are proved on paper. -/
namespace Eastern.MenuQuotient

theorem original {k s q : Int} (small : s+2*q ≤ k) :
    5*k+3*s+6*q ≤ 8*k := by omega

theorem independent {k s q : Int} (large : k < s+2*q) (paired : 0≤s) :
    2*(5*k+3*s+6*q) < 8*k+10*s+16*q := by omega

theorem lowFace {c a s q w L U P : Int}
    (counts : 1 ≤ c ∧ 0 ≤ a ∧ 0 ≤ s ∧ 0 ≤ q)
    (weight : w = a-s-2*q+2*c-6)
    (lower : L = 6*c+3*s+6*q+5*a)
    (upper : U = 8*c+10*s+16*q+8*a)
    (power : P = 4 ∨ P % 8 = 0)
    (miss : P < L ∧ U < 2*P)
    (low : w ≤ 0) :
    (-1 ≤ w ∧ L-P = 2+w ∧ U = 2*P+2*s-8 ∧
      14+6*s ≤ P ∧ (w = -1 → 2 ≤ c)) := by
  have hcong : (L-P-2-w) % 4 = 0 := by omega
  have hbound : L-P+s ≤ 5+w := by omega
  have hgap : L-P = 2+w := by omega
  have hprice : 14+6*s ≤ P := by omega
  omega

theorem adjacent {L₁ L₂ U₁ U₂ P₁ P₂ s₁ s₂ m : Int}
    (bounds : 0≤m ∧ m≤s₁ ∧ m≤s₂)
    (face₁ : L₁≤P₁+2 ∧ U₁=2*P₁+2*s₁-8 ∧ 14+6*s₁≤P₁)
    (face₂ : L₂≤P₂+2 ∧ U₂=2*P₂+2*s₂-8 ∧ 14+6*s₂≤P₂) :
    L₁+L₂-6 ≤ 2*max P₁ P₂ ∧ 2*max P₁ P₂ ≤ U₁+U₂-6-10*m := by
  omega

theorem charge {negative positive edges weight : Int}
    (neighbors : 2*negative ≤ edges)
    (forest : edges ≤ negative+positive)
    (lower : positive-negative ≤ weight) :
    0 ≤ weight := by omega

theorem sumFaces {d c a s q k S Q w : Int}
    (count : c=2*d ∧ a=k ∧ s=S-2*d ∧ q=Q)
    (nonneg : 0≤w)
    (total : w=a-s-2*q+2*c-6*(d+1)) :
    S+2*Q+6≤k := by omega

theorem contract {N N₁₆ n₀ n₁ n₂ H t b : Int}
    (base : b=5*N+N₁₆+2*n₂+n₁)
    (quotient : n₀+H≤2*(t-b)-2) :
    10*N+2*N₁₆+4*n₂+2*n₁+n₀+H≤2*t-2 := by omega

end Eastern.MenuQuotient
#print axioms Eastern.MenuQuotient.original
#print axioms Eastern.MenuQuotient.independent
#print axioms Eastern.MenuQuotient.lowFace
#print axioms Eastern.MenuQuotient.adjacent
#print axioms Eastern.MenuQuotient.charge
#print axioms Eastern.MenuQuotient.sumFaces
#print axioms Eastern.MenuQuotient.contract
