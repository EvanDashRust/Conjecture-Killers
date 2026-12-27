import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases

/-! Graph definitions shared across the density proof. The degree in a finite
    set counts the actual neighbors in the set, whether or not the vertex is
    itself a member. -/
namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type}

def cnt (G : SimpleGraph V) (S : Finset V) (v : V) : ℕ :=
  (S.filter (G.Adj v)).card

/-- Internal connectivity, formulated as the absence of a nontrivial closed side. -/
def Joined (G : SimpleGraph V) (C : Finset V) : Prop :=
  ∀ S : Finset V, S ⊆ C → S.Nonempty →
    (∀ u ∈ S, ∀ v ∈ C, G.Adj u v → v ∈ S) → S = C

structure Triple (V : Type) where
  l : V
  m : V
  r : V

def Triple.sites (t : Triple V) : Finset V := {t.l, t.m, t.r}

def Triple.Good (t : Triple V) (G : SimpleGraph V) (D C : Finset V) : Prop :=
  t.l ∈ D ∧ t.r ∈ D ∧ t.sites ⊆ C ∧
    G.Adj t.l t.m ∧ G.Adj t.m t.r ∧ t.l ≠ t.r

/-- Ends in D, all three vertices in C. -/
def Packed (G : SimpleGraph V) (D C : Finset V) (T : Finset (Triple V)) : Prop :=
  (∀ t ∈ T, t.Good G D C) ∧
    ∀ t ∈ T, ∀ u ∈ T, t ≠ u → Disjoint t.sites u.sites

end
end Eastern
