import VivianEligibleShore
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem smallShore_card_ge_three (G : SimpleGraph V) {W C : Finset V}
    (h : SmallShore G W C) : 3≤C.card := by
  obtain ⟨v,p,hp⟩ := h.2.2.2.2
  have h1 := hp.three_le_length
  have h2 := hp.length_le_natCard
  rw [Nat.card_eq_fintype_card] at h2
  change p.length ≤ Fintype.card ↥C at h2
  rw [Fintype.card_coe] at h2
  omega

/-- The larger center exclusion remains negligible versus the reservoir
size, even with all 5354 module vertices protected. -/
theorem extended_backward_budget (n : Nat) (hOk : ParamsOk n) :
    (L n:ℝ)^40+5358<ν n*(B n:ℝ)/4 := by
  let x : ℝ := L n
  have hx : 100≤x := by dsimp [x]; exact_mod_cast hOk.L_ge
  have hxpos : 0<x := by linarith
  have h1 : (x+2)^2≤4*x^2 := by nlinarith only [hx]
  have h2 : 5358≤x^40 := by
    calc (5358:ℝ) ≤ 100^40 := by norm_num
      _ ≤ x^40 := pow_le_pow_left₀ (by norm_num) hx _
  have h3 : 128000≤x^3 := by
    calc (128000:ℝ) ≤ 100^3 := by norm_num
      _ ≤ x^3 := pow_le_pow_left₀ (by norm_num) hx _
  have h4 : 128000*x^42≤x^45 := by
    calc 128000*x^42 ≤ x^3*x^42 := mul_le_mul_of_nonneg_right h3 (by positivity)
      _ = x^45 := by ring
  have h5 : x^45<x^100 := pow_lt_pow_right₀ (by linarith) (by decide)
  have hmul : (x^40+5358)*(16000*(x+2)^2) ≤ (2*x^40)*(64000*x^2) :=
    mul_le_mul (by linarith) (by linarith) (by positivity) (by positivity)
  have hprod : (2*x^40)*(64000*x^2)=128000*x^42 := by ring
  have hfin := hmul.trans_lt (by rw [hprod];exact h4.trans_lt h5)
  unfold ν α B
  push_cast
  change x^40+5358 < (1/(1000*(x+2)^2)/4)*x^100/4
  have heq : (1/(1000*(x+2)^2)/4)*x^100/4 = x^100/(16000*(x+2)^2) := by field_simp;ring
  rw [heq]
  exact (lt_div_iff₀ (by positivity)).mpr hfin

