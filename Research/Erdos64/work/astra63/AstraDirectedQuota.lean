import AstraFactorHall
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow Vivian266
open scoped Classical
set_option maxHeartbeats 1600000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Distinct outgoing choices and distinct incoming rejections are
both realized on real edges. A rejected arc cannot be chosen. -/
theorem separateChoices (G : SimpleGraph V) (q : V → ℕ) (qd : ∀ v, q v ≤ G.degree v)
    (cuts : ∀ X Y : Finset V,
     (∑ v ∈ X, q v) ≤ (∑ v ∈ Y,q v) + cross G X (univ \ Y)) :
    ∃ A B : V → Finset V,
      (∀ v, (A v).card = q v) ∧ (∀ v, (B v).card = G.degree v-q v) ∧
      (∀ v w, w ∈ A v → G.Adj v w) ∧ (∀ v w, w ∈ B v → G.Adj v w) ∧
      ∀ v w, w ∈ A v → v ∉ B w := by
  classical
  obtain ⟨f,hf,mem⟩ := claimArcs G q qd cuts
  let x (v : V) (i : Fin (q v)) : Slot (sideQuota G q) := ⟨.inl v,i⟩
  let y (v : V) (i : Fin (G.degree v-q v)) : Slot (sideQuota G q) := ⟨.inr v,i⟩
  let a (v : V) (i : Fin (q v)) := (f (x v i)).2
  let b (v : V) (i : Fin (G.degree v-q v)) := (f (y v i)).1
  have hx (v : V) (i : Fin (q v)) : f (x v i) = (v,a v i) ∧ G.Adj v (a v i) := by
    have h := mem (x v i)
    change f (x v i) ∈ boxes G {v} univ at h
    simp only [boxes,mem_filter,mem_product,mem_singleton,mem_univ,and_true] at h
    exact ⟨Prod.ext h.1 rfl,by have t := h.2; rw [h.1] at t; exact t⟩
  have hy (v : V) (i : Fin (G.degree v-q v)) : f (y v i) = (b v i,v) ∧ G.Adj v (b v i) := by
    have h := mem (y v i)
    change f (y v i) ∈ boxes G univ {v} at h
    simp only [boxes,mem_filter,mem_product,mem_singleton,mem_univ,true_and] at h
    exact ⟨Prod.ext rfl h.1,by have t := h.2.symm; rw [h.1] at t; exact t⟩
  refine ⟨fun v => univ.image (a v),fun v => univ.image (b v),?_,?_,?_,?_,?_⟩
  · intro v
    have inj : Function.Injective (a v) := by
      intro i j e
      have same : x v i = x v j := hf (by rw [(hx v i).1,(hx v j).1,e])
      exact eq_of_heq (Sigma.mk.inj same).2
    rw [card_image_of_injective _ inj,card_univ,Fintype.card_fin]
  · intro v
    have inj : Function.Injective (b v) := by
      intro i j e
      have same : y v i = y v j := hf (by rw [(hy v i).1,(hy v j).1,e])
      exact eq_of_heq (Sigma.mk.inj same).2
    rw [card_image_of_injective _ inj,card_univ,Fintype.card_fin]
  · intro v w hw
    obtain ⟨i,_,rfl⟩ := mem_image.mp hw
    exact (hx v i).2
  · intro v w hw
    obtain ⟨i,_,rfl⟩ := mem_image.mp hw
    exact (hy v i).2
  · intro v w ha hb
    obtain ⟨i,_,hi⟩ := mem_image.mp ha
    obtain ⟨j,_,hj⟩ := mem_image.mp hb
    have same : x v i = y w j := hf (by rw [(hx v i).1,(hy w j).1,hi,hj])
    have bad : (Sum.inl v : V ⊕ V) = Sum.inr w := congrArg Sigma.fst same
    contradiction

theorem directedQuota (G : SimpleGraph V) (q : V → ℕ) (q2 : ∀ v, q v ≤ 2)
    (qd : ∀ v, q v ≤ G.degree v)
    (budget : bDef G univ + (∑ v, (2-q v)) ≤ 2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    ∃ A : V → Finset V, (∀ v w, w ∈ A v → G.Adj v w) ∧
      (∀ v, (A v).card = q v) ∧ ∀ v, (univ.filter (fun w => v ∈ A w)).card = q v := by
  obtain ⟨A,B,out,skip,adj,rev,sep⟩ :=
    separateChoices G q qd (quotaAllCuts G q q2 qd budget hNo hMin)
  let C (v : V) := univ.filter (fun w => v ∈ A w)
  have up (v : V) : (C v).card ≤ q v := by
    have dis : Disjoint (C v) (B v) := Finset.disjoint_left.mpr
      fun w h => sep w v (mem_filter.mp h).2
    have sub : C v ∪ B v ⊆ G.neighborFinset v := by
      intro w hw
      rw [G.mem_neighborFinset]
      rcases mem_union.mp hw with h|h
      · exact (adj _ _ (mem_filter.mp h).2).symm
      · exact rev _ _ h
    have le := card_le_card sub
    rw [card_union_of_disjoint dis,G.card_neighborFinset_eq_degree,skip] at le
    omega
  have total : (∑ v, (C v).card) = ∑ v, q v := by
    calc
      _ = ∑ v, ∑ w, if v ∈ A w then 1 else (0:ℕ) := by
        apply sum_congr rfl
        intro v _
        exact card_filter _ _
      _ = ∑ w, ∑ v, if v ∈ A w then 1 else (0:ℕ) := sum_comm
      _ = _ := by
        apply sum_congr rfl
        intro w _
        rw [←card_filter]
        have eq : univ.filter (fun v => v ∈ A w) = A w := by ext; simp
        rw [eq,out]
  refine ⟨A,adj,out,?_⟩
  intro v
  exact (up v).antisymm (by
    by_contra! lt
    have strict : (∑ x, (C x).card) < ∑ x, q x := sum_lt_sum
      (fun x _ => up x) ⟨v,mem_univ _,lt⟩
    omega)

#print axioms directedQuota
end Erdos64.BinaryIncidence
