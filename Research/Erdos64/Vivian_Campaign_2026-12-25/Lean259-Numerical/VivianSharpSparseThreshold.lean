import VivianSharpLowCutAlternative
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 100000
set_option exponentiation.threshold 3000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem two_cut_threshold_exact_lower (s : Nat) (hs : 1≤s) (hhi : s≤2451) :
    (s:ℝ)/(100*log2 (2*(s:ℝ))) < 2 := by
  by_cases h : s≤2048
  · exact small_qualifying_threshold_lt_two s hs h
  have hsR : (2048:ℝ)<s := by exact_mod_cast (by omega : 2048<s)
  have hiR : (s:ℝ)≤2451 := by exact_mod_cast hhi
  have hsPos : 0<(s:ℝ) := by linarith
  have hp : (2:Nat)^2451<4902^200 := by decide
  have hpR : (2:ℝ)^2451<(4902:ℝ)^200 := by simpa only [Nat.cast_pow,Nat.cast_ofNat] using (Nat.cast_lt (α:=ℝ)).mpr hp
  have hbase := Real.log_lt_log (pow_pos (by norm_num : (0:ℝ)<2) 2451) hpR
  rw [Real.log_pow,Real.log_pow] at hbase
  norm_num at hbase
  have hhalf : (1/2:ℝ)≤Real.log 2 := by
    have h := Real.log_le_sub_one_of_pos (by norm_num : 0<(2:ℝ)⁻¹)
    rw [Real.log_inv] at h
    norm_num at h ⊢
    linarith
  have hlogmul : Real.log 4902=Real.log (2*(s:ℝ))+Real.log (2451/(s:ℝ)) := by
    rw [←Real.log_mul (by positivity : 2*(s:ℝ)≠0) (by positivity : 2451/(s:ℝ)≠0)]
    congr 1
    field_simp <;> norm_num
  have hlogle := Real.log_le_sub_one_of_pos (by positivity : 0<(2451:ℝ)/(s:ℝ))
  have hcoef : (200:ℝ)/(s:ℝ)≤Real.log 2 :=
    (div_le_iff₀ hsPos).mpr (by nlinarith only [hhalf,hsR,mul_le_mul_of_nonneg_right hhalf (show 0≤(s:ℝ) by positivity)])
  have hmul := mul_le_mul_of_nonneg_right hcoef (sub_nonneg.mpr hiR)
  have hrat : 200*(2451/(s:ℝ)-1)=200/(s:ℝ)*(2451-(s:ℝ)) := by field_simp
  have hfinal : (s:ℝ)*Real.log 2<200*Real.log (2*(s:ℝ)) := by
    rw [hlogmul] at hbase
    have h1 : 200*Real.log (2451/(s:ℝ))≤200/(s:ℝ)*(2451-(s:ℝ)) := by rw [←hrat];linarith
    nlinarith only [hbase,h1,hmul]
  have hpos : 0<100*log2 (2*(s:ℝ)) := by exact mul_pos (by norm_num) (log2_pos (by linarith))
  apply (div_lt_iff₀ hpos).mpr
  unfold log2
  have hlog2 : 0<Real.log 2 := Real.log_pos (by norm_num)
  rw [show (2:ℝ)*(100*(Real.log (2*(s:ℝ))/Real.log 2))=200*Real.log (2*(s:ℝ))/Real.log 2 by ring]
  exact (lt_div_iff₀ hlog2).mpr hfinal

theorem sharp_sparse_threshold (s : Nat) (hs : 2452≤s) :
    (s:ℝ)/(100*log2 (2*(s:ℝ))) < (s:ℝ)/1225 := by
  have hsR : (2452:ℝ)≤s := by exact_mod_cast hs
  have hp : (2:Nat)^49<4904^4 := by decide
  have hpR : (2:ℝ)^49<(4904:ℝ)^4 := by exact_mod_cast hp
  have hh := log2_lt_log2 (pow_pos (by norm_num : (0:ℝ)<2) 49) hpR
  rw [log2_two_pow,log2_pow] at hh
  norm_num at hh
  have hlog := log2_le_log2 (by norm_num : (0:ℝ)<4904) (show (4904:ℝ)≤2*(s:ℝ) by linarith)
  exact div_lt_div_of_pos_left (by linarith) (by norm_num) (by linarith)

theorem qualifying_cubic_shore_sparse_sharp (G : SimpleGraph V) (S : Finset V)
    (hG : G.IsEdgeConnected 2) (hc : ∀v,G.degree v=3)
    (hS : Qualifies G S) (hproper : S.card<Fintype.card V) :
    2452≤S.card∧((orientedCut G S).card:ℝ)<(S.card:ℝ)/1225 := by
  obtain ⟨hne,hq⟩ := hS
  rw [full_cubic_deficit_eq_cut G S (fun v _=>hc v)] at hq
  have hlow := two_edge_connected_cut_ge_two G hG S hne hproper
  have hs : 1≤S.card := Finset.card_pos.mpr hne
  have hbig : 2452≤S.card := by
    by_contra hn
    have h := two_cut_threshold_exact_lower S.card hs (by omega)
    have hh : (2:ℝ)≤((orientedCut G S).card:ℝ) := by exact_mod_cast hlow
    linarith
  exact ⟨hbig,hq.trans_lt (sharp_sparse_threshold _ hbig)⟩

theorem cubic_expander_order_ceiling_sharp :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
      (G : SimpleGraph V), N≤Fintype.card V→
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (∀S : Finset V,S.Nonempty→2*S.card≤Fintype.card V→
        (S.card:ℝ)/1225≤((orientedCut G S).card:ℝ))→
      ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  obtain ⟨N,hN⟩ := cubic_large_minimal_core_ceiling
  refine ⟨2*N,?_⟩
  intro V _ _ _ G hn hc hG hExp
  obtain ⟨W,hW⟩ := exists_minimalCore G (fun v=>le_of_eq (hc v).symm)
  have hWbig : N≤W.card := by
    by_contra hnW
    have hh : 2*W.card≤Fintype.card V := by omega
    have hproper : W.card<Fintype.card V := by have := Finset.card_pos.mpr hW.qual.1;omega
    have hsp := (qualifying_cubic_shore_sparse_sharp G W hG hc hW.qual hproper).2
    exact (not_lt_of_ge (hExp W hW.qual.1 hh)) hsp
  exact hN G W hWbig hW hc hG

/-- A genuine dyadic-free cubic two-edge-connected host must have
one of two features: an order bound or a bounded-size proper
qualifying sparse shore. This states the precise small-core loophole
as a finite patch obstruction. -/
theorem cubic_finite_sparse_patch_alternative_sharp :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
      (G : SimpleGraph V),(∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      Fintype.card V<N ∨
        ∃W : Finset V,MinimalCore G W∧2452≤W.card∧W.card<N∧
          W.card<Fintype.card V∧((orientedCut G W).card:ℝ)<(W.card:ℝ)/1225 := by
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
    obtain ⟨hlo,hs⟩ := qualifying_cubic_shore_sparse_sharp G W hG hc hW.qual hp
    exact Or.inr ⟨W,hW,hlo,hsmall,hp,hs⟩

#print axioms cubic_expander_order_ceiling_sharp
#print axioms cubic_finite_sparse_patch_alternative_sharp
#print axioms qualifying_cubic_shore_sparse_sharp
end VivianPortFlow
