import Mathlib.Combinatorics.SimpleGraph.Paths

namespace Erdos64.Peripheral
open SimpleGraph

variable {V : Type*} {G : SimpleGraph V} {u v : V}

private theorem start_not_in_tail {a b : V} (p : G.Walk a b) (hp : p.IsPath) :
    a ∉ p.support.tail := by
  have hd := hp.support_nodup
  rw [← p.cons_tail_support, List.nodup_cons] at hd
  exact hd.1

/-- A physical outside path meeting a simple rim only at its ends closes
both complementary arcs into simple cycles, retaining every outside edge.
The clockwise arc is measured on the actual rim. -/
theorem two_physical_cycles [DecidableEq V] (rim : G.Walk u u) (hr : rim.IsCycle)
    (hv : v ∈ rim.support) (hne : u ≠ v) (out : G.Walk v u) (ho : out.IsPath)
    (hinter : ∀ x, x ∈ rim.support → x ∈ out.support → x = u ∨ x = v)
    (m : ℕ) (hm : 3 ≤ m) (hper : rim.length = 2*m)
    (hpos : (rim.takeUntil v hv).length + 1 = m) :
    ∃ c d : G.Walk u u, c.IsCycle ∧ d.IsCycle ∧
      c.length = out.length + (m-1) ∧ d.length = c.length + 2 ∧
      out.edges ⊆ c.edges ∧ out.edges ⊆ d.edges := by
  let a := rim.takeUntil v hv
  let b := rim.dropUntil v hv
  have hab : a.append b = rim := rim.take_spec hv
  have ha : a.IsPath := hr.isPath_takeUntil hv
  have hb : b.IsPath := Walk.IsCycle.isPath_of_append_right
    (Walk.not_nil_of_ne hne) (hab.symm ▸ hr)
  have hbr : b.reverse.IsPath := b.isPath_reverse_iff.mpr hb
  have hal : a.length + 1 = m := hpos
  have hsum : a.length + b.length = 2*m := by rw [← Walk.length_append, hab, hper]
  have close (p : G.Walk u v) (hp : p.IsPath) (hin : p.support ⊆ rim.support)
      (hl : 1 < p.length) : (p.append out).IsCycle := by
    apply hp.isCycle_append ho _ (Or.inl hl)
    apply List.disjoint_left.mpr
    intro x hx hy
    obtain rfl | rfl := hinter x (hin (List.tail_subset _ hx)) (List.tail_subset _ hy)
    · exact start_not_in_tail p hp hx
    · exact start_not_in_tail out ho hy
  have hbsub : b.reverse.support ⊆ rim.support := by
    intro x hx
    apply rim.support_dropUntil_subset_support hv
    simpa [Walk.support_reverse] using hx
  refine ⟨a.append out, b.reverse.append out,
    close a ha (rim.support_takeUntil_subset_support hv) (by omega),
    close b.reverse hbr hbsub (by simp only [Walk.length_reverse]; omega), ?_, ?_, ?_, ?_⟩
  · rw [Walk.length_append]; omega
  · simp only [Walk.length_append, Walk.length_reverse]; omega
  · simp only [Walk.edges_append]; exact List.subset_append_right ..
  · simp only [Walk.edges_append]; exact List.subset_append_right ..

#print axioms two_physical_cycles
end Erdos64.Peripheral
