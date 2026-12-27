import VivianNoLowShoreLocal
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem eventually_linked_module_bank_local (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (∀v,G.degree v=3)→(∀C,SmallShore G W C→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) →
      ∃ (RS : ReservoirSystem G W) (P : Fin ((L W.card)^20)→LinkedModule G W RS),
        (∀ a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a (i : Fin (P a).ports),((P a).resIdx i).val/4=a.val ∧
           ((P a).resIdx i).val<4*(L W.card)^20) := by
  obtain ⟨N₁,hN₁⟩ := eventually_clean_eligible_population r₀ r hr₀
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max 5355 (max N₁ N₂),?_⟩
  intro T _ _ G W hn hW hcubic hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn2 : N₂≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : 5354<W.card := by have := (le_max_left 5355 (max N₁ N₂)).trans hn;omega
  obtain ⟨hOk,hpop⟩ := hN₁ G W hn1 hW hcubic hNo
  have hBudget := hN₂ W.card hn2
  obtain ⟨RS⟩ := exists_reservoirSystem G hW hOk
  have hres_ok := hOk.res_count_ok
  let cap := (L W.card)^20
  have hcap : cap=(L W.card)^20 := rfl
  let pieceTgt : ∀ k<cap,Fin 4→Fin (tRes W.card) :=
    fun k hk j=>⟨4*k+j.val,by omega⟩
  have hbuild_all : ∀ m≤cap,
    ∃ P : Fin m→LinkedModule G W RS,
      (∀ a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
      (∀ a (i : Fin (P a).ports),((P a).resIdx i).val/4=a.val ∧ ((P a).resIdx i).val<4*cap) := by
    intro m
    induction m with
    | zero => exact fun _=>⟨fun a=>Fin.elim0 a,fun a=>Fin.elim0 a,fun a=>Fin.elim0 a⟩
    | succ k ih =>
      intro hk
      obtain ⟨P,hdisj,hres⟩ := ih (by omega)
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
      obtain ⟨Q,hQX,hQres⟩ := fresh_linked_module G hW hOk hcubic
        hG hBudget RS hXbound radius hr r hrbig hpop tgt htgt
      let P' : Fin (k+1)→LinkedModule G W RS :=
        fun a=>if h : a.val<k then P ⟨a.val,h⟩ else Q
      refine ⟨P',?_,?_⟩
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


theorem eventually_uniform_signed_bank_reserved_local (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→(∀C,SmallShore G W C→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (P : Fin (900*D W.card)→LinkedModule G W RS)
        (T : ∀a,TripleComparison (P a)),
        (∀a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a b (i : Fin (P a).ports) (j : Fin (P b).ports),a≠b→(P a).resIdx i≠(P b).resIdx j) ∧
        (∀a b,(T a).key=(T b).key) ∧
        (∀a (i : Fin (P a).ports),((P a).resIdx i).val<4*(L W.card)^20) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_linked_module_bank_local r₀ radius r hr₀ hr hrbig
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_signed_supply_inequality
  refine ⟨max 5356 (max N₁ N₂),?_⟩
  intro T₀ _ _ G W hn hW hcubic hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn2 : N₂≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : 5355<W.card := by have := (le_max_left 5356 (max N₁ N₂)).trans hn;omega
  obtain ⟨hsize,hpos⟩ := hN₂ W.card hn2
  obtain ⟨RS,P,hDis,hRes⟩ := hN₁ G W hn1 hW hcubic hG hNo
  let T : ∀a,TripleComparison (P a) := fun a=>Classical.choice ((P a).choose_triple_local hG hn3 hcubic)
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


theorem eventually_large_cubic_routes_local (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→(∀C,SmallShore G W C→2≤(orientedCut G C).card)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (R : Fin 3→ProtectedFamily RS),
      ParamsOk W.card ∧
      (∀r,(R r).span=100*D W.card ∧ (R r).base≤100*D W.card*(9*D W.card+3) ∧
        (R r).thin.card≤600*(D W.card)^2) ∧
      (∀a b,a≠b→Disjoint (R a).thin (R b).thin)∧
      (∀a b,a≠b→Disjoint (R a).used (R b).used)∧
      (∀a i,i∈(R a).used→i.val<4*(L W.card)^20) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_uniform_signed_bank_reserved_local r₀ radius r hr₀ hr hrbig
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


theorem eventually_scaled_cubic_supply_local (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→(∀C,SmallShore G W C→2≤(orientedCut G C).card)→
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
  obtain ⟨N₁,hN₁⟩ := eventually_large_cubic_routes_local r₀ radius r hr₀ hr hrbig
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max N₁ N₂,?_⟩
  intro V _ _ G W hn hW hcubic hG hNo target hlo hhi
  obtain ⟨RS,P,hOk,hSize,hPt,hPr,hReserve⟩ := hN₁ G W ((le_max_left _ _).trans hn) hW hcubic hG hNo
  have hB := hN₂ W.card ((le_max_right _ _).trans hn)
  obtain ⟨R,h⟩ := scale_three_routes P hW hOk hSize hPt hPr hReserve (by omega) (by omega) target hlo hhi
  exact ⟨RS,R,hOk,h⟩


theorem cubic_large_minimal_core_ceiling_local :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→(∀C,SmallShore G W C→2≤(orientedCut G C).card)→
      ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_scaled_cubic_supply_local (4*5354) 5354 (s₀+5354+1)
    (by omega) (by omega) (by omega)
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


#print axioms cubic_large_minimal_core_ceiling_local
end VivianPortFlow
