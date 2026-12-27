import Std

/-!
Conditional local and global arithmetic for Transfer.md.
The incidence choices, coloring and tight word statements are graph arguments.
-/

set_option maxHeartbeats 2000000

namespace Eastern.Transfer

/-- The independent marked seven-path test and the site bound. -/
theorem localEstimates {a X d w C r δ l T N : Int}
    (exposure : X ≤ 3*C+2+2*w-r+l)
    (cost : T = 8*C+4+d+2*w+10*δ-6*r+6*l-a-X)
    (tree : 4*(a+X) ≤ 3*T+52+21*d+10*w-30*δ+10*r-10*l)
    (extra : N = 10*C-2*a) :
    N ≤ 2*T-4-2*d-20*δ+10*r-10*l ∧
    32*C+34*l ≤ 7*T+36+17*d+2*w-70*δ+34*r := by omega

/-- Any exceptional group can be paid for out of its own term.
    The small-charge input implications are established in the text. -/
theorem localCharge {a X d w C r δ dx l T p g : Int}
    (sign : 0 ≤ a ∧ 0 ≤ X ∧ 0 ≤ C ∧ 0 ≤ g ∧ 0 ≤ T ∧ 0 ≤ r ∧ 0 ≤ l)
    (rangeD : 0 ≤ d ∧ d ≤ 2) (rangeW : 0 ≤ w ∧ w ≤ 1)
    (charge : 0 ≤ dx ∧ dx ≤ δ ∧ δ ≤ 2*w)
    (rem : r ≤ 2-w+2*δ ∧ r ≤ 4)
    (exposure : X ≤ 3*C+2+2*w-r+l)
    (cost : T = 8*C+4+d+2*w+10*δ-6*r+6*l-a-X)
    (tree : 4*(a+X) ≤ 3*T+52+21*d+10*w-30*δ+10*r-10*l)
    (blocking : 0 ≤ p ∧ (p=0 ∨ (δ ≥ 1 ∧ p ≤ 2+δ-dx-d)))
    (small0 : T=0 → C≤1 ∧ p=0 ∧ (w=1 → C=0) ∧ (w=0 → d=0))
    (single : w=0 → T=1 → r>0 → C≤1)
    (double : w=1 → T=1 → δ=0 → r=1 → C≤1 ∧ (d=2 → C=0))
    (charged1 : w=1 → T=1 → δ>0 →
       d=1 ∧ r=2 ∧ δ=1 ∧ C=0 ∧ dx=0 ∧ p≤1)
    (charged2 : w=1 → T=2 → δ>0 → 1≤d ∧ r≤2) :
    14+4*w-2*a-10*δ+10*C+X+5*d-6*g+3*dx+24*p ≤
      35*max 1 T := by
  have bds := localEstimates exposure cost tree (N:=10*C-2*a) rfl
  have V : 14+4*w-2*a-10*δ+10*C+X+5*d-6*g+3*dx+24*p ≤
      12+6*w+2*T+3*d-30*δ+9*r+3*C-9*l+3*dx+24*p := by
    clear small0 single double charged1 charged2 blocking tree cost
    omega
  rcases rangeW with ⟨w0,w1⟩
  by_cases large : 3 ≤ T
  · clear small0 single double charged1 charged2 tree cost
    apply Int.le_trans V
    rcases blocking.2 with h|h
    · by_cases zw : w=0 <;> omega
    · omega
  by_cases two : T=2
  · clear small0 single double charged1 tree cost
    apply Int.le_trans V
    by_cases pos : 1 ≤ δ
    · have := charged2 (by clear charged2 blocking; omega) two pos
      clear charged2
      omega
    · clear charged2
      omega
  clear charged2
  by_cases one : T=1
  · clear small0
    by_cases singleGroup : w=0
    · clear double charged1
      by_cases rr : 0<r
      · have := single singleGroup one rr
        clear single
        omega
      · clear single
        apply Int.le_trans V
        omega
    · clear single
      by_cases pos : 1 ≤ δ
      · clear double
        have := charged1 (by clear blocking charged1; omega) one pos
        clear charged1
        omega
      · clear charged1
        by_cases rr : r=1
        · have := double (by clear blocking double; omega) one (by clear blocking double; omega) rr
          clear double
          by_cases db : d=2
          · omega
          · apply Int.le_trans V; omega
        · clear double
          apply Int.le_trans V
          omega
  clear single double charged1
  have := small0 (by clear small0 blocking; omega)
  clear small0
  by_cases zw : w=0 <;> omega

