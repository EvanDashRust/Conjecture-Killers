import AstraLinearPocket
import VivianHall266
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow Vivian266
open scoped Classical
set_option maxHeartbeats 1600000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Count the two units of shortfall at a row using its retained degree
and its true deficit in the full graph. This works without minimum degree. -/
theorem contactBudget (G : SimpleGraph V) (S T : Finset V) (sep : Disjoint S T)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    2*T.card ≤ cross G T (univ \ S) + bDef G univ + 2*(S.card-1) := by
  let p (v : V) := min 2 (dIn G S v - 1)
  let L := T.filter (fun v => 1 ≤ dIn G S v)
  have z : (∑ v ∈ T, p v) = ∑ v ∈ L, p v := by
    symm
    apply sum_filter_of_ne
    intro x _ h
    unfold p at h
    omega
  have cost : (∑ v ∈ T, p v) ≤ 2*(S.card-1) := by
    rw [z]
    exact physicalCapacity G S L (sep.mono_right (filter_subset _ _))
      (fun b hb => (mem_filter.mp hb).2) hNo hMin
  have miss : (∑ v ∈ T, (3 - dIn G univ v)) ≤ bDef G univ :=
    sum_le_sum_of_subset (subset_univ _)
  have pay : (∑ _v ∈ T, 2) ≤
      ∑ v ∈ T, (dIn G (univ \ S) v + (3-dIn G univ v) + p v) := by
    apply sum_le_sum
    intro v _
    unfold p
    have := dIn_partition G (subset_univ S) v
    omega
  rw [sum_add_distrib,sum_add_distrib,sum_const,smul_eq_mul] at pay
  unfold cross
  omega

theorem cutQuota (G : SimpleGraph V) (q : V → ℕ) (q2 : ∀ v, q v ≤ 2)
    (qd : ∀ v, q v ≤ G.degree v)
    (budget : bDef G univ + (∑ v, (2-q v)) ≤ 2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (S T : Finset V) (sep : Disjoint S T) :
    (∑ v ∈ T, q v) ≤ (∑ v ∈ S, q v) + cross G T (univ \ S) := by
  by_cases h : S.Nonempty
  · have eq : (∑ v ∈ S, q v) + (∑ v ∈ S, (2-q v)) = 2*S.card := by
      rw [←sum_add_distrib]
      calc
        _ = ∑ _v ∈ S, 2 := sum_congr rfl (fun v _ => Nat.add_sub_of_le (q2 v))
        _ = _ := by simp [Nat.mul_comm]
    have pay : (∑ v ∈ S, (2-q v)) ≤ ∑ v, (2-q v) :=
      sum_le_sum_of_subset (subset_univ _)
    have le : (∑ v ∈ T, q v) ≤ ∑ _v ∈ T, 2 := sum_le_sum (fun v _ => q2 v)
    rw [sum_const,smul_eq_mul] at le
    have := card_pos.mpr h
    have cost := contactBudget G S T sep hNo hMin
    omega
  · rw [not_nonempty_iff_eq_empty.mp h,sdiff_empty,sum_empty,zero_add]
    apply sum_le_sum
    intro v _
    unfold dIn
    rw [← SimpleGraph.neighborFinset_eq_filter, G.card_neighborFinset_eq_degree]
    exact qd v

omit [Fintype V] in
theorem crossSplit (G : SimpleGraph V) (S T U : Finset V) (h : T ⊆ S) :
    cross G (S \ T) U + cross G T U = cross G S U := sum_sdiff h

theorem crossOverlap (G : SimpleGraph V) (X Y : Finset V) :
    cross G (X \ Y) (univ \ (Y \ X)) ≤ cross G X (univ \ Y) := by
  let I := X ∩ Y
  have e1 : X \ I = X \ Y := by ext; simp [I]
  have e2 : (univ \ (Y \ X)) \ I = univ \ Y := by ext; simp [I]; tauto
  have p := crossSplit G X I (univ \ Y) inter_subset_left
  rw [e1] at p
  have h : I ⊆ univ \ (Y \ X) := by
    intro x hx
    exact mem_sdiff.mpr ⟨mem_univ _,fun hn => (mem_sdiff.mp hn).2 (mem_inter.mp hx).1⟩
  have r := crossSplit G (univ \ (Y \ X)) I (X \ Y) h
  rw [e2,cross_comm G (univ \ Y),cross_comm G (univ \ (Y \ X))] at r
  have l : cross G I (X \ Y) ≤ cross G I (univ \ Y) := by
    apply sum_le_sum
    intro x _
    exact dIn_le G (sdiff_subset_sdiff (subset_univ _) (Subset.refl _)) _
  omega

theorem quotaAllCuts (G : SimpleGraph V) (q : V → ℕ) (q2 : ∀ v, q v ≤ 2)
    (qd : ∀ v, q v ≤ G.degree v)
    (budget : bDef G univ + (∑ v, (2-q v)) ≤ 2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) (X Y : Finset V) :
    (∑ v ∈ X, q v) ≤ (∑ v ∈ Y, q v) + cross G X (univ \ Y) := by
  have sep : Disjoint (Y \ X) (X \ Y) :=
    disjoint_left.mpr fun _ hy hx => (mem_sdiff.mp hy).2 (mem_sdiff.mp hx).1
  have cut := cutQuota G q q2 qd budget hNo hMin (Y \ X) (X \ Y) sep
  have hx := sum_sdiff (f:=q) (show X ∩ Y ⊆ X from inter_subset_left)
  have hy := sum_sdiff (f:=q) (show X ∩ Y ⊆ Y from inter_subset_right)
  rw [show X \ (X ∩ Y) = X \ Y by ext; simp] at hx
  rw [show Y \ (X ∩ Y) = Y \ X by ext; simp] at hy
  have := crossOverlap G X Y
  omega

#print axioms quotaAllCuts
end Erdos64.BinaryIncidence
