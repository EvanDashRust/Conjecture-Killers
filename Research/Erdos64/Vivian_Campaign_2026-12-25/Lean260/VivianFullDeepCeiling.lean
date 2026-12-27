import VivianFullLocalTwoPort
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem fresh_deep_linked_module_full
    (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hNoLow : ∀C : Finset V,SmallShore G W C→(∀v∈C,3≤G.degree v)→2≤(orientedCut G C).card)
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
  have hk2 : 2≤k := hNoLow C he.1 (fun v hv=>le_of_eq (hcubic v hv).symm)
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


theorem eventually_deep_linked_module_bank_full (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (ε*(W.card:ℝ)≤((deepCubic G W (r₀+r)).card:ℝ))→(∀C,SmallShore G W C→(∀v∈C,3≤G.degree v)→2≤(orientedCut G C).card)→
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
      obtain ⟨Q,hQcube,hQX,hQres⟩ := fresh_deep_linked_module_full G hW hOk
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



theorem eventually_deep_signed_bank_full (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (ε*(W.card:ℝ)≤((deepCubic G W (r₀+r)).card:ℝ))→(∀C,SmallShore G W C→(∀v∈C,3≤G.degree v)→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (P : Fin (900*D W.card)→LinkedModule G W RS)
        (T : ∀a,TripleComparison (P a)),
        (∀a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a b (i : Fin (P a).ports) (j : Fin (P b).ports),a≠b→(P a).resIdx i≠(P b).resIdx j) ∧
        (∀a b,(T a).key=(T b).key) ∧
        (∀a (i : Fin (P a).ports),((P a).resIdx i).val<4*(L W.card)^20) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_deep_linked_module_bank_full r₀ radius r hr₀ hr hrbig ε hε
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_signed_supply_inequality
  refine ⟨max 5356 (max N₁ N₂),?_⟩
  intro T₀ _ _ G W hn hW hcubic hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn2 : N₂≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : 5355<W.card := by have := (le_max_left 5356 (max N₁ N₂)).trans hn;omega
  obtain ⟨hsize,hpos⟩ := hN₂ W.card hn2
  obtain ⟨RS,P,hPc,hDis,hRes⟩ := hN₁ G W hn1 hW hcubic hG hNo
  let T : ∀a,TripleComparison (P a) := fun a=>Classical.choice ((P a).choose_triple_local_on_full hG hn3 (hPc a))
  obtain ⟨key,hkey⟩ := signed_triple_repetition P T (show 0<900*D W.card by positivity) hsize
  obtain ⟨Sel,hSel,hcard⟩ := Finset.exists_subset_card_eq hkey
  let eqv : Fin (900*D W.card) ≃ Sel :=
    (Fintype.equivFinOfCardEq (by simpa [Fintype.card_coe] using hcard)).symm
  let pick : Fin (900*D W.card)→Fin ((L W.card)^20) := fun a=>(eqv a).val
  have hInj : Function.Injective pick := fun a b h=>eqv.injective (Subtype.ext h)
  have hMem : ∀a,(T (pick a)).key=key := by
    intro a
    exact (Finset.mem_filter.mp (hSel (eqv a).property)).2
  refine ⟨RS,fun a=>P (pick a),fun a=>T (pick a),?_,?_,?_,?_⟩
  · intro a b hne
    exact hDis _ _ (fun h=>hne (hInj h))
  · intro a b i j hne hEq
    have h1 := (hRes (pick a) i).1
    have h2 := (hRes (pick b) j).1
    have e : (pick a).val=(pick b).val := h1.symm.trans ((congrArg (fun u : Fin (tRes W.card)=>u.val/4) hEq).trans h2)
    exact hne (hInj (Fin.ext e))
  · intro a b
    exact (hMem a).trans (hMem b).symm

  · intro a i
    exact (hRes (pick a) i).2


theorem eventually_deep_cubic_routes_full (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (ε*(W.card:ℝ)≤((deepCubic G W (r₀+r)).card:ℝ))→(∀C,SmallShore G W C→(∀v∈C,3≤G.degree v)→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (R : Fin 3→ProtectedFamily RS),
      ParamsOk W.card ∧
      (∀r,(R r).span=100*D W.card ∧ (R r).base≤100*D W.card*(9*D W.card+3) ∧
        (R r).thin.card≤600*(D W.card)^2) ∧
      (∀a b,a≠b→Disjoint (R a).thin (R b).thin)∧
      (∀a b,a≠b→Disjoint (R a).used (R b).used)∧
      (∀a i,i∈(R a).used→i.val<4*(L W.card)^20) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_deep_signed_bank_full r₀ radius r hr₀ hr hrbig ε hε
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_serial_budget
  obtain ⟨N₃,hN₃⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max N₁ (max N₂ N₃),?_⟩
  intro T₀ _ _ G W hn hW hcubic hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans hn
  have hn2 : N₂≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : N₃≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  obtain ⟨RS,P,T,hDis,hRes,hKey,hReserve⟩ := hN₁ G W hn1 hW hcubic hG hNo
  obtain ⟨hOk,hbudget,hH⟩ := hN₂ W.card hn2
  have hpiece := hN₃ W.card hn3
  let d := D W.card
  let c := 2*(H W.card+1)+2
  have hc : c≤d := by unfold c d;omega
  have hH' : 6*H W.card+2≤2*d := hH
  have hd : 100≤d := by
    unfold d D
    exact hOk.L_ge.trans (le_self_pow₀ (hOk.L_ge.trans' (by decide : 1≤100)) (by decide))
  let m := 300*d
  have hm : 3*m=900*D W.card := by simp [m,d];ring
  let P' : Fin (3*m)→LinkedModule G W RS := fun i=>P (Fin.cast hm i)
  let T' : ∀i,TripleComparison (P' i) := fun i=>T (Fin.cast hm i)
  have hBm : 3*m*D W.card+(m*2)*c≤(L W.card)^40 := by
    rw [hm]
    have h : m*2≤20*d^3 := by
      have hd2 : 30≤d^2 := by have := le_self_pow₀ (by omega : 1≤d) (by decide : 2≠0);omega
      calc m*2=600*d := by simp [m];ring
        _ ≤ 20*d^2*d := Nat.mul_le_mul_right d (by omega)
        _ = 20*d^3 := by ring
    exact (Nat.add_le_add_left (Nat.mul_le_mul_right c h) _).trans hbudget
  obtain ⟨B,hSize,hBt,hBr,hBReserve⟩ := protected_block_bank G hW hOk RS m P' T'
    (fun a b h=>hDis _ _ (fun e=>h (Fin.ext (congrArg (fun x : Fin (900*D W.card)=>x.val) e))))
    (fun a b i j h=>hRes _ _ i j (fun e=>h (Fin.ext (congrArg (fun x : Fin (900*D W.card)=>x.val) e))))
    (fun a b=>hKey _ _) (fun a i=>hReserve _ i) hBm
  let n := 100*d-1
  have hnd : n+1=100*d := by unfold n;omega
  have hnm : 3*(n+1)=m := by rw [hnd];unfold m;ring
  let idx : Fin 3→Fin (n+1)→Fin m := fun r b=>Fin.cast hnm ⟨r.val*(n+1)+b.val,by
    have hr := r.isLt
    have hb := b.isLt
    have ht := Nat.mul_le_mul_right (n+1) (show r.val+1≤3 by omega)
    rw [Nat.add_mul] at ht
    omega⟩
  have hidx : ∀(r₁ r₂ : Fin 3) (b₁ b₂ : Fin (n+1)), idx r₁ b₁ = idx r₂ b₂ → r₁ = r₂ ∧ b₁ = b₂ := by
    intro r r' b b' h
    have he := congrArg Fin.val h
    change r.val*(n+1)+b.val=r'.val*(n+1)+b'.val at he
    have hb := b.isLt
    have hb' := b'.isLt
    have hr : r.val=r'.val := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with h|h
      · have h' := Nat.mul_le_mul_right (n+1) (show r.val+1≤r'.val by omega)
        rw [Nat.add_mul] at h'
        omega
      · have h' := Nat.mul_le_mul_right (n+1) (show r'.val+1≤r.val by omega)
        rw [Nat.add_mul] at h'
        omega
    exact ⟨Fin.ext hr,Fin.ext (by rw [hr] at he;omega)⟩
  let B' : Fin 3→Fin (n+1)→ProtectedFamily RS := fun r b=>B (idx r b)
  have hSize' : ∀r b,(B' r b).span=1∧(B' r b).base≤7*d+3∧(B' r b).thin.card≤5*d := by
    intro r b
    obtain ⟨h0,h1,h2⟩ := hSize (idx r b)
    exact ⟨h0,by change (B (idx r b)).base≤7*d+3;have hdEq : d=D W.card := rfl; omega,
      by change (B (idx r b)).thin.card≤5*d;have hdEq : d=D W.card := rfl; omega⟩
  have hb' : 3*(n+1)*(5*d)+3*n*c≤(L W.card)^40 := by
    have h1 : 3*n*c≤3*(n+1)*d := Nat.mul_le_mul (Nat.mul_le_mul_left _ (Nat.le_succ _)) hc
    have h2 : 1800≤d^6 := by
      calc 1800≤100^6 := by decide
        _ ≤ d^6 := Nat.pow_le_pow_left hd _
    calc
      3*(n+1)*(5*d)+3*n*c≤3*(n+1)*(5*d)+3*(n+1)*d := Nat.add_le_add_left h1 _
      _=1800*d^2 := by rw [hnd];ring
      _≤d^6*d^2 := Nat.mul_le_mul_right _ h2
      _=(L W.card)^40 := by unfold d D;ring
  obtain ⟨R,hRsize,hRt,hRu,hRres⟩ := three_route_bank G hW hOk RS n (7*d+3) (5*d) B' hSize'
    (fun r r' b b' h=>hBt _ _ (fun e=>h.elim (fun hn=>hn (hidx _ _ _ _ e).1) (fun hn=>hn (hidx _ _ _ _ e).2)))
    (fun r r' b b' h=>hBr _ _ (fun e=>h.elim (fun hn=>hn (hidx _ _ _ _ e).1) (fun hn=>hn (hidx _ _ _ _ e).2)))
    (fun r b i hi=>hBReserve _ i hi) hb'
  refine ⟨RS,R,hOk,?_,hRt,hRu,hRres⟩
  intro r
  obtain ⟨hs,hb,ht⟩ := hRsize r
  have hb1 : n*(6*H W.card+2)≤(n+1)*(2*d) := Nat.mul_le_mul (Nat.le_succ _) hH'
  have ht1 : n*c≤(n+1)*d := Nat.mul_le_mul (Nat.le_succ _) hc
  refine ⟨hs.trans hnd,?_,?_⟩
  · calc (R r).base≤(n+1)*(7*d+3)+n*(6*H W.card+2) := hb
      _≤(n+1)*(7*d+3)+(n+1)*(2*d) := Nat.add_le_add_left hb1 _
      _=100*d*(9*d+3) := by rw [hnd];ring
  · calc (R r).thin.card≤(n+1)*(5*d)+n*c := ht
      _≤(n+1)*(5*d)+(n+1)*d := Nat.add_le_add_left ht1 _
      _=600*d^2 := by rw [hnd];ring


theorem eventually_deep_scaled_supply_full (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (ε*(W.card:ℝ)≤((deepCubic G W (r₀+r)).card:ℝ))→(∀C,SmallShore G W C→(∀v∈C,3≤G.degree v)→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∀ target : Nat,(D W.card)^3-30*D W.card≤target→target≤2*(D W.card)^3→
      ∃ (RS : ReservoirSystem G W) (R : Fin 3→ProtectedFamily RS),
      ParamsOk W.card∧
      (∀i,(R i).span=100*D W.card∧target≤(R i).base∧
        (R i).base≤target+2*D W.card∧(R i).thin.card≤600*(D W.card)^2+2*(D W.card)^4)∧
      (∀i j,i≠j→Disjoint (R i).thin (R j).thin)∧
      (∀i j,i≠j→Disjoint (R i).used (R j).used)∧
      (∀i k,k∈(R i).used→k.val<4*(L W.card)^20∨
        (5*(L W.card)^20+2≤k.val∧k.val<5*(L W.card)^20+2+6*(D W.card)^3)) := by
  obtain ⟨N₁,hN₁⟩ := eventually_deep_cubic_routes_full r₀ radius r hr₀ hr hrbig ε hε
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max N₁ N₂,?_⟩
  intro V _ _ G W hn hW hcubic hG hNo target hlo hhi
  obtain ⟨RS,P,hOk,hSize,hPt,hPr,hReserve⟩ := hN₁ G W ((le_max_left _ _).trans hn) hW hcubic hG hNo
  have hB := hN₂ W.card ((le_max_right _ _).trans hn)
  obtain ⟨R,h⟩ := scale_three_routes P hW hOk hSize hPt hPr hReserve (by omega) (by omega) target hlo hhi
  exact ⟨RS,R,hOk,h⟩


/-- A positive density of deep degree-three vertices suffices for the
large-core proof in an arbitrary host, provided there are no small
cyclic physical shores of cut zero or one. -/
theorem deep_cubic_large_core_ceiling_full (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (ε*(W.card:ℝ)≤((deepCubic G W (4*5354+(s₀+5354+1))).card:ℝ))→(∀C,SmallShore G W C→(∀v∈C,3≤G.degree v)→2≤(orientedCut G C).card)→
      ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_deep_scaled_supply_full (4*5354) 5354 (s₀+5354+1)
    (by omega) (by omega) (by omega) ε hε
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  obtain ⟨N₃,hN₃⟩ := exists_N0_paramsOk
  refine ⟨max N₁ (max N₂ N₃),?_⟩
  intro V _ _ G W hn hW hcubic hG
  by_contra hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans hn
  have hn2 : N₂≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : N₃≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hOk := hN₃ W.card hn3
  have hpiece := hN₂ W.card hn2
  let d := D W.card
  have hDge : 100≤d := by
    unfold d D
    calc 100≤100^5 := by decide
      _≤(L W.card)^5 := Nat.pow_le_pow_left hOk.L_ge _
  have hd3 : 100≤d^3 := hDge.trans (le_self_pow₀ (by omega) (by decide))
  let k := Nat.clog 2 (2*d^3)
  have hlo : 2*d^3≤2^k := Nat.le_pow_clog (by decide : 1<2) _
  have hk : 2≤k := by
    by_contra h
    have h' : 2^k≤2^1 := Nat.pow_le_pow_right (by decide) (by omega)
    omega
  have hhi : 2^k≤4*d^3 := by
    have hpred : 2^(k-1)<2*d^3 := Nat.pow_pred_clog_lt_self (b:=2) (by omega : 1<2*d^3)
    have heq : 2^k=2*2^(k-1) := by
      have h : k=(k-1)+1 := by omega
      conv_lhs => rw [h,pow_succ']
    omega
  let p := 2^k
  have heven : Even p := by
    unfold p
    have h : k=(k-1)+1 := by omega
    rw [h,pow_succ']
    exact even_two_mul _
  let target := p/2-30*d
  have htlo : d^3-30*d≤target := by unfold target p;omega
  have hthi : target≤2*d^3 := by unfold target p;omega
  obtain ⟨RS,P,hOk',hSize,hPt,hPr,hReserve⟩ :=
    hN₁ G W hn1 hW hcubic hG hNo target htlo hthi
  have hcyc := scaled_routes_exact_closure P hW hOk'
    (fun i=>⟨(hSize i).1,Nat.zero_le _,(hSize i).2.2.2⟩) hPt hPr hReserve
    (by omega) p heven hlo (fun i=>⟨(hSize i).2.1,(hSize i).2.2.1⟩)
  exact hNo ⟨k,hk,hcyc⟩




#print axioms deep_cubic_large_core_ceiling_full
end VivianPortFlow
