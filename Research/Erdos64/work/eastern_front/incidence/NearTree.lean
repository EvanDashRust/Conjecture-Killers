import Std

/- Conditional numerical steps of NearTree.md. -/
namespace Eastern.NearTree

theorem root
    {R d loss g f W : Int}
    (hd : 0 ≤ d ∧ d ≤ 2)
    (ll : (d < 2 ∧ loss = 1) ∨ (d = 2 ∧ loss = 0))
    (leg : W ≤ f+g+loss)
    (score : 3 = 60-21*d-24*loss-R+24*(f+g+loss-W))
    (tree : R ≤ 18 ∧ (d = 1 → R ≤ 15)) :
    (d = 1 ∧ R = 12) ∨ (d = 2 ∧ R = 15) := by omega

theorem refine
    {C k A d ν p f g M : Int}
    (hd : d = 1 ∨ d = 2)
    (nn : 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ ν)
    (total : A = 3+d+8*C+6*k)
    (cost : C = 2+f+g-M+ν-d)
    (four : M ≤ f+2) (eight : p ≤ g+2)
    (first : d = 1 → A = 12 ∨ A-8*p ≤ -60)
    (second : d = 2 → A = 5 ∨ A = 13 ∨ (A = 21 ∧ A-8*p ≤ -27) ∨ A-8*p ≤ -51)
    (chains : d = 2 → A = 21 → k = 0 → ν = 0 → M+3 ≤ f+g) :
    (d = 1 ∧ A = 12 ∧ C = 1 ∧ k = 0) ∨
    (d = 2 ∧ A = 5 ∧ C = 0 ∧ k = 0) ∨
    (d = 2 ∧ A = 13 ∧ C = 1 ∧ k = 0) := by
  have ub : -13-7*d ≤ A-8*p := by omega
  have aux : (A = 12 ∨ A = 13 ∨ A = 21) → k = 0 ∨ k = 1 ∨ k = 2 := by omega
  rcases hd with h | h
  · have hA : A = 12 := by specialize first h; omega
    left
    rcases aux (.inl hA) with h' | h' | h' <;> omega
  · right
    rcases second h with hA | hA | hA | hA
    · left; omega
    · right
      rcases aux (.inr (.inl hA)) with h' | h' | h' <;> omega
    · have hk : k = 0 := by
        rcases aux (.inr (.inr hA.1)) with h' | h' | h' <;> omega
      have hn : ν = 0 := by omega
      have hx := chains h hA.1 hk hn
      omega
    · omega

theorem clean
    {V T w δ J r D ρ : Int}
    (hw : w = 0 ∨ w = 1) (hr : r ≤ 2+2*w)
    (bounds : J ≤ δ ∧ 0 ≤ δ ∧ δ ≤ 2*w)
    (rem : w = 1 → r ≤ 1+2*δ)
    (nonneg : 0 ≤ T ∧ 0 ≤ ρ ∧ 1 ≤ T+ρ)
    (lower : 2*D-2*w ≤ T)
    (localV : V = 10*D-4+6*w-6*δ+2*r-T+4*J) :
    V ≤ 15*(T+4*ρ) := by
  have hδ : δ = 0 ∨ δ = 1 ∨ δ = 2 := by omega
  have ht : T = 0 ∨ T = 1 ∨ 2 ≤ T := by omega
  rcases hw with h | h <;> rcases hδ with ha | ha | ha <;> rcases ht with hb | hb | hb <;> omega

theorem singleMixed
    {V T k A C d : Int}
    (nn : 1 ≤ T ∧ 0 ≤ k ∧ d ≤ 2)
    (total : A = 8*C+4+d+6*k-T)
    (localV : V = A-d+2*(1+C+k))
    (near : T = 1 → C ≤ 1 ∧ k = 0)
    (mono : 4*A+10*k ≤ 3*T+52+21*d) :
    V ≤ 15*T := by omega

theorem lowDouble
    {V T d k C A δ r : Int}
    (nn : 0 ≤ C ∧ 0 ≤ k ∧ 0 ≤ δ ∧ 0 ≤ d)
    (rem : 0 ≤ r ∧ r ≤ 2 ∧ r ≤ 1+2*δ)
    (total : A = 8*C+6+d+10*δ-6*r+6*k-T)
    (low : 1 ≤ T ∧ T ≤ 2 ∧ 1 ≤ A ∧ A ≤ 8)
    (localV : V ≤ 10*C+8*k+12+18*δ-8*r-T) :
    (T = 1 → V ≤ 13) ∧ (T = 2 → V ≤ 20) := by
  have hδ : δ = 0 ∨ δ = 1 := by omega
  have hk : k = 0 ∨ k = 1 := by omega
  have hc : C = 0 ∨ C = 1 := by omega
  rcases hδ with ha | ha <;> rcases hk with hb | hb <;> rcases hc with hd | hd <;> omega

theorem highDouble
    {V T d k C A δ r ρ : Int}
    (nn : 0 ≤ k ∧ 0 ≤ δ ∧ d ≤ 2 ∧ r ≤ 2)
    (high : 0 ≤ T ∧ 0 ≤ ρ ∧ 3 ≤ T+4*ρ)
    (total : A = 8*C+6+d+10*δ-6*r+6*k-T)
    (mono : 4*A+10*k ≤ 3*T+62+21*d-30*δ+10*r)
    (localV : V ≤ 10*C+8*k+12+18*δ-8*r-T) :
    V ≤ 15*(T+4*ρ) := by omega

theorem identity
    {V A a X x t ρ E U F B w d D k J Λ : Int}
    (blanks : A = a+X)
    (rank : 2*t = a+x+2*w-2*ρ)
    (incidence : U = x+d-X-2*w)
    (equation : Λ = t+2*ρ+2*E+U+F+B+D+k)
    (localV : V = A-d+4*w+2*(D+k)+4*J) :
    2*Λ = 2*ρ+4*E+3*U+2*F+2*B+V-4*J := by omega

theorem density
    {e n Γ Λ V count J ρ E Ey U F B Z : Int}
    (nn : 0 ≤ ρ ∧ 0 ≤ E ∧ Ey ≤ E ∧ 0 ≤ U ∧ 0 ≤ F ∧ 0 ≤ B)
    (defΓ : Γ = 43*n-23*e) (defΛ : Λ = 15*n-8*e)
    (sumΓ : 2*Γ = 8*ρ+10*E+7*U+8*F+8*B+Z)
    (sumΛ : 2*Λ = 2*ρ+4*E+3*U+2*F+2*B+V-4*J)
    (total : V ≤ 15*Z+4*count)
    (witness : count ≤ Ey+B+E+J) :
    Λ ≤ 15*Γ ∧ 337*e ≤ 630*n := by omega

end Eastern.NearTree
#print axioms Eastern.NearTree.root
#print axioms Eastern.NearTree.refine
#print axioms Eastern.NearTree.clean
#print axioms Eastern.NearTree.singleMixed
#print axioms Eastern.NearTree.lowDouble
#print axioms Eastern.NearTree.highDouble
#print axioms Eastern.NearTree.identity
#print axioms Eastern.NearTree.density