end Eastern.Transfer
#print axioms Eastern.Transfer.localEstimates
#print axioms Eastern.Transfer.localCharge


namespace Eastern.Transfer

/-- The identities in the original group accounts, before the partition. -/
theorem identities {x y U F B E w X a ρ t C m k g f d δ q : Int}
    (rank : 2*t = a+x+2*w-2*ρ)
    (sites : U=x+d-X-2*w) (four : F=2*t-f) (eight : B=2*t-g)
    (combined : E=x+y-δ) (spare : y=2*m+2*t-k)
    (value : C = 2*m-k+X+f+g-d)
    (excess : 2*q=2*(m+t)+a+x) :
    g-C-2*w+δ=U+F-E ∧ C-a-δ=x+E-U-F-B-2*ρ ∧ q=m+w+a+x-ρ := by
  omega

/-- P counts four-site paths, L all low groups, s all single
    paths of remainder two, c those of order five, H the non-low
    ones with d=1, N those of order seventeen, J clean doubles and
    Z mixed doubles. All other local totals refer only to exceptions. -/
theorem transfer
    {P L s c H N J Z b w X d a δ C g p dx ℓ j R ex ey E x U F B q ρ : Int}
    (accounts : E = ex+ey ∧ x=ex+dx)
    (counts : s=L-P+H+N ∧ P+c≤L)
    (low : 2*(L-R) ≤ X)
    (exceptions : R ≤ ex+6*(ey-j)+p)
    (promotion : H≤4*F+2*b+2*R)
    (two : U=x+2*P+d-X-2*w)
    (eight : N-c+g-C-2*w+δ ≤ U+F-E)
    (clean : s-J-2*Z+C-a-δ=x+E-U-F-B-2*ρ)
    (order : q=P+s+2*J+4*Z+b+w+a+x-ρ)
    (cost : ℓ=14*b+4*w-2*a-10*δ+10*C+X+5*d-6*g+3*dx+24*p) :
    2*q ≤ 17*ex+134*ey-144*j+34*F+5*U+4*B+6*ρ+ℓ := by
  have sBound : s ≤ 4*R+5*F+x-E+2*b+d+C-δ-g := by omega
  have doubleBound : J+2*Z ≤ 4*R+6*F-2*E+U+B+2*ρ+2*b+d+2*C-a-2*δ-g := by omega
  have sumEq : 2*q = 6*J+12*Z+2*b+4*w+4*a+2*δ-2*C+X-d+
      3*x+2*E-U-2*F-2*B-6*ρ := by omega
  omega

theorem density {n e q ρ ex ey T F U B j ε ℓ : Int}
    (parts : 2*(43*n-23*e)=12*ρ+10*(ex+ey)+7*U+8*F+8*B+T)
    (excess : q=2*n-e)
    (cost : ℓ≤35*(T+ρ+j))
    (combined : 2*q≤17*ex+134*ey-144*j+34*F+5*U+4*B+6*ρ+ℓ)
    (slack : 2*ε≤ex ∧ 2*ε≤ey ∧ 2*ε≤F ∧ 2*ε≤U ∧ 2*ε≤B) :
    379*ρ+109*j+2622*ε ≤ 6*(501*n-268*e) := by omega

end Eastern.Transfer
#print axioms Eastern.Transfer.identities
#print axioms Eastern.Transfer.transfer
#print axioms Eastern.Transfer.density
