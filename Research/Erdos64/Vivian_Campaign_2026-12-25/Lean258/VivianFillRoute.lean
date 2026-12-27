import VivianProtectedExtension
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Grow a protected route to its prescribed length scale, within
one physical step of the target. Every new label comes from the
reserved fresh list; every new thin vertex avoids the protected set. -/
theorem ProtectedFamily.fill {G : SimpleGraph V} {W X : Finset V}
    {RS : ReservoirSystem G W} (P : ProtectedFamily RS)
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hPX : P.thin⊆X) (m target : Nat) (f : Fin m→Fin (tRes W.card))
    (hf : Function.Injective f) (hfresh : ∀i,f i∉P.used)
    (hBudget : X.card+m*(2*(H W.card+1)+2)≤(L W.card)^40)
    (hReach : target≤P.base+m) (hStart : P.base≤target+4*H W.card+2) :
    ∃ (R : ProtectedFamily RS) (Y : Finset V),
      R.left=P.left∧R.leftPt=P.leftPt∧P.used⊆R.used∧
      R.used⊆P.used∪Finset.univ.image f∧R.thin=P.thin∪Y∧
      Y.card≤m*(2*(H W.card+1)+2)∧Disjoint Y X∧Disjoint Y RS.allVerts∧
      target≤R.base∧R.base≤target+4*H W.card+2∧R.span=P.span := by
  classical
  induction m generalizing X P with
  | zero =>
    refine ⟨P,∅,rfl,rfl,Finset.Subset.refl _,Finset.subset_union_left,by simp,by simp,by simp,by simp,?_,hStart,rfl⟩
    omega
  | succ m ih =>
    by_cases hdone : target≤P.base
    · exact ⟨P,∅,rfl,rfl,Finset.Subset.refl _,Finset.subset_union_left,by simp,by simp,by simp,by simp,hdone,hStart,rfl⟩
    · let c := 2*(H W.card+1)+2
      have hXnat : X.card≤(L W.card)^40 := by omega
      have hX : (X.card:ℝ)≤(L W.card:ℝ)^40 := by exact_mod_cast hXnat
      obtain ⟨Q,Y,hQl,hQr,hQlp,hQu,hQt,hYsize,hYX,hYR,hlo,hhi,hQs⟩ :=
        P.extend hW hOk hX hPX (f 0) (hfresh 0)
      let X' := X∪Y
      have hQX : Q.thin⊆X' := by rw [hQt];exact Finset.union_subset_union hPX (Finset.Subset.refl _)
      have hBudget' : X'.card+m*c≤(L W.card)^40 := by
        have hX' := Finset.card_union_le X Y
        change Y.card≤c at hYsize
        change X.card+(m+1)*c≤_ at hBudget
        rw [Nat.add_mul] at hBudget
        change X'.card≤X.card+Y.card at hX'
        simp only [Nat.one_mul] at hBudget
        omega
      have hReach' : target≤Q.base+m := by omega
      have hStart' : Q.base≤target+4*H W.card+2 := by omega
      let f' : Fin m→Fin (tRes W.card) := f∘Fin.succ
      have hf' : Function.Injective f' := fun i j e=>Fin.succ_injective _ (hf e)
      have hFresh' : ∀i,f' i∉Q.used := by
        intro i hi
        rw [hQu] at hi
        rcases Finset.mem_insert.mp hi with h|h
        · have he := hf (show f i.succ=f 0 from h)
          have he' := congrArg Fin.val he
          simp at he'
        · exact hfresh i.succ h
      obtain ⟨R,Z,hRl,hRlp,hQsub,hRused,hRt,hZsize,hZX,hZR,hRlo,hRhi,hRs⟩ :=
        ih Q hQX f' hf' hFresh' hBudget' hReach' hStart'
      refine ⟨R,Y∪Z,hRl.trans hQl,hRlp.trans hQlp,?_,?_,?_,?_,?_,?_,hRlo,hRhi,hRs.trans hQs⟩
      · rw [hQu] at hQsub
        exact Finset.subset_insert _ _ |>.trans hQsub
      · intro w hw
        rcases Finset.mem_union.mp (hRused hw) with hw|hw
        · rw [hQu] at hw
          rcases Finset.mem_insert.mp hw with e|h
          · exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨0,Finset.mem_univ _,e.symm⟩)
          · exact Finset.mem_union_left _ h
        · obtain ⟨i,_,hi⟩ := Finset.mem_image.mp hw
          exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨i.succ,Finset.mem_univ _,hi⟩)
      · rw [hRt,hQt,Finset.union_assoc]
      · have h := Finset.card_union_le Y Z
        change Y.card≤c at hYsize
        change Z.card≤m*c at hZsize
        change (Y∪Z).card≤(m+1)*c
        rw [Nat.add_mul,Nat.one_mul]
        omega
      · exact Finset.disjoint_union_left.mpr ⟨hYX,Disjoint.mono_right Finset.subset_union_left hZX⟩
      · exact Finset.disjoint_union_left.mpr ⟨hYR,hZR⟩

#print axioms ProtectedFamily.fill
end VivianPortFlow
