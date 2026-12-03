import ClassTwoA7Checks0
namespace ClassTwoData.A7
open ClassTwoTheta ClassTwoSeparation
theorem all_traces : ∀ r ∈ rows, onTrace r 7 := by
  simp only [rows,List.mem_cons,List.not_mem_nil,or_false]
  intro r h
  rcases h with rfl|rfl|rfl|rfl
  · exact trace0
  · exact trace1
  · exact trace2
  · exact trace3

theorem cycle [Group G] [Finite G] {graph : SimpleGraph V} {t u c : G} (rel : Relations t u c)
    (odd : Odd (Nat.card G)) (hc : c≠1) {r : Row} (hr : r ∈ rows)
    (cfg : Hosting graph 7 r t u c) :
    ∃ (v : V) (w : graph.Walk v v), w.IsCycle ∧ w.length=r.length :=
  physical_cycle rel odd hc (all_traces r hr) cfg
theorem all_lengths : ∀ r ∈ rows, r.length = 32 := by decide
#print axioms cycle
end ClassTwoData.A7
