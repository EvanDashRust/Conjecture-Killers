import VivianProtectedBlockBank
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

def PhysicalJoin.copyLeft {G : SimpleGraph V} {W : Finset V} {RS : ReservoirSystem G W}
    {i i' j : Fin (tRes W.card)} {a a' b : V}
    (J : PhysicalJoin RS i j a b) (hi : i=i') (ha : a=a') :
    PhysicalJoin RS i' j a' b := hi ▸ ha ▸ J

theorem PhysicalJoin.copyLeft_thin {G : SimpleGraph V} {W : Finset V} {RS : ReservoirSystem G W}
    {i i' j : Fin (tRes W.card)} {a a' b : V}
    (J : PhysicalJoin RS i j a b) (hi : i=i') (ha : a=a') :
    (J.copyLeft hi ha).Y=J.Y := by cases hi;cases ha;rfl

theorem PhysicalJoin.copyLeft_length {G : SimpleGraph V} {W : Finset V} {RS : ReservoirSystem G W}
    {i i' j : Fin (tRes W.card)} {a a' b : V}
    (J : PhysicalJoin RS i j a b) (hi : i=i') (ha : a=a') :
    (J.copyLeft hi ha).q.length=J.q.length := by cases hi;cases ha;rfl

theorem fin_biUnion_castSucc {A : Type*} [DecidableEq A] {n : Nat} (f : Fin (n+1)→Finset A) :
    Finset.univ.biUnion f=(Finset.univ.biUnion (fun i : Fin n=>f i.castSucc))∪f (Fin.last n) := by
  ext w
  simp only [Finset.mem_biUnion,Finset.mem_univ,true_and,Finset.mem_union]
  constructor
  · rintro ⟨i,hi⟩
    induction i using Fin.lastCases with
    | last => exact Or.inr hi
    | cast i => exact Or.inl ⟨i,hi⟩
  · rintro (⟨i,h⟩|h)
    · exact ⟨i.castSucc,h⟩
    · exact ⟨Fin.last n,h⟩

