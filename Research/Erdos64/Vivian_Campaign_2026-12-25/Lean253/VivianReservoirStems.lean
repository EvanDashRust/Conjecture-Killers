import VivianReservoirInterface

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- A genuine clean cubic center in the pruned reservoir core either
has a bounded cyclic shore or yields five physical stems to five actual
reservoirs with the exact center/exit incidence. -/
theorem reservoir_clean_path_stems
    (G : SimpleGraph V) {W X R : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ) ≤ (L W.card:ℝ)^40)
    (hP : ((RS.allVerts ∪ X).card:ℝ) ≤ (L W.card:ℝ)^150)
    (hR : R ⊆ pruneE G W (RS.allVerts ∪ X))
    (hExp : ∀ A ⊆ R, s₀ ≤ A.card → A.card ≤ M W.card → K < (extN G R A).card)
    (tgt : Fin 5→Fin (tRes W.card)) (htgt : Function.Injective tgt)
    (spare : Fin (tRes W.card)) (hspare : ∀i,spare≠tgt i)
    (a b c : V) (hab : a≠b) (hbc : b≠c) (hac : a≠c)
    (heab : G.Adj a b) (hebc : G.Adj b c) (hnac : ¬G.Adj a c)
    (hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3) :
    SmallCyclicShore G {a,b,c} ∨
    (∃ (center e : Fin 5→V) (perm : Equiv.Perm (Fin 5)) (tp : Fin 5→V)
      (stems : ∀i : Fin 5,G.Walk (center i) (tp i)),
      Function.Injective e ∧
      (∀i, e i∈vertexBoundary G {a,b,c}) ∧
      (∀v∈vertexBoundary G {a,b,c},∃i,e i=v) ∧
      (∀i, center i∈({a,b,c}:Finset V) ∧ G.Adj (center i) (e i)) ∧
      (∀i,tp i∈(RS.res (tgt (perm i))).verts) ∧
      (∀i,(stems i).IsPath) ∧
      (∀i,2≤(stems i).length) ∧
      (∀i z,z∈(stems i).support→z≠center i→z≠tp i→
        z∈W \ (X∪RS.allVerts∪{a,b,c})) ∧
      (∀i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→z=center i∧z=center j) ∧
      (∑i : Fin 5,(stems i).length)≤5*augmentationBudget W.card) := by
  classical
  let C : Finset V := {a,b,c}
  let P₀ := RS.allVerts ∪ X
  let T : Fin 5→Finset V := fun i=>(RS.res (tgt i)).verts
  let Pq : Fin 5→Finset V := fun q=>(Finset.univ.erase (tgt q)).biUnion (fun i=>(RS.res i).verts)
  let Ord := W \ (X∪RS.allVerts∪C)
  have hE := (pruneE_spec G W P₀ hW hOk hP).1
  have hRW : R⊆W := hR.trans (hE.trans Finset.sdiff_subset)
  have hRnot : ∀v∈R,v∉RS.allVerts ∧ v∉X := by
    intro v hv
    simpa [P₀,not_or] using (Finset.mem_sdiff.mp (hE (hR hv))).2
  have hRes : ∀j, (RS.res j).verts⊆RS.allVerts := by
    intro j v hv
    exact Finset.mem_biUnion.mpr ⟨j,Finset.mem_univ _,hv⟩
  have hB : 5≤B W.card := by
    unfold B
    have h := hOk.L_ge
    exact le_trans (by decide : 5≤100^100) (Nat.pow_le_pow_left (by omega : 100≤L W.card) _)
  have hspCard : 5≤(RS.res spare).verts.card := by rw [(RS.res spare).card_eq];exact hB
  have hRproper : R.card<W.card := by
    apply Finset.card_lt_card
    apply Finset.ssubset_iff_subset_ne.mpr
    refine ⟨hRW,?_⟩
    intro he
    obtain ⟨v,hv⟩ := Finset.card_pos.mp (by omega : 0<(RS.res spare).verts.card)
    exact (hRnot v (he ▸ (RS.res spare).verts_sub_W hv)).1 (hRes spare hv)
  have hcenter : ∀v∈C,∃p : G.Walk b v,p.length≤1 := by
    intro v hv
    simp only [C,Finset.mem_insert,Finset.mem_singleton] at hv
    rcases hv with rfl|rfl|rfl
    · exact ⟨.cons (G.symm.1 _ _ heab) .nil,by simp⟩
    · exact ⟨.nil,by simp⟩
    · exact ⟨.cons hebc .nil,by simp⟩
  have hC : C⊆R := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).1
  have hCcard : C.card=3 := by simp [C,hab,hac,hbc]
  have hCdeg : ∀v∈C,G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).2
  have hbd : ∀v∈vertexBoundary G C,v∈R∧G.degree v=3 := by
    intro v hv
    obtain ⟨_,u,hu,huv⟩ := mem_vertexBoundary.mp hv
    obtain ⟨p,hp⟩ := hcenter u hu
    refine hball v ⟨p.append (.cons huv .nil),?_⟩
    simp [SimpleGraph.Walk.length_append]
    have hs : 1≤s₀ := by decide
    omega
  rcases cubic_path_exits_or_small_boundary G a b c hab hbc hac heab hebc hnac
      (hCdeg a (by simp [C])) (hCdeg b (by simp [C])) (hCdeg c (by simp [C]))
    with hsmall | ⟨e,heInj,heB,heSurj,heUnique⟩
  · have hSub : C∪absorb G C⊆R := by
      intro v hv
      rcases Finset.mem_union.mp hv with hc|ha
      · exact hC hc
      · exact (hbd v (Finset.mem_filter.mp ha).1).1
    have hDeg : ∀v∈C∪absorb G C,G.degree v=3 := by
      intro v hv
      rcases Finset.mem_union.mp hv with hc|ha
      · exact hCdeg v hc
      · exact (hbd v (Finset.mem_filter.mp ha).1).2
    obtain ⟨hsize,hcut,hcyc⟩ :=
      minimal_cubic_failed_round_certificate G W C hW (by omega)
        (lt_of_le_of_lt (Finset.card_le_card hSub) hRproper) hDeg hsmall
    exact Or.inl ⟨C∪absorb G C,Finset.subset_union_left,hsize,hcut,hcyc⟩
  · choose center hcenterProp _ using heUnique
    obtain ⟨s,hsInj,hsRes⟩ := choose_five_dummy_labels (RS.res spare).verts hspCard
    have hOrdLabel : ∀v∈Ord,∀i,v≠s i := by
      intro v hv i heq
      exact (Finset.mem_sdiff.mp hv).2 (Finset.mem_union_left _ (Finset.mem_union_right _ (heq.symm ▸ hRes spare (hsRes i))))
    have heOrd : ∀i,e i∈Ord := by
      intro i
      have her := (hbd (e i) (heB i)).1
      exact Finset.mem_sdiff.mpr ⟨hRW her,by
        simp only [Finset.mem_union,not_or]
        exact ⟨⟨(hRnot _ her).2,(hRnot _ her).1⟩,(mem_vertexBoundary.mp (heB i)).1⟩⟩
    have hsep : ∀i j,s i≠e j := fun i j h=>hOrdLabel _ (heOrd j) i h.symm
    let Hnet := dedicatedGateGraph G s e hsep
    have hTOrd : ∀q,Disjoint (T q) Ord := by
      intro q
      rw [Finset.disjoint_left]
      intro v hv hvo
      exact (Finset.mem_sdiff.mp hvo).2 (Finset.mem_union_left _ (Finset.mem_union_right _ (hRes _ hv)))
    have hTlabels : ∀q v,v∈T q→∀i,v≠s i := by
      intro q v hv i h
      exact (Finset.disjoint_left.mp (RS.disjoint spare (tgt q) (hspare q)) (h ▸ hsRes i) hv)
    have hCT : ∀q,Disjoint C (T q) := by
      intro q
      rw [Finset.disjoint_left]
      intro v hvC hvT
      exact (hRnot v (hC hvC)).1 (hRes _ hvT)
    have hCO : Disjoint C Ord := by
      rw [Finset.disjoint_left]
      intro v hvC hvO
      exact (Finset.mem_sdiff.mp hvO).2 (Finset.mem_union_right _ hvC)
    let data : CleanLinkageData G Hnet W Ord (fun i=>{s i}) T :=
      { R := R, C := C, X := X, P₀ := P₀, Pq := Pq, b := b
        hW := hW, hOk := hOk, hP₀ := hP
        hPq := fun q=>(reservoir_backward_pruning G hOk RS (tgt q)).1
        hR := hR, hRsmall := hRproper, hC := hC
        hCsize := by omega, hCmax := by omega, hX := hX, hRexp := hExp
        hE₀ := by
          intro v hv
          rcases Finset.mem_sdiff.mp (hE hv) with ⟨hw,hn⟩
          by_cases hc : v∈C
          · exact Finset.mem_union_left _ hc
          · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hw,by simpa [P₀,not_or, and_comm, and_left_comm] using And.intro hn hc⟩)
        hEq := by
          intro q v hv
          have hh := (pruneE_spec G W (Pq q) hW hOk (reservoir_backward_pruning G hOk RS (tgt q)).1).1 hv
          rcases Finset.mem_sdiff.mp hh with ⟨hw,hn⟩
          by_cases hx : v∈X
          · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ hx))
          by_cases hc : v∈C
          · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ hc))
          by_cases hr : v∈RS.allVerts
          · obtain ⟨j,hj,hvj⟩ := Finset.mem_biUnion.mp hr
            have hjq : j=tgt q := by
              by_contra hneq
              exact hn (Finset.mem_biUnion.mpr ⟨j,Finset.mem_erase.mpr ⟨hneq,hj⟩,hvj⟩)
            subst j; exact Finset.mem_union_right _ hvj
          · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hw,by simp [hx,hc,hr]⟩))
        hhalf := fun q=>(reservoir_backward_pruning G hOk RS (tgt q)).2
        hE₀T := by
          intro q
          rw [Finset.disjoint_left]
          intro v hv ht
          exact (Finset.mem_sdiff.mp (hE hv)).2 (Finset.mem_union_left _ (hRes _ ht))
        hCT := hCT, hCOrd := hCO, hcenter := hcenter, hball := hball
        hunique := dedicated_gate_unique G s e hsep hsInj Ord T hOrdLabel
        hcover := by
          intro u hu v hv huv
          have hvB : v∈vertexBoundary G C := mem_vertexBoundary.mpr
            ⟨fun hc=>Finset.disjoint_left.mp hCO hc hv,u,hu,huv⟩
          obtain ⟨i,hi⟩ := heSurj v hvB
          exact ⟨i,hi ▸ dedicated_gate_exit G s e hsep Ord T i (heOrd i)⟩
        hordinary := fun u hu v hv hadj=>dedicated_ordinary_edge G s e hsep (hOrdLabel u hu) (hOrdLabel v hv) hadj
        htarget := fun q u hu v hv hadj=>dedicated_ordinary_edge G s e hsep (hOrdLabel v hv) (hTlabels q u hu) (G.symm.1 _ _ hadj) }
    rcases clean_physical_five_stems_or_shore G s e center hsep hsInj W Ord T data
      hOrdLabel hTOrd hTlabels
      (fun q r hqr=>RS.disjoint (tgt q) (tgt r) (fun h=>hqr (htgt h)))
      (fun i hi=>Finset.disjoint_left.mp hCO (hcenterProp i).1 hi)
      (fun i q hi=>Finset.disjoint_left.mp (hCT q) (hcenterProp i).1 hi)
      (fun i=>(hcenterProp i).2)
      with ⟨perm,tp,stems,ht,hp,hl,hi,hd,hsum⟩ | hshore
    · exact Or.inr ⟨center,e,perm,tp,stems,heInj,heB,heSurj,hcenterProp,ht,hp,hl,hi,hd,hsum⟩
    · exact Or.inl hshore

#print axioms reservoir_clean_path_stems
end Erdos64Vivian
