import VivianDeepCubic
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def deepEligible (G : SimpleGraph V) (W : Finset V) (r : Nat) : Finset V :=
  deepCubic G W r∩eligibleCovered G W

/-- Descending through smaller crossing shores costs at most a fixed
number of host edges. Deepness ensures the entire witness stays cubic,
so the bounded-degree counting argument remains valid in an arbitrary host. -/
theorem deep_covered_subset_eligible_halo (G : SimpleGraph V) (W : Finset V)
    (r₀ r : Nat) (hr₀ : 4*5354≤r₀) :
    deepCubic G W (r₀+r)∩shoreCoveredConnected G W⊆
      badHalo (cubicRegionGraph G) (deepEligible G W r) r₀ := by
  classical
  intro b hb
  obtain ⟨hbDeep,hbCover⟩ := Finset.mem_inter.mp hb
  obtain ⟨_,C,hbC,hCW,hroot,hmax,hcut,hcyc⟩ := Finset.mem_filter.mp hbCover
  have hs : SmallShore G W C := ⟨hCW,hmax,hcut,⟨b,hroot⟩,hcyc⟩
  obtain ⟨D,hD,w,hw,p,hp⟩ := covered_near_eligible G W C hs b hroot.1
  have hp' : p.length≤r₀ := hp.trans ((Nat.mul_le_mul_right _ hcut).trans hr₀)
  have hwDeep := deepCubic_shift G W r₀ r hbDeep p hp'
  have hwE : w∈eligibleCovered G W := Finset.mem_filter.mpr ⟨hD.1.1 hw,D,hD,hw⟩
  have hwDeepE : w∈deepEligible G W r := Finset.mem_inter.mpr ⟨hwDeep,hwE⟩
  obtain ⟨q,hq⟩ := deepCubic_walk_region G W (r₀+r) hbDeep p (by omega)
  exact halo_monotone _ _ (show q.length≤r₀ by omega) (walk_to_halo _ _ q hwDeepE)

theorem deep_covered_card_le_eligible_factor (G : SimpleGraph V) (W : Finset V)
    (r₀ r : Nat) (hr₀ : 4*5354≤r₀) :
    (deepCubic G W (r₀+r)∩shoreCoveredConnected G W).card≤4^r₀*(deepEligible G W r).card :=
  (Finset.card_le_card (deep_covered_subset_eligible_halo G W r₀ r hr₀)).trans
    (badHalo_card _ _ (cubicRegionGraph_max_degree G) r₀)

/-- Positive density of deep cubic vertices implies eventual supply
of eligible vertices exceeding every fixed-radius pruned loss. -/
theorem eventually_deep_eligible_population (r₀ r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : s₀+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      ε*(W.card:ℝ)≤((deepCubic G W (r₀+r)).card:ℝ)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ParamsOk W.card ∧
      (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) < ((deepEligible G W r).card:ℝ) := by
  obtain ⟨N₁,hN₁⟩ := deep_cubic_near_coverage (r₀+r) (by omega) (ε/2) (by positivity)
  let C : ℝ := 2*4^(r+r₀)/ε
  have hC : 0<C := by dsimp [C];positivity
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp (eventually_clean_loss C hC)
  refine ⟨max N₁ N₂,?_⟩
  intro T _ _ G W hn hW hDeep hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans hn
  have hn2 : N₂≤W.card := (le_max_right _ _).trans hn
  obtain ⟨hOk,hLoss⟩ := hN₂ W.card hn2
  have hNear := hN₁ G W hn1 hW hNo
  have hLe := deep_covered_card_le_eligible_factor G W r₀ r hr₀
  have hLeR : ((deepCubic G W (r₀+r)∩shoreCoveredConnected G W).card:ℝ)≤
      (4:ℝ)^r₀*((deepEligible G W r).card:ℝ) := by exact_mod_cast hLe
  have hsum := Finset.card_sdiff_add_card_inter (deepCubic G W (r₀+r)) (shoreCoveredConnected G W)
  have hsumR : ((deepCubic G W (r₀+r)\shoreCoveredConnected G W).card:ℝ)+
      ((deepCubic G W (r₀+r)∩shoreCoveredConnected G W).card:ℝ)=
      ((deepCubic G W (r₀+r)).card:ℝ) := by exact_mod_cast hsum
  have hpop : ε*(W.card:ℝ)/2< (4:ℝ)^r₀*((deepEligible G W r).card:ℝ) := by linarith
  have hh : (4:ℝ)^r₀*((4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))))) < ε*(W.card:ℝ)/2 := by
    dsimp [C] at hLoss
    rw [pow_add,mul_div_assoc] at hLoss
    have h := (div_lt_iff₀ hε).mp (show (2*4^r*4^r₀*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))))/ε<(W.card:ℝ) from by
        convert hLoss using 1 <;> ring)
    linarith only [h]
  exact ⟨hOk,(mul_lt_mul_iff_right₀ (by positivity : 0<(4:ℝ)^r₀)).mp (hh.trans hpop)⟩

