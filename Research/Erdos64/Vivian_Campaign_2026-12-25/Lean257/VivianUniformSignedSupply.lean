import VivianSignedBank
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem eventually_signed_supply_inequality :
    ∀ᶠ n : Nat in atTop, 900*D n*10709^2≤(L n)^20 ∧ 0<D n := by
  filter_upwards [tendsto_L_atTop.eventually (eventually_ge_atTop (900*10709^2))] with n hL
  have hL1 : 1≤L n := by omega
  have hpow : L n≤(L n)^15 := le_self_pow₀ hL1 (by decide)
  have hconst : 900*10709^2≤(L n)^15 := hL.trans hpow
  constructor
  · calc
      900*D n*10709^2=(L n)^5*(900*10709^2) := by unfold D;ring
      _ ≤ (L n)^5*(L n)^15 := Nat.mul_le_mul_left _ hconst
      _ = (L n)^20 := by rw [←pow_add]
  · unfold D
    positivity

/-- All hypotheses for a uniformly signed bank of 900D modules are
now supplied by the large cubic minimal-core alternative. The bank
contains actual assigned stems and common deltas, but does not yet
include serial reservoir joins. -/
theorem eventually_uniform_signed_bank (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ∃ (RS : ReservoirSystem G W) (P : Fin (900*D W.card)→LinkedModule G W RS)
        (T : ∀a,TripleComparison (P a)),
        (∀a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a b (i : Fin (P a).ports) (j : Fin (P b).ports),a≠b→(P a).resIdx i≠(P b).resIdx j) ∧
        (∀a b,(T a).key=(T b).key) := by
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
  refine ⟨RS,fun a=>P (pick a),fun a=>T (pick a),?_,?_,?_⟩
  · intro a b hne
    exact hDis _ _ (fun h=>hne (hInj h))
  · intro a b i j hne hEq
    have h1 := (hRes (pick a) i).1
    have h2 := (hRes (pick b) j).1
    have e : (pick a).val=(pick b).val := h1.symm.trans ((congrArg (fun u : Fin (tRes W.card)=>u.val/4) hEq).trans h2)
    exact hne (hInj (Fin.ext e))
  · intro a b
    exact (hMem a).trans (hMem b).symm

#print axioms eventually_signed_supply_inequality
#print axioms eventually_uniform_signed_bank
end VivianPortFlow
