import VivianCubicCeiling
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The exact qualifying deficit threshold is below two through
order 2048. The proof uses three elementary dyadic log bounds. -/
theorem small_qualifying_threshold_lt_two (s : Nat) (hs : 1≤s) (hhi : s≤2048) :
    (s:ℝ)/(100*log2 (2*(s:ℝ))) < 2 := by
  have hsR : (1:ℝ)≤(s:ℝ) := by exact_mod_cast hs
  have hp : 0<log2 (2*(s:ℝ)) := log2_pos (by linarith)
  apply (div_lt_iff₀ (show 0<100*log2 (2*(s:ℝ)) by positivity)).mpr
  by_cases h : s<100
  · have hlog := log2_le_log2 (by norm_num : (0:ℝ)<2) (show (2:ℝ)≤2*(s:ℝ) by linarith)
    rw [log2_two] at hlog
    have hr : (s:ℝ)<100 := by exact_mod_cast h
    linarith
  · by_cases h' : s<1024
    · have hr : (100:ℝ)≤(s:ℝ) := by exact_mod_cast (by omega : 100≤s)
      have hlog := log2_le_log2 (show (0:ℝ)<2^7 by norm_num) (show (2:ℝ)^7≤2*(s:ℝ) by norm_num;linarith)
      rw [log2_two_pow] at hlog
      norm_num at hlog
      have hr' : (s:ℝ)<1024 := by exact_mod_cast h'
      linarith
    · have hr : (1024:ℝ)≤(s:ℝ) := by exact_mod_cast (by omega : 1024≤s)
      have hlog := log2_le_log2 (show (0:ℝ)<2^11 by norm_num) (show (2:ℝ)^11≤2*(s:ℝ) by norm_num;linarith)
      rw [log2_two_pow] at hlog
      norm_num at hlog
      have hr' : (s:ℝ)≤2048 := by exact_mod_cast hhi
      linarith

theorem large_qualifying_threshold_lt_expansion (s : Nat) (h : 2048<s) :
    (s:ℝ)/(100*log2 (2*(s:ℝ))) < (s:ℝ)/1200 := by
  have hsR : (2048:ℝ)<(s:ℝ) := by exact_mod_cast h
  have hlog := log2_lt_log2 (show (0:ℝ)<2^12 by norm_num) (show (2:ℝ)^12<2*(s:ℝ) by norm_num;linarith)
  rw [log2_two_pow] at hlog
  norm_num at hlog
  exact div_lt_div_of_pos_left (by linarith) (by norm_num) (by linarith)

/-- Any proper qualifying cubic shore of a bridgeless host has more
than 2048 vertices and strictly less than 1/1200 edge expansion. -/
theorem qualifying_cubic_shore_sparse (G : SimpleGraph V) (S : Finset V)
    (hG : G.IsEdgeConnected 2) (hc : ∀v,G.degree v=3)
    (hS : Qualifies G S) (hproper : S.card<Fintype.card V) :
    2048<S.card ∧ ((orientedCut G S).card:ℝ)<(S.card:ℝ)/1200 := by
  obtain ⟨hne,hq⟩ := hS
  rw [full_cubic_deficit_eq_cut G S (fun v _=>hc v)] at hq
  have hlow := two_edge_connected_cut_ge_two G hG S hne hproper
  have hs : 1≤S.card := Finset.card_pos.mpr hne
  have hbig : 2048<S.card := by
    by_contra hn
    have h := small_qualifying_threshold_lt_two S.card hs (by omega)
    have hh : (2:ℝ)≤((orientedCut G S).card:ℝ) := by exact_mod_cast hlow
    linarith
  exact ⟨hbig,hq.trans_lt (large_qualifying_threshold_lt_expansion _ hbig)⟩

/-- For cubic graphs with edge expansion at least 1/1200 on all
nonempty half-size sets, the minimal-core ceiling really is a
whole-graph order ceiling. No girth hypothesis. -/
theorem cubic_expander_order_ceiling :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
      (G : SimpleGraph V), N≤Fintype.card V→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (∀S : Finset V,S.Nonempty→2*S.card≤Fintype.card V→
        (S.card:ℝ)/1200≤((orientedCut G S).card:ℝ))→
      ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  obtain ⟨N,hN⟩ := cubic_large_minimal_core_ceiling
  refine ⟨2*N,?_⟩
  intro V _ _ _ G hn hc hG hExp
  obtain ⟨W,hW⟩ := exists_minimalCore G (fun v=>le_of_eq (hc v).symm)
  have hWbig : N≤W.card := by
    by_contra hnW
    have hh : 2*W.card≤Fintype.card V := by omega
    have hproper : W.card<Fintype.card V := by have := Finset.card_pos.mpr hW.qual.1;omega
    have hsp := (qualifying_cubic_shore_sparse G W hG hc hW.qual hproper).2
    exact (not_lt_of_ge (hExp W hW.qual.1 hh)) hsp
  exact hN G W hWbig hW hc hG

/-- A genuine dyadic-free cubic two-edge-connected host must have
one of two features: an order bound or a bounded-size proper
qualifying sparse shore. This states the precise small-core loophole
as a finite patch obstruction. -/
theorem cubic_finite_sparse_patch_alternative :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
      (G : SimpleGraph V),(∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      Fintype.card V<N ∨
        ∃W : Finset V,MinimalCore G W∧2048<W.card∧W.card<N∧
          W.card<Fintype.card V∧((orientedCut G W).card:ℝ)<(W.card:ℝ)/1200 := by
  obtain ⟨N,hN⟩ := cubic_large_minimal_core_ceiling
  refine ⟨N,?_⟩
  intro V _ _ _ G hc hG hNo
  by_cases h : Fintype.card V<N
  · exact Or.inl h
  · obtain ⟨W,hW⟩ := exists_minimalCore G (fun v=>le_of_eq (hc v).symm)
    have hsmall : W.card<N := by
      by_contra hn
      exact hNo (hN G W (by omega) hW hc hG)
    have hp : W.card<Fintype.card V := by omega
    obtain ⟨hlo,hs⟩ := qualifying_cubic_shore_sparse G W hG hc hW.qual hp
    exact Or.inr ⟨W,hW,hlo,hsmall,hp,hs⟩

#print axioms qualifying_cubic_shore_sparse
#print axioms cubic_expander_order_ceiling
#print axioms cubic_finite_sparse_patch_alternative
end VivianPortFlow
