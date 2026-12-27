import VivianLocallyCubicTwoPort
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem fresh_deep_linked_module
    (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hNoLow : ∀C : Finset V,SmallShore G W C→2≤(orientedCut G C).card)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40)
    (radius : Nat) (hr : 5354≤radius) (r : Nat) (hrbig : s₀+radius+1≤r)
    (hpop : (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) < ((deepEligible G W r).card:ℝ))
    (tgt : Fin 4→Fin (tRes W.card)) (htgt : Function.Injective tgt) :
    ∃ P : LinkedModule G W RS, (∀v∈P.C,G.degree v=3)∧Disjoint P.thin X ∧
      ∀i : Fin P.ports,∃j : Fin 4,P.resIdx i=tgt j := by
  classical
  obtain ⟨R,C,b,hb,hP,hR,hExp,he,hCs,hcenter,hball⟩ :=
    clean_deep_eligible_module_supply G hW hOk RS hX radius hr r hrbig hpop
  have hcubic : ∀v∈C,G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).2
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
    exact eligible_cut_distinct_ports_on G he hcubic (Finset.mem_coe.mpr (hcut i)) (Finset.mem_coe.mpr (hcut j)) hij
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
  exact ⟨P,hcubic,(by rw [Finset.disjoint_left]; intro z hz hx; exact (hth z hz).2.1 hx),
    fun i=>⟨Fin.castLE hk4 (perm i),rfl⟩⟩


theorem eventually_deep_linked_module_bank (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (ε*(W.card:ℝ)≤((deepCubic G W (r₀+r)).card:ℝ))→(∀C,SmallShore G W C→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) →
      ∃ (RS : ReservoirSystem G W) (P : Fin ((L W.card)^20)→LinkedModule G W RS),
        (∀a v,v∈(P a).C→G.degree v=3) ∧ (∀ a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a (i : Fin (P a).ports),((P a).resIdx i).val/4=a.val ∧
           ((P a).resIdx i).val<4*(L W.card)^20) := by
  obtain ⟨N₁,hN₁⟩ := eventually_deep_eligible_population r₀ r hr₀ (by omega) ε hε
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max 5355 (max N₁ N₂),?_⟩
  intro T _ _ G W hn hW hDeep hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn2 : N₂≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : 5354<W.card := by have := (le_max_left 5355 (max N₁ N₂)).trans hn;omega
  obtain ⟨hOk,hpop⟩ := hN₁ G W hn1 hW hDeep hNo
  have hBudget := hN₂ W.card hn2
  obtain ⟨RS⟩ := exists_reservoirSystem G hW hOk
  have hres_ok := hOk.res_count_ok
  let cap := (L W.card)^20
  have hcap : cap=(L W.card)^20 := rfl
  let pieceTgt : ∀ k<cap,Fin 4→Fin (tRes W.card) :=
    fun k hk j=>⟨4*k+j.val,by omega⟩
  have hbuild_all : ∀ m≤cap,
    ∃ P : Fin m→LinkedModule G W RS,
      (∀a v,v∈(P a).C→G.degree v=3) ∧ (∀ a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
      (∀ a (i : Fin (P a).ports),((P a).resIdx i).val/4=a.val ∧ ((P a).resIdx i).val<4*cap) := by
    intro m
    induction m with
    | zero => exact fun _=>⟨fun a=>Fin.elim0 a,fun a=>Fin.elim0 a,fun a=>Fin.elim0 a,fun a=>Fin.elim0 a⟩
    | succ k ih =>
      intro hk
      obtain ⟨P,hPcube,hdisj,hres⟩ := ih (by omega)
      let Xk := Finset.univ.biUnion (fun a : Fin k=>(P a).thin)
      have hX : Xk.card≤k*D W.card := by
        calc Xk.card ≤ ∑a : Fin k,(P a).thin.card := Finset.card_biUnion_le
          _ ≤ ∑_a : Fin k,D W.card := Finset.sum_le_sum (fun a _=>(P a).thin_size)
          _ = k*D W.card := by simp
      have hXbound : (Xk.card:ℝ)≤(L W.card:ℝ)^40 := by
        have h1 := hX.trans (Nat.mul_le_mul_right _ (show k≤cap by omega))
        have h2 : cap*D W.card≤(L W.card)^40 := by
          unfold cap D
          rw [←pow_add]
          exact Nat.pow_le_pow_right (by have := hOk.L_ge;omega) (by decide)
        exact_mod_cast h1.trans h2
      let tgt := pieceTgt k (by omega)
      have htgt : Function.Injective tgt := by
        intro i j hij
        apply Fin.ext
        have := congrArg Fin.val hij
        simp [tgt,pieceTgt] at this
        omega
      obtain ⟨Q,hQcube,hQX,hQres⟩ := fresh_deep_linked_module G hW hOk
        hG hBudget RS hXbound radius hr r hrbig hpop tgt htgt
      let P' : Fin (k+1)→LinkedModule G W RS :=
        fun a=>if h : a.val<k then P ⟨a.val,h⟩ else Q
      refine ⟨P',?_,?_,?_⟩
      · intro a v hv
        by_cases ha : a.val<k
        · simp only [P',ha,↓reduceDIte] at hv
          exact hPcube _ v hv
        · simp only [P',ha,↓reduceDIte] at hv
          exact hQcube v hv
      · intro a b hab
        by_cases ha : a.val<k <;> by_cases hb : b.val<k
        · simp only [P',ha,hb,↓reduceDIte]
          exact hdisj ⟨a.val,ha⟩ ⟨b.val,hb⟩ (fun h=>hab (Fin.ext (by simpa using congrArg Fin.val h)))
        · simp only [P',ha,hb,↓reduceDIte]
          exact (Disjoint.mono_right (Finset.subset_biUnion_of_mem (fun x : Fin k=>(P x).thin)
            (Finset.mem_univ (⟨a.val,ha⟩ : Fin k))) hQX).symm
        · simp only [P',ha,hb,↓reduceDIte]
          exact Disjoint.mono_right (Finset.subset_biUnion_of_mem (fun x : Fin k=>(P x).thin)
            (Finset.mem_univ (⟨b.val,hb⟩ : Fin k))) hQX
        · exact (hab (Fin.ext (by omega))).elim
      · intro a i
        by_cases ha : a.val<k
        · have hPa : P' a=P ⟨a.val,ha⟩ := by simp [P',ha]
          revert i
          rw [hPa]
          exact hres ⟨a.val,ha⟩
        · have hPa : P' a=Q := by simp [P',ha]
          revert i
          rw [hPa]
          intro i
          obtain ⟨j,hj⟩ := hQres i
          have heq : a.val=k := by omega
          have hv : (Q.resIdx i).val=4*k+j.val := by rw [hj]
          rw [hv,heq]
          exact ⟨by omega,by omega⟩
  exact ⟨RS,hbuild_all cap le_rfl⟩



#print axioms fresh_deep_linked_module
#print axioms eventually_deep_linked_module_bank
end VivianPortFlow
