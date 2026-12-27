import VivianSharedFlow
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Add a common target vertex to the auxiliary apex graph. Target
contacts are ordinary vertices, so split capacities force distinct
contacts even though the endpoint gates share a physical label. -/
noncomputable def fanNetwork (G : SimpleGraph V) (C Q : Finset V) (z t : V)
    (hz : z∉C) (ht : t∉C) (hzt : z≠t) (hQ : Q⊆C) : SimpleGraph V where
  Adj u v := (apexGraph G C z hz).Adj u v ∨
      (u=t∧v∈Q)∨(v=t∧u∈Q)
  symm := ⟨by
    intro u v h
    rcases h with h|h|h
    · exact Or.inl ((apexGraph G C z hz).symm.1 _ _ h)
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨by
    intro u h
    rcases h with h|⟨rfl,h⟩|⟨rfl,h⟩
    · exact (apexGraph G C z hz).loopless.irrefl _ h
    · exact ht (hQ h)
    · exact ht (hQ h)⟩

/-- A shared-source flow cannot stall in a graph with no separator of
order at most two while three target contact vertices remain. -/
theorem three_fan_augmentation (G : SimpleGraph V) {W C Q : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hQ : Q⊆C) (hQcard : 3≤Q.card) (hports : 3≤(orientedCut G C).card)
    (F : Flow01 (fanNetwork G C Q z t hz ht hzt hQ) C
        (fun _ : Fin 3=>{z}) (fun _ : Fin 3=>{t}))
    (hcf : F.IsCycleFree) (hval : F.val<3) :
    ∃ F' : Flow01 (fanNetwork G C Q z t hz ht hzt hQ) C
        (fun _ : Fin 3=>{z}) (fun _ : Fin 3=>{t}), F'.IsCycleFree ∧ F'.val=F.val+1 := by
  classical
  let H := apexGraph G C z hz
  let N := fanNetwork G C Q z t hz ht hzt hQ
  let U := insert z C
  let A := forwardSeq F H U {z} 0
  have hUnused : ∃i : Fin 3,¬F.usedS i := by
    by_contra h
    push Not at h
    have heq : (Finset.univ.filter (fun i : Fin 3=>F.usedS i))=Finset.univ :=
      Finset.filter_true_of_mem (fun i _=>h i)
    have hv : F.val=3 := by unfold Flow01.val;rw [heq,Finset.card_univ,Fintype.card_fin]
    omega
  obtain ⟨i₀,hi₀⟩ := hUnused
  have hUnusedT : ∃q : Fin 3,¬F.usedT q := by
    by_contra h
    push Not at h
    have hc := usedT_card_le_val_public F hcf
    have heq : (Finset.univ.filter (fun i : Fin 3=>F.usedT i))=Finset.univ :=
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
      have hvU := (apex_support G C z hz hadj).2
      exact (Finset.mem_insert.mp hvU).resolve_left (fun he=>hn (he.symm ▸ hroot j (Finset.mem_singleton_self _)))
    apply multi_source_growth_of_first F hcf _ hOrd (2*j)
    intro w hw hnr
    exfalso
    apply hnr
    obtain ⟨_,u,hu,huw⟩ := mem_vertexBoundary.mp hw
    rcases Finset.mem_union.mp (hreach j hu) with huz|huR
    · have he : u=z := Finset.mem_singleton.mp huz
      have hb : BaseArc N C (fun _ : Fin 3=>{z}) (fun _ : Fin 3=>{t}) (.gateS i₀) (.vin w) :=
        ⟨hOrd hw,z,Finset.mem_singleton_self _,Or.inl (show H.Adj z w by rw [←he];exact huw)⟩
      have hRes : F.ResArc (.gateS i₀) (.vin w) := Or.inl ⟨hb,fun _ h=>by cases h⟩
      exact ⟨i₀,hi₀,.cons hRes (.nil _),by simp [Flow01.ResWalk.cost,F.resCost_fwd hb]⟩
    · have huR' : u∈multiReach F (2*j) := by simpa only [Nat.zero_add] using huR
      obtain ⟨huC,i,hi,p,hp⟩ := Finset.mem_filter.mp huR'
      have hb : BaseArc N C (fun _ : Fin 3=>{z}) (fun _ : Fin 3=>{t}) (.vout u) (.vin w) :=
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
    have hb : BaseArc N C (fun _ : Fin 3=>{z}) (fun _ : Fin 3=>{t}) (.vout v) (.gateT q) :=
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
      exact (apex_support G C z hz ha).2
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
    obtain ⟨a,ha,b,hb,hab⟩ := apex_no_small_separator G he hcubic z hz hports (A j) B X
      (hsub j) Finset.sdiff_subset hXU hcover hAB' hAB hBX
      ⟨z,hroot j (Finset.mem_singleton_self _)⟩ hBn (by omega)
    have hbNot : b∉A j := fun h=>Finset.disjoint_left.mp hAB' h hb
    have hbX : b∈X := mem_vertexBoundary.mpr ⟨hbNot,a,ha,hab⟩
    exact Finset.disjoint_left.mp hBX hb hbX

theorem three_fan_full_flow (G : SimpleGraph V) {W C Q : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hQ : Q⊆C) (hQcard : 3≤Q.card) (hports : 3≤(orientedCut G C).card) :
    ∃ F : Flow01 (fanNetwork G C Q z t hz ht hzt hQ) C
        (fun _ : Fin 3=>{z}) (fun _ : Fin 3=>{t}), F.IsCycleFree ∧ F.val=3 := by
  let N := fanNetwork G C Q z t hz ht hzt hQ
  let S : Fin 3→Finset V := fun _=>{z}
  let T : Fin 3→Finset V := fun _=>{t}
  have hrec : ∀ n≤3,∃ F : Flow01 N C S T,F.IsCycleFree∧F.val=n := by
    intro n hn
    induction n with
    | zero =>
      let F := Flow01.empty (G:=N) (Ord:=C) (S:=S) (T:=T)
      exact ⟨F,by intro e he;simp [F,Flow01.empty] at he,Flow01.val_empty⟩
    | succ k ih =>
      obtain ⟨F,hcf,hv⟩ := ih (by omega)
      obtain ⟨F',hcf',hv'⟩ := three_fan_augmentation G he hcubic z t hz ht hzt hQ hQcard hports F hcf (by omega)
      exact ⟨F',hcf',by omega⟩
  exact hrec 3 le_rfl

#print axioms three_fan_augmentation
#print axioms three_fan_full_flow
end VivianPortFlow
