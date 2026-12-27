/- Asymptotic comparison adapted from RA fangtang, TheoremC/Asymptotics.lean,
   eg-large-girth-v1.0 (96e26f1f10ba1de172888af933c39a299ab52c5a).
   The important change is an arbitrary constant multiplier in the clean-radius loss. -/
import VivianCleanPiece
namespace Erdos64Vivian
open TheoremC Filter
open scoped Classical
set_option maxRecDepth 4000
set_option maxHeartbeats 1000000
private lemma eventually_pow_lt_two_pow (k : ℕ) (C : ℝ) :
    ∀ᶠ m : ℕ in atTop, C * (m : ℝ) ^ k < (2 : ℝ) ^ m := by
  have h0 := tendsto_pow_const_div_const_pow_of_one_lt k (r := (2 : ℝ)) (by norm_num)
  have hε : (0 : ℝ) < 1 / (max C 1) := by positivity
  have hev := (Metric.tendsto_atTop.mp h0) (1 / (max C 1)) hε
  filter_upwards [Filter.eventually_atTop.mpr hev] with m hm
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (by positivity)] at hm
  have hpos : (0 : ℝ) < (2 : ℝ) ^ m := by positivity
  have hmax_pos : (0 : ℝ) < max C 1 := by positivity
  rw [div_lt_div_iff₀ hpos hmax_pos] at hm
  have h3 : C * (m : ℝ) ^ k ≤ max C 1 * (m : ℝ) ^ k :=
    mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
  linarith

private lemma eventually_L_pow_lt_n (k : ℕ) (C : ℝ) :
    ∀ᶠ n : ℕ in atTop, C * (L n : ℝ) ^ k < (n : ℝ) := by
  have h1 : ∀ᶠ m : ℕ in atTop, (2 * C) * (m : ℝ) ^ k < (2 : ℝ) ^ m :=
    eventually_pow_lt_two_pow k (2 * C)
  filter_upwards [tendsto_L_atTop.eventually h1, eventually_ge_atTop 2] with n hn hn2
  have hpow : (2 : ℝ) ^ (L n - 1) < (n : ℝ) := by exact_mod_cast two_pow_L_pred_lt hn2
  have hL1 : 1 ≤ L n := by
    have : 0 < Nat.clog 2 n := Nat.clog_pos (by decide) hn2
    unfold L; omega
  have hsplit : (2 : ℝ) ^ (L n) = 2 * (2 : ℝ) ^ (L n - 1) := by
    conv_lhs => rw [← Nat.sub_add_cancel hL1, pow_succ, mul_comm]
  linarith

private lemma eventually_log2_nat_pow_lt (k : ℕ) (C : ℝ) :
    ∀ᶠ m : ℕ in atTop, C * (log2 (m : ℝ)) ^ k < (m : ℝ) := by
  filter_upwards [eventually_L_pow_lt_n k (max C 1), eventually_ge_atTop 2] with m hm hm2
  have hle : log2 (m : ℝ) ≤ (L m : ℝ) := log2_n_le_L (by omega)
  have hnn : 0 ≤ log2 (m : ℝ) := log2_nonneg (by exact_mod_cast (by omega : 1 ≤ m))
  have hpow : (log2 (m : ℝ)) ^ k ≤ (L m : ℝ) ^ k := pow_le_pow_left₀ hnn hle k
  have h1 : C * (log2 (m : ℝ)) ^ k ≤ max C 1 * (log2 (m : ℝ)) ^ k :=
    mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
  have h2 : max C 1 * (log2 (m : ℝ)) ^ k ≤ max C 1 * (L m : ℝ) ^ k :=
    mul_le_mul_of_nonneg_left hpow (by positivity)
  linarith

private lemma eventually_lam_pow_lt_L (k : ℕ) (C : ℝ) :
    ∀ᶠ n : ℕ in atTop, C * (lam n) ^ k < (L n : ℝ) :=
  tendsto_L_atTop.eventually (eventually_log2_nat_pow_lt k C)

private lemma H_le_cube_of_L_ge {n : ℕ} (hL : 10 ≤ L n) :
    (H n : ℝ) ≤ 10 ^ 6 * (L n : ℝ) ^ 3 := by
  have hLr : (10 : ℝ) ≤ (L n : ℝ) := by exact_mod_cast hL
  have h1 := H_le_poly n
  have h2 : ((L n : ℝ) + 2) ^ 3 ≤ 8 * (L n : ℝ) ^ 3 := by
    calc ((L n : ℝ) + 2) ^ 3 ≤ (2 * (L n : ℝ)) ^ 3 :=
          pow_le_pow_left₀ (by positivity) (by linarith) 3
      _ = 8 * (L n : ℝ) ^ 3 := by ring
  have h3 : (1 : ℝ) ≤ (L n : ℝ) ^ 3 := one_le_pow₀ (by linarith)
  linarith


