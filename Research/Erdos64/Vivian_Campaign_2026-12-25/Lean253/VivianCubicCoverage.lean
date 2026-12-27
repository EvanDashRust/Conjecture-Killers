import VivianCubicAsymptotics
namespace Erdos64Vivian
open Finset SimpleGraph TheoremC Filter
open scoped Classical
set_option maxRecDepth 4000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def shoreCovered (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun b=>SmallCyclicShore G {b})

/-- Conditional reservoir assembly proves a dyadic cycle without a girth
assumption. Proof arithmetic adapted from Fangtang theorem_C. -/
theorem dyadic_of_piece_supply (G : SimpleGraph V) {W : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hbuild : ∀ (RS : ReservoirSystem G W) (X : Finset V),
      (X.card : ℝ) + (3 * (D W.card : ℝ) + 100) ≤ (L W.card : ℝ)^40 →
      ∀ tgt : Fin 5 → Fin (tRes W.card), Function.Injective tgt →
      ∃ P : Erdos64VivianAssembly.Piece G W RS, Disjoint P.thinVerts X ∧ (∀ i : Fin 5, ∃ j : Fin 5, P.resIdx i = tgt j)) :
    ∃ k : ℕ, 2≤k ∧ HasSimpleCycleOfLen G (2^k) := by
  let k := Nat.clog 2 (2 * (D W.card) ^ 3)
  have hDge : 100 ≤ D W.card := by
    unfold D; have := hOk.L_ge
    calc 100 ≤ 100 ^ 5 := by decide
      _ ≤ (L W.card) ^ 5 := Nat.pow_le_pow_left (by omega) 5
  have h2D3_gt4 : 4 < 2 * (D W.card) ^ 3 := by
    have : 100 ≤ (D W.card) ^ 3 := le_trans hDge (Nat.le_self_pow (by decide) _)
    omega
  have hk_ge2 : 2 ≤ k := by
    by_contra hlt
    have hk_le1 : k ≤ 1 := by omega
    have h1 : 2 * (D W.card) ^ 3 ≤ 2 ^ k := Nat.le_pow_clog (by decide : 1 < 2) (2 * (D W.card) ^ 3)
    have h2 : 2 ^ k ≤ 2 ^ 1 := Nat.pow_le_pow_right (by decide) hk_le1
    omega
  have hpow_lo : 2 * (D W.card) ^ 3 ≤ 2 ^ k := Nat.le_pow_clog (by decide : 1 < 2) _
  have hpow_hi : 2 ^ k ≤ 4 * (D W.card) ^ 3 := by
    have hpred : 2 ^ (k - 1) < 2 * (D W.card) ^ 3 :=
      Nat.pow_pred_clog_lt_self (b := 2) (by omega : 1 < 2 * (D W.card) ^ 3)
    have hpow_eq : 2 ^ k = 2 * 2 ^ (k - 1) := by
      have hk1 : k = (k - 1) + 1 := by omega
      conv_lhs => rw [hk1, pow_succ']
    omega
  have hpow_even : Even (2 ^ k) := by
    have hk1 : k = (k - 1) + 1 := by omega
    rw [hk1, pow_succ']
    exact even_two_mul _
  have hcycW := Erdos64VivianAssembly.core_even_cycles G hW hOk hbuild (2^k) hpow_even hpow_lo hpow_hi
  exact ⟨k,hk_ge2,hasSimpleCycleOfLen_subG G W hcycW⟩

/-- Actual near-coverage theorem. In a dyadic-cycle-free cubic graph,
the uncovered part of any sufficiently large minimal core is bounded
by the fixed radius multiplier times the pruned loss and its deficit. -/
theorem cubic_core_uncovered_bound (G : SimpleGraph V) {W : Finset V}
    (r : Nat) (hr : s₀+1≤r) (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (hcubic : ∀v,G.degree v=3)
    (hNo : ¬∃k : ℕ,2≤k∧HasSimpleCycleOfLen G (2^k)) :
    ((W\shoreCovered G W).card:ℝ) ≤
      (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) := by
  classical
  by_contra hlt
  push Not at hlt
  apply hNo
  have hNo4 : ¬HasSimpleCycleOfLen G 4 := fun h=>hNo ⟨2,by decide,h⟩
  apply dyadic_of_piece_supply G hW hOk
  intro RS X hX_room tgt htgt
  have hX : (X.card:ℝ)≤(L W.card:ℝ)^40 := by
    have h : 0≤3*(D W.card:ℝ)+100 := by positivity
    linarith
  obtain ⟨hP,R,hR,hExp,hLoss⟩ := reservoir_forward_pruning_with_loss G hW hOk RS hX
  have hRW := hR.trans (pruneE_subset_W G W _ hW hOk hP)
  let U := (W\R)∪vertexBoundary G W
  let Bbad := badHalo G U r
  have hU : (U.card:ℝ)≤(L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
    have hu := Finset.card_union_le (W\R) (vertexBoundary G W)
    have huR : (U.card:ℝ)≤((W\R).card:ℝ)+((vertexBoundary G W).card:ℝ) := by exact_mod_cast hu
    have hb := cubic_boundary_le_deficit G W hcubic
    have hbR : ((vertexBoundary G W).card:ℝ)≤(deficit G W:ℝ) := by exact_mod_cast hb
    have hd := hW.qual.2
    linarith
  have hh := badHalo_card G U (fun v=>le_of_eq (hcubic v)) r
  have hhR : (Bbad.card:ℝ)≤(4:ℝ)^r*(U.card:ℝ) := by exact_mod_cast hh
  have hB : (Bbad.card:ℝ)≤(4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) :=
    hhR.trans (mul_le_mul_of_nonneg_left hU (by positivity))
  have hcard : Bbad.card<(W\shoreCovered G W).card := (Nat.cast_lt (α:=ℝ)).mp (hB.trans_lt hlt)
  obtain ⟨b,hb,hbn⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
  have hbW := (Finset.mem_sdiff.mp hb).1
  have hbNot := (Finset.mem_sdiff.mp hb).2
  have hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hv
    exact ⟨clean_walk_endpoint G W R U hRW Finset.subset_union_left Finset.subset_union_right p hbW
      (fun hReach=>hbn (show b∈Bbad from halo_monotone G U (hp.trans hr) hReach)),hcubic v⟩
  rcases clean_center_piece_or_shore G hW hOk RS hX_room hBudget hP hR hExp tgt htgt b hball hNo4 with hs|hp
  · exact (hbNot (Finset.mem_filter.mpr ⟨hbW,hs⟩)).elim
  · exact hp

/-- For every epsilon > 0, all but epsilon of a sufficiently large
minimal core of a dyadic-free cubic graph are covered by cyclic shores
of order at most 5354 and boundary at most four. -/
theorem cubic_core_near_coverage_at_radius (r : Nat) (hr : s₀+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : ℕ, ∀ {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (∀v,G.degree v=3) → (¬∃k : ℕ,2≤k∧HasSimpleCycleOfLen G (2^k)) →
      ((W\shoreCovered G W).card:ℝ)< ε*(W.card:ℝ) := by
  let C : ℝ := 4^r/ε
  have hC : 0<C := by dsimp [C]; positivity
  have hboth : ∀ᶠ n : ℕ in atTop,
    (ParamsOk n ∧ C*((L n:ℝ)^130+smallDelBound n+(n:ℝ)/(100*log2 (2*(n:ℝ))))<(n:ℝ)) ∧
      5*augmentationBudget n+4*H n+2*(H n+1)+20≤D n :=
    (eventually_clean_loss C hC).and eventually_piece_budget
  obtain ⟨N,hN⟩ := Filter.eventually_atTop.mp hboth
  refine ⟨N,?_⟩
  intro T _ _ G W hn hW hdeg hNo
  obtain ⟨⟨hOk,hLoss⟩,hBudget⟩ := hN W.card hn
  have hbd := cubic_core_uncovered_bound G r hr hW hOk hBudget hdeg hNo
  apply hbd.trans_lt
  dsimp [C] at hLoss
  rw [div_mul_eq_mul_div] at hLoss
  simpa only [mul_comm (W.card:ℝ) ε] using (div_lt_iff₀ hε).mp hLoss

#print axioms dyadic_of_piece_supply
#print axioms cubic_core_uncovered_bound
#print axioms cubic_core_near_coverage_at_radius
end Erdos64Vivian
