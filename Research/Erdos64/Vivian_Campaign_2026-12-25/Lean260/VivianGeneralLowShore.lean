import VivianDeepCubicCeiling
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- With minimum host degree three, truncated deficit never exceeds
the physical edge cut, even for vertices of arbitrarily high degree. -/
theorem min_degree_deficit_le_cut (G : SimpleGraph V) (C : Finset V)
    (hc : ∀v∈C,3≤G.degree v) :
    deficit G C≤(orientedCut G C).card := by
  classical
  have hmap : ∀e∈orientedCut G C,e.1∈C := fun e he=>(mem_orientedCut.mp he).1
  have hsum := Finset.card_eq_sum_card_fiberwise (f:=Prod.fst) hmap
  unfold deficit
  rw [hsum]
  apply Finset.sum_le_sum
  intro v hv
  have h := degree_split_at G C v hv
  have hdeg := hc v hv
  omega

/-- The general minimum-degree version of the one-cut size bound. -/
theorem minimal_general_one_shore_order (G : SimpleGraph V) (W C : Finset V)
    (hW : MinimalCore G W) (hc : ∀v,3≤G.degree v) (hC : SmallShore G W C)
    (hproper : C.card<W.card) (hcut : (orientedCut G C).card<2) :
    C.card≤1111 := by
  by_contra h
  have ht := threshold_gt_one C.card (by omega)
  have hdef := min_degree_deficit_le_cut G C (fun v _=>hc v)
  have hdefR : (deficit G C:ℝ)≤1 := by exact_mod_cast (by omega : deficit G C≤1)
  have hqual : Qualifies G C := ⟨Finset.card_pos.mp (by have := smallShore_card_ge_three G hC;omega),hdefR.trans (le_of_lt ht)⟩
  exact (not_le.mpr hproper) (hW.minimal C hqual)

theorem doubled_min_degree {A : Type*} [Fintype A] [DecidableEq A]
    (K : SimpleGraph A) (u : A) (hu : 2≤K.degree u)
    (hothers : ∀v,v≠u→3≤K.degree v) :
    ∀v,3≤(doubledShore K u).degree v := by
  classical
  let H := doubledShore K u
  intro v
  cases v with
  | inl v =>
    by_cases e : v=u
    · subst v
      have hN : H.neighborFinset (.inl u)=insert (.inr u) ((K.neighborFinset u).image Sum.inl) := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset]
      change 3≤H.degree (.inl u)
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp),
        Finset.card_image_of_injective _ Sum.inl_injective,SimpleGraph.card_neighborFinset_eq_degree]
      omega
    · have hN : H.neighborFinset (.inl v)=(K.neighborFinset v).image Sum.inl := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset,e]
      change 3≤H.degree (.inl v)
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_image_of_injective _ Sum.inl_injective,
        SimpleGraph.card_neighborFinset_eq_degree]
      exact hothers v e
  | inr v =>
    by_cases e : v=u
    · subst v
      have hN : H.neighborFinset (.inr u)=insert (.inl u) ((K.neighborFinset u).image Sum.inr) := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset]
      change 3≤H.degree (.inr u)
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp),
        Finset.card_image_of_injective _ Sum.inr_injective,SimpleGraph.card_neighborFinset_eq_degree]
      omega
    · have hN : H.neighborFinset (.inr v)=(K.neighborFinset v).image Sum.inr := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset,e]
      change 3≤H.degree (.inr v)
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_image_of_injective _ Sum.inr_injective,
        SimpleGraph.card_neighborFinset_eq_degree]
      exact hothers v e

theorem general_low_shore_double_bound (G : SimpleGraph V) {W C : Finset V}
    (hc : ∀v,3≤G.degree v) (hC : SmallShore G W C) (hcut : (orientedCut G C).card<2)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) :
    ∃ n : Nat,0<n∧n≤2*C.card∧∃ K : SimpleGraph (Fin n),
      (∀v,3≤K.degree v)∧(¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k)) := by
  classical
  let A := ↥(↑C:Set V)
  let K := G.induce (↑C:Set V)
  have hcard : Fintype.card A=C.card := Fintype.card_coe C
  have hCpos : 0<C.card := by have := smallShore_card_ge_three G hC;omega
  have hKNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k) := by
    rintro ⟨k,hk,v,p,hp,hl⟩
    let f : K→g G := ⟨Subtype.val,fun h=>h⟩
    exact hNo ⟨k,hk,v.val,p.map f,hp.map Subtype.val_injective,by simpa using hl⟩
  by_cases hz : (orientedCut G C).card=0
  · have hzero : orientedCut G C=∅ := Finset.card_eq_zero.mp hz
    have hdeg : ∀v : A,3≤K.degree v := by
      intro v
      rw [degree_induced_finset]
      have h := degree_split_at G C v.val v.property
      rw [hzero] at h
      have hcv := hc v.val
      simp at h
      omega
    let e := Fintype.equivFin A
    let K' := K.comap e.symm
    have hEquiv : K'≃g K := Iso.comap e.symm K
    refine ⟨Fintype.card A,by omega,by omega,K',?_,?_⟩
    · intro v
      rw [←hEquiv.degree_eq]
      exact hdeg _
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hEquiv v,p.map hEquiv.toHom,hp.map hEquiv.injective,by simpa using hl⟩
  · have h1 : (orientedCut G C).card=1 := by omega
    obtain ⟨⟨a,b⟩,hab⟩ := Finset.card_eq_one.mp h1
    have ha : a∈C := (mem_orientedCut.mp (hab.symm ▸ Finset.mem_singleton_self (a,b))).1
    let u : A := ⟨a,ha⟩
    have hu : 2≤K.degree u := by
      rw [degree_induced_finset]
      have h := degree_split_at G C a ha
      rw [hab] at h
      simp [Finset.filter_singleton] at h
      have hca := hc a
      change 2≤degIn G C a
      omega
    have hv : ∀v : A,v≠u→3≤K.degree v := by
      intro v hv
      have hva : v.val≠a := fun h=>hv (Subtype.ext h)
      rw [degree_induced_finset]
      have h := degree_split_at G C v.val v.property
      rw [hab] at h
      simp [Finset.filter_singleton,hva.symm] at h
      have hcv := hc v.val
      omega
    let J := doubledShore K u
    have hJ := doubled_min_degree K u hu hv
    have hJNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k) := by
      rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hl ▸ doubled_cycle K u p hp⟩
    let e := Fintype.equivFin (A⊕A)
    let J' := J.comap e.symm
    have hEquiv : J'≃g J := Iso.comap e.symm J
    have hcard' : Fintype.card (A⊕A)=2*C.card := by rw [Fintype.card_sum,hcard];omega
    refine ⟨Fintype.card (A⊕A),by omega,by omega,J',?_,?_⟩
    · intro v
      rw [←hEquiv.degree_eq]
      exact hJ _
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hJNo ⟨k,hk,hEquiv v,p.map hEquiv.toHom,hp.map hEquiv.injective,by simpa using hl⟩


#print axioms min_degree_deficit_le_cut
#print axioms minimal_general_one_shore_order
#print axioms general_low_shore_double_bound
end VivianPortFlow
