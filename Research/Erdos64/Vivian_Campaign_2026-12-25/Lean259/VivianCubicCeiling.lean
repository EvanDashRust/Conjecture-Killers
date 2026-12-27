/- Based on RA fangtang TheoremC/Assembly.lean, eg-large-girth-v1.0,
   and the principal signed-three proof. The route supply and physical
   closure are extended to cubic two-edge-connected hosts without
   a girth assumption. -/
import VivianTerminalParity
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Complete the dyadic closure of three scale-aligned routes,
using the two reserved terminal reservoirs and parity pigeonhole. -/
theorem scaled_routes_exact_closure {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : Fin 3→ProtectedFamily RS)
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hSize : ∀i,(P i).span=100*D W.card∧(P i).base≥0∧
      (P i).thin.card≤600*(D W.card)^2+2*(D W.card)^4)
    (hPt : ∀i j,i≠j→Disjoint (P i).thin (P j).thin)
    (hPr : ∀i j,i≠j→Disjoint (P i).used (P j).used)
    (hReserve : ∀i k,k∈(P i).used→k.val<4*(L W.card)^20∨
      (5*(L W.card)^20+2≤k.val∧k.val<5*(L W.card)^20+2+6*(D W.card)^3))
    (hC : 2*(H W.card+1)+2≤D W.card)
    (p : Nat) (heven : Even p) (hplo : 2*(D W.card)^3≤p)
    (hBase : ∀i,p/2-30*D W.card≤(P i).base∧(P i).base≤p/2-30*D W.card+2*D W.card) :
    HasSimpleCycleOfLen G p := by
  classical
  let d := D W.card
  let c := 2*(H W.card+1)+2
  let t := p/2-30*d
  have hd : 10000≤d := by
    unfold d D
    calc 10000≤100^5 := by decide
      _≤(L W.card)^5 := Nat.pow_le_pow_left hOk.L_ge _
  have hc : c≤d := hC
  have hH : 2*H W.card≤d := hOk.tree_diam_le_D
  have hdcub : 60*d+10<d^3 := hOk.D_cubed_ge
  have hp2 : p=2*(p/2) := by rcases heven with ⟨k,hk⟩;omega
  have htEq : 2*t+60*d=p := by unfold t;change 2*d^3≤p at hplo;omega
  let l : Fin (tRes W.card) := ⟨5*(L W.card)^20,by have := hOk.res_count_ok;omega⟩
  let r : Fin (tRes W.card) := ⟨5*(L W.card)^20+1,by have := hOk.res_count_ok;omega⟩
  have hlr : l≠r := by
    intro h
    have he := congrArg Fin.val h
    change 5*(L W.card)^20=5*(L W.card)^20+1 at he
    omega
  have hFreshL : ∀i,l∉(P i).used := by
    intro i hi
    rcases hReserve i l hi with h|h
    · change 5*(L W.card)^20<4*(L W.card)^20 at h
      omega
    · change 5*(L W.card)^20+2≤5*(L W.card)^20∧_ at h
      omega
  have hFreshR : ∀i,r∉(P i).used := by
    intro i hi
    rcases hReserve i r hi with h|h
    · change 5*(L W.card)^20+1<4*(L W.card)^20 at h
      omega
    · change 5*(L W.card)^20+2≤5*(L W.card)^20+1∧_ at h
      omega
  let X := Finset.univ.biUnion (fun i : Fin 3=>(P i).thin)
  have hX : X.card≤3*(600*d^2+2*d^4) := by
    calc X.card≤∑i,(P i).thin.card := Finset.card_biUnion_le
      _≤∑_i : Fin 3,(600*d^2+2*d^4) := Finset.sum_le_sum (fun i _=>(hSize i).2.2)
      _=_ := by simp
  have hd24 : d^2≤d^4 := Nat.pow_le_pow_right (by omega) (by decide)
  have hd14 : d≤d^4 := le_self_pow₀ (by omega) (by decide)
  have hconst : 1812≤d^4 := by
    calc 1812≤10000^4 := by decide
      _≤d^4 := Nat.pow_le_pow_left hd _
  have hBudget : X.card+6*c≤(L W.card)^40 := by
    calc X.card+6*c≤3*(600*d^2+2*d^4)+6*d := Nat.add_le_add hX (Nat.mul_le_mul_left _ hc)
      _≤3*(600*d^4+2*d^4)+6*d^4 :=
        Nat.add_le_add (Nat.mul_le_mul_left _ (Nat.add_le_add_right (Nat.mul_le_mul_left _ hd24) _)) (Nat.mul_le_mul_left _ hd14)
      _=1812*d^4 := by ring
      _≤d^4*d^4 := Nat.mul_le_mul_right _ hconst
      _=(L W.card)^40 := by unfold d D;ring
  obtain ⟨R,hR,hRt,hRu⟩ := attach_both_terminals hW hOk P l r hlr hFreshL hFreshR hPt hPr hBudget
  obtain ⟨i,j,hij,hcol⟩ := three_binary_colors (fun i=>(R i).parityColor)
    (fun i=>Nat.mod_lt _ (by decide))
  have hl : (R i).left=(R j).left := (hR i).1.trans (hR j).1.symm
  have hr : (R i).right=(R j).right := (hR i).2.1.trans (hR j).2.1.symm
  have hused : ∀k∈(R i).used,k∈(R j).used→k=(R i).left∨k=(R i).right := by
    intro k hk hk'
    rw [(hR i).1,(hR i).2.1]
    exact hRu i j hij k hk hk'
  apply same_color_exact_cycle (R i) (R j) hl hr (hRt i j hij) hused hcol p heven
  · omega
  · obtain ⟨_,_,_,hiLow,hiHigh⟩ := hR i
    obtain ⟨_,_,_,hjLow,hjHigh⟩ := hR j
    have hi := (hBase i).2
    have hj := (hBase j).2
    change (P i).base≤t+2*d at hi
    change (P j).base≤t+2*d at hj
    omega
  · obtain ⟨_,_,hiSpan,hiLow,_⟩ := hR i
    obtain ⟨_,_,_,hjLow,_⟩ := hR j
    have hi := (hBase i).1
    have hj := (hBase j).1
    have hs := (hSize i).1
    change t≤(P i).base at hi
    change t≤(P j).base at hj
    change (P i).span=100*d at hs
    omega

/-- Cubic large-minimal-core ceiling, independent of girth. If a
finite simple two-edge-connected cubic host admits a sufficiently
large minimum-cardinality truncated-degree core, it has a power-of-two
simple cycle. No conditional local switching or linkage hypothesis
appears in the conclusion. -/
theorem cubic_large_minimal_core_ceiling :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_scaled_cubic_supply (4*5354) 5354 (s₀+5354+1)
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

#print axioms scaled_routes_exact_closure
#print axioms cubic_large_minimal_core_ceiling
end VivianPortFlow
