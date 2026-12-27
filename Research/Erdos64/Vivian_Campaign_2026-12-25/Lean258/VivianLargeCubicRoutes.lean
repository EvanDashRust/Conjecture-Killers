import VivianThreeRouteBank
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- From the actual uniform signed bank, create three globally
disjoint adjustable routes of 100D flips each. Their initial bases
are O(D²), far below the eventual D³ length-filling scale. -/
theorem eventually_large_cubic_routes (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (R : Fin 3→ProtectedFamily RS),
      ParamsOk W.card ∧
      (∀r,(R r).span=100*D W.card ∧ (R r).base≤100*D W.card*(9*D W.card+3) ∧
        (R r).thin.card≤600*(D W.card)^2) ∧
      (∀a b,a≠b→Disjoint (R a).thin (R b).thin)∧
      (∀a b,a≠b→Disjoint (R a).used (R b).used)∧
      (∀a i,i∈(R a).used→i.val<4*(L W.card)^20) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_uniform_signed_bank_reserved r₀ radius r hr₀ hr hrbig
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

#print axioms eventually_large_cubic_routes
end VivianPortFlow
