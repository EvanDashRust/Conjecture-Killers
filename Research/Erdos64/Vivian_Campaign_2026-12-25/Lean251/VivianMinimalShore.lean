import TheoremC.Extraction
import VivianCutCycle

set_option maxRecDepth 20000
set_option exponentiation.threshold 10000

namespace Erdos64Vivian
open Finset SimpleGraph
open TheoremC
open scoped Classical BigOperators
variable {V : Type*} [Fintype V] [DecidableEq V]

lemma internal_card_eq_sum_degIn (G : SimpleGraph V) (S : Finset V) :
    (internalArcs G S).card = ∑ u ∈ S, degIn G S u := by
  classical
  have hmap : Set.MapsTo Prod.fst (↑(internalArcs G S) : Set (V×V)) (↑S : Set V) := by
    intro e he
    exact (Finset.mem_product.mp (Finset.mem_filter.mp (Finset.mem_coe.mp he)).1).1
  rw [Finset.card_eq_sum_card_fiberwise hmap]
  apply Finset.sum_congr rfl
  intro u hu
  have heq : ((internalArcs G S).filter (fun e => e.1 = u)) =
      ({u} : Finset V).product (S.filter (fun v => G.Adj u v)) := by
    ext e
    obtain ⟨a,b⟩ := e
    simp only [internalArcs,Finset.product_eq_sprod,Finset.mem_filter,Finset.mem_product,
      Finset.mem_singleton]
    constructor
    · intro h
      have hb : b ∈ S := h.1.1.2
      have hab : G.Adj a b := h.1.2
      have hau : a=u := h.2
      subst a
      exact ⟨rfl,hb,hab⟩
    · rintro ⟨rfl,hb,hab⟩
      exact ⟨⟨⟨hu,hb⟩,hab⟩,rfl⟩
  rw [heq,Finset.product_eq_sprod,Finset.card_product,Finset.card_singleton,one_mul]
  rfl

/-- Exact equality between Fangtang's truncated-degree deficit and the
physical host edge cut for a full degree-three shore. -/
theorem full_cubic_deficit_eq_cut (G : SimpleGraph V) (S : Finset V)
    (hdeg : ∀ v ∈ S, G.degree v = 3) :
    deficit G S = (orientedCut G S).card := by
  have hTr : truncSum G S = (internalArcs G S).card := by
    rw [internal_card_eq_sum_degIn]
    unfold truncSum
    apply Finset.sum_congr rfl
    intro v hv
    have hle := degIn_mono G (Finset.subset_univ S) v
    rw [degIn_univ,hdeg v hv] at hle
    exact min_eq_right hle
  have hOut : (outgoingArcs G S).card = 3*S.card := by
    rw [outgoing_card_eq_sum,Finset.sum_congr rfl hdeg]
    simp [Nat.mul_comm]
  have hsplit := outgoing_partition G S
  have hsum := truncSum_add_deficit G S
  omega

/-- A genuinely smaller full-cubic shore cannot qualify as the minimum
truncated-degree core; its physical cut strictly exceeds the threshold. -/
theorem minimal_shore_strict_threshold (G : SimpleGraph V) (W S : Finset V)
    (hW : MinimalCore G W) (hs : S.Nonempty) (hlt : S.card < W.card)
    (hdeg : ∀ v ∈ S, G.degree v = 3) :
    (S.card : ℝ) / (100 * log2 (2 * (S.card : ℝ))) < ((orientedCut G S).card : ℝ) := by
  by_contra hn
  have hqual : Qualifies G S := by
    refine ⟨hs,?_⟩
    rw [full_cubic_deficit_eq_cut G S hdeg]
    exact le_of_not_gt hn
  exact (not_le.mpr hlt) (hW.minimal S hqual)

