import VivianBlockProtected
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def ModuleTraversal.ofComparison {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (A : PortComparison M) :
    ModuleTraversal RS :=
  ⟨M,A,Classical.choose A.serial_switch,(Classical.choose_spec A.serial_switch).1,
    (Classical.choose_spec A.serial_switch).2⟩

def joinReindex {I : Type*} {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (i j : I→Fin (tRes W.card)) (a b : I→V)
    {k l : I} (h : k=l) (J : PhysicalJoin RS (i k) (j k) (a k) (b k)) :
    PhysicalJoin RS (i l) (j l) (a l) (b l) := h ▸ J

theorem joinReindex_thin {I : Type*} {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (i j : I→Fin (tRes W.card)) (a b : I→V)
    {k l : I} (h : k=l) (J : PhysicalJoin RS (i k) (j k) (a k) (b k)) :
    (joinReindex i j a b h J).Y=J.Y := by cases h; rfl

theorem physical_join_bank_finite {I : Type*} [Fintype I] (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card) (RS : ReservoirSystem G W)
    (i j : I→Fin (tRes W.card)) (a b : I→V)
    (hij : ∀k,i k≠j k) (ha : ∀k,a k∈(RS.res (i k)).verts)
    (hb : ∀k,b k∈(RS.res (j k)).verts)
    (hbudget : X.card+Fintype.card I*(2*(H W.card+1)+2)≤(L W.card)^40) :
    ∃ J : ∀k,PhysicalJoin RS (i k) (j k) (a k) (b k),
      (∀k,Disjoint (J k).Y X)∧(∀k l,k≠l→Disjoint (J k).Y (J l).Y) := by
  classical
  let e := Fintype.equivFin I
  obtain ⟨J,hJX,hJJ⟩ := physical_join_bank G hW hOk RS (Fintype.card I)
    (i∘e.symm) (j∘e.symm) (a∘e.symm) (b∘e.symm)
    (fun k=>hij (e.symm k)) (fun k=>ha (e.symm k)) (fun k=>hb (e.symm k)) hbudget
  let J' : ∀k,PhysicalJoin RS (i k) (j k) (a k) (b k) := fun k=>
    joinReindex i j a b (e.symm_apply_apply k) (J (e k))
  have hThin : ∀k,(J' k).Y=(J (e k)).Y := fun k=>joinReindex_thin i j a b _ _
  refine ⟨J',?_,?_⟩
  · intro k
    rw [hThin]
    exact hJX _
  · intro k l hn
    rw [hThin,hThin]
    exact hJJ _ _ (fun h=>hn (e.injective h))

/-- Construct the complete disjoint bank of adjustable protected
three-module blocks. All internal physical joins are chosen together
with pairwise disjoint thin interiors and the original module bank
protected. -/
theorem protected_block_bank (G : SimpleGraph V) {W : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card) (RS : ReservoirSystem G W)
    (m : Nat) (P : Fin (3*m)→LinkedModule G W RS)
    (T : ∀a,TripleComparison (P a))
    (hDis : ∀a b,a≠b→Disjoint (P a).thin (P b).thin)
    (hRes : ∀a b (i : Fin (P a).ports) (j : Fin (P b).ports),a≠b→(P a).resIdx i≠(P b).resIdx j)
    (hKey : ∀a b,(T a).key=(T b).key)
    (hReserve : ∀a (i : Fin (P a).ports),((P a).resIdx i).val<4*(L W.card)^20)
    (hBudget : 3*m*D W.card+(m*2)*(2*(H W.card+1)+2)≤(L W.card)^40) :
    ∃ Bk : Fin m→ProtectedFamily RS,
      (∀b,(Bk b).span=1∧(Bk b).base≤3*(D W.card+1)+2*(6*H W.card+2)∧
        (Bk b).thin.card≤3*D W.card+2*(2*(H W.card+1)+2)) ∧
      (∀a b,a≠b→Disjoint (Bk a).thin (Bk b).thin) ∧
      (∀a b,a≠b→Disjoint (Bk a).used (Bk b).used) ∧
      (∀b i,i∈(Bk b).used→i.val<4*(L W.card)^20) := by
  classical
  let Q : Fin m→Fin 3→ModuleTraversal RS := fun b i=>ModuleTraversal.ofComparison ((T (blockIndex b i)).slot i)
  have hM : ∀b i,(Q b i).M=P (blockIndex b i) := by intros;rfl
  let X := Finset.univ.biUnion (fun a : Fin (3*m)=>(P a).thin)
  have hX : X.card≤3*m*D W.card := by
    calc X.card≤∑a : Fin (3*m),(P a).thin.card := Finset.card_biUnion_le
      _≤∑_a : Fin (3*m),D W.card := Finset.sum_le_sum (fun a _=>(P a).thin_size)
      _=3*m*D W.card := by simp
  have hQX : ∀b i,(Q b i).M.thin⊆X := fun b i=>
    Finset.subset_biUnion_of_mem (fun a : Fin (3*m)=>(P a).thin) (Finset.mem_univ (blockIndex b i))
  have hJbudget : X.card+Fintype.card (Fin m × Fin 2)*(2*(H W.card+1)+2)≤(L W.card)^40 := by
    rw [Fintype.card_prod,Fintype.card_fin,Fintype.card_fin]
    exact (Nat.add_le_add_right hX _).trans hBudget
  -- Let the two connector indices explicitly choose modules 0→1 and 1→2.
  let l : Fin 2→Fin 3 := fun k=>k.castSucc
  let r : Fin 2→Fin 3 := fun k=>k.succ
  let i : Fin m × Fin 2→Fin (tRes W.card) := fun k=>(Q k.1 (l k.2)).rightLabel
  let j : Fin m × Fin 2→Fin (tRes W.card) := fun k=>(Q k.1 (r k.2)).leftLabel
  let a : Fin m × Fin 2→V := fun k=>(Q k.1 (l k.2)).rightPt
  let b : Fin m × Fin 2→V := fun k=>(Q k.1 (r k.2)).leftPt
  have hIJ : ∀k,i k≠j k := by
    intro k
    apply hRes (blockIndex k.1 (l k.2)) (blockIndex k.1 (r k.2)) _ _
    intro h
    have e := (blockIndex_injective h).2
    have e' := congrArg Fin.val e
    simp [l,r] at e'
  obtain ⟨J,hJX,hJJ⟩ := physical_join_bank_finite G hW hOk RS i j a b hIJ
    (fun k=>(Q k.1 (l k.2)).M.tp_res (Q k.1 (l k.2)).A.j)
    (fun k=>(Q k.1 (r k.2)).M.tp_res (Q k.1 (r k.2)).A.i) hJbudget
  let labs : Fin m→Fin 6→Fin (tRes W.card) := fun k=>
    ![(Q k 0).leftLabel,(Q k 0).rightLabel,(Q k 1).leftLabel,(Q k 1).rightLabel,
      (Q k 2).leftLabel,(Q k 2).rightLabel]
  -- Describe the six labels without case analysis: index/2 is the module,
  -- parity is the endpoint. This also proves global injectivity by pairs.
  let modIdx : Fin 6→Fin 3 := fun k=>⟨k.val/2,by have := k.isLt;omega⟩
  let side : Fin 6→Fin 2 := fun k=>⟨k.val%2,by omega⟩
  have hLab : ∀k v,labs k v=if side v=0 then (Q k (modIdx v)).leftLabel else (Q k (modIdx v)).rightLabel := by
    intro k v
    fin_cases v <;> rfl
  have hLabRes : ∀k v,∃p : Fin (P (blockIndex k (modIdx v))).ports,
      labs k v=(P (blockIndex k (modIdx v))).resIdx p := by
    intro k v
    rw [hLab]
    by_cases h : side v=0
    · rw [if_pos h];exact ⟨(Q k (modIdx v)).A.i,rfl⟩
    · rw [if_neg h];exact ⟨(Q k (modIdx v)).A.j,rfl⟩
  have hLabInj : ∀ k k' v v',labs k v=labs k' v'→k=k'∧v=v' := by
    intro k k' v v' he
    obtain ⟨p,hp⟩ := hLabRes k v
    obtain ⟨p',hp'⟩ := hLabRes k' v'
    have hidx : blockIndex k (modIdx v)=blockIndex k' (modIdx v') := by
      by_contra h
      exact hRes _ _ p p' h (hp.symm.trans (he.trans hp'))
    obtain ⟨hk,hm⟩ := blockIndex_injective hidx
    subst k'
    have hs : side v=side v' := by
      by_contra hne
      have hs' : (side v=0∧side v'≠0)∨(side v≠0∧side v'=0) := by
        have h1 := (side v).isLt
        have h2 := (side v').isLt
        by_cases h0 : side v=0
        · exact Or.inl ⟨h0,fun e=>hne (h0.trans e.symm)⟩
        · right
          refine ⟨h0,?_⟩
          apply Fin.ext
          have hVal : (side v).val≠(side v').val := fun e=>hne (Fin.ext e)
          have hVal0 : (side v).val≠0 := fun e=>h0 (Fin.ext e)
          omega
      rw [hLab,hLab,hm] at he
      rcases hs' with ⟨h0,h1⟩|⟨h0,h1⟩
      · rw [if_pos h0,if_neg h1] at he
        exact (Q k (modIdx v')).labels_ne he
      · rw [if_neg h0,if_pos h1] at he
        exact (Q k (modIdx v')).labels_ne he.symm
    have hm' := congrArg Fin.val hm
    have hs' := congrArg Fin.val hs
    change v.val/2=v'.val/2 at hm'
    change v.val%2=v'.val%2 at hs'
    exact ⟨rfl,Fin.ext (by omega)⟩
  have hThinQ : ∀k k' u u', (k≠k'∨u≠u')→Disjoint (Q k u).M.thin (Q k' u').M.thin := by
    intro k k' u u' h
    apply hDis
    intro he
    obtain ⟨hk,hu⟩ := blockIndex_injective he
    exact h.elim (fun e=>e hk) (fun e=>e hu)
  let th : Fin m→Fin 5→Finset V := fun k=>
    ![(Q k 0).M.thin,(J (k,0)).Y,(Q k 1).M.thin,(J (k,1)).Y,(Q k 2).M.thin]
  -- The five thin regions are disjoint globally except for identical index pairs.
  let mi : Fin 5→Fin 3 := fun u=>⟨u.val/2,by have := u.isLt;omega⟩
  let ji : Fin 5→Fin 2 := fun u=>⟨(u.val/2)%2,by omega⟩
  let even : Fin 5→Prop := fun u=>u.val%2=0
  have hThRepr : ∀k u,th k u=if even u then (Q k (mi u)).M.thin else (J (k,ji u)).Y := by
    intro k u
    fin_cases u <;> rfl
  have hMI : ∀u v,even u→even v→mi u=mi v→u=v := by
    intro u v hu hv h
    have he := congrArg Fin.val h
    change u.val/2=v.val/2 at he
    change u.val%2=0 at hu
    change v.val%2=0 at hv
    exact Fin.ext (by omega)
  have hJI : ∀u v,¬even u→¬even v→ji u=ji v→u=v := by
    intro u v hu hv h
    have he := congrArg Fin.val h
    change (u.val/2)%2=(v.val/2)%2 at he
    change u.val%2≠0 at hu
    change v.val%2≠0 at hv
    have h1 := u.isLt
    have h2 := v.isLt
    exact Fin.ext (by omega)
  have hTh : ∀k k' u u',(k≠k'∨u≠u')→Disjoint (th k u) (th k' u') := by
    intro k k' u v h
    rw [hThRepr,hThRepr]
    by_cases hu : even u
    · rw [if_pos hu]
      by_cases hv : even v
      · rw [if_pos hv]
        apply hThinQ
        exact h.imp id (fun hn e=>hn (hMI u v hu hv e))
      · rw [if_neg hv]
        exact (Disjoint.mono_right (hQX _ _) (hJX _)).symm
    · rw [if_neg hu]
      by_cases hv : even v
      · rw [if_pos hv]
        exact Disjoint.mono_right (hQX _ _) (hJX _)
      · rw [if_neg hv]
        apply hJJ
        intro he
        exact h.elim (fun hn=>hn (congrArg Prod.fst he)) (fun hn=>hn (hJI u v hu hv (congrArg Prod.snd he)))
  have hB : ∀k,∃ R : ProtectedFamily RS,
      R.left=(Q k 0).leftLabel∧R.right=(Q k 2).rightLabel∧
      R.leftPt=(Q k 0).leftPt∧R.rightPt=(Q k 2).rightPt∧
      R.used=Finset.univ.image (labs k)∧
      R.thin=(Q k 0).M.thin∪(J (k,0)).Y∪(Q k 1).M.thin∪(J (k,1)).Y∪(Q k 2).M.thin∧
      R.base=(Q k 0).base+(J (k,0)).q.length+(Q k 1).base+(J (k,1)).q.length+(Q k 2).base∧R.span=1 := by
    intro k
    have hsum := triple_block_sum P T hKey k
    rw [Fin.sum_univ_three] at hsum
    exact physical_triple_protected (Q k 0) (Q k 1) (Q k 2) (labs k)
      (fun u v h=>(hLabInj k k u v h).2) rfl rfl rfl rfl rfl rfl
      (J (k,0)) (J (k,1)) (fun u v h=>hTh k k u v (Or.inr h)) hsum
  choose Bk hBl hBr hBlp hBrp hUsed hThin hBase hSpan using hB
  have hThEq : ∀k,(Bk k).thin=Finset.univ.biUnion (th k) := by
    intro k
    rw [hThin]
    ext w
    constructor
    · intro h
      simp only [Finset.mem_union] at h
      rcases h with (((h|h)|h)|h)|h
      · exact Finset.mem_biUnion.mpr ⟨0,Finset.mem_univ _,h⟩
      · exact Finset.mem_biUnion.mpr ⟨1,Finset.mem_univ _,h⟩
      · exact Finset.mem_biUnion.mpr ⟨2,Finset.mem_univ _,h⟩
      · exact Finset.mem_biUnion.mpr ⟨3,Finset.mem_univ _,h⟩
      · exact Finset.mem_biUnion.mpr ⟨4,Finset.mem_univ _,h⟩
    · intro h
      obtain ⟨i,_,hi⟩ := Finset.mem_biUnion.mp h
      fin_cases i <;> simp only [Finset.mem_union]
      · exact Or.inl (Or.inl (Or.inl (Or.inl hi)))
      · exact Or.inl (Or.inl (Or.inl (Or.inr hi)))
      · exact Or.inl (Or.inl (Or.inr hi))
      · exact Or.inl (Or.inr hi)
      · exact Or.inr hi
  refine ⟨Bk,?_,?_,?_,?_⟩
  · intro k
    refine ⟨hSpan k,?_,?_⟩
    · rw [hBase]
      have h0 := (Q k 0).base_le
      have h1 := (Q k 1).base_le
      have h2 := (Q k 2).base_le
      have h3 := (J (k,0)).len_high
      have h4 := (J (k,1)).len_high
      omega
    · rw [hThin]
      have h0 := (Q k 0).M.thin_size
      have h1 := (Q k 1).M.thin_size
      have h2 := (Q k 2).M.thin_size
      have h3 := (J (k,0)).size
      have h4 := (J (k,1)).size
      have h5 := Finset.card_union_le ((Q k 0).M.thin) (J (k,0)).Y
      have h6 := Finset.card_union_le ((Q k 0).M.thin∪(J (k,0)).Y) (Q k 1).M.thin
      have h7 := Finset.card_union_le ((Q k 0).M.thin∪(J (k,0)).Y∪(Q k 1).M.thin) (J (k,1)).Y
      have h8 := Finset.card_union_le ((Q k 0).M.thin∪(J (k,0)).Y∪(Q k 1).M.thin∪(J (k,1)).Y) (Q k 2).M.thin
      omega
  · intro k k' h
    rw [hThEq,hThEq,Finset.disjoint_left]
    intro w hw hw'
    obtain ⟨u,_,hu⟩ := Finset.mem_biUnion.mp hw
    obtain ⟨v,_,hv⟩ := Finset.mem_biUnion.mp hw'
    exact Finset.disjoint_left.mp (hTh k k' u v (Or.inl h)) hu hv
  · intro k k' h
    rw [hUsed,hUsed,Finset.disjoint_left]
    intro w hw hw'
    obtain ⟨u,_,hu⟩ := Finset.mem_image.mp hw
    obtain ⟨v,_,hv⟩ := Finset.mem_image.mp hw'
    exact h (hLabInj k k' u v (hu.trans hv.symm)).1
  · intro k w hw
    rw [hUsed] at hw
    obtain ⟨u,_,rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨p,hp⟩ := hLabRes k u
    rw [hp]
    exact hReserve _ p

#print axioms physical_join_bank_finite
#print axioms protected_block_bank
end VivianPortFlow
