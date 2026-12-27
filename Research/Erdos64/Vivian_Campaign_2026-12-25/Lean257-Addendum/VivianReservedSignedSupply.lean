import VivianRegionCompatibility
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem eventually_uniform_signed_bank_reserved (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (P : Fin (900*D W.card)→LinkedModule G W RS)
        (T : ∀a,TripleComparison (P a)),
        (∀a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a b (i : Fin (P a).ports) (j : Fin (P b).ports),a≠b→(P a).resIdx i≠(P b).resIdx j) ∧
        (∀a b,(T a).key=(T b).key) ∧
        (∀a (i : Fin (P a).ports),((P a).resIdx i).val<4*(L W.card)^20) := by
  classical
  obtain ⟨N₁,hN₁⟩ := eventually_linked_module_bank r₀ radius r hr₀ hr hrbig
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_signed_supply_inequality
  refine ⟨max 5356 (max N₁ N₂),?_⟩
  intro T₀ _ _ G W hn hW hcubic hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn2 : N₂≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : 5355<W.card := by have := (le_max_left 5356 (max N₁ N₂)).trans hn;omega
  obtain ⟨hsize,hpos⟩ := hN₂ W.card hn2
  obtain ⟨RS,P,hDis,hRes⟩ := hN₁ G W hn1 hW hcubic hG hNo
  let T : ∀a,TripleComparison (P a) := fun a=>Classical.choice ((P a).choose_triple hG hn3 hcubic)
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

/-- The same scale budget accommodates all selected thin regions
and up to 20D³ connector interiors. Each connector cost is at most D
eventually by the existing piece budget. -/
theorem eventually_serial_budget :
    ∀ᶠ n : Nat in atTop, ParamsOk n ∧
      900*D n*D n+20*(D n)^3*(2*(H n+1)+2)≤(L n)^40 ∧
      6*H n+2≤2*D n := by
  filter_upwards [eventually_paramsOk,eventually_piece_budget] with n hOk hB
  have hL : 100≤L n := hOk.L_ge
  have hD : 1≤D n := by unfold D;exact Nat.one_le_pow _ _ (by omega)
  have hC : 2*(H n+1)+2≤D n := by omega
  have hlen : 6*H n+2≤2*D n := by omega
  have h1 : 900*(D n)^2≤900*(D n)^4 := by
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) (by decide))
  have h2 : 20*(D n)^3*(2*(H n+1)+2)≤20*(D n)^3*D n :=
    Nat.mul_le_mul_left _ hC
  have h3 : 920≤(D n)^4 := by
    have hD100 : 100≤D n := by unfold D;exact hL.trans (le_self_pow₀ (by omega : 1≤L n) (by decide))
    calc 920≤100^4 := by decide
      _ ≤ (D n)^4 := Nat.pow_le_pow_left hD100 _
  refine ⟨hOk,?_,hlen⟩
  calc
    900*D n*D n+20*(D n)^3*(2*(H n+1)+2) ≤ 900*(D n)^4+20*(D n)^4 := by
      rw [show 900*D n*D n=900*(D n)^2 by ring] 
      rw [show 20*(D n)^4=20*(D n)^3*D n by ring]
      exact Nat.add_le_add h1 h2
    _ = 920*(D n)^4 := by ring
    _ ≤ (D n)^4*(D n)^4 := Nat.mul_le_mul_right _ h3
    _ = (L n)^40 := by unfold D;ring

#print axioms eventually_uniform_signed_bank_reserved
#print axioms eventually_serial_budget
end VivianPortFlow
