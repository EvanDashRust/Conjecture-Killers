import AstraDirectedQuota
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow Vivian266
open scoped Classical
set_option maxHeartbeats 1600000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Twice the desired weight is a symmetric natural number in {0,1,2}.
Equality of incoming and outgoing quotas gives the weighted degree. -/
def HalfDegree (G : SimpleGraph V) (q : V → ℕ) (w : V → V → ℕ) : Prop :=
  (∀ x y, w x y = w y x) ∧ (∀ x y, w x y ≤ 2) ∧
  (∀ x y, 0 < w x y → G.Adj x y) ∧ ∀ x, (∑ y, w x y) = 2*q x

theorem halfDegree (G : SimpleGraph V) (q : V → ℕ) (q2 : ∀ v, q v ≤ 2)
    (qd : ∀ v, q v ≤ G.degree v)
    (budget : bDef G univ + (∑ v, (2-q v)) ≤ 2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    ∃ w, HalfDegree G q w := by
  obtain ⟨A,adj,out,inc⟩ := directedQuota G q q2 qd budget hNo hMin
  refine ⟨fun x y => (if y ∈ A x then 1 else 0) + (if x ∈ A y then 1 else 0),
    fun x y => add_comm _ _,?_,?_,?_⟩
  · intro x y
    by_cases a : y ∈ A x <;> by_cases b : x ∈ A y <;> simp [a,b]
  · intro x y h
    by_contra no
    have hx : y ∉ A x := fun he => no (adj _ _ he)
    have hy : x ∉ A y := fun he => no (adj _ _ he).symm
    simp [hx, hy] at h
  · intro x
    rw [sum_add_distrib,←card_filter,←card_filter,inc]
    have eq : univ.filter (fun v => v ∈ A x) = A x := by ext; simp
    rw [eq,out,two_mul]

theorem hostHalf (G : SimpleGraph V) (hd : ∀ v, 3 ≤ G.degree v)
    (q : V → ℕ) (q2 : ∀ v, q v ≤ 2) (budget : (∑ v, (2-q v)) ≤ 2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    ∃ w, HalfDegree G q w := by
  have zero : bDef G univ = 0 := by
    apply sum_eq_zero
    intro v _
    apply Nat.sub_eq_zero_of_le
    unfold dIn
    rw [←SimpleGraph.neighborFinset_eq_filter,G.card_neighborFinset_eq_degree]
    exact hd v
  exact halfDegree G q q2 (fun v => (q2 v).trans ((by decide : 2 ≤ 3).trans (hd v)))
    (by rw [zero,zero_add]; exact budget) hNo hMin

theorem removeAnyVertex (G : SimpleGraph V) (hd : ∀ v, 3 ≤ G.degree v)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) (p : V) :
    ∃ w, HalfDegree G (fun v => if v=p then 0 else 2) w ∧ (∀ v, w p v=0) := by
  let q (v : V) : ℕ := if v=p then 0 else 2
  have budget : (∑ v, (2-q v)) ≤ 2 := by
    rw [sum_eq_single p]
    · simp [q]
    · intro v _ ne
      simp [q,ne]
    · simp
  obtain ⟨w,h⟩ := hostHalf G hd q (by intro v; unfold q; split <;> decide)
    budget hNo hMin
  refine ⟨w,h,?_⟩
  have zero := h.2.2.2 p
  simp [q] at zero
  exact zero

#print axioms halfDegree
#print axioms hostHalf
#print axioms removeAnyVertex
end Erdos64.BinaryIncidence
