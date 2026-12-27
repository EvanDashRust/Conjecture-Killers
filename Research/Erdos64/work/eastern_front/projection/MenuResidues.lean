import Std

/- The local arithmetic of MenuResidues.md. Cycle-dependent simultaneous
   realizations and the terminal budget argument are written proofs. -/
namespace Eastern.MenuResidues

theorem withA {k a b : Int} (powerResidue : k%3=1 ∨ k%3=2)
    (count : b=k-a) (positive : 1≤a ∧ 0≤b) :
    b%3≤a ∧ b/3≤(b+1)/2 ∧ 4*a+3*b+3*(b/3)+b%3=4*k := by omega

theorem enhanced {k j : Int} (size : k=4 ∨ 8≤k)
    (count : j=k%3) (powerResidue : j=1 ∨ j=2) :
    0≤(k-4*j)/3 ∧ j+(k-4*j)/3≤k/2 ∧ 3*k+4*j+3*((k-4*j)/3)=4*k := by omega

theorem missing {P L : Int} (gap : P<L ∧ 2*L-4<2*P) :
    P=L-1 := by omega

theorem arcs {p q k A B : Int}
    (cycle : p+q=k-2) (prices : A=3*p+5 ∧ B=3*q+5) :
    A+B=2*k+k+4 := by omega

theorem forest {r kept removed : Int} (count : kept+removed=r)
    (small : 4*removed≤r) :
    (3*r+3)/4 ≤ kept := by omega

theorem total {t D M P N n₁ n₂ r a b : Int}
    (base : a=D+M+P+2*N+n₁+2*n₂)
    (selected : (3*r+3)/4 ≤ b)
    (budget : a+b≤2*t-2) :
    D+M+P+2*N+n₁+2*n₂+(3*r+3)/4≤2*t-2 := by omega

end Eastern.MenuResidues
#print axioms Eastern.MenuResidues.withA
#print axioms Eastern.MenuResidues.enhanced
#print axioms Eastern.MenuResidues.missing
#print axioms Eastern.MenuResidues.arcs
#print axioms Eastern.MenuResidues.forest
#print axioms Eastern.MenuResidues.total
