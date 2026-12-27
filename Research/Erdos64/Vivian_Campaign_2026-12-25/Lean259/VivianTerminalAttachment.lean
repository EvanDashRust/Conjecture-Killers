import VivianScaledCubicSupply
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Reversal preserves every physical support, length and adjustable
choice. Only the endpoint labels and points are exchanged. -/
def ProtectedFamily.reverse {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : ProtectedFamily RS) : ProtectedFamily RS where
  left := P.right
  right := P.left
  leftPt := P.rightPt
  rightPt := P.leftPt
  left_mem := P.right_mem
  right_mem := P.left_mem
  ne := P.ne.symm
  used := P.used
  left_used := P.right_used
  right_used := P.left_used
  thin := P.thin
  thin_no_res := P.thin_no_res
  carrier := P.carrier
  carrier_sub := P.carrier_sub
  left_only := P.right_only
  right_only := P.left_only
  base := P.base
  span := P.span
  family := fun k hk=>by
    obtain ⟨p,hp,hlen,hs⟩ := P.family k hk
    exact ⟨p.reverse,hp.reverse,by simpa using hlen,fun w hw=>hs w (by simpa using hw)⟩

/-- Connect every route to the same terminal reservoir, stopping at
the first contact. The fresh thin sets are mutually disjoint even
though the common terminal label is deliberately shared. -/
theorem attach_end_bank {G : SimpleGraph V} {W X : Finset V}
    {RS : ReservoirSystem G W} (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (n : Nat) (P : Fin n→ProtectedFamily RS) (terminal : Fin (tRes W.card))
    (hPX : ∀i,(P i).thin⊆X) (hfresh : ∀i,terminal∉(P i).used)
    (hBudget : X.card+n*(2*(H W.card+1)+2)≤(L W.card)^40) :
    ∃ (R : Fin n→ProtectedFamily RS) (Y : Fin n→Finset V),
      (∀i,(R i).left=(P i).left∧(R i).right=terminal∧(R i).leftPt=(P i).leftPt∧
        (R i).used=insert terminal (P i).used∧(R i).thin=(P i).thin∪Y i∧
        (Y i).card≤2*(H W.card+1)+2∧Disjoint (Y i) X∧Disjoint (Y i) RS.allVerts∧
        (P i).base+1≤(R i).base∧(R i).base≤(P i).base+4*H W.card+2∧
        (R i).span=(P i).span)∧
      (∀i j,i≠j→Disjoint (Y i) (Y j)) := by
  classical
  induction n with
  | zero => exact ⟨fun i=>Fin.elim0 i,fun i=>Fin.elim0 i,fun i=>Fin.elim0 i,fun i=>Fin.elim0 i⟩
  | succ n ih =>
    let c := 2*(H W.card+1)+2
    have hB' : X.card+n*c≤(L W.card)^40 :=
      (Nat.add_le_add_left (Nat.mul_le_mul_right c (Nat.le_succ _)) _).trans hBudget
    obtain ⟨R,Y,hR,hY⟩ := ih (P∘Fin.castSucc) (fun i=>hPX i.castSucc)
      (fun i=>hfresh i.castSucc) hB'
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
    have hZr : (Z.card:ℝ)≤(L W.card:ℝ)^40 := by
      exact_mod_cast (show Z.card≤(L W.card)^40 by omega)
    let k := Fin.last n
    obtain ⟨Q,Y₀,hQl,hQr,hQlp,hQu,hQt,hYsize,hYZ,hYR,hlo,hhi,hQs⟩ :=
      (P k).extend hW hOk hZr ((hPX k).trans Finset.subset_union_left) terminal (hfresh k)
    let R' : Fin (n+1)→ProtectedFamily RS := Fin.lastCases Q R
    let Y' : Fin (n+1)→Finset V := Fin.lastCases Y₀ Y
    have hYX : Disjoint Y₀ X := Disjoint.mono_right Finset.subset_union_left hYZ
    have hYy : ∀i : Fin n,Disjoint Y₀ (Y i) := fun i=>
      Disjoint.mono_right ((Finset.subset_biUnion_of_mem Y (Finset.mem_univ i)).trans Finset.subset_union_right) hYZ
    refine ⟨R',Y',?_,?_⟩
    · intro i
      induction i using Fin.lastCases with
      | last => simpa [R',Y',k] using And.intro hQl (And.intro hQr (And.intro hQlp (And.intro hQu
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

/-- Connect both ends of all routes to the two prescribed terminals;
reserve all previously used thin vertices during both banks. -/
theorem attach_both_terminals {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (P : Fin 3→ProtectedFamily RS) (l r : Fin (tRes W.card)) (hlr : l≠r)
    (hFreshL : ∀i,l∉(P i).used) (hFreshR : ∀i,r∉(P i).used)
    (hPt : ∀i j,i≠j→Disjoint (P i).thin (P j).thin)
    (hPr : ∀i j,i≠j→Disjoint (P i).used (P j).used)
    (hBudget : (Finset.univ.biUnion (fun i : Fin 3=>(P i).thin)).card+
      6*(2*(H W.card+1)+2)≤(L W.card)^40) :
    ∃ R : Fin 3→ProtectedFamily RS,
      (∀i,(R i).left=l∧(R i).right=r∧(R i).span=(P i).span∧
        (P i).base≤(R i).base∧(R i).base≤(P i).base+2*(4*H W.card+2))∧
      (∀i j,i≠j→Disjoint (R i).thin (R j).thin)∧
      (∀i j,i≠j→∀k∈(R i).used,k∈(R j).used→k=l∨k=r) := by
  classical
  let X := Finset.univ.biUnion (fun i : Fin 3=>(P i).thin)
  let c := 2*(H W.card+1)+2
  have hPX : ∀i,(P i).thin⊆X := fun i=>
    Finset.subset_biUnion_of_mem (fun i : Fin 3=>(P i).thin) (Finset.mem_univ i)
  have hB : X.card+3*c≤(L W.card)^40 := by
    change X.card+6*c≤_ at hBudget
    omega
  obtain ⟨Q,Y,hQ,hY⟩ := attach_end_bank hW hOk 3 P r hPX hFreshR hB
  have hQt : ∀i,(Q i).thin=(P i).thin∪Y i := fun i=>(hQ i).2.2.2.2.1
  have hQu : ∀i,(Q i).used=insert r (P i).used := fun i=>(hQ i).2.2.2.1
  have hYX : ∀i,Disjoint (Y i) X := fun i=>(hQ i).2.2.2.2.2.2.1
  have hYsize : ∀i,(Y i).card≤c := fun i=>(hQ i).2.2.2.2.2.1
  let X' := X∪Finset.univ.biUnion Y
  have hX' : X'.card≤X.card+3*c := by
    calc X'.card≤X.card+(Finset.univ.biUnion Y).card := Finset.card_union_le _ _
      _≤X.card+∑i,(Y i).card := Nat.add_le_add_left Finset.card_biUnion_le _
      _≤X.card+∑_i : Fin 3,c := Nat.add_le_add_left (Finset.sum_le_sum (fun i _=>hYsize i)) _
      _=_ := by simp
  have hB' : X'.card+3*c≤(L W.card)^40 := by
    change X.card+6*c≤_ at hBudget
    omega
  have hQX : ∀i,(Q i).reverse.thin⊆X' := by
    intro i
    change (Q i).thin⊆X'
    rw [hQt]
    exact Finset.union_subset_union (hPX i) (Finset.subset_biUnion_of_mem Y (Finset.mem_univ i))
  have hfL : ∀i,l∉(Q i).reverse.used := by
    intro i
    change l∉(Q i).used
    rw [hQu]
    simp [hlr,hFreshL i]
  obtain ⟨S,Z,hS,hZ⟩ := attach_end_bank hW hOk 3 (fun i=>(Q i).reverse) l hQX hfL hB'
  let R := fun i=>(S i).reverse
  have hZu : ∀i,(R i).used=insert l (insert r (P i).used) := by
    intro i
    change (S i).used=_
    rw [(hS i).2.2.2.1]
    exact congrArg (insert l) (hQu i)
  have hZt : ∀i,(R i).thin=(P i).thin∪Y i∪Z i := by
    intro i
    change (S i).thin=_
    rw [(hS i).2.2.2.2.1]
    exact congrArg (fun A=>A∪Z i) (hQt i)
  have hZX : ∀i,Disjoint (Z i) X' := fun i=>(hS i).2.2.2.2.2.2.1
  have hZP : ∀i j,Disjoint (Z i) (P j).thin := fun i j=>
    Disjoint.mono_right ((hPX j).trans Finset.subset_union_left) (hZX i)
  have hZY : ∀i j,Disjoint (Z i) (Y j) := fun i j=>
    Disjoint.mono_right ((Finset.subset_biUnion_of_mem Y (Finset.mem_univ j)).trans Finset.subset_union_right) (hZX i)
  refine ⟨R,?_,?_,?_⟩
  · intro i
    obtain ⟨hql,hqr,hqlp,hqu,hqt,hys,hyx,hyr,hqlo,hqhi,hqs⟩ := hQ i
    obtain ⟨hsl,hsr,hslp,hsu,hst,hzs,hzx,hzr,hslo,hshi,hss⟩ := hS i
    change (S i).right=l∧(S i).left=r∧(S i).span=(P i).span∧
      (P i).base≤(S i).base∧(S i).base≤(P i).base+2*(4*H W.card+2)
    change (S i).left=(Q i).right at hsl
    change (S i).span=(Q i).span at hss
    change (Q i).base+1≤(S i).base at hslo
    change (S i).base≤(Q i).base+4*H W.card+2 at hshi
    exact ⟨hsr,hsl.trans hqr,hss.trans hqs,by omega,by omega⟩
  · intro i j h
    rw [hZt,hZt,Finset.disjoint_union_left,Finset.disjoint_union_left,Finset.disjoint_union_right,Finset.disjoint_union_right,
      Finset.disjoint_union_right,Finset.disjoint_union_right,Finset.disjoint_union_right,Finset.disjoint_union_right]
    exact ⟨⟨⟨⟨hPt i j h,(Disjoint.mono_right (hPX i) (hYX j)).symm⟩,(hZP j i).symm⟩,
      ⟨⟨Disjoint.mono_right (hPX j) (hYX i),hY i j h⟩,(hZY j i).symm⟩⟩,
      ⟨⟨hZP i j,hZY i j⟩,hZ i j h⟩⟩
  · intro i j h k hi hj
    rw [hZu] at hi hj
    rcases Finset.mem_insert.mp hi with e|hi
    · exact Or.inl e
    rcases Finset.mem_insert.mp hi with e|hi
    · exact Or.inr e
    rcases Finset.mem_insert.mp hj with e|hj
    · exact Or.inl e
    rcases Finset.mem_insert.mp hj with e|hj
    · exact Or.inr e
    exact (Finset.disjoint_left.mp (hPr i j h) hi hj).elim

#print axioms ProtectedFamily.reverse
#print axioms attach_end_bank
#print axioms attach_both_terminals
end VivianPortFlow
