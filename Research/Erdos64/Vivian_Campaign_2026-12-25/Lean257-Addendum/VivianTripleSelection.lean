import VivianReservedSignedSupply
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

def TripleComparison.slot {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS}
    (T : TripleComparison M) (i : Fin 3) : PortComparison M :=
  ![T.A,T.B,T.C] i

theorem TripleComparison.slot_sum {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS}
    (T : TripleComparison M) : ∑i : Fin 3,(T.slot i).delta=2 := by
  rw [Fin.sum_univ_three]
  exact T.sum_eq

theorem TripleComparison.slot_congr {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M N : LinkedModule G W RS}
    (T : TripleComparison M) (S : TripleComparison N) (h : T.key=S.key) (i : Fin 3) :
    (T.slot i).delta=(S.slot i).delta := by
  obtain ⟨ha,hb,hc⟩ := T.key_eq_deltas S h
  fin_cases i <;> assumption

def blockIndex {m : Nat} (b : Fin m) (i : Fin 3) : Fin (3*m) :=
  ⟨3*b.val+i.val,by have := b.isLt;have := i.isLt;omega⟩

theorem blockIndex_injective {m : Nat} {b c : Fin m} {i j : Fin 3}
    (h : blockIndex b i=blockIndex c j) : b=c∧i=j := by
  have hEq := congrArg Fin.val h
  change 3*b.val+i.val=3*c.val+j.val at hEq
  have hi := i.isLt
  have hj := j.isLt
  exact ⟨Fin.ext (by omega),Fin.ext (by omega)⟩

/-- Pick the three slots from three distinct modules, so the changes
are simultaneous independent choices rather than three traversals
of a single module. -/
theorem triple_block_sum {m : Nat} {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : Fin (3*m)→LinkedModule G W RS)
    (T : ∀a,TripleComparison (P a)) (hKey : ∀a b,(T a).key=(T b).key)
    (b : Fin m) :
    ∑i : Fin 3,((T (blockIndex b i)).slot i).delta=2 := by
  calc
    _ = ∑i : Fin 3,((T (blockIndex b 0)).slot i).delta := by
      apply Finset.sum_congr rfl
      intro i _
      exact TripleComparison.slot_congr _ _ (hKey _ _) i
    _ = 2 := (T (blockIndex b 0)).slot_sum

#print axioms TripleComparison.slot_sum
#print axioms blockIndex_injective
#print axioms triple_block_sum
end VivianPortFlow
