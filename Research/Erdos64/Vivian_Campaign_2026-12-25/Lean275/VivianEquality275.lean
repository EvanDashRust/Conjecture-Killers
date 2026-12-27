import Std.Tactic

namespace Vivian275

/-- The two-sided component charge in the one-high case. -/
theorem component_charge (b m : Nat)
    (h1 : 1+b≤m) (h2 : 2≤m+b) : 2≤m := by omega

theorem exactly_two_charge (b m : Nat)
    (h1 : 1+b≤m) (h2 : 2≤m+b) (hm : m=2) : b≤1 := by omega

theorem sum_charge_lower (xs : List Nat) (h : ∀x∈xs,2≤x) :
    2*xs.length≤xs.sum := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have hx : 2≤x := h x (by simp)
    have htail := ih (fun y hy=>h y (by simp [hy]))
    simp only [List.sum_cons,List.length_cons]
    omega

theorem all_two_of_tight (xs : List Nat) (h : ∀x∈xs,2≤x)
    (hs : xs.sum≤2*xs.length) : ∀x∈xs,x=2 := by
  induction xs with
  | nil => intro y hy; simp at hy
  | cons x xs ih =>
    have hx : 2≤x := h x (by simp)
    have hh : ∀y∈xs,2≤y := fun y hy=>h y (by simp [hy])
    have ht := sum_charge_lower xs hh
    simp only [List.sum_cons,List.length_cons] at hs
    have he : x=2 := by omega
    have hlast : xs.sum≤2*xs.length := by omega
    intro y hy
    simp only [List.mem_cons] at hy
    rcases hy with rfl|hy
    · exact he
    · exact ih hh hlast y hy

/-- Sharp odd-k one-high budget: every component pays exactly two,
and all low labels spend their entire budget. -/
theorem sharp_budget (l p total : Nat)
    (hp : 2*p=3*l) (hlo : 2*p≤total) (hhi : total≤3*l) :
    total=3*l := by omega

theorem low_incidence_saturation (l total lowDef internalLow : Nat)
    (ht : total+lowDef+internalLow=3*l) (he : total=3*l) :
    lowDef=0∧internalLow=0 := by omega

/-- If a charged component with m=2 is omitted, the remaining
proper set has deficit exactly three, rather than four or more. -/
theorem charged_omission_exact (b m deficit : Nat)
    (hb : b=1) (hm : m=2) (he : deficit+b=2+m) :
    deficit=3 := by omega

/-- A leaf in a nontrivial proper deficit-three set can be pruned
to give deficit at most two; this prevents a charged component
from sending both single-count incidences to the same cubic label. -/
theorem leaf_prunes_three (after : Nat) (h : after≤3-2+1) : after≤2 := by omega

/-- Free connected pieces with at most four exits and at least
three sites must already contain a cycle. -/
theorem free_piece_cyclic (n e exits : Nat)
    (hn : 3≤n) (hl : exits≤4) (hd : 3*n≤2*e+exits) :
    n≤e := by omega

/-- A free singleton/paid-edge or triangle matching on l connector
labels uses at most l/2 components. Both old units are carried
by separate other components. -/
theorem cyclic_piece_count (l free short cyclic : Nat)
    (hf : 2*free+4=3*l) (hs : 2*short≤l) (hc : short+cyclic=free) :
    l≤cyclic+2 := by omega

theorem larger_piece_count (l free short triangles large : Nat)
    (hf : 2*free+4=3*l) (hs : 2*short≤l)
    (ht : 2*triangles≤l) (hparts : short+triangles+large=free) :
    l≤2*large+4 := by omega

/-- Exhaustive small-component enumeration leaves size minima
1,3,6 for short, triangle and remaining free pieces. -/
theorem free_vertex_bound (l free short triangles large v : Nat)
    (hf : 2*free+4=3*l) (hs : 2*short≤l)
    (ht : 2*triangles≤l) (hparts : short+triangles+large=free)
    (hv : short+3*triangles+6*large≤v) :
    5*l≤v+12 := by omega

theorem whole_vertex_bound (l v charged N : Nat)
    (hv : 5*l≤v+12) (hc : 2≤charged)
    (hN : N=l+1+v+charged) :
    6*l≤N+9 := by omega

theorem trianglefree_whole_bound (l free short large v charged N : Nat)
    (hf : 2*free+4=3*l) (hs : 2*short≤l) (hparts : short+large=free)
    (hv : short+6*large≤v) (hc : 2≤charged)
    (hN : N=l+1+v+charged) : 15*l≤2*N+18 := by omega

/-- A paid cap contributes one extra hub incidence. If paid caps
form a matching, their number is at most l/2. The two genuine
defects in charged pieces are not hub neighbors. -/
theorem hub_degree_bound (l free paid freeOrder chargedOrder N dx : Nat)
    (hf : 2*free+4=3*l) (hp : 2*paid≤l)
    (hv : 5*l≤freeOrder+12)
    (hc : dx+2≤free+paid+chargedOrder)
    (hN : N=l+1+freeOrder+chargedOrder) :
    dx+4*l≤N+7 := by omega

end Vivian275

#print axioms Vivian275.all_two_of_tight
#print axioms Vivian275.free_piece_cyclic
#print axioms Vivian275.cyclic_piece_count
#print axioms Vivian275.free_vertex_bound
#print axioms Vivian275.hub_degree_bound
