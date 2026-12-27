import Std

/-!
Arithmetic only for the factor-barrier audit. Incidence capacity, the
Tutte criterion, graph identities and realization of witnesses are inputs.
-/
namespace Erdos64.BarrierAudit

theorem slack {s t b ds dt reserve cost : Nat}
    (S : 1 ≤ s) (budget : b+ds+dt+reserve ≤ 2)
    (capacity : 2*t ≤ cost+b+2*s-2)
    (enough : 2*s ≥ ds) (feasible : 2*t ≥ dt) :
    2*t-dt+reserve ≤ cost+(2*s-ds) := by omega

theorem identity {s t xs xt es et links i j h eta : Int}
    (rowS : 3*s+xs = 2*es+links+i)
    (rowT : 3*t+xt = 2*et+links+j)
    (tutte : eta = 2*s+t+xt-links-h) :
    3*eta = 2*(xt-xs)+2*et+4*es+j+2*i-3*h := by omega

theorem parity {s t xt et links j h eta : Int}
    (rowT : 3*t+xt = 2*et+links+j)
    (odd : j%2 = h%2) (tutte : eta = 2*s+t+xt-links-h) :
    eta%2 = 0 := by omega

theorem componentCharge {i j : Nat} (noBridge : i+j ≠ 1) :
    3*(j%2) ≤ j + 2*i := by omega

theorem lowerS {xs xt es et loss eta : Int}
    (id : 3*eta = 2*(xt-xs)+2*et+4*es+loss) (bad : eta ≤ -2)
    (nonneg : xt ≥ 0 ∧ es ≥ 0 ∧ et ≥ 0 ∧ loss ≥ 0) :
    xs ≥ 3 := by omega

theorem moving {k j eps rs rt : Int}
    (nonneg : k ≥ 0 ∧ j ≥ 0 ∧ eps ≥ 0 ∧ eps ≤ 1 ∧ rs ≥ 0 ∧ rt ≥ 0)
    (parS : rs%2 = (eps-j)%2) (parT : rt%2 = (eps-j+k)%2)
    (strictS : 0 < 2-j+eps-rs) (strictT : 0 < k+j-2+eps-rt) :
    j ≤ 1 ∧ k+j ≥ 3 ∧ k ≥ 2 ∧
    (eps = 0 → j = 0 ∧ k ≥ 4) ∧
    (eps = 1 → (j = 1 → rs = 0) ∧ (k+j = 3 → rt = 0)) := by omega

theorem exactBarrier {eta r : Int} (bad : eta ≤ -2)
    (nonneg : r ≥ 0) (even : eta%2 = 0)
    (maximal : 0 ≤ eta + 2 - r) : eta = -2 ∧ r=0 := by omega

/-- z counts T sites with zero S-neighbors. loss counts trimmed incidences. -/
theorem residualCount {s t xt links h eta z loss : Int}
    (tutte : eta = 2*s+t+xt-links-h) (bad : eta ≤ -2)
    (incidence : links-loss-t+z ≤ 2*s-2) :
    4+z+xt-loss ≤ h := by omega

theorem expense {xs xt xc es et cost total : Int}
    (id : -6 = 2*(xt-xs)+2*et+4*es+2*cost) (sum : total=xs+xt+xc) :
    total=3+2*xt+et+2*es+xc+cost := by omega

theorem cyclicCharge {i j c : Nat} (cyclic : 3 ≤ c ∧ c ≤ i+j)
    (parity : j%2 = 1) :
    2*((c-2)/2) + 3 ≤ j+2*i := by omega

theorem tightBarrier {s t xs xt xc es et cost total r h links : Int}
    (base : r ≥ 1 ∧ 4 ≤ h)
    (nonneg : 0 ≤ xt ∧ 0 ≤ xc ∧ 0 ≤ et ∧ 0 ≤ es)
    (expense : total=3+2*xt+et+2*es+xc+cost)
    (exact : total=3+4*r)
    (charges : 4*r ≤ cost ∧ (h>4 → 5*r ≤ cost))
    (sum : total=xs+xt+xc)
    (tutte : -2=2*s+t+xt-links-h)
    (clean : xc=0 → es=0 → links=3*s+xs) :
    h=4 ∧ xt=0 ∧ xc=0 ∧ et=0 ∧ es=0 ∧ t=s+total+2 := by omega

theorem sparseArithmetic {B L d D : Nat}
    (size : L = B+20 ∧ 64*L ≤ d ∧ D = 2*d) :
    3*B < d-L-B-7 ∧
    d < D-2*L-B-11 ∧ d < D-B-8 ∧ D+2*L-B-B-12 > D ∧
    2*d-2*L < D-B-6 ∧ 8*L+10 < D/3 := by omega

theorem crossing {top first L small : Nat}
    (size : 128*L ≤ first ∧ first ≤ top ∧ L ≥ 21)
    (lower : top+first ≤ small+4*L)
    (upper : 3*small ≤ 4*top+3*(8*L+10)) :
    top < small ∧ small < 2*top := by omega

#print axioms slack
#print axioms identity
#print axioms parity
#print axioms componentCharge
#print axioms lowerS
#print axioms moving
#print axioms exactBarrier
#print axioms residualCount
#print axioms expense
#print axioms cyclicCharge
#print axioms tightBarrier
#print axioms sparseArithmetic
#print axioms crossing
end Erdos64.BarrierAudit
