import VivianPhysicalStems
import VivianFiveExits
import TheoremC.Linkage

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

-- The pruning arithmetic is adapted from Fangtang, TheoremC.Linkage,
-- five_branch_linkage and linkage_augment_step (tag eg-large-girth-v1.0).
theorem reservoir_forward_pruning (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W) (hX : (X.card:ℝ) ≤ (L W.card:ℝ)^40) :
    let P₀ := RS.allVerts ∪ X
    (P₀.card:ℝ) ≤ (L W.card:ℝ)^150 ∧
    ∃ R : Finset V, R ⊆ pruneE G W P₀ ∧
      (∀ A ⊆ R, s₀ ≤ A.card → A.card ≤ M W.card → K < (extN G R A).card) ∧
      (((pruneE G W P₀ \ R).card:ℝ) ≤ smallDelBound W.card) := by
  let P₀ := RS.allVerts ∪ X
  have hP0_cardR : (P₀.card : ℝ) ≤ (tRes W.card : ℝ) * (B W.card : ℝ) + (L W.card : ℝ) ^ 40 := by
    have hall_le : RS.allVerts.card ≤ tRes W.card * B W.card := by
      calc RS.allVerts.card ≤ ∑ i : Fin (tRes W.card), (RS.res i).verts.card := Finset.card_biUnion_le
        _ = ∑ _i : Fin (tRes W.card), B W.card := Finset.sum_congr rfl (fun i _ => (RS.res i).card_eq)
        _ = tRes W.card * B W.card := by simp
    have hu : P₀.card ≤ RS.allVerts.card + X.card := Finset.card_union_le _ _
    have huR : (P₀.card : ℝ) ≤ (RS.allVerts.card : ℝ) + (X.card : ℝ) := by exact_mod_cast hu
    have hallR : (RS.allVerts.card : ℝ) ≤ (tRes W.card : ℝ) * (B W.card : ℝ) := by exact_mod_cast hall_le
    linarith only [huR, hallR, hX]
  have hP0_le150 : (P₀.card : ℝ) ≤ (L W.card : ℝ) ^ 150 := by
    have h1 : (P₀.card : ℝ) ≤ (L W.card : ℝ) ^ 130 := by
      have hα := α_pos W.card
      have hnonneg : 0 ≤ (tRes W.card : ℝ) * (B W.card : ℝ) + (L W.card : ℝ) ^ 40 := by positivity
      have h1le : (1 : ℝ) ≤ 1 + 2 / α W.card := by
        have : 0 < 2 / α W.card := div_pos (by norm_num) hα; linarith
      have hmul := mul_le_mul_of_nonneg_right h1le hnonneg
      linarith only [hP0_cardR, hmul, hOk.Q_bound]
    have hL1 : (1 : ℝ) ≤ (L W.card : ℝ) := by have := hOk.L_ge; exact_mod_cast (by omega : 1 ≤ L W.card)
    exact le_trans h1 (pow_le_pow_right₀ hL1 (by decide))
  set E₀ := pruneE G W P₀
  set Q := W \ E₀
  have hE₀_spec := pruneE_spec G W P₀ hW hOk hP0_le150
  have hE₀_subW : E₀ ⊆ W := pruneE_subset_W G W P₀ hW hOk hP0_le150
  have hQ_le : (Q.card : ℝ) ≤ (L W.card : ℝ) ^ 130 := by
    have hQcard : Q.card = W.card - E₀.card := Finset.card_sdiff_of_subset hE₀_subW
    have hQ1 : (Q.card : ℝ) ≤ (P₀.card : ℝ) + 2 * (P₀.card : ℝ) / α W.card := by
      rw [hQcard]; exact hE₀_spec.2.1
    have hring : (P₀.card : ℝ) + 2 * (P₀.card : ℝ) / α W.card = (1 + 2 / α W.card) * (P₀.card : ℝ) := by ring
    have hpos : 0 ≤ 1 + 2 / α W.card := by have := α_pos W.card; positivity
    have hmul := mul_le_mul_of_nonneg_left hP0_cardR hpos
    linarith only [hQ1, hring, hmul, hOk.Q_bound]
  obtain ⟨R,hR,hExp,hDel,_⟩ := small_set_lemma G hW hOk (Q:=Q) Finset.sdiff_subset hQ_le
  have heq : W \ Q = E₀ := by
    ext v
    simp only [Q,Finset.mem_sdiff]
    constructor
    · rintro ⟨hw,hn⟩
      by_contra he
      exact hn ⟨hw,he⟩
    · intro hv
      exact ⟨hE₀_subW hv,fun h=>h.2 hv⟩
  rw [heq] at hR hDel
  exact ⟨hP0_le150,R,hR,hExp,hDel⟩

theorem reservoir_backward_pruning (G : SimpleGraph V) {W : Finset V}
    (hOk : ParamsOk W.card) (RS : ReservoirSystem G W) (j : Fin (tRes W.card)) :
    let P := (Finset.univ.erase j).biUnion (fun i => (RS.res i).verts)
    (P.card:ℝ) ≤ (L W.card:ℝ)^150 ∧
    (B W.card:ℝ)/2 ≤ (((RS.res j).verts ∩ pruneE G W P).card:ℝ) := by
  let P := (Finset.univ.erase j).biUnion (fun i => (RS.res i).verts)
  have h1 : P.card ≤ (L W.card) ^ 150 := by
    calc P.card ≤ ∑ i ∈ Finset.univ.erase j, ((RS.res i).verts).card := Finset.card_biUnion_le
      _ = ∑ _i ∈ Finset.univ.erase j, B W.card := Finset.sum_congr rfl (fun i _ => (RS.res i).card_eq)
      _ ≤ tRes W.card * B W.card := by
        rw [Finset.sum_const,smul_eq_mul]
        exact Nat.mul_le_mul_right _ (by
          rw [Finset.card_erase_of_mem (Finset.mem_univ _),Finset.card_univ,Fintype.card_fin]
          exact Nat.sub_le _ _)
      _ ≤ m₀ W.card * B W.card := Nat.mul_le_mul_right _ (le_of_lt hOk.tRes_lt_m0)
      _ = (L W.card)^50 * (L W.card)^100 := rfl
      _ = (L W.card)^150 := by rw [←pow_add]
  refine ⟨by exact_mod_cast h1,?_⟩
  have h2 : (B W.card:ℝ) ≤ 2 * (((RS.res j).verts ∩ pruneE G W P).card:ℝ) := by
    exact_mod_cast RS.half_in_pruneE j
  linarith

#print axioms reservoir_forward_pruning
#print axioms reservoir_backward_pruning
end Erdos64Vivian
