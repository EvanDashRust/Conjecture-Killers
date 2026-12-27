import VivianInducedCoreDensity
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Stronger than high host degree: a large minimum core in a minimum
unrestricted counterexample must have linearly many high INTERNAL-degree
incidences. Edges escaping W cannot account for this obstruction. -/
theorem eventual_internal_high_incidence :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      (W.card:ℝ)/2 < (highCore (subG G W) W).card+
        (4:ℝ)^cubicDeepRadius*(highContacts (subG G W) W).card ∧
      (W.card:ℝ)/2 < (highCore (subG G W) W).card+
        (4:ℝ)^cubicDeepRadius*(∑u∈highCore (subG G W) W,(degIn G W u:ℝ)) := by
  obtain ⟨N₁,hN₁⟩ := induced_core_deep_fraction_small (1/4) (by norm_num)
  obtain ⟨N₂,hN₂⟩ := eventually_deficit_negligible (cubicDeepRadius+2)
  refine ⟨max N₁ N₂,?_⟩
  intro V _ _ G W hn hW horder hNo hMin
  have hn1 : N₁≤W.card := (le_max_left _ _).trans hn
  have hn2 : N₂≤W.card := (le_max_right _ _).trans hn
  let J := subG G W
  have hJW := minimalCore_induced_host G hW
  have hdeep := hN₁ G W hn1 hW horder hNo hMin
  have hdef := hN₂ J W hn2 hJW
  have hSupp : SupportedOn J W := fun h=>⟨h.1,h.2.1⟩
  have hcov := supported_core_high_contact_cover J W hSupp cubicDeepRadius
  have hcovR : (W.card:ℝ)≤(lowCore J W).card+(highCore J W).card+(deepCubic J W cubicDeepRadius).card+
      (4:ℝ)^cubicDeepRadius*((lowContacts J W).card+(highContacts J W).card) := by exact_mod_cast hcov
  have hlow : ((lowCore J W).card:ℝ)≤deficit J W := by exact_mod_cast lowCore_card_le_deficit J W
  have hcontact : ((lowContacts J W).card:ℝ)≤2*((lowCore J W).card:ℝ) := by exact_mod_cast lowContacts_card_le_twice_low J W
  have hlog : 1≤(4:ℝ)^cubicDeepRadius := one_le_pow₀ (by norm_num)
  have hm : (deficit J W:ℝ)≤(4:ℝ)^cubicDeepRadius*(deficit J W:ℝ) := by
    simpa using mul_le_mul_of_nonneg_right hlog (show 0≤(deficit J W:ℝ) by positivity)
  have hm2 := mul_le_mul_of_nonneg_left (show ((lowContacts J W).card:ℝ)≤2*(deficit J W:ℝ) by linarith)
    (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  rw [pow_add] at hdef
  norm_num at hdef
  rw [mul_add] at hcovR
  have h1 : (W.card:ℝ)/2<(highCore J W).card+(4:ℝ)^cubicDeepRadius*(highContacts J W).card := by
    have hnon : 0≤(4:ℝ)^cubicDeepRadius*(deficit J W:ℝ) := by positivity
    linarith only [hcovR,hdeep,hdef,hlow,hm,hm2,hnon]
  have hcontacts : ((highContacts J W).card:ℝ)≤∑u∈highCore J W,(degIn J W u:ℝ) := by
    exact_mod_cast high_contact_card_le_internal_degrees J W
  have hEq : ∀u∈highCore J W,degIn J W u=degIn G W u := by
    intro u hu
    have huW := (Finset.mem_filter.mp hu).1
    unfold degIn J
    congr 1
    ext v
    simp only [Finset.mem_filter]
    change (v∈W∧u∈W∧v∈W∧G.Adj u v)↔(v∈W∧G.Adj u v)
    simp [huW]
  rw [Finset.sum_congr rfl (fun u hu=>by rw [hEq u hu])] at hcontacts
  have h2 := mul_le_mul_of_nonneg_left hcontacts (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  exact ⟨h1,by linarith only [h1,h2]⟩

theorem eventual_internal_bounded_degree_high_density (Δ : Nat) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v∈W,degIn G W v≤Δ)→2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      (W.card:ℝ)/(2*(1+(4:ℝ)^cubicDeepRadius*Δ))<(highCore (subG G W) W).card := by
  obtain ⟨N,hN⟩ := eventual_internal_high_incidence
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW hmax horder hNo hMin
  have h := (hN G W hn hW horder hNo hMin).2
  let J := subG G W
  have hs : ∑u∈highCore J W,(degIn G W u:ℝ)≤(highCore J W).card*(Δ:ℝ) := by
    calc _≤∑_u∈highCore J W,(Δ:ℝ) := Finset.sum_le_sum (fun u hu=>by
          exact_mod_cast hmax u (Finset.mem_filter.mp hu).1)
      _=_ := by simp
  have hm := mul_le_mul_of_nonneg_left hs (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  apply (div_lt_iff₀ (show 0<2*(1+(4:ℝ)^cubicDeepRadius*Δ) by positivity)).mpr
  nlinarith only [h,hm]

/-- In particular, sufficiently large qualifying cores of minimum
unrestricted counterexamples cannot have induced maximum degree three.
This does not bound arbitrary cores that have internally high degrees. -/
theorem eventual_minimum_core_not_subcubic :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      ∃v∈W,4≤degIn G W v := by
  obtain ⟨N,hN⟩ := eventual_internal_high_incidence
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW horder hNo hMin
  have h := (hN G W hn hW horder hNo hMin).2
  have hne : (highCore (subG G W) W).Nonempty := by
    by_contra hn
    rw [Finset.not_nonempty_iff_eq_empty.mp hn] at h
    simp at h
    have hnon : (0:ℝ)≤(W.card:ℝ)/2 := by positivity
    linarith
  obtain ⟨v,hv⟩ := hne
  obtain ⟨hvW,hvdeg⟩ := Finset.mem_filter.mp hv
  exact ⟨v,hvW,(degIn_eq_degree_subG G W hvW).symm ▸ hvdeg⟩

#print axioms eventual_internal_high_incidence
#print axioms eventual_internal_bounded_degree_high_density
#print axioms eventual_minimum_core_not_subcubic
end VivianPortFlow
