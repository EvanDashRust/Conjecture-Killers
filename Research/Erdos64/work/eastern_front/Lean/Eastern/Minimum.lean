import Eastern.Core

namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type}

/-- Usual simple graph walk definition. -/
def Dyadic (G : SimpleGraph V) : Prop :=
  ∃ k : ℕ, 2 ≤ k ∧ ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = 2^k

/-- Consequences of minimizing order first and number of edges second.
    Smaller graphs are allowed arbitrary edges, including new ones.
    The carrier of a comparison graph can be padded with isolated vertices. -/
structure Least [Fintype V] (G : SimpleGraph V) : Prop where
  pos : Nonempty V
  degree : ∀ v : V, 3 ≤ cnt G univ v
  clean : ¬ Dyadic G
  small : ∀ K : SimpleGraph V, (¬ Dyadic K) → ∀ S : Finset V,
    S.Nonempty → S.card < Fintype.card V → ∃ v ∈ S, cnt K S v ≤ 2
  fewer : ∀ K : SimpleGraph V, K < G → ∃ v : V, cnt K univ v ≤ 2

end
end Eastern