/-- Concatenate any nonempty sequence of disjoint protected blocks
with protected physical joins, preserving every occupied thin set,
reservoir label, exact base and additive adjustable span. -/
theorem protected_chain {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (n : Nat) (P : Fin (n+1)→ProtectedFamily RS)
    (J : ∀k : Fin n,PhysicalJoin RS (P k.castSucc).right (P k.succ).left
      (P k.castSucc).rightPt (P k.succ).leftPt)
    (hPt : ∀i j,i≠j→Disjoint (P i).thin (P j).thin)
    (hPr : ∀i j,i≠j→Disjoint (P i).used (P j).used)
    (hJt : ∀i j,i≠j→Disjoint (J i).Y (J j).Y)
    (hJP : ∀i j,Disjoint (J i).Y (P j).thin) :
    ∃ R : ProtectedFamily RS,
      R.left=(P 0).left∧R.right=(P (Fin.last n)).right∧
      R.leftPt=(P 0).leftPt∧R.rightPt=(P (Fin.last n)).rightPt∧
      R.used=Finset.univ.biUnion (fun i=>(P i).used)∧
      R.thin=(Finset.univ.biUnion (fun i=>(P i).thin))∪(Finset.univ.biUnion (fun i=>(J i).Y))∧
      R.base=(∑i,(P i).base)+(∑i,(J i).q.length)∧R.span=∑i,(P i).span := by
  classical
  induction n with
  | zero =>
    refine ⟨P 0,rfl,rfl,rfl,rfl,?_,?_,?_,?_⟩
    · ext w
      simp only [Finset.mem_biUnion,Finset.mem_univ,true_and]
      constructor
      · exact fun h=>⟨0,h⟩
      · rintro ⟨i,h⟩
        have hi : i=0 := Fin.ext (by have := i.isLt;simp at *)
        exact hi ▸ h
    · ext w
      simp only [Finset.mem_biUnion,Finset.mem_univ,true_and,Finset.mem_union]
      constructor
      · exact fun h=>Or.inl ⟨0,h⟩
      · rintro (⟨i,h⟩|⟨i,_⟩)
        · have hi : i=0 := Fin.ext (by have := i.isLt;simp at *)
          exact hi ▸ h
        · exact Fin.elim0 i
    · simp [Fin.sum_univ_one]
    · simp [Fin.sum_univ_one]
  | succ n ih =>
    let P' : Fin (n+1)→ProtectedFamily RS := P∘Fin.castSucc
    let J' : ∀k : Fin n,PhysicalJoin RS (P' k.castSucc).right (P' k.succ).left
        (P' k.castSucc).rightPt (P' k.succ).leftPt := fun k=>J k.castSucc
    obtain ⟨R,hRl,hRr,hRlp,hRrp,hRu,hRt,hRb,hRs⟩ := ih P' J'
      (fun i j h=>hPt _ _ (fun e=>h (Fin.castSucc_injective _ e)))
      (fun i j h=>hPr _ _ (fun e=>h (Fin.castSucc_injective _ e)))
      (fun i j h=>hJt _ _ (fun e=>h (Fin.castSucc_injective _ e)))
      (fun i j=>hJP _ _)
    let k := Fin.last n
    let last := Fin.last (n+1)
    have hneP : ∀i : Fin (n+1),i.castSucc≠last := by
      intro i h
      have he := congrArg Fin.val h
      have := i.isLt
      simp [last] at he
      omega
    have hneJ : ∀i : Fin n,i.castSucc≠k := by
      intro i h
      have he := congrArg Fin.val h
      have := i.isLt
      simp [k] at he
      omega
    have hRtP : Disjoint R.thin (P last).thin := by
      rw [hRt,Finset.disjoint_left]
      intro w hw hw'
      rcases Finset.mem_union.mp hw with h|h
      · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
        exact Finset.disjoint_left.mp (hPt _ _ (hneP i)) hi hw'
      · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
        exact Finset.disjoint_left.mp (hJP i.castSucc last) hi hw'
    have hRuP : Disjoint R.used (P last).used := by
      rw [hRu,Finset.disjoint_left]
      intro w hw hw'
      obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp hw
      exact Finset.disjoint_left.mp (hPr _ _ (hneP i)) hi hw'
    have hJR : Disjoint (J k).Y R.thin := by
      rw [hRt,Finset.disjoint_left]
      intro w hw hw'
      rcases Finset.mem_union.mp hw' with h|h
      · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
        exact Finset.disjoint_left.mp (hJP k i.castSucc) hw hi
      · obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
        exact Finset.disjoint_left.mp (hJt _ _ (hneJ i).symm) hw hi
    have hJr : R.right=(P k.castSucc).right := hRr
    have hJp : R.rightPt=(P k.castSucc).rightPt := hRrp
    have hlast : k.succ=last := rfl
    let Jlast : PhysicalJoin RS R.right (P last).left R.rightPt (P last).leftPt :=
      (J k).copyLeft hJr.symm hJp.symm
    have hJY : Jlast.Y=(J k).Y := PhysicalJoin.copyLeft_thin _ _ _
    have hJL : Jlast.q.length=(J k).q.length := PhysicalJoin.copyLeft_length _ _ _
    obtain ⟨S,hSl,hSr,hSlp,hSrp,hSu,hSt,hSb,hSs⟩ := R.append (P last) Jlast hRtP hRuP
      (hJY.symm ▸ hJR) (hJY.symm ▸ hJP k last)
    refine ⟨S,hSl.trans hRl,hSr,hSlp.trans hRlp,hSrp,?_,?_,?_,?_⟩
    · rw [hSu,hRu,fin_biUnion_castSucc (fun i : Fin (n+2)=>(P i).used)]
      rfl
    · rw [hSt,hRt,hJY,fin_biUnion_castSucc (fun i : Fin (n+2)=>(P i).thin),
        fin_biUnion_castSucc (fun i : Fin (n+1)=>(J i).Y)]
      simp only [P',J',Function.comp_apply,last,k]
      ac_rfl
    · rw [hSb,hRb,hJL,Fin.sum_univ_castSucc (f:=fun i : Fin (n+2)=>(P i).base),
        Fin.sum_univ_castSucc (f:=fun i : Fin (n+1)=>(J i).q.length)]
      simp only [P',J',Function.comp_apply,last,k]
      omega
    · rw [hSs,hRs,Fin.sum_univ_castSucc (f:=fun i : Fin (n+2)=>(P i).span)]
      rfl

#print axioms protected_chain
end VivianPortFlow
