import Std

/-!
Integer part of side_projection.md. Positions of the switchable
passages are distinct. Each position is used once. The physical
availability of the joint choices is a separate graph assertion.
-/

namespace Erdos64.SideProjection

/-- Accumulated price of a list of switchable links.
At each link a choice may be low or high. -/
inductive Pays (f : Int) : List Int → Int → Prop where
| nil : Pays f [] 0
| lower {a s : Int} {l : List Int} :
    Pays f l s → Pays f (a :: l) (a+s)
| upper {a s : Int} {l : List Int} :
    Pays f l s → Pays f (a :: l) (a+f+s)

theorem grid (f : Int) (l : List Int) (j : Int) (hj : 0 ≤ j)
    (hj' : j ≤ (l.length : Int)) :
    Pays f l (l.sum + j*f) := by
  induction l generalizing j with
  | nil =>
    simp only [List.length_nil, Int.natCast_zero] at hj'
    have : j = 0 := by omega
    subst j
    simpa using Pays.nil (f := f)
  | cons a l ih =>
    simp only [List.length_cons, Int.natCast_add, Int.natCast_one] at hj'
    rw [List.sum_cons]
    by_cases h : j ≤ (l.length : Int)
    · rw [Int.add_assoc]
      exact Pays.lower (ih _ hj h)
    have paid := Pays.upper (a := a) (ih (j-1) (by omega) (by omega))
    rw [Int.sub_mul, Int.one_mul] at paid
    have eq : a + l.sum + j*f = a+f+(l.sum+(j*f-f)) := by omega
    rw [eq]
    exact paid

/-- Any target in the indicated range is reached by exactly one
price per link, a fixed part, and an integer from one f-term run. -/
theorem run_and_grid (l : List Int) (f base target : Int)
    (hf : 0 < f) (low : base+l.sum ≤ target)
    (high : target < base+l.sum + (l.length : Int)*f + f) :
    ∃ s r, Pays f l s ∧ 0 ≤ r ∧ r < f ∧ base+s+r = target := by
  let d := target-(base+l.sum)
  have hd : 0 ≤ d := by unfold d; omega
  have lim : d/f < (l.length : Int)+1 := by
    rw [Int.ediv_lt_iff_lt_mul hf, Int.add_mul, Int.one_mul]
    unfold d
    omega
  have eq := Int.ediv_mul_add_emod d f
  refine ⟨l.sum + d/f*f,d%f,grid f l _ (Int.ediv_nonneg hd (by omega))
    (by omega),Int.emod_nonneg _ (by omega),Int.emod_lt_of_pos _ hf,?_⟩
  have hd' : d = target-(base+l.sum) := rfl
  omega

/-- Subtraction of one last turn, price overshoot and all routing
costs may be charged against the distance to the two grid ends.
Everything is measured in ordinary units, with the center doubled. -/
theorem hit_near_center (l : List Int) (f base target arc err : Int)
    (hf : 0 < f)
    (left : 2*target - err ≤ arc) (right : arc ≤ 2*target+err)
    (slack₁ : arc - err ≤ 2*(base+l.sum) + (l.length : Int)*f)
    (slack₂ : 2*(base+l.sum) + (l.length : Int)*f ≤ arc + err)
    (room : 2*err ≤ (l.length : Int)*f) :
    ∃ s r, Pays f l s ∧ 0 ≤ r ∧ r < f ∧ base+s+r = target := by
  exact run_and_grid l f base target hf (by omega) (by omega)

/-- Fix the sum s of the two side-run starts before choosing the arc.
Only the residual target and the routing cost enter the error test. -/
theorem recentered (l : List Int) (f s toll target arc err : Int)
    (hf : 0 < f)
    (left : 2*(target-s) - err ≤ arc)
    (right : arc ≤ 2*(target-s) + err)
    (slack₁ : arc - err ≤ 2*(toll+l.sum) + (l.length : Int)*f)
    (slack₂ : 2*(toll+l.sum) + (l.length : Int)*f ≤ arc + err)
    (room : 2*err ≤ (l.length : Int)*f) :
    ∃ z r, Pays f l z ∧ 0 ≤ r ∧ r < f ∧ s+toll+z+r = target := by
  obtain ⟨z,r,paid,lo,hi,hit⟩ :=
    hit_near_center l f toll (target-s) arc err hf left right slack₁ slack₂ room
  exact ⟨z,r,paid,lo,hi,by omega⟩

end Erdos64.SideProjection

#print axioms Erdos64.SideProjection.grid
#print axioms Erdos64.SideProjection.run_and_grid
#print axioms Erdos64.SideProjection.hit_near_center
#print axioms Erdos64.SideProjection.recentered
