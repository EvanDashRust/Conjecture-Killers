import VivianScaledThreeRoutes
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- No remaining module, linker or scale-filling hypothesis: under
the sufficiently large cubic minimal-core alternative, all three
adjustable routes can be constructed at every target in the
specified interval, with two reserved terminal reservoirs unused. -/
theorem eventually_scaled_cubic_supply (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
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
  obtain ⟨N₁,hN₁⟩ := eventually_large_cubic_routes r₀ radius r hr₀ hr hrbig
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max N₁ N₂,?_⟩
  intro V _ _ G W hn hW hcubic hG hNo target hlo hhi
  obtain ⟨RS,P,hOk,hSize,hPt,hPr,hReserve⟩ := hN₁ G W ((le_max_left _ _).trans hn) hW hcubic hG hNo
  have hB := hN₂ W.card ((le_max_right _ _).trans hn)
  obtain ⟨R,h⟩ := scale_three_routes P hW hOk hSize hPt hPr hReserve (by omega) (by omega) target hlo hhi
  exact ⟨RS,R,hOk,h⟩

#print axioms eventually_scaled_cubic_supply
end VivianPortFlow
