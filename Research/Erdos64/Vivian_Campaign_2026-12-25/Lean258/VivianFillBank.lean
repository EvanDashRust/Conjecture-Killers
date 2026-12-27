import VivianFillRoute
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Fill a bank of routes simultaneously, using independent reserved
label lists and one protected accumulating thin set. -/
theorem fill_bank {G : SimpleGraph V} {W X : Finset V}
    {RS : ReservoirSystem G W} (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (n m target : Nat) (P : Fin n→ProtectedFamily RS) (f : Fin n→Fin m→Fin (tRes W.card))
    (hPX : ∀i,(P i).thin⊆X) (hf : ∀i,Function.Injective (f i))
    (hfresh : ∀i k,f i k∉(P i).used)
    (hBudget : X.card+n*(m*(2*(H W.card+1)+2))≤(L W.card)^40)
    (hReach : ∀i,target≤(P i).base+m)
    (hStart : ∀i,(P i).base≤target+4*H W.card+2) :
    ∃ (R : Fin n→ProtectedFamily RS) (Y : Fin n→Finset V),
      (∀i,(R i).left=(P i).left∧(R i).leftPt=(P i).leftPt∧
        (P i).used⊆(R i).used∧(R i).used⊆(P i).used∪Finset.univ.image (f i)∧
        (R i).thin=(P i).thin∪Y i∧(Y i).card≤m*(2*(H W.card+1)+2)∧
        Disjoint (Y i) X∧Disjoint (Y i) RS.allVerts∧
        target≤(R i).base∧(R i).base≤target+4*H W.card+2∧(R i).span=(P i).span)∧
      (∀i j,i≠j→Disjoint (Y i) (Y j)) := by
  classical
  induction n with
  | zero => exact ⟨fun i=>Fin.elim0 i,fun i=>Fin.elim0 i,fun i=>Fin.elim0 i,fun i=>Fin.elim0 i⟩
  | succ n ih =>
    let c := m*(2*(H W.card+1)+2)
    have hBudget' : X.card+n*c≤(L W.card)^40 :=
      (Nat.add_le_add_left (Nat.mul_le_mul_right c (Nat.le_succ _)) _).trans hBudget
    obtain ⟨R,Y,hR,hY⟩ := ih (P∘Fin.castSucc) (f∘Fin.castSucc) (fun i=>hPX i.castSucc)
      (fun i=>hf i.castSucc) (fun i=>hfresh i.castSucc) hBudget'
      (fun i=>hReach i.castSucc) (fun i=>hStart i.castSucc)
    let Z := X∪Finset.univ.biUnion Y
    have hZ : Z.card≤X.card+n*c := by
      calc Z.card≤X.card+(Finset.univ.biUnion Y).card := Finset.card_union_le _ _
        _≤X.card+∑i,(Y i).card := Nat.add_le_add_left Finset.card_biUnion_le _
        _≤X.card+∑_i : Fin n,c := Nat.add_le_add_left (Finset.sum_le_sum (fun i _=>(hR i).2.2.2.2.2.1)) _
        _=_ := by simp
    have hZbudget : Z.card+c≤(L W.card)^40 := by
      calc Z.card+c≤X.card+n*c+c := Nat.add_le_add_right hZ _
        _=X.card+(n+1)*c := by rw [Nat.add_mul,Nat.one_mul];omega
        _≤_ := hBudget
    let k := Fin.last n
    obtain ⟨Q,Y₀,hQl,hQlp,hQsub,hQused,hQt,hYsize,hYZ,hYR,hlo,hhi,hQs⟩ :=
      (P k).fill hW hOk ((hPX k).trans Finset.subset_union_left) m target (f k) (hf k) (hfresh k)
        (by simpa [c] using hZbudget) (hReach k) (hStart k)
    let R' : Fin (n+1)→ProtectedFamily RS := Fin.lastCases Q R
    let Y' : Fin (n+1)→Finset V := Fin.lastCases Y₀ Y
    have hYX : Disjoint Y₀ X := Disjoint.mono_right Finset.subset_union_left hYZ
    have hYy : ∀i : Fin n,Disjoint Y₀ (Y i) := fun i=>
      Disjoint.mono_right ((Finset.subset_biUnion_of_mem Y (Finset.mem_univ i)).trans Finset.subset_union_right) hYZ
    refine ⟨R',Y',?_,?_⟩
    · intro i
      induction i using Fin.lastCases with
      | last => simpa [R',Y',k] using And.intro hQl (And.intro hQlp (And.intro hQsub (And.intro hQused
          (And.intro hQt (And.intro hYsize (And.intro hYX (And.intro hYR (And.intro hlo (And.intro hhi hQs)))))))))
      | cast i => simpa [R',Y'] using hR i
    · intro i j h
      induction i using Fin.lastCases with
      | last =>
        induction j using Fin.lastCases with
        | last => exact (h rfl).elim
        | cast j => simpa [Y'] using hYy j
      | cast i =>
        induction j using Fin.lastCases with
        | last => simpa [Y'] using (hYy i).symm
        | cast j => simpa [Y'] using hY i j (fun e=>h (congrArg Fin.castSucc e))

#print axioms fill_bank
end VivianPortFlow
