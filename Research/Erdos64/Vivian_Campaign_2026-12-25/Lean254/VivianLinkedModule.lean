import VivianEligiblePorts
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- A physical eligible module linked at all its distinct ports. The
cut, stems, supports, and cost are properties of the real graph. -/
structure LinkedModule (G : SimpleGraph V) (W : Finset V) (RS : ReservoirSystem G W) where
  ports : Nat
  ports_low : 2≤ports
  ports_high : ports≤4
  C : Finset V
  eligible : EligibleShore G W C
  cut_eq : (orientedCut G C).card=ports
  center : Fin ports→V
  exit : Fin ports→V
  center_inj : Function.Injective center
  edge : ∀i,(center i,exit i)∈orientedCut G C
  covers : ∀v∈orientedCut G C,∃i,(center i,exit i)=v
  resIdx : Fin ports→Fin (tRes W.card)
  res_inj : Function.Injective resIdx
  tp : Fin ports→V
  tp_res : ∀i,tp i∈(RS.res (resIdx i)).verts
  stems : ∀i : Fin ports,G.Walk (center i) (tp i)
  stems_path : ∀i,(stems i).IsPath
  stems_len : ∀i,2≤(stems i).length
  thin : Finset V
  thin_sub : thin⊆W
  C_thin : C⊆thin
  thin_no_res : Disjoint thin RS.allVerts
  thin_size : thin.card≤D W.card
  stems_inside : ∀i z,z∈(stems i).support→z≠tp i→z∈thin
  stems_avoid_centers : ∀i z,z∈(stems i).support→z≠center i→z∉C
  stems_disjoint : ∀i j,i≠j→∀z,z∈(stems i).support→z∉(stems j).support
  stems_cost : (∑i : Fin ports,(stems i).length)≤ports*augmentationBudget W.card