/-- Obtain a clean locally cubic eligible module from the deep pool
regardless of any high-degree vertices elsewhere. -/
theorem clean_deep_eligible_module_supply (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40)
    (radius : Nat) (hr : 5354≤radius)
    (r : Nat) (hrbig : s₀+radius+1≤r)
    (hpop : (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) < ((deepEligible G W r).card:ℝ)) :
    ∃ R C : Finset V,∃ b∈C,
      ((RS.allVerts∪X).card:ℝ)≤(L W.card:ℝ)^150 ∧
      R⊆pruneE G W (RS.allVerts∪X) ∧
      (∀ A⊆R,s₀≤A.card→A.card≤M W.card→K<(extN G R A).card) ∧
      EligibleShore G W C ∧ 3≤C.card ∧
      (∀v∈C,∃p : G.Walk b v,p.length≤radius) ∧
      (∀v,(∃p : G.Walk b v,p.length≤s₀+radius+1)→v∈R∧G.degree v=3) := by
  classical
  obtain ⟨hP,R,hR,hExp,hLoss⟩ := reservoir_forward_pruning_with_loss G hW hOk RS hX
  let Bbad := badHalo (cubicRegionGraph G) (W\R) r
  have hh := badHalo_card (cubicRegionGraph G) (W\R) (cubicRegionGraph_max_degree G) r
  have hhR : (Bbad.card:ℝ)≤(4:ℝ)^r*((W\R).card:ℝ) := by exact_mod_cast hh
  have hU : ((W\R).card:ℝ)≤(L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
    have h0 : 0≤(W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
      have hpos : 0<W.card := Finset.card_pos.mpr hW.qual.1
      have hposR : (1:ℝ)≤(W.card:ℝ) := by exact_mod_cast hpos
      exact div_nonneg (by positivity) (mul_nonneg (by norm_num) (log2_nonneg (by linarith)))
    linarith
  have hB := hhR.trans (mul_le_mul_of_nonneg_left hU (by positivity : 0≤(4:ℝ)^r))
  have hcard : Bbad.card<(deepEligible G W r).card := (Nat.cast_lt (α:=ℝ)).mp (hB.trans_lt hpop)
  obtain ⟨b,hb,hbn⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
  obtain ⟨hbDeep,hbE⟩ := Finset.mem_inter.mp hb
  obtain ⟨hbW,C,hC,hbC⟩ := Finset.mem_filter.mp hbE
  obtain ⟨a,ha⟩ := hC.1.2.2.2.1
  have hroot := rooted_connected_rebase G ha hbC
  have hclean := deepCubic_clean_after_prune G W R r hbDeep hbn
  refine ⟨R,C,b,hbC,hP,hR,hExp,hC,smallShore_card_ge_three G hC.1,?_,?_⟩
  · intro v hv
    obtain ⟨p,hp,_⟩ := rooted_connected_short_walk G hroot hv
    have hmax := hC.1.2.1
    exact ⟨p,by omega⟩
  · intro v hv
    obtain ⟨p,hp⟩ := hv
    exact hclean v ⟨p,hp.trans hrbig⟩

#print axioms deep_covered_card_le_eligible_factor
#print axioms eventually_deep_eligible_population
#print axioms clean_deep_eligible_module_supply
end VivianPortFlow
