import VivianHighDegreeIncidence
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

def cubicDeepRadius : Nat := 4*5354+(s₀+5354+1)

theorem eventually_deep_fraction_small (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,3≤G.degree v)→2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      ((deepCubic G W cubicDeepRadius).card:ℝ)<ε*(W.card:ℝ) := by
  obtain ⟨N,hN⟩ := deep_cubic_large_core_ceiling ε hε
  refine ⟨max N 5355,?_⟩
  intro V _ _ G W hn hW hc horder hNo hMin
  by_contra h
  push Not at h
  have hbig : 5354<W.card := by have := (le_max_right N 5355).trans hn;omega
  exact hNo (hN G W ((le_max_left _ _).trans hn) hW h
    (minimum_no_low_shore G hW hbig hc hNo horder hMin))

attribute [irreducible] cubicDeepRadius

theorem eventually_deficit_negligible (r : Nat) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (4:ℝ)^r*(deficit G W:ℝ)<(W.card:ℝ)/4 := by
  let C : ℝ := 4*4^r
  have hC : 0<C := by dsimp [C];positivity
  obtain ⟨N,hN⟩ := Filter.eventually_atTop.mp (eventually_clean_loss C hC)
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW
  obtain ⟨hOk,hLoss⟩ := hN W.card hn
  have hpos : 0<W.card := Finset.card_pos.mpr hW.qual.1
  have hposR : (1:ℝ)≤(W.card:ℝ) := by exact_mod_cast hpos
  have hlog : 0≤log2 (2*(W.card:ℝ)) := log2_nonneg (by linarith)
  have hlam : 0≤lam W.card := by
    unfold lam
    exact log2_nonneg (by have := hOk.L_ge;exact_mod_cast (by omega : 1≤L W.card))
  have hdel : 0≤smallDelBound W.card := by
    unfold smallDelBound smallExcCount
    positivity
  have hdef := hW.qual.2
  have hp : 0≤(L W.card:ℝ)^130 := by positivity
  have hh : (4:ℝ)^r*(deficit G W:ℝ)≤(4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) :=
    mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  dsimp [C] at hLoss
  linarith only [hLoss,hh]

/-- In a minimum unrestricted counterexample, a sufficiently large
qualifying core cannot have many deep cubic vertices. Consequently
the high-degree vertices and their internal degree-three contacts
cover a positive linear amount of the core after a fixed radius blowup.
No bound on host maximum degree is required. -/
theorem eventual_minimum_high_incidence :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,3≤G.degree v)→2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      (W.card:ℝ)/2 < (highCore G W).card+(4:ℝ)^cubicDeepRadius*(highContacts G W).card ∧
      (W.card:ℝ)/2 < (highCore G W).card+
        (4:ℝ)^cubicDeepRadius*(∑u∈highCore G W,(degIn G W u:ℝ)) := by
  obtain ⟨N₁,hN₁⟩ := eventually_deep_fraction_small (1/4) (by norm_num)
  obtain ⟨N₂,hN₂⟩ := eventually_deficit_negligible cubicDeepRadius
  refine ⟨max N₁ N₂,?_⟩
  intro V _ _ G W hn hW hc horder hNo hMin
  have hn1 : N₁≤W.card := (le_max_left _ _).trans hn
  have hn2 : N₂≤W.card := (le_max_right _ _).trans hn
  have hdeep := hN₁ G W hn1 hW hc horder hNo hMin
  have hdef := hN₂ G W hn2 hW
  have hcover := core_high_contact_cover G W hc cubicDeepRadius
  have hcoverR : (W.card:ℝ)≤(highCore G W).card+(deepCubic G W cubicDeepRadius).card+
      (4:ℝ)^cubicDeepRadius*((defectiveCubic G W).card+(highContacts G W).card) := by exact_mod_cast hcover
  have hdefR : ((defectiveCubic G W).card:ℝ)≤deficit G W := by exact_mod_cast defectiveCubic_card_le_deficit G W
  have hmul := mul_le_mul_of_nonneg_left hdefR (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  have h1 : (W.card:ℝ)/2 < (highCore G W).card+(4:ℝ)^cubicDeepRadius*(highContacts G W).card := by
    rw [mul_add] at hcoverR
    linarith only [hcoverR,hdeep,hdef,hmul]
  have hH := high_contact_card_le_internal_degrees G W
  have hHR : ((highContacts G W).card:ℝ)≤∑u∈highCore G W,(degIn G W u:ℝ) := by exact_mod_cast hH
  have hh := mul_le_mul_of_nonneg_left hHR (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  exact ⟨h1,by linarith only [h1,hh]⟩

/-- Bounded maximum degree yields a positive density of high-degree
core vertices in every sufficiently large minimum counterexample. -/
theorem eventual_bounded_degree_high_density (Δ : Nat) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,3≤G.degree v)→(∀v∈W,G.degree v≤Δ)→2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      (W.card:ℝ)/(2*(1+(4:ℝ)^cubicDeepRadius*Δ))<(highCore G W).card := by
  obtain ⟨N,hN⟩ := eventual_minimum_high_incidence
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW hmin hmax horder hNo hMin
  have h := (hN G W hn hW hmin horder hNo hMin).2
  have hs : ∑u∈highCore G W,(degIn G W u:ℝ)≤(highCore G W).card*(Δ:ℝ) := by
    calc _≤∑_u∈highCore G W,(Δ:ℝ) := Finset.sum_le_sum (fun u hu=>by
          have hle := degIn_mono G (Finset.subset_univ W) u
          rw [degIn_univ] at hle
          exact_mod_cast hle.trans (hmax u (Finset.mem_filter.mp hu).1))
      _=_ := by simp
  have hm := mul_le_mul_of_nonneg_left hs (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  apply (div_lt_iff₀ (show 0<2*(1+(4:ℝ)^cubicDeepRadius*Δ) by positivity)).mpr
  nlinarith only [h,hm]

#print axioms eventually_deep_fraction_small
#print axioms eventual_minimum_high_incidence
#print axioms eventual_bounded_degree_high_density
end VivianPortFlow
