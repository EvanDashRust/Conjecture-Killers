import Mathlib.Combinatorics.SimpleGraph.Paths

namespace Erdos64.PrivateRouteMenus

open SimpleGraph

variable {V : Type*} {G : SimpleGraph V}

/-- Alternatives for successive physical segments, each with its own set of
eligible sites after its starting vertex. Adjacent segments share a join. -/
inductive Chain (G : SimpleGraph V) : V → V → Type _
  | stop (v : V) : Chain G v v
  | step {u v w : V} (options : Set (G.Walk u v)) (sites : Set V)
      (rest : Chain G v w) : Chain G u w

def Chain.sites {u v : V} : Chain G u v → Set V
  | .stop _ => ∅
  | .step _ S rest => S ∪ rest.sites

/-- Privacy is tested on the actual physical paths for every available option,
independently of all other option choices. -/
def Chain.valid {u v : V} : Chain G u v → Prop
  | .stop _ => True
  | .step A S rest =>
      (∀ p ∈ A, p.IsPath ∧ ∀ x ∈ p.support.tail, x ∈ S) ∧
      Disjoint S rest.sites ∧ rest.valid

def Chain.lengths {u v : V} : Chain G u v → Set ℕ
  | .stop _ => {0}
  | .step A _ rest =>
      {n | ∃ p ∈ A, ∃ d ∈ rest.lengths, n = p.length + d}

theorem Chain.realizes {u v : V} (C : Chain G u v) (hv : C.valid)
    {n : ℕ} (hn : n ∈ C.lengths) :
    ∃ p : G.Walk u v, p.length = n ∧ p.support.tail.Nodup ∧
      ∀ x ∈ p.support.tail, x ∈ C.sites := by
  induction C generalizing n with
  | stop x =>
    have h : n = 0 := hn
    subst n
    exact ⟨.nil, rfl, by simp, by simp⟩
  | step A S rest ih =>
    obtain ⟨each, hdis, hr⟩ := hv
    obtain ⟨p, hp, d, hd, rfl⟩ := hn
    obtain ⟨q, hq, hnodup, hsites⟩ := ih hr hd
    obtain ⟨hpath, hS⟩ := each p hp
    refine ⟨p.append q, by simp [hq], ?_, ?_⟩
    · rw [Walk.tail_support_append, List.nodup_append']
      refine ⟨hpath.support_nodup.tail, hnodup, ?_⟩
      exact fun x hx hy => Set.disjoint_left.mp hdis (hS x hx) (hsites x hy)
    · intro x hx
      rw [Walk.tail_support_append, List.mem_append] at hx
      rcases hx with left | right
      · exact Or.inl (hS _ left)
      · exact Or.inr (hsites _ right)

/-- If a cyclic succession of private physical menus has an attainable length
of at least three, one vertex-simple cycle in the original graph has that
exact length. This includes all simultaneously selected detours. -/
theorem Chain.cycle_of_length {u : V} (C : Chain G u u) (hv : C.valid)
    {n : ℕ} (hn : n ∈ C.lengths) (hthree : 3 ≤ n) :
    ∃ c : G.Walk u u, c.IsCycle ∧ c.length = n := by
  obtain ⟨c, hlen, hnodup, _⟩ := C.realizes hv hn
  have hpos : ¬c.Nil := Walk.not_nil_iff_lt_length.mpr (by omega)
  refine ⟨c, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_, by omega⟩, hlen⟩
  rw [Walk.isPath_def, Walk.support_tail_of_not_nil _ hpos]
  exact hnodup

#print axioms Chain.realizes
#print axioms Chain.cycle_of_length

end Erdos64.PrivateRouteMenus
