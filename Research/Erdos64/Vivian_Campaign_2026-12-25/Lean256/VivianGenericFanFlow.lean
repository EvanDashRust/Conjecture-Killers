import VivianShortCycleGcd
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]
noncomputable def genericFanNetwork (H : SimpleGraph V) (Q : Finset V) (t : V) (ht : t∉Q) : SimpleGraph V where
  Adj u v := H.Adj u v ∨
      (u=t∧v∈Q)∨(v=t∧u∈Q)
  symm := ⟨by
    intro u v h
    rcases h with h|h|h
    · exact Or.inl (H.symm.1 _ _ h)
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨by
    intro u h
    rcases h with h|⟨rfl,h⟩|⟨rfl,h⟩
    · exact H.loopless.irrefl _ h
    · exact ht h
    · exact ht h⟩

theorem generic_fan_augmentation (H : SimpleGraph V) {C Q : Finset V} {k : Nat} [NeZero k]
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hQ : Q⊆C) (hQcard : k≤Q.card)
    (hU : SupportedOn H (insert z C))
    (hSep : ∀ A B X : Finset V,
      A⊆insert z C→B⊆insert z C→X⊆insert z C→insert z C⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<k→
      ∃a∈A,∃b∈B,H.Adj a b)
    (F : Flow01 (genericFanNetwork H Q t (fun h=>ht (hQ h))) C
        (fun _ : Fin k=>{z}) (fun _ : Fin k=>{t}))
    (hcf : F.IsCycleFree) (hval : F.val<k) :
    ∃ F' : Flow01 (genericFanNetwork H Q t (fun h=>ht (hQ h))) C
        (fun _ : Fin k=>{z}) (fun _ : Fin k=>{t}), F'.IsCycleFree ∧ F'.val=F.val+1 := by
  classical
  let N := genericFanNetwork H Q t (fun h=>ht (hQ h))
  let U := insert z C
  let A := forwardSeq F H U {z} 0
  have hk : 0<k := Nat.pos_of_ne_zero (NeZero.ne k)
  have hUnused : ∃i : Fin k,¬F.usedS i := by
    by_contra h
    push Not at h
    have heq : (Finset.univ.filter (fun i : Fin k=>F.usedS i))=Finset.univ :=
      Finset.filter_true_of_mem (fun i _=>h i)
    have hv : F.val=k := by unfold Flow01.val;rw [heq,Finset.card_univ,Fintype.card_fin]
    omega
  obtain ⟨i₀,hi₀⟩ := hUnused
  have hUnusedT : ∃q : Fin k,¬F.usedT q := by
    by_contra h
    push Not at h
    have hc := usedT_card_le_val_public F hcf
    have heq : (Finset.univ.filter (fun i : Fin k=>F.usedT i))=Finset.univ :=
      Finset.filter_true_of_mem (fun i _=>h i)
    rw [heq,Finset.card_univ,Fintype.card_fin] at hc
    omega
  obtain ⟨q,hq⟩ := hUnusedT
  have hsub := forwardSeq_subset (G:=H) F U {z} 0 (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self _ _))
  have hroot := forwardSeq_initial (G:=H) F U {z} 0
  have hreach := forwardSeq_reachable (G:=H) F U {z} {z} 0 Finset.subset_union_left
  have hStep : ∀j,(vertexBoundary H (A j)).card≤
       (vertexBoundary H (A j)∩multiReach F (2*j+2)).card+F.val := by
    intro j
    have hOrd : vertexBoundary H (A j)⊆C := by
      intro v hv
      obtain ⟨hn,u,hu,hadj⟩ := mem_vertexBoundary.mp hv
      have hvU := (hU hadj).2
      exact (Finset.mem_insert.mp hvU).resolve_left (fun he=>hn (he.symm ▸ hroot j (Finset.mem_singleton_self _)))
    apply multi_source_growth_of_first F hcf _ hOrd (2*j)
    intro w hw hnr
    exfalso
    apply hnr
    obtain ⟨_,u,hu,huw⟩ := mem_vertexBoundary.mp hw
    rcases Finset.mem_union.mp (hreach j hu) with huz|huR
    · have he : u=z := Finset.mem_singleton.mp huz
      have hb : BaseArc N C (fun _ : Fin k=>{z}) (fun _ : Fin k=>{t}) (.gateS i₀) (.vin w) :=
        ⟨hOrd hw,z,Finset.mem_singleton_self _,Or.inl (show H.Adj z w by rw [←he];exact huw)⟩
      have hRes : F.ResArc (.gateS i₀) (.vin w) := Or.inl ⟨hb,fun _ h=>by cases h⟩
      exact ⟨i₀,hi₀,.cons hRes (.nil _),by simp [Flow01.ResWalk.cost,F.resCost_fwd hb]⟩
    · have huR' : u∈multiReach F (2*j) := by simpa only [Nat.zero_add] using huR
      obtain ⟨huC,i,hi,p,hp⟩ := Finset.mem_filter.mp huR'
      have hb : BaseArc N C (fun _ : Fin k=>{z}) (fun _ : Fin k=>{t}) (.vout u) (.vin w) :=
        ⟨huC,hOrd hw,Or.inl huw⟩
      have hRes : F.ResArc (.vout u) (.vin w) := Or.inl ⟨hb,fun _ h=>by cases h⟩
      exact ⟨i,hi,p.append (.cons hRes (.nil _)),by rw [Flow01.ResWalk.cost_append];simp [Flow01.ResWalk.cost,F.resCost_fwd hb];omega⟩
  by_contra hNone
  have hAvoid : ∀j,Disjoint (A j) Q := by
    intro j
    rw [Finset.disjoint_left]
    intro v hv hvQ
    have hvne : v≠z := fun h=>hz (h ▸ hQ hvQ)
    have hr := (Finset.mem_union.mp (hreach j hv)).resolve_left (fun h=>hvne (Finset.mem_singleton.mp h))
    obtain ⟨hvC,i,hi,p,_⟩ := Finset.mem_filter.mp hr
    have hb : BaseArc N C (fun _ : Fin k=>{z}) (fun _ : Fin k=>{t}) (.vout v) (.gateT q) :=
      ⟨hvC,t,Finset.mem_singleton_self _,Or.inr (Or.inr ⟨rfl,hvQ⟩)⟩
    have hres : F.ResArc (.vout v) (.gateT q) := Or.inl ⟨hb,fun _ h=>by cases h⟩
    obtain ⟨F₁,hv',_⟩ := F.augment hi hq (p.append (.cons hres (.nil _)))
    exact hNone ⟨F₁.stripCycles,F₁.stripCycles_isCycleFree,by rw [F₁.stripCycles_val,hv']⟩
  rcases finite_growth_dichotomy A (forwardSeq_mono (G:=H) F U {z} 0) U.card with hbig|⟨j,_,hstall⟩
  · have hEq := Finset.eq_of_subset_of_card_le (hsub _) hbig
    change A U.card=U at hEq
    obtain ⟨v,hv⟩ := Finset.card_pos.mp (by omega : 0<Q.card)
    exact Finset.disjoint_left.mp (hAvoid _) (show v∈A U.card by rw [hEq];exact Finset.mem_insert_of_mem (hQ hv)) hv
  · let X := vertexBoundary H (A j)
    have hXU : X⊆U := by
      intro v hv
      obtain ⟨_,u,hu,ha⟩ := mem_vertexBoundary.mp hv
      exact (hU ha).2
    have hAB : Disjoint (A j) X := by
      rw [Finset.disjoint_left]
      intro v ha hx
      exact (mem_vertexBoundary.mp hx).1 ha
    have hstop := forwardSeq_stall_disjoint (G:=H) F U {z} 0 j hstall
    rw [extN_eq_vertexBoundary_of_subset H U (A j) hXU] at hstop
    have hdisj : Disjoint X (multiReach F (2*j+2)) := by
      have he : 0+2*(j+1)=2*j+2 := by omega
      rwa [he] at hstop
    have hs := hStep j
    rw [Finset.disjoint_iff_inter_eq_empty.mp hdisj,Finset.card_empty,zero_add] at hs
    change X.card≤F.val at hs
    let B := U\(A j∪X)
    have hBn : B.Nonempty := by
      by_contra hn
      have hsubQ : Q⊆X := by
        intro v hv
        have hvU : v∈U := Finset.mem_insert_of_mem (hQ hv)
        by_contra hnv
        have hvB : v∈B := Finset.mem_sdiff.mpr ⟨hvU,fun he=>by
          rcases Finset.mem_union.mp he with ha|hx
          · exact Finset.disjoint_left.mp (hAvoid _) ha hv
          · exact hnv hx⟩
        exact hn ⟨v,hvB⟩
      have hc := Finset.card_le_card hsubQ
      omega
    have hcover : U⊆A j∪B∪X := by
      intro v hv
      by_cases ha : v∈A j
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ ha)
      by_cases hx : v∈X
      · exact Finset.mem_union_right _ hx
      · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hv,by simp [ha,hx]⟩))
    have hAB' : Disjoint (A j) B := by
      rw [Finset.disjoint_left]
      intro v hv hb
      exact (Finset.mem_sdiff.mp hb).2 (Finset.mem_union_left _ hv)
    have hBX : Disjoint B X := by
      rw [Finset.disjoint_left]
      intro v hv hx
      exact (Finset.mem_sdiff.mp hv).2 (Finset.mem_union_right _ hx)
    obtain ⟨a,ha,b,hb,hab⟩ := hSep (A j) B X
      (hsub j) Finset.sdiff_subset hXU hcover hAB' hAB hBX
      ⟨z,hroot j (Finset.mem_singleton_self _)⟩ hBn (by omega)
    have hbNot : b∉A j := fun h=>Finset.disjoint_left.mp hAB' h hb
    have hbX : b∈X := mem_vertexBoundary.mpr ⟨hbNot,a,ha,hab⟩
    exact Finset.disjoint_left.mp hBX hb hbX

