import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.List.Chain
import Mathlib.Data.List.Nodup

namespace Erdos64.PolygonBlockWinding

open SimpleGraph

variable {V : Type*} {G : SimpleGraph V}

/-- The chosen simple passage inside one vertex block. A zero-edge walk is allowed. -/
structure Passage (G : SimpleGraph V) where
  block : Set V
  entry : V
  exit : V
  path : G.Walk entry exit
  simple : path.IsPath
  inside : ∀ v ∈ path.support, v ∈ block

/-- Every junction in the ordered list is an actual edge of the ambient graph. -/
def Linked (p q : Passage G) : Prop := G.Adj p.exit q.entry

/-- The exit of the last passage in the nonempty sequence `p :: rest`. -/
def lastExit (p : Passage G) : List (Passage G) → V
  | [] => p.exit
  | q :: rest => lastExit q rest

private theorem open_walk (p : Passage G) (rest : List (Passage G))
    (links : (p :: rest).IsChain Linked) :
    ∃ w : G.Walk p.entry (lastExit p rest),
      w.support = (p :: rest).flatMap (fun a => a.path.support) ∧
      w.length = rest.length + ((p :: rest).map (fun a => a.path.length)).sum := by
  induction rest generalizing p with
  | nil =>
    simp only [lastExit]
    exact ⟨p.path, by simp, by simp⟩
  | cons q rest ih =>
    simp only [lastExit] at ⊢
    obtain ⟨join, tailLinks⟩ := List.isChain_cons_cons.mp links
    change G.Adj p.exit q.entry at join
    obtain ⟨w, hw, hlen⟩ := ih q tailLinks
    refine ⟨p.path.append (.cons join w), ?_, ?_⟩
    · rw [Walk.support_append, Walk.support_cons join w, List.tail_cons, hw]
      rfl
    · rw [Walk.length_append, Walk.length_cons join w, hlen]
      simp [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

/-- Concatenate the chosen internal paths and all junction edges, including the
last-to-first edge. The cycle's support after its initial vertex records the
chosen paths in order, even when a block contributes only a single vertex. -/
theorem cycle_of_disjoint_blocks (p : Passage G) (rest : List (Passage G))
    (separate : (p :: rest).Pairwise (fun a b => Disjoint a.block b.block))
    (links : (p :: rest).IsChain Linked)
    (close : G.Adj (lastExit p rest) p.entry)
    (enough : 3 ≤ (p :: rest).length + ((p :: rest).map (fun a => a.path.length)).sum) :
    ∃ c : G.Walk (lastExit p rest) (lastExit p rest),
      c.IsCycle ∧ c.length = (p :: rest).length + ((p :: rest).map (fun a => a.path.length)).sum ∧
      c.support.tail = (p :: rest).flatMap (fun a => a.path.support) := by
  obtain ⟨w, hw, hlen⟩ := open_walk p rest links
  have path : w.IsPath := by
    rw [Walk.isPath_def, hw, List.nodup_flatMap]
    refine ⟨fun a _ => a.simple.support_nodup, separate.imp ?_⟩
    intro a b hab
    apply List.disjoint_left.mpr
    intro v ha hb
    exact Set.disjoint_left.mp hab (a.inside v ha) (b.inside v hb)
  have length : (Walk.cons close w).length =
      (p :: rest).length + ((p :: rest).map (fun a => a.path.length)).sum := by
    simp [hlen, Nat.add_assoc, Nat.add_comm]
  refine ⟨.cons close w, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_, length ▸ enough⟩,
    length, ?_⟩
  · rw [Walk.tail_cons]
    exact (w.isPath_copy _ _).mpr path
  · simpa only [Walk.support_cons, List.tail_cons] using hw

#print axioms cycle_of_disjoint_blocks

end Erdos64.PolygonBlockWinding
