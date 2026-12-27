import Std
/- Numerical implications of SupplierColors.md. The route and coloring arguments,
   and the graph inputs of ProtectedSupply, are separate written proofs. -/
namespace Eastern.SupplierColors

theorem degree {low e₁ e₂ : Int} (positive : 1≤low) (cap : e₁+e₂≤2*low) :
    2*e₁+2*e₂ < 5*low := by omega

theorem discard {d ℓ : Int} (range : 0≤d ∧ d≤1) (contacts : ℓ+d≤2) :
    1+ℓ≤2*(2-d) := by omega

theorem interval {k : Int} (size : 3≤k) :
    2*(3*k+3)≤8*k := by omega

theorem changes {R₀ L A h X η H N m G₁ G₂ F ex ey p j b s : Int}
    (counts : h= -2*A+2*G₁+4*G₂)
    (requests : 2*(L+A-R₀)≤X-η)
    (contacts : H+N≤4*F+s+m+G₁+2*G₂)
    (colors : R₀+s+m≤2*ex+b+5*(ey-j) ∧ b≤p) :
    6*(L+H+N)≤12*ex+30*(ey-j)+6*p+24*F+3*(h+X-η) := by omega

theorem aggregate {Λ ρ ex ey U F B L J Z j q p x dx h X η b z t : Int}
    (signJ : 0≤J)
    (account : 8*Λ=20*ρ+10*(ex+ey)+11*U+14*F+14*B+x+6*L+2*J+4*Z+q)
    (first : x=ex+dx)
    (second : J+Z≤ex+ey+B+b)
    (transfer : 6*L≤12*ex+30*(ey-j)+6*p+24*F+3*(h+X-η))
    (prices : z=q+dx+4*b+6*p+3*(h+X-η))
    (localBound : z≤9*t+18*ρ+8*j) :
    8*Λ≤38*ρ+27*ex+44*ey-22*j+11*U+38*F+18*B+9*t := by omega

theorem density {n e ρ ex ey U F B j t : Int}
    (ledger : 2*(43*n-23*e)=12*ρ+10*(ex+ey)+7*U+8*F+8*B+t)
    (estimate : 8*(15*n-8*e)≤38*ρ+27*ex+44*ey-22*j+11*U+38*F+18*B+9*t) :
    70*ρ+63*ex+46*ey+52*U+34*F+54*B+22*j≤2*(327*n-175*e) := by omega

end Eastern.SupplierColors
#print axioms Eastern.SupplierColors.degree
#print axioms Eastern.SupplierColors.discard
#print axioms Eastern.SupplierColors.interval
#print axioms Eastern.SupplierColors.changes
#print axioms Eastern.SupplierColors.aggregate
#print axioms Eastern.SupplierColors.density
