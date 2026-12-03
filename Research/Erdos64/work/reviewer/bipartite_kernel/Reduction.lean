import GraphWrapper

namespace ParityDescent
open SimpleGraph
universe u

/-- The full assertion at each universe is equivalent to its restriction to
nonbipartite input graphs. Recursive calls strictly decrease the vertex count. -/
theorem all_graphs_iff_nonbipartite :
    (∀ (V : Type u) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
      G.minDegree ≥ 3 → HasDyadic G) ↔
    (∀ (V : Type u) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
      ¬ G.IsBipartite → G.minDegree ≥ 3 → HasDyadic G) := by
  constructor
  · intro all V G _ _ _ high
    exact all V G high
  · intro nonbip
    have every (n : Nat) : ∀ (V : Type u) (G : SimpleGraph V) [Fintype V]
        [DecidableRel G.Adj], Fintype.card V = n → G.minDegree ≥ 3 → HasDyadic G := by
      induction n using Nat.strong_induction_on with
      | h n ih =>
        intro V G _ _ order high
        by_contra clean
        by_cases bip : G.IsBipartite
        · obtain ⟨W,inst,H,dec,smaller,deg,avoids⟩ := smaller_minDegree_counterexample G bip high clean
          let _ : Fintype W := inst
          let _ : DecidableRel H.Adj := dec
          exact avoids (ih (Fintype.card W) (smaller.trans_eq order) W H rfl deg)
        · exact clean (nonbip V G bip high)
    intro V G _ _ high
    exact every _ V G rfl high

#print axioms all_graphs_iff_nonbipartite
end ParityDescent