/-- The population theorem gives a module for every protected thin set
within budget and every prescribed block of four reservoir indices.
Only the k reserved indices needed by its actual cut are consumed. -/
theorem fresh_linked_module
    (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hcubic : ∀v,G.degree v=3)
    (hNoLow : ∀C : Finset V,SmallShore G W C→2≤(orientedCut G C).card)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40)
    (radius : Nat) (hr : 5354≤radius) (r : Nat) (hrbig : s₀+radius+1≤r)
    (hpop : (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) < ((eligibleCovered G W).card:ℝ))
    (tgt : Fin 4→Fin (tRes W.card)) (htgt : Function.Injective tgt) :
    ∃ P : LinkedModule G W RS, Disjoint P.thin X ∧
      ∀i : Fin P.ports,∃j : Fin 4,P.resIdx i=tgt j := by
  classical
  obtain ⟨R,C,b,hb,hP,hR,hExp,he,hCs,hcenter,hball⟩ :=
    clean_eligible_module_supply G hW hOk hcubic RS hX radius hr r hrbig hpop
  let k := (orientedCut G C).card
  have hk2 : 2≤k := hNoLow C he.1
  have hk4 : k≤4 := he.1.2.2.1
  letI : NeZero k := ⟨by omega⟩
  let tgt' : Fin k→Fin (tRes W.card) := fun i=>tgt (Fin.castLE hk4 i)
  have htgt' : Function.Injective tgt' := fun i j hij=>Fin.ext (congrArg (fun j : Fin 4=>j.val) (htgt hij))
  have ht : 4<tRes W.card := by
    have h := hOk.res_count_ok
    have hL : 1≤L W.card := by have := hOk.L_ge;omega
    have hp : 1≤L W.card^20 := Nat.one_le_pow _ _ (by omega)
    omega
  have hcard : (Finset.univ.image tgt).card=4 := by rw [Finset.card_image_of_injective _ htgt,Finset.card_univ,Fintype.card_fin]
  obtain ⟨spare,_,hsp⟩ := Finset.exists_mem_notMem_of_card_lt_card (s:=Finset.univ.image tgt) (t:=Finset.univ)
    (by rw [hcard,Finset.card_univ,Fintype.card_fin];exact ht)
  have hspare : ∀i,spare≠tgt' i := fun i he=>hsp (Finset.mem_image.mpr ⟨Fin.castLE hk4 i,Finset.mem_univ _,he.symm⟩)
  obtain ⟨center,e,perm,tp,stems,heI,hcut,hcov,htp,hp,hlen,hi,hd,hsum⟩ :=
    eligible_reservoir_all_ports G b radius hW hOk RS hX hP hR hExp he hCs hb
      (extended_backward_budget W.card hOk) (rfl : (orientedCut G C).card=k)
      tgt' htgt' spare hspare hcenter hball
  have hcinj : Function.Injective center := by
    intro i j hij
    apply heI
    exact eligible_cut_distinct_ports G he hcubic (Finset.mem_coe.mpr (hcut i)) (Finset.mem_coe.mpr (hcut j)) hij
  have hCsub : C⊆R := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).1
  have hRsub : R⊆W\(RS.allVerts∪X) := hR.trans (pruneE_spec G W _ hW hOk hP).1
  have hCclean := hCsub.trans hRsub
  have htpR : ∀i,tp i∈RS.allVerts := fun i=>Finset.mem_biUnion.mpr ⟨tgt' (perm i),Finset.mem_univ _,htp i⟩
  have hcentC : ∀i,center i∈C := fun i=>(mem_orientedCut.mp (hcut i)).1
  have hti : ∀i z,z∈(stems i).support→z≠tp i→z∈W∧z∉X∧z∉RS.allVerts := by
    intro i z hz hnt
    by_cases hzc : z=center i
    · have h := Finset.mem_sdiff.mp (hCclean (hcentC i))
      rw [hzc]
      exact ⟨h.1,fun hx=>h.2 (Finset.mem_union_right _ hx),fun hr=>h.2 (Finset.mem_union_left _ hr)⟩
    · have h := Finset.mem_sdiff.mp (hi i z hz hzc hnt)
      exact ⟨h.1,fun hx=>h.2 (Finset.mem_union_left _ (Finset.mem_union_left _ hx)),
        fun hr=>h.2 (Finset.mem_union_left _ (Finset.mem_union_right _ hr))⟩
  let U := Finset.univ.biUnion (fun i=> (stems i).support.toFinset)
  let thin := C ∪ (U\RS.allVerts)
  have hth : ∀z∈thin,z∈W∧z∉X∧z∉RS.allVerts := by
    intro z hz
    rcases Finset.mem_union.mp hz with hzC|hzS
    · have h := Finset.mem_sdiff.mp (hCclean hzC)
      exact ⟨h.1,fun hx=>h.2 (Finset.mem_union_right _ hx),fun hr=>h.2 (Finset.mem_union_left _ hr)⟩
    · obtain ⟨hzU,hnr⟩ := Finset.mem_sdiff.mp hzS
      obtain ⟨i,_,hzi⟩ := Finset.mem_biUnion.mp hzU
      exact hti i z (List.mem_toFinset.mp hzi) (fun he=>hnr (he.symm ▸ htpR i))
  have hUcard : U.card≤∑i : Fin k,((stems i).length+1) := by
    exact Finset.card_biUnion_le.trans (Finset.sum_le_sum (fun i _=>Erdos64VivianAssembly.walk_support_toFinset_card_le _))
  have hsum1 : (∑i : Fin k,((stems i).length+1))=(∑i : Fin k,(stems i).length)+k := by simp [Finset.sum_add_distrib]
  have hthinCard : thin.card≤C.card+U.card :=
    (Finset.card_union_le _ _).trans (Nat.add_le_add_left (Finset.card_le_card Finset.sdiff_subset) _)
  have hmax := he.1.2.1
  have haug : 5358≤augmentationBudget W.card := by unfold augmentationBudget s₀;omega
  have hs_mul : k*augmentationBudget W.card≤4*augmentationBudget W.card := Nat.mul_le_mul_right _ hk4
  have h5 : 5*augmentationBudget W.card=4*augmentationBudget W.card+augmentationBudget W.card := by ring
  have hsumk : (∑i : Fin k,(stems i).length)≤k*augmentationBudget W.card := hsum
  have hsize : thin.card≤D W.card := by omega
  let resIdx : Fin k→Fin (tRes W.card) := tgt'∘perm
  let P : LinkedModule G W RS :=
    { ports := k, ports_low := hk2, ports_high := hk4, C := C, eligible := he, cut_eq := rfl
      center := center, exit := e, center_inj := hcinj, edge := hcut, covers := hcov
      resIdx := resIdx, res_inj := htgt'.comp perm.injective, tp := tp, tp_res := htp
      stems := stems, stems_path := hp, stems_len := hlen, thin := thin
      thin_sub := fun z hz=>(hth z hz).1, C_thin := Finset.subset_union_left
      thin_no_res := by rw [Finset.disjoint_left]; intro z hz hres; exact (hth z hz).2.2 hres
      thin_size := hsize
      stems_inside := by
        intro i z hz hnt
        exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨Finset.mem_biUnion.mpr ⟨i,Finset.mem_univ _,List.mem_toFinset.mpr hz⟩,
          (hti i z hz hnt).2.2⟩)
      stems_avoid_centers := by
        intro i z hz hzc hzC
        by_cases hzt : z=tp i
        · exact (Finset.mem_sdiff.mp (hCclean hzC)).2 (Finset.mem_union_left _ (hzt.symm ▸ htpR i))
        · exact (Finset.mem_sdiff.mp (hi i z hz hzc hzt)).2 (Finset.mem_union_right _ hzC)
      stems_disjoint := by
        intro i j hij z hzi hzj
        obtain ⟨hz1,hz2⟩ := hd i j hij z hzi hzj
        exact hij (hcinj (hz1.symm.trans hz2))
      stems_cost := hsum }
  exact ⟨P,(by rw [Finset.disjoint_left]; intro z hz hx; exact (hth z hz).2.1 hx),
    fun i=>⟨Fin.castLE hk4 (perm i),rfl⟩⟩

#print axioms fresh_linked_module
end VivianPortFlow
