import Detour

namespace DetourReplay

universe u

-- replay.py checks this body against the pinned upstream theorem's type.
def DeskTarget : Prop :=
    ∀ (V : Type*) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
        G.minDegree ≥ 3 → ∃ (k : ℕ) (v : V) (c : G.Walk v v),
            k ≥ 2 ∧ c.IsCycle ∧ c.length = 2^k

theorem target_eq : DeskTarget.{u} = TerminalCycles.erdos64Statement.{u} := rfl

theorem desk_iff_detour : DeskTarget.{u} ↔ TerminalCycles.two_defect_detour.{u} :=
  TerminalCycles.erdos64_iff_two_defect_detour

#print axioms target_eq
#print axioms TerminalCycles.erdos64_iff_two_defect_detour
#print axioms desk_iff_detour

end DetourReplay
