import VivianSharpIncidence263
import VivianTruncatedPocket262
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Vivian262
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem subtype_adj_count (G : SimpleGraph V) (H L : Finset V) (v : L) :
    middleInc (fun a:H=>fun b:L=>G.Adj a.val b.val) v=dIn G H v.val := by
  classical
  rw [middleInc_eq_card]
  unfold dIn
  apply Finset.card_bij (fun a _=>a.val)
  · intro a ha
    exact Finset.mem_filter.mpr ⟨a.property,G.adj_symm ((Finset.mem_filter.mp ha).2)⟩
  · intro a ha b hb he
    exact Subtype.ext he
  · intro a ha
    obtain ⟨ha,hr⟩ := Finset.mem_filter.mp ha
    exact ⟨⟨a,ha⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hr.symm⟩,rfl⟩

/-- Every physical collection of vertices with at least two contacts
into a proper branch set has at most 2|H|-3 members in an order-minimum
counterexample. No bound on the middle vertices' degree. -/
theorem minimum_physical_shared_bound (G : SimpleGraph V) (H L : Finset V)
    (hsep : Disjoint H L) (hsmall : H.card<Fintype.card V)
    (hL : ∀v∈L,2≤dIn G H v)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) :
    L.card≤2*H.card-3 := by
  classical
  let RR : H→L→Prop := fun a b=>G.Adj a.val b.val
  by_cases hn : L.Nonempty
  · obtain ⟨v,hv⟩ := hn
    have hA : 2≤H.card := by
      have hh := hL v hv
      unfold dIn at hh
      exact hh.trans (Finset.card_filter_le _ _)
    have hmid : ∀b:L,2≤middleInc RR b := by
      intro b
      rw [show middleInc RR b=dIn G H b.val from subtype_adj_count G H L b]
      exact hL b.val b.property
    have h := minimum_shared_count_bound RR G
      (⟨Subtype.val,Subtype.val_injective⟩ : H↪V)
      (⟨Subtype.val,Subtype.val_injective⟩ : L↪V)
      (fun a b he=>by change a.val=b.val at he; exact Finset.disjoint_left.mp hsep a.property (he.symm ▸ b.property))
      (fun _ _ h=>h) (by simpa using hsmall) hNo hMin (by simpa using hA)
    have hEq : (Finset.univ.filter (fun b:L=>2≤middleInc RR b))=Finset.univ := by
      ext b
      simp [hmid b]
    rw [hEq,Finset.card_univ,Fintype.card_coe,Fintype.card_coe] at h
    exact h
  · simp [Finset.not_nonempty_iff_eq_empty.mp hn]

/-- Weighted 3-shared incidence bound on actual physical sets.
Extra host edges within or outside either set are irrelevant. -/
theorem minimum_physical_weighted_bound (G : SimpleGraph V) (H L : Finset V)
    (hsep : Disjoint H L) (hsmall : H.card<Fintype.card V)
    (hcap : ∀v∈L,dIn G H v≤3) (hH : 3≤H.card)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) :
    (∑v∈L,(dIn G H v-1))≤3*H.card-6 := by
  classical
  let RR : H→L→Prop := fun a b=>G.Adj a.val b.val
  have hmidd : ∀b:L,middleInc RR b≤3 := by
    intro b
    rw [show middleInc RR b=dIn G H b.val from subtype_adj_count G H L b]
    exact hcap b.val b.property
  have h := minimum_weighted_shared_bound RR G
    (⟨Subtype.val,Subtype.val_injective⟩ : H↪V)
    (⟨Subtype.val,Subtype.val_injective⟩ : L↪V)
    (fun a b he=>by change a.val=b.val at he; exact Finset.disjoint_left.mp hsep a.property (he.symm ▸ b.property))
    (fun _ _ h=>h) (by simpa using hsmall) hNo hMin hmidd (by simpa using hH)
  have hEq : (∑b:L,(middleInc RR b-1))=(∑b∈L,(dIn G H b-1)) := by
    calc _ = ∑b:L,(dIn G H b.val-1) := Finset.sum_congr rfl (fun b _=>by rw [show middleInc RR b=dIn G H b.val from subtype_adj_count G H L b])
      _ = _ := by
        change (∑b∈(Finset.univ : Finset L),(dIn G H b.val-1))=_
        rw [Finset.univ_eq_attach]
        exact Finset.sum_attach L (fun b:V=> (dIn G H b-1 : Nat))
  rw [hEq,Fintype.card_coe] at h
  exact h

#print axioms minimum_physical_shared_bound
#print axioms minimum_physical_weighted_bound
end VivianPortFlow
