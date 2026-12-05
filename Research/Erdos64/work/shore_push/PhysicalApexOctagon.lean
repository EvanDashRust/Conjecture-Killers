import CycleSurgery

open SimpleGraph SimpleGraph.Walk
open scoped Sym2

namespace TerminalCycles.PhysicalApex

variable {V : Type*} {G : SimpleGraph V} {x y left right apex : V}

/-- A simple physical path and two distinct external first sites connected to
one outside apex give a simple cycle with four additional edges. -/
theorem close_with_two_first_sites (p : G.Walk x y) (hp : p.IsPath)
    (hx : G.Adj left x) (hy : G.Adj y right)
    (ha : G.Adj apex left) (hb : G.Adj right apex)
    (apart : left ≠ right) (hl : left ∉ p.support)
    (hr : right ∉ p.support) (haoff : apex ∉ p.support) :
    ∃ c : G.Walk apex apex, c.IsCycle ∧ c.length = p.length + 4 := by
  let finish : G.Walk y apex := .cons hy (.cons hb .nil)
  let q : G.Walk left apex := .cons hx (p.append finish)
  have qs : q.support = left :: (p.support ++ [right, apex]) := by
    simp [q, finish, Walk.support_append]
  have simple : q.IsPath := by
    rw [Walk.isPath_def, qs, List.nodup_cons, List.nodup_append']
    refine ⟨by simp [hl, apart, ha.ne.symm], hp.support_nodup, ?_, ?_⟩
    · simpa using hb.ne
    · apply List.disjoint_left.mpr
      intro z hz hnew
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hnew
      rcases hnew with rfl | rfl
      · exact hr hz
      · exact haoff hz
  have omitted : s(apex, left) ∉ q.edges := by
    intro mem
    have mem' : s(left, apex) ∈ q.edges := by simpa only [Sym2.eq_swap] using mem
    have eq : apex = x := by
      simpa only [q, Walk.snd_cons] using simple.eq_snd_of_mem_edges mem'
    exact haoff (eq ▸ p.start_mem_support)
  exact ⟨.cons ha q, (Walk.cons_isCycle_iff q ha).mpr ⟨simple, omitted⟩,
    by simp [q, finish, Walk.length_append]⟩

/-- The physical length-four case witnesses precisely the journal target's
cycle predicate, with exponent three. -/
theorem hasPowerCycle_of_four_edge_path (p : G.Walk x y) (hp : p.IsPath)
    (four : p.length = 4) (hx : G.Adj left x) (hy : G.Adj y right)
    (ha : G.Adj apex left) (hb : G.Adj right apex)
    (apart : left ≠ right) (hl : left ∉ p.support)
    (hr : right ∉ p.support) (haoff : apex ∉ p.support) :
    hasPowerCycle G := by
  obtain ⟨c, hc, len⟩ :=
    close_with_two_first_sites p hp hx hy ha hb apart hl hr haoff
  exact ⟨3, apex, c, by decide, hc, by rw [len, four]; decide⟩

/-- Consequently absence of a dyadic forces the two physical first sites
of the endpoints to coincide. -/
theorem first_sites_equal_of_no_power_cycle (absent : ¬hasPowerCycle G)
    (p : G.Walk x y) (hp : p.IsPath) (four : p.length = 4)
    (hx : G.Adj left x) (hy : G.Adj y right)
    (ha : G.Adj apex left) (hb : G.Adj right apex)
    (hl : left ∉ p.support) (hr : right ∉ p.support) (haoff : apex ∉ p.support) :
    left = right := by
  by_contra apart
  exact absent (hasPowerCycle_of_four_edge_path p hp four hx hy ha hb apart hl hr haoff)

/-- In the cap with the two specified apex edges deleted, the two remaining
apex incidences suffice. The resulting cycle is literally in the deletion. -/
theorem octagon_avoids_incident_marks (F : SimpleGraph V) (s t : V)
    (p : (F.deleteEdges {s(apex, s), s(apex, t)}).Walk x y) (hp : p.IsPath)
    (four : p.length = 4)
    (hx : (F.deleteEdges {s(apex, s), s(apex, t)}).Adj left x)
    (hy : (F.deleteEdges {s(apex, s), s(apex, t)}).Adj y right)
    (ha : F.Adj apex left) (hb : F.Adj apex right)
    (ls : left ≠ s) (lt : left ≠ t) (rs : right ≠ s) (rt : right ≠ t)
    (apart : left ≠ right) (hl : left ∉ p.support)
    (hr : right ∉ p.support) (haoff : apex ∉ p.support) :
    hasPowerCycle (F.deleteEdges {s(apex, s), s(apex, t)}) := by
  have keep {q : V} (edge : F.Adj apex q) (qs : q ≠ s) (qt : q ≠ t) :
      (F.deleteEdges {s(apex, s), s(apex, t)}).Adj apex q := by
    exact deleteEdges_adj.mpr ⟨edge, by simp [qs, qt, edge.ne.symm]⟩
  exact hasPowerCycle_of_four_edge_path p hp four hx hy (keep ha ls lt) (keep hb rs rt).symm
    apart hl hr haoff

#print axioms close_with_two_first_sites
#print axioms hasPowerCycle_of_four_edge_path
#print axioms first_sites_equal_of_no_power_cycle
#print axioms octagon_avoids_incident_marks

end TerminalCycles.PhysicalApex
