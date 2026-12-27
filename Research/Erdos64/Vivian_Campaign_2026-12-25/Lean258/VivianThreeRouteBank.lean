import VivianProtectedChain
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Assemble three independently adjustable protected routes from
disjoint blocks. Every inter-block connector is created in the same
protected join bank, so the resulting three routes remain disjoint
in their entire thin regions and reservoir labels. -/
theorem three_route_bank (G : SimpleGraph V) {W : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card) (RS : ReservoirSystem G W)
    (n Bmax Tmax : Nat) (P : Fin 3→Fin (n+1)→ProtectedFamily RS)
    (hSize : ∀r b,(P r b).span=1∧(P r b).base≤Bmax∧(P r b).thin.card≤Tmax)
    (hPt : ∀r r' b b',r≠r'∨b≠b'→Disjoint (P r b).thin (P r' b').thin)
    (hPr : ∀r r' b b',r≠r'∨b≠b'→Disjoint (P r b).used (P r' b').used)
    (hReserve : ∀r b i,i∈(P r b).used→i.val<4*(L W.card)^20)
    (hBudget : 3*(n+1)*Tmax+3*n*(2*(H W.card+1)+2)≤(L W.card)^40) :
    ∃ R : Fin 3→ProtectedFamily RS,
      (∀r,(R r).span=n+1∧(R r).base≤(n+1)*Bmax+n*(6*H W.card+2)∧
        (R r).thin.card≤(n+1)*Tmax+n*(2*(H W.card+1)+2)) ∧
      (∀r r',r≠r'→Disjoint (R r).thin (R r').thin) ∧
      (∀r r',r≠r'→Disjoint (R r).used (R r').used) ∧
      (∀r i,i∈(R r).used→i.val<4*(L W.card)^20) := by
  classical
  let X := Finset.univ.biUnion (fun k : Fin 3 × Fin (n+1)=>(P k.1 k.2).thin)
  have hX : X.card≤3*(n+1)*Tmax := by
    calc X.card≤∑k : Fin 3 × Fin (n+1),(P k.1 k.2).thin.card := Finset.card_biUnion_le
      _≤∑_k : Fin 3 × Fin (n+1),Tmax := Finset.sum_le_sum (fun k _=>(hSize k.1 k.2).2.2)
      _=3*(n+1)*Tmax := by simp
  have hPX : ∀r b,(P r b).thin⊆X := fun r b=>
    Finset.subset_biUnion_of_mem (fun k : Fin 3 × Fin (n+1)=>(P k.1 k.2).thin) (Finset.mem_univ (r,b))
  have hJbudget : X.card+Fintype.card (Fin 3 × Fin n)*(2*(H W.card+1)+2)≤(L W.card)^40 := by
    rw [Fintype.card_prod,Fintype.card_fin,Fintype.card_fin]
    exact (Nat.add_le_add_right hX _).trans hBudget
  let i : Fin 3 × Fin n→Fin (tRes W.card) := fun k=>(P k.1 k.2.castSucc).right
  let j : Fin 3 × Fin n→Fin (tRes W.card) := fun k=>(P k.1 k.2.succ).left
  let a : Fin 3 × Fin n→V := fun k=>(P k.1 k.2.castSucc).rightPt
  let b : Fin 3 × Fin n→V := fun k=>(P k.1 k.2.succ).leftPt
  have hne : ∀k : Fin 3 × Fin n,k.2.castSucc≠k.2.succ := by
    intro k h
    have := congrArg Fin.val h
    simp at this
  have hij : ∀k,i k≠j k := by
    intro k h
    change (P k.1 k.2.castSucc).right=(P k.1 k.2.succ).left at h
    exact Finset.disjoint_left.mp (hPr k.1 k.1 k.2.castSucc k.2.succ (Or.inr (hne k)))
      (P k.1 k.2.castSucc).right_used (h.symm ▸ (P k.1 k.2.succ).left_used)
  obtain ⟨J,hJX,hJJ⟩ := physical_join_bank_finite G hW hOk RS i j a b hij
    (fun k=>(P k.1 k.2.castSucc).right_mem) (fun k=>(P k.1 k.2.succ).left_mem) hJbudget
  have hbuild : ∀r,∃ R : ProtectedFamily RS,
      R.left=(P r 0).left∧R.right=(P r (Fin.last n)).right∧
      R.leftPt=(P r 0).leftPt∧R.rightPt=(P r (Fin.last n)).rightPt∧
      R.used=Finset.univ.biUnion (fun i=>(P r i).used)∧
      R.thin=(Finset.univ.biUnion (fun i=>(P r i).thin))∪(Finset.univ.biUnion (fun i=>(J (r,i)).Y))∧
      R.base=(∑i,(P r i).base)+(∑i,(J (r,i)).q.length)∧R.span=∑i,(P r i).span := by
    intro r
    exact protected_chain n (P r) (fun k=>J (r,k))
      (fun i j h=>hPt r r i j (Or.inr h)) (fun i j h=>hPr r r i j (Or.inr h))
      (fun i j h=>hJJ (r,i) (r,j) (fun e=>h (congrArg Prod.snd e)))
      (fun i j=>Disjoint.mono_right (hPX r j) (hJX (r,i)))
  choose R hRl hRr hRlp hRrp hRu hRt hRb hRs using hbuild
  refine ⟨R,?_,?_,?_,?_⟩
  · intro r
    refine ⟨?_,?_,?_⟩
    · rw [hRs]
      simp [fun i=>(hSize r i).1]
    · rw [hRb]
      have hP : ∑i,(P r i).base≤(n+1)*Bmax := by
        calc _≤∑_i : Fin (n+1),Bmax := Finset.sum_le_sum (fun i _=>(hSize r i).2.1)
          _=_ := by simp
      have hJ : ∑i,(J (r,i)).q.length≤n*(6*H W.card+2) := by
        calc _≤∑_i : Fin n,(6*H W.card+2) := Finset.sum_le_sum (fun i _=>(J (r,i)).len_high)
          _=_ := by simp
      omega
    · rw [hRt]
      have hp : (Finset.univ.biUnion (fun i=>(P r i).thin)).card≤(n+1)*Tmax := by
        calc _≤∑i,(P r i).thin.card := Finset.card_biUnion_le
          _≤∑_i : Fin (n+1),Tmax := Finset.sum_le_sum (fun i _=>(hSize r i).2.2)
          _=_ := by simp
      have hj : (Finset.univ.biUnion (fun i=>(J (r,i)).Y)).card≤n*(2*(H W.card+1)+2) := by
        calc _≤∑i,(J (r,i)).Y.card := Finset.card_biUnion_le
          _≤∑_i : Fin n,(2*(H W.card+1)+2) := Finset.sum_le_sum (fun i _=>(J (r,i)).size)
          _=_ := by simp
      exact (Finset.card_union_le _ _).trans (Nat.add_le_add hp hj)
  · intro r r' h
    rw [hRt,hRt,Finset.disjoint_left]
    intro w hw hw'
    rcases Finset.mem_union.mp hw with hw|hw <;> rcases Finset.mem_union.mp hw' with hw'|hw'
    · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp hw
      obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hw'
      exact Finset.disjoint_left.mp (hPt _ _ _ _ (Or.inl h)) hi hj
    · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp hw
      obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hw'
      exact Finset.disjoint_left.mp (hJX (r',j)) hj (hPX r i hi)
    · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp hw
      obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hw'
      exact Finset.disjoint_left.mp (hJX (r,i)) hi (hPX r' j hj)
    · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp hw
      obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hw'
      exact Finset.disjoint_left.mp (hJJ (r,i) (r',j) (fun e=>h (congrArg Prod.fst e))) hi hj
  · intro r r' h
    rw [hRu,hRu,Finset.disjoint_left]
    intro w hw hw'
    obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp hw
    obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hw'
    exact Finset.disjoint_left.mp (hPr _ _ _ _ (Or.inl h)) hi hj
  · intro r i hi
    rw [hRu] at hi
    obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hi
    exact hReserve r j i hj

#print axioms three_route_bank
end VivianPortFlow
