import ClassTwoH15Checks0
import ClassTwoH15Checks1
import ClassTwoH15Checks2
import ClassTwoH15Checks3
import ClassTwoH15Checks4
import ClassTwoH15Checks5
namespace ClassTwoData.H15
open ClassTwoTheta ClassTwoSeparation
theorem all_traces : ∀ r ∈ rows, onTrace r 15 := by
  simp only [rows,List.mem_cons,List.not_mem_nil,or_false]
  intro r h
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact trace0
  · exact trace1
  · exact trace2
  · exact trace3
  · exact trace4
  · exact trace5
  · exact trace6
  · exact trace7
  · exact trace8
  · exact trace9
  · exact trace10
  · exact trace11
  · exact trace12
  · exact trace13
  · exact trace14
  · exact trace15
  · exact trace16
  · exact trace17
  · exact trace18
  · exact trace19
  · exact trace20
  · exact trace21
  · exact trace22
  · exact trace23
  · exact trace24
  · exact trace25
  · exact trace26
  · exact trace27
  · exact trace28
  · exact trace29
  · exact trace30
  · exact trace31
  · exact trace32
  · exact trace33
  · exact trace34
  · exact trace35
  · exact trace36
  · exact trace37
  · exact trace38
  · exact trace39
  · exact trace40
  · exact trace41
  · exact trace42
  · exact trace43
  · exact trace44
  · exact trace45
  · exact trace46
  · exact trace47
  · exact trace48
  · exact trace49
  · exact trace50
  · exact trace51
  · exact trace52
  · exact trace53
  · exact trace54
  · exact trace55
  · exact trace56
  · exact trace57

theorem cycle [Group G] [Finite G] {graph : SimpleGraph V} {t u c : G} (rel : Relations t u c)
    (odd : Odd (Nat.card G)) (hc : c≠1) {r : Row} (hr : r ∈ rows)
    (cfg : Hosting graph 15 r t u c) :
    ∃ (v : V) (w : graph.Walk v v), w.IsCycle ∧ w.length=r.length :=
  physical_cycle rel odd hc (all_traces r hr) cfg
theorem all_lengths : ∀ r ∈ rows, r.length = 64 := by decide
#print axioms cycle
end ClassTwoData.H15