/-- If the protected eligible population exceeds the uniform radius loss,
then a clean rooted eligible module exists for the current forbidden set.
It can be linked to any prescribed distinct target reservoirs at all ports. -/
theorem clean_eligible_module_supply (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hcubic : ∀v,G.degree v=3)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40)
    (radius : Nat) (hr : 5354≤radius)
    (r : Nat) (hrbig : s₀+radius+1≤r)
    (hpop : (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) < ((eligibleCovered G W).card:ℝ)) :
    ∃ R C : Finset V,∃ b∈C,
      ((RS.allVerts∪X).card:ℝ)≤(L W.card:ℝ)^150 ∧
      R⊆pruneE G W (RS.allVerts∪X) ∧
      (∀ A⊆R,s₀≤A.card→A.card≤M W.card→K<(extN G R A).card) ∧
      EligibleShore G W C ∧ 3≤C.card ∧
      (∀v∈C,∃p : G.Walk b v,p.length≤radius) ∧
      (∀v,(∃p : G.Walk b v,p.length≤s₀+radius+1)→v∈R∧G.degree v=3) := by
  classical
  obtain ⟨hP,R,hR,hExp,hLoss⟩ := reservoir_forward_pruning_with_loss G hW hOk RS hX
  have hRW := hR.trans (pruneE_subset_W G W _ hW hOk hP)
  let U := (W\R)∪vertexBoundary G W
  let Bbad := badHalo G U r
  have hU : (U.card:ℝ)≤(L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
    have hu := Finset.card_union_le (W\R) (vertexBoundary G W)
    have huR : (U.card:ℝ)≤((W\R).card:ℝ)+((vertexBoundary G W).card:ℝ) := by exact_mod_cast hu
    have hbR : ((vertexBoundary G W).card:ℝ)≤(deficit G W:ℝ) := by exact_mod_cast cubic_boundary_le_deficit G W hcubic
    have hd := hW.qual.2
    linarith
  have hh := badHalo_card G U (fun v=>le_of_eq (hcubic v)) r
  have hhR : (Bbad.card:ℝ)≤(4:ℝ)^r*(U.card:ℝ) := by exact_mod_cast hh
  have hB : (Bbad.card:ℝ)≤(4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) :=
    hhR.trans (mul_le_mul_of_nonneg_left hU (by positivity))
  have hcard : Bbad.card<(eligibleCovered G W).card := (Nat.cast_lt (α:=ℝ)).mp (hB.trans_lt hpop)
  obtain ⟨b,hb,hbn⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
  obtain ⟨hbW,C,hC,hbC⟩ := Finset.mem_filter.mp hb
  obtain ⟨a,ha⟩ := hC.1.2.2.2.1
  have hroot := rooted_connected_rebase G ha hbC
  refine ⟨R,C,b,hbC,hP,hR,hExp,hC,smallShore_card_ge_three G hC.1,?_,?_⟩
  · intro v hv
    obtain ⟨p,hp,_⟩ := rooted_connected_short_walk G hroot hv
    have hmax := hC.1.2.1
    exact ⟨p,by omega⟩
  · intro v hv
    obtain ⟨p,hp⟩ := hv
    exact ⟨clean_walk_endpoint G W R U hRW Finset.subset_union_left Finset.subset_union_right p hbW
      (fun hReach=>hbn (show b∈Bbad from halo_monotone G U (hp.trans hrbig) hReach)),hcubic v⟩

/-- Uniform eventual population-versus-loss inequality from the already
verified near-coverage theorem, with explicit radius parameters to
avoid reducing the enormous fixed powers during elaboration. -/
theorem eventually_clean_eligible_population (r₀ r : Nat)
    (hr₀ : 4*5354≤r₀) :
    ∃ N : Nat, ∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (∀v,G.degree v=3)→ (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) →
      ParamsOk W.card ∧
      (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) < ((eligibleCovered G W).card:ℝ) := by
  obtain ⟨N₁,hN₁⟩ := cubic_core_connected_near_coverage_at_radius (s₀+1) le_rfl (1/2) (by norm_num)
  let C : ℝ := 2*4^(r+r₀)
  have hC : 0<C := by dsimp [C];positivity
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp (eventually_clean_loss C hC)
  refine ⟨max N₁ N₂,?_⟩
  intro T _ _ G W hn hW hdeg hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans hn
  have hn2 : N₂≤W.card := (le_max_right _ _).trans hn
  obtain ⟨hOk,hLoss⟩ := hN₂ W.card hn2
  have hNear := hN₁ G W hn1 hW hdeg hNo
  have hLe := covered_card_le_eligible_factor G W hdeg r₀ hr₀
  have hLeR : ((shoreCoveredConnected G W).card:ℝ)≤(4:ℝ)^r₀*((eligibleCovered G W).card:ℝ) := by exact_mod_cast hLe
  have hsub : shoreCoveredConnected G W⊆W := Finset.filter_subset _ _
  have hsum := Finset.card_sdiff_add_card_inter W (shoreCoveredConnected G W)
  have heq : W∩shoreCoveredConnected G W=shoreCoveredConnected G W := Finset.inter_eq_right.mpr hsub
  rw [heq] at hsum
  have hsumR : ((W\shoreCoveredConnected G W).card:ℝ)+((shoreCoveredConnected G W).card:ℝ)=(W.card:ℝ) := by exact_mod_cast hsum
  have hpop : (W.card:ℝ)/2 < (4:ℝ)^r₀*((eligibleCovered G W).card:ℝ) := by linarith
  have hh : (4:ℝ)^r₀*( (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))))) < (W.card:ℝ)/2 := by
    dsimp [C] at hLoss
    rw [pow_add] at hLoss
    linarith only [hLoss]
  refine ⟨hOk,?_⟩
  exact (mul_lt_mul_iff_right₀ (by positivity : 0<(4:ℝ)^r₀)).mp (hh.trans hpop)

#print axioms extended_backward_budget
#print axioms clean_eligible_module_supply
#print axioms eventually_clean_eligible_population
end VivianPortFlow
