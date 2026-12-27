import Std

/- Numerical implications in MergedMarks.md.
   The realizations, three packings and small connected patterns are separate. -/
namespace Eastern.MergedMarks

theorem marked {A s b m d P Z sites leaves : Int}
    (count : A = sites+m+d)
    (incidence : 2*sites-leaves = s+P-Z)
    (subset : leaves≤b) :
    2*A ≤ s+b+2*m+2*d+P-Z := by omega

theorem packing {P B H d l u used : Int}
    (arms : l+used≤H+1)
    (unused : 0≤u ∧ (2≤d-used → u=1))
    (count : 0≤used)
    (bound : P-B≤l-u) :
    P-B≤H+1 ∧ (2≤d → P-B≤H) ∧
    (P-B=H+1 → l=H+1 ∧ used=0) := by omega

theorem block {A s b m d P Z I B H P₁ P₂ P₃ : Int}
    (signs : 0≤d ∧ 0≤Z ∧ 0≤H ∧ H≤2)
    (count : 2*A ≤ s+b+2*m+2*d+P-Z)
    (dual : I=m+max (d-2) 0)
    (covering : P≤P₁+P₂+P₃)
    (promotion : P₁-B≤2 ∧ P₂-B≤2 ∧ P₃-B≤2)
    (small : H≤1 → P₁-B≤H+1 ∧ P₂-B≤H+1 ∧ P₃-B≤H+1)
    (two : H≤1 → 2≤d → P₁-B≤H ∧ P₂-B≤H ∧ P₃-B≤H)
    (threeSix : H≤1 → d=1 → Z=0 →
      ¬(P₁-B=H+1 ∧ P₂-B=H+1 ∧ P₃-B=H+1)) :
    2*A-s-b ≤ 4+2*I+3*B+3*H := by
  by_cases hs : H≤1
  · have h := small hs
    by_cases hd : 2≤d
    · have e := two hs hd
      omega
    · have e := threeSix hs
      omega
  · omega

theorem total {h p n e x f s A r z ρ I B H : Int}
    (blocks : 2*A-s-(2*h-x) ≤ 4*z+2*I+3*B+3*H)
    (scales : I≤2*f-2 ∧ B≤2*f-2 ∧ H≤2*f-2)
    (contacts : s+2*p-2*ρ≤A+4*r+2*z)
    (sizes : s=n-h ∧ p=r+z ∧ f=h-p ∧ 2*n-e=h+f+ρ) :
    x-5*f+3*ρ+16 ≤ 13*n-7*e ∧ h+2*x-9*f+7*ρ+32 ≤ 28*n-15*e := by omega

theorem necessary {h f a x ρ : Int}
    (count : 2*f=a+x-2*ρ)
    (violation : h+2*x-9*f+7*ρ+32<0) :
    9*f>h+2*x+7*ρ+32 ∧ 9*a+5*x>2*h+32*ρ+64 := by omega

theorem cycle {s k j B H : Int}
    (counts : s=3*k+j ∧ 0≤j ∧ j≤2 ∧ 0≤H ∧ H≤2)
    (promotion : B≥k-2)
    (small : H≤1 → k≤B+H+1)
    (outside : H=2 ∨ j≤1) :
    s≤4+3*B+3*H := by omega

theorem trim {h p n e x f s A r z ρ I B H T D R b₀ : Int}
    (blocks : 2*A-s-(2*h-x-b₀) ≤ 4*z+2*I+3*B+3*H)
    (scales : I≤2*T-2 ∧ B≤2*T-2 ∧ H≤2*T-2)
    (contacts : s+2*p-2*ρ=A+4*r+2*z+D-R)
    (sizes : s=n-h ∧ p=r+z ∧ f=h-p ∧ 2*n-e=h+f+ρ) :
    x-5*f+3*ρ+16+16*(f-T)-2*D+2*R+b₀ ≤ 13*n-7*e := by omega

theorem identity {h p n e x f s A r z ρ I B H T D R S₂ S₄ S₈ Δ : Int}
    (blocks : Δ = 4*z+2*I+3*B+3*H+s-(2*A)+(2*h-x))
    (scales : S₂=2*T-2-I ∧ S₄=2*T-2-B ∧ S₈=2*T-2-H)
    (contacts : s+2*p-2*ρ=A+4*r+2*z+D-R)
    (sizes : s=n-h ∧ p=r+z ∧ f=h-p ∧ 2*n-e=h+f+ρ) :
    13*n-7*e = x-5*f+3*ρ+16+16*(f-T)-2*D+2*R+2*S₂+3*S₄+3*S₈+Δ := by omega

theorem sharpen {n e h f x ρ S₂ a : Int}
    (size : f+1≤h) (signs : 0≤ρ ∧ 0≤S₂ ∧ 0≤x)
    (ledger : h+2*x-9*f+7*ρ+32+4*S₂ ≤ 28*n-15*e)
    (allHigh : 6≤h → 5≤x)
    (free : 6≤f → 3≤S₂)
    (violation : 28*n<15*e)
    (count : 2*f=a+x-2*ρ) :
    9*f>h+2*x+7*ρ+44 ∧ 9*a+5*x>2*h+32*ρ+88 := by omega

end Eastern.MergedMarks
#print axioms Eastern.MergedMarks.marked
#print axioms Eastern.MergedMarks.packing
#print axioms Eastern.MergedMarks.block
#print axioms Eastern.MergedMarks.total
#print axioms Eastern.MergedMarks.necessary
#print axioms Eastern.MergedMarks.cycle
#print axioms Eastern.MergedMarks.trim
#print axioms Eastern.MergedMarks.identity
#print axioms Eastern.MergedMarks.sharpen