/-- Exact numeric threshold f(s)>4 from s=5355 onward. The comparison of
large natural powers is kernel-reduced with decide, not native_decide. -/
theorem threshold_gt_four (s : Nat) (hs : 5355 ≤ s) :
    (4 : ℝ) < (s : ℝ) / (100 * log2 (2 * (s : ℝ))) := by
  have hsR : (5355 : ℝ) ≤ (s : ℝ) := by exact_mod_cast hs
  have hsPos : 0 < (s : ℝ) := by linarith
  have hlog2pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hhalf : (1/2 : ℝ) ≤ Real.log 2 := by
    have h := Real.log_le_sub_one_of_pos (by norm_num : 0 < (2 : ℝ)⁻¹)
    rw [Real.log_inv] at h
    norm_num at h ⊢
    linarith
  have hp : (10710 : Nat)^80 < 2^1071 := by decide
  have hpR : (10710 : ℝ)^80 < (2 : ℝ)^1071 := by
    exact_mod_cast hp
  have hbase := Real.log_lt_log (pow_pos (by norm_num : (0 : ℝ) < 10710) 80) hpR
  rw [Real.log_pow,Real.log_pow] at hbase
  have hbase' : 400 * Real.log 10710 < 5355 * Real.log 2 := by
    norm_num at hbase
    linarith
  have hlogmul : Real.log (2*(s : ℝ)) =
      Real.log 10710 + Real.log ((s : ℝ)/5355) := by
    rw [← Real.log_mul (by norm_num : (10710 : ℝ) ≠ 0) (by positivity : (s : ℝ)/5355 ≠ 0)]
    congr 1 <;> ring
  have hlogle := Real.log_le_sub_one_of_pos (by positivity : 0 < (s : ℝ)/5355)
  have hm : (400/5355 : ℝ) ≤ Real.log 2 := by
    have hnum : (400/5355 : ℝ) ≤ 1/2 := by norm_num
    exact hnum.trans hhalf
  have hmul := mul_le_mul_of_nonneg_right hm (sub_nonneg.mpr hsR)
  have hfinal : 400 * Real.log (2*(s : ℝ)) < (s : ℝ)*Real.log 2 := calc
    400 * Real.log (2*(s : ℝ)) =
        400 * Real.log 10710 + 400 * Real.log ((s : ℝ)/5355) := by rw [hlogmul]; ring
    _ ≤ 400 * Real.log 10710 + (400/5355 : ℝ)*((s : ℝ)-5355) := by linarith
    _ < 5355 * Real.log 2 + (400/5355 : ℝ)*((s : ℝ)-5355) :=
      by linarith only [hbase']
    _ ≤ 5355 * Real.log 2 + Real.log 2*((s : ℝ)-5355) := by linarith only [hmul]
    _ = (s : ℝ)*Real.log 2 := by ring
  have hd : 400 * Real.log (2*(s : ℝ))/Real.log 2 < (s : ℝ) :=
    (div_lt_iff₀ hlog2pos).mpr hfinal
  have hpos : 0 < 100 * log2 (2*(s : ℝ)) := mul_pos (by norm_num) (log2_pos (by linarith))
  apply (lt_div_iff₀ hpos).mpr
  unfold log2
  convert hd using 1 <;> ring

/-- The full-cubic shore bound used in Pass 249/250, now in the external
formalization's exact definition of MinimalCore. -/
theorem minimal_full_cubic_four_shore_order
    (G : SimpleGraph V) (W S : Finset V) (hW : MinimalCore G W)
    (hsn : S.Nonempty) (hlt : S.card<W.card)
    (hdeg : ∀ v ∈ S, G.degree v=3)
    (hcut : (orientedCut G S).card ≤ 4) :
    S.card ≤ 5354 := by
  by_contra hn
  have hs : 5355 ≤ S.card := by omega
  have ht := threshold_gt_four S.card hs
  have hmin := minimal_shore_strict_threshold G W S hW hsn hlt hdeg
  have hc : ((orientedCut G S).card : ℝ) ≤ 4 := by exact_mod_cast hcut
  linarith

/-- Combined actual end-to-end failed-round shore certificate (the
connectedness of S and its physical position are managed by linkage). -/
theorem minimal_cubic_failed_round_certificate
    (G : SimpleGraph V) (W A : Finset V) (hW : MinimalCore G W)
    (hs : 3 ≤ A.card) (hsmall : (A ∪ absorb G A).card < W.card)
    (hdeg : ∀ v ∈ A ∪ absorb G A, G.degree v=3)
    (hboundary : (vertexBoundary G A).card ≤ 4) :
    (A ∪ absorb G A).card ≤ 5354 ∧
    (orientedCut G (A ∪ absorb G A)).card ≤ 4 ∧
    ∃ (v : ↥(↑(A ∪ absorb G A) : Set V))
      (c : (G.induce (↑(A ∪ absorb G A) : Set V)).Walk v v), c.IsCycle := by
  have hpos : 0 < A.card := by omega
  have hne : (A ∪ absorb G A).Nonempty :=
    (Finset.card_pos.mp hpos).mono Finset.subset_union_left
  have hdegAbs : ∀ v ∈ absorb G A, G.degree v≤3 :=
    fun v hv => le_of_eq (hdeg v (Finset.mem_union_right _ hv))
  have hcut := le_trans (absorb_boundary_card G A hdegAbs) hboundary
  exact ⟨minimal_full_cubic_four_shore_order G W _ hW hne hsmall hdeg hcut,
    hcut,cubic_small_vertex_cut_has_cycle G A hs hdeg hboundary⟩

#print axioms full_cubic_deficit_eq_cut
#print axioms minimal_shore_strict_threshold
#print axioms threshold_gt_four
#print axioms minimal_full_cubic_four_shore_order
#print axioms minimal_cubic_failed_round_certificate

end Erdos64Vivian