theorem eventually_clean_loss (C : ℝ) (hC : 0<C) :
    ∀ᶠ n : ℕ in atTop, ParamsOk n ∧ C*((L n:ℝ)^130 + smallDelBound n +
      (n:ℝ)/(100*log2 (2*(n:ℝ)))) < (n:ℝ) := by
  filter_upwards [eventually_paramsOk, eventually_ge_atTop 100,
    tendsto_L_atTop.eventually (eventually_ge_atTop (Nat.ceil (max (4*C) 100))),
    eventually_lam_pow_lt_L 1 (4*C*10^6),
    eventually_L_pow_lt_n 130 (4*C)] with n hOk hn hLbig hlamL hL130
  have hL : 100≤L n := hOk.L_ge
  have hlam := hOk.lam_ge
  have hexc := hOk.small_exc_tiny
  have hLr : (100:ℝ)≤(L n:ℝ) := by exact_mod_cast hL
  have hLpos : 0<(L n:ℝ) := by linarith
  have hn_nn : (0:ℝ)≤(n:ℝ) := by positivity
  have hn_pos : (0:ℝ)<(n:ℝ) := by exact_mod_cast (by omega : 0<n)
  have hlog2n_ge : (L n : ℝ) ≤ log2 (2 * (n : ℝ)) := by
    rw [log2_mul (by norm_num) (by positivity), log2_two]
    have := L_sub_one_lt_log2_n (n := n) (by omega)
    linarith
  have h1 : (n : ℝ) / (100 * log2 (2 * (n : ℝ))) ≤ (n : ℝ) / (100 * (L n : ℝ)) :=
    div_le_div_of_nonneg_left hn_nn (by positivity) (by linarith)
  have h1b : (n : ℝ) / (50 * log2 (2 * (n : ℝ))) ≤ (n : ℝ) / (50 * (L n : ℝ)) :=
    div_le_div_of_nonneg_left hn_nn (by positivity) (by linarith)
  have hexc_small : smallExcCount n ≤ (n : ℝ) / (10 ^ 6 * (L n : ℝ)) := by
    have hL3 : (1 : ℝ) ≤ (L n : ℝ) ^ 3 := one_le_pow₀ (by linarith)
    have h0 : 0 ≤ smallExcCount n := by unfold smallExcCount; positivity
    have : smallExcCount n ≤ smallExcCount n * (L n : ℝ) ^ 3 := le_mul_of_one_le_right h0 hL3
    linarith
  have hAff : smallAffBound n ≤ (n : ℝ) / (L n : ℝ) := by
    unfold smallAffBound K
    push_cast
    have h0 : (0 : ℝ) ≤ (n : ℝ) / (L n : ℝ) := by positivity
    have h100 : (100 : ℝ) * ((n : ℝ) / (10 ^ 6 * (L n : ℝ))) = (1 / 10000) * ((n : ℝ) / (L n : ℝ)) := by ring
    have h50 : (n : ℝ) / (50 * (L n : ℝ)) = (1 / 50) * ((n : ℝ) / (L n : ℝ)) := by ring
    linarith
  have hDel : smallDelBound n ≤ 10 ^ 6 * lam n * ((n : ℝ) / (L n : ℝ)) := by
    unfold smallDelBound K
    push_cast
    have h0 : (0 : ℝ) ≤ (n : ℝ) / (L n : ℝ) := by positivity
    have hsum : (n : ℝ) / (50 * log2 (2 * (n : ℝ))) + 4 * 100 * smallExcCount n ≤
        (n : ℝ) / (2 * (L n : ℝ)) := by
      have h50 : (n : ℝ) / (50 * (L n : ℝ)) = (1 / 50) * ((n : ℝ) / (L n : ℝ)) := by ring
      have h400 : 4 * 100 * ((n : ℝ) / (10 ^ 6 * (L n : ℝ))) = (4 / 10000) * ((n : ℝ) / (L n : ℝ)) := by ring
      have hhalf : (n : ℝ) / (2 * (L n : ℝ)) = (1 / 2) * ((n : ℝ) / (L n : ℝ)) := by ring
      linarith
    have hC : 10 ^ 6 * lam n * ((n : ℝ) / (50 * log2 (2 * (n : ℝ))) + 4 * 100 * smallExcCount n) ≤
        10 ^ 6 * lam n * ((n : ℝ) / (2 * (L n : ℝ))) :=
      mul_le_mul_of_nonneg_left hsum (by positivity)
    have hB : (n : ℝ) / (10 ^ 6 * (L n : ℝ)) ≤ 10 ^ 6 * lam n * ((n : ℝ) / (2 * (L n : ℝ))) := by
      have hhalf : (n : ℝ) / (2 * (L n : ℝ)) = (1 / 2) * ((n : ℝ) / (L n : ℝ)) := by ring
      have h106 : (n : ℝ) / (10 ^ 6 * (L n : ℝ)) = (1 / 10 ^ 6) * ((n : ℝ) / (L n : ℝ)) := by ring
      rw [hhalf, h106]
      have hc : (1 / 10 ^ 6 : ℝ) ≤ 10 ^ 6 * lam n * (1 / 2) := by linarith
      calc (1 / 10 ^ 6) * ((n : ℝ) / (L n : ℝ))
          ≤ (10 ^ 6 * lam n * (1 / 2)) * ((n : ℝ) / (L n : ℝ)) :=
            mul_le_mul_of_nonneg_right hc h0
        _ = 10 ^ 6 * lam n * ((1 / 2) * ((n : ℝ) / (L n : ℝ))) := by ring
    have hD : 10 ^ 6 * lam n * ((n : ℝ) / (2 * (L n : ℝ))) +
        10 ^ 6 * lam n * ((n : ℝ) / (2 * (L n : ℝ))) = 10 ^ 6 * lam n * ((n : ℝ) / (L n : ℝ)) := by ring
    linarith only [hexc, hB, hC, hD]
  have hCL : 4*C≤(L n:ℝ) := by
    have h1 : (Nat.ceil (max (4*C) 100):ℝ)≤(L n:ℝ) := by exact_mod_cast hLbig
    exact (le_max_left _ _).trans ((Nat.le_ceil _).trans h1)
  have hth : C*((n:ℝ)/(100*log2 (2*(n:ℝ)))) ≤ (n:ℝ)/4 := by
    have hmul := mul_le_mul_of_nonneg_left h1 (le_of_lt hC)
    have hcmp : C*((n:ℝ)/(100*(L n:ℝ))) ≤ (n:ℝ)/4 := by
      rw [show C*((n:ℝ)/(100*(L n:ℝ))) = C*(n:ℝ)/(100*(L n:ℝ)) by ring]
      apply (div_le_div_iff₀ (by positivity) (by norm_num : (0:ℝ)<4)).mpr
      nlinarith only [mul_le_mul_of_nonneg_right hCL hn_nn]
    exact hmul.trans hcmp
  have hdel : C*smallDelBound n ≤ (n:ℝ)/4 := by
    have hmul := mul_le_mul_of_nonneg_left hDel (le_of_lt hC)
    have hlt : 4*C*10^6*lam n < (L n:ℝ) := by simpa using hlamL
    have hcmp : C*(10^6*lam n*((n:ℝ)/(L n:ℝ))) ≤ (n:ℝ)/4 := by
      rw [show C*(10^6*lam n*((n:ℝ)/(L n:ℝ)))=C*10^6*lam n*(n:ℝ)/(L n:ℝ) by ring]
      apply (div_le_div_iff₀ hLpos (by norm_num : (0:ℝ)<4)).mpr
      nlinarith only [mul_le_mul_of_nonneg_right (le_of_lt hlt) hn_nn]
    exact hmul.trans hcmp
  refine ⟨hOk,?_⟩
  rw [mul_add,mul_add]
  linarith only [hL130,hth,hdel,hn_pos]

theorem eventually_piece_budget :
    ∀ᶠ n : ℕ in atTop, 5*augmentationBudget n+4*H n+2*(H n+1)+20≤D n := by
  filter_upwards [tendsto_L_atTop.eventually (eventually_ge_atTop (10^20))] with n hL
  have hH : H n≤10^6*(L n)^3 := by exact_mod_cast H_le_cube_of_L_ge (by omega : 10≤L n)
  have hL3 : 1≤(L n)^3 := Nat.one_le_pow _ _ (by omega)
  have hL2 : 10^12≤(L n)^2 := by
    have h := le_self_pow₀ (by omega : 1≤L n) (by decide : 2≠0)
    omega
  have h5 : 10^12*(L n)^3≤(L n)^5 := by
    calc 10^12*(L n)^3≤(L n)^2*(L n)^3 := Nat.mul_le_mul_right _ hL2
      _ = (L n)^5 := by ring
  unfold augmentationBudget M D s₀
  omega

#print axioms eventually_clean_loss
#print axioms eventually_piece_budget
end Erdos64Vivian
