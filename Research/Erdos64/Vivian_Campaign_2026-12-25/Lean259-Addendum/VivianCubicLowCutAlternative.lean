import VivianSmallLowShore
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The cubic dyadic-cycle conjecture through the stated order. -/
def CubicFiniteVerified (b : Nat) : Prop :=
  ∀n : Nat,0<n→n≤b→∀K : SimpleGraph (Fin n),
    (∀v,K.degree v=3)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k)

/-- Removing global 2-edge-connectedness: every sufficiently large
cubic minimal core either contains a dyadic cycle in the host or
yields an actual cubic counterexample of order ≤10708 by a small
low-cut shore. The latter alternative is not assumed eliminated. -/
theorem cubic_large_core_low_cut_alternative :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→
      (∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))∨
      (∃n : Nat,0<n∧n≤10708∧∃ K : SimpleGraph (Fin n),
        (∀v,K.degree v=3)∧(¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))) := by
  classical
  obtain ⟨N,hN⟩ := cubic_large_minimal_core_ceiling_local
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW hc
  by_cases h : ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)
  · exact Or.inl h
  by_cases hLow : ∀C,SmallShore G W C→2≤(orientedCut G C).card
  · exact Or.inl (hN G W hn hW hc hLow)
  · push Not at hLow
    obtain ⟨C,hC,hcut⟩ := hLow
    exact Or.inr (low_shore_small_cubic_counterexample G hc hC (by omega) h)
    
/-- The only extra finite verification needed to remove the global
edge-connectivity assumption from the large-core cubic theorem is
the explicit order-10708 cubic range. No claim that this finite
verification has already been performed. -/
theorem cubic_large_core_ceiling_if_finite (hFinite : CubicFiniteVerified 10708) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  obtain ⟨N,hN⟩ := cubic_large_core_low_cut_alternative
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW hc
  rcases hN G W hn hW hc with h|⟨n,hn0,hnB,K,hdeg,hNo⟩
  · exact h
  · exact (hNo (hFinite n hn0 hnB K hdeg)).elim

/-- At any order-minimum cubic counterexample above the explicit
small-shore bound, the new local ceiling applies without assuming
the counterexample is bridgeless. -/
theorem cubic_minimum_counterexample_core_ceiling :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),
      10708<Fintype.card V→MinimalCore G W→(∀v,G.degree v=3)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,K.degree v=3)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      W.card<N := by
  obtain ⟨N,hN⟩ := cubic_large_core_low_cut_alternative
  refine ⟨N,?_⟩
  intro V _ _ G W hcard hW hc hNo hMin
  by_contra h
  rcases hN G W (by omega) hW hc with h|⟨n,hn0,hnB,K,hdeg,hNo'⟩
  · exact hNo h
  · exact hNo' (hMin n hn0 (by omega) K hdeg)

#print axioms cubic_large_core_low_cut_alternative
#print axioms cubic_large_core_ceiling_if_finite
#print axioms cubic_minimum_counterexample_core_ceiling
end VivianPortFlow