theorem generic_fan_full_flow (H : SimpleGraph V) {C Q : Finset V} {k : Nat} [NeZero k]
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hQ : Q⊆C) (hQcard : k≤Q.card)
    (hU : SupportedOn H (insert z C))
    (hSep : ∀ A B X : Finset V,
      A⊆insert z C→B⊆insert z C→X⊆insert z C→insert z C⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<k→
      ∃a∈A,∃b∈B,H.Adj a b) :
    ∃ F : Flow01 (genericFanNetwork H Q t (fun h=>ht (hQ h))) C
        (fun _ : Fin k=>{z}) (fun _ : Fin k=>{t}), F.IsCycleFree ∧ F.val=k := by
  let N := genericFanNetwork H Q t (fun h=>ht (hQ h))
  let S : Fin k→Finset V := fun _=>{z}
  let T : Fin k→Finset V := fun _=>{t}
  have hrec : ∀ n≤k,∃ F : Flow01 N C S T,F.IsCycleFree∧F.val=n := by
    intro n hn
    induction n with
    | zero =>
      let F := Flow01.empty (G:=N) (Ord:=C) (S:=S) (T:=T)
      exact ⟨F,by intro e he;simp [F,Flow01.empty] at he,Flow01.val_empty⟩
    | succ k ih =>
      obtain ⟨F,hcf,hv⟩ := ih (by omega)
      obtain ⟨F',hcf',hv'⟩ := generic_fan_augmentation H z t hz ht hzt hQ hQcard hU hSep F hcf (by omega)
      exact ⟨F',hcf',by omega⟩
  exact hrec k le_rfl


#print axioms generic_fan_full_flow
end VivianPortFlow
