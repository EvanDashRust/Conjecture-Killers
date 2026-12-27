import VivianCubicLowCutAlternative
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem threshold_gt_one (s : Nat) (hs : 1112 ≤ s) :
    (1 : ℝ) < (s : ℝ) / (100 * log2 (2 * (s : ℝ))) := by
  have hsR : (1112 : ℝ) ≤ (s : ℝ) := by exact_mod_cast hs
  have hsPos : 0 < (s : ℝ) := by linarith
  have hlog2pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hhalf : (1/2 : ℝ) ≤ Real.log 2 := by
    have h := Real.log_le_sub_one_of_pos (by norm_num : 0 < (2 : ℝ)⁻¹)
    rw [Real.log_inv] at h
    norm_num at h ⊢
    linarith
  have hp : (2224 : Nat)^100 < 2^1112 := by decide
  have hpR : (2224 : ℝ)^100 < (2 : ℝ)^1112 := by
    exact_mod_cast hp
  have hbase := Real.log_lt_log (pow_pos (by norm_num : (0 : ℝ) < 2224) 100) hpR
  rw [Real.log_pow,Real.log_pow] at hbase
  have hbase' : 100 * Real.log 2224 < 1112 * Real.log 2 := by
    norm_num at hbase
    linarith
  have hlogmul : Real.log (2*(s : ℝ)) =
      Real.log 2224 + Real.log ((s : ℝ)/1112) := by
    rw [← Real.log_mul (by norm_num : (2224 : ℝ) ≠ 0) (by positivity : (s : ℝ)/1112 ≠ 0)]
    congr 1 <;> ring
  have hlogle := Real.log_le_sub_one_of_pos (by positivity : 0 < (s : ℝ)/1112)
  have hm : (100/1112 : ℝ) ≤ Real.log 2 := by
    have hnum : (100/1112 : ℝ) ≤ 1/2 := by norm_num
    exact hnum.trans hhalf
  have hmul := mul_le_mul_of_nonneg_right hm (sub_nonneg.mpr hsR)
  have hfinal : 100 * Real.log (2*(s : ℝ)) < (s : ℝ)*Real.log 2 := calc
    100 * Real.log (2*(s : ℝ)) =
        100 * Real.log 2224 + 100 * Real.log ((s : ℝ)/1112) := by rw [hlogmul]; ring
    _ ≤ 100 * Real.log 2224 + (100/1112 : ℝ)*((s : ℝ)-1112) := by linarith
    _ < 1112 * Real.log 2 + (100/1112 : ℝ)*((s : ℝ)-1112) :=
      by linarith only [hbase']
    _ ≤ 1112 * Real.log 2 + Real.log 2*((s : ℝ)-1112) := by linarith only [hmul]
    _ = (s : ℝ)*Real.log 2 := by ring
  have hd : 100 * Real.log (2*(s : ℝ))/Real.log 2 < (s : ℝ) :=
    (div_lt_iff₀ hlog2pos).mpr hfinal
  have hpos : 0 < 100 * log2 (2*(s : ℝ)) := mul_pos (by norm_num) (log2_pos (by linarith))
  apply (lt_div_iff₀ hpos).mpr
  unfold log2
  convert hd using 1 <;> ring


/-- One-cut shores within a strictly larger minimal core have order at
most 1111, reducing the doubled counterexample bound to 2222. -/
theorem minimal_cubic_one_shore_order (G : SimpleGraph V) (W C : Finset V)
    (hW : MinimalCore G W) (hc : ∀v,G.degree v=3) (hC : SmallShore G W C)
    (hproper : C.card<W.card) (hcut : (orientedCut G C).card<2) :
    C.card≤1111 := by
  by_contra h
  have hthreshold := threshold_gt_one C.card (by omega)
  have hpos := smallShore_card_ge_three G hC
  have hmin := minimal_shore_strict_threshold G W C hW (Finset.card_pos.mp (by omega)) hproper (fun v _=>hc v)
  have hcutR : ((orientedCut G C).card:ℝ)≤1 := by exact_mod_cast (by omega : (orientedCut G C).card≤1)
  linarith

#print axioms threshold_gt_one
#print axioms minimal_cubic_one_shore_order
end VivianPortFlow
