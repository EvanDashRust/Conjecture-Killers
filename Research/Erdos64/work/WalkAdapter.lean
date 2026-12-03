import Mathlib.Combinatorics.SimpleGraph.Paths

namespace HeptagonFan

open SimpleGraph

theorem cycle_of_cyclic_list {V : Type*} {G : SimpleGraph V}
    (vertices : List V) (hn : vertices ≠ []) (hlen : 3 ≤ vertices.length)
    (distinct : vertices.Nodup) (chain : vertices.IsChain G.Adj)
    (closing : G.Adj (vertices.getLast hn) (vertices.head hn)) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = vertices.length := by
  let p := SimpleGraph.Walk.ofSupport vertices hn chain
  have hp : p.IsPath := by
    simpa [SimpleGraph.Walk.isPath_def, p, SimpleGraph.Walk.support_ofSupport] using distinct
  have plen : p.length = vertices.length - 1 := SimpleGraph.Walk.length_ofSupport hn chain
  use vertices.getLast hn, p.cons closing
  have length_eq : (p.cons closing).length = vertices.length := by
    rw [SimpleGraph.Walk.length_cons, plen]
    omega
  refine ⟨SimpleGraph.Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_, ?_⟩, length_eq⟩
  · rw [SimpleGraph.Walk.tail_cons]
    exact (SimpleGraph.Walk.isPath_copy p _ _).mpr hp
  · rwa [length_eq]

private theorem chain_and_last {V : Type*} {R : V → V → Prop} {last : V → Prop}
    (a : V) (tail : List V) (h : HeptagonWalk.Consecutive R last (a :: tail)) :
    (a :: tail).IsChain R ∧ last ((a :: tail).getLast (by simp)) := by
  induction tail generalizing a with
  | nil => exact ⟨.singleton _, h⟩
  | cons b rest ih =>
    obtain ⟨chain, endpoint⟩ := ih b h.2
    exact ⟨List.isChain_cons_cons.mpr ⟨h.1, chain⟩, endpoint⟩

theorem mathlib_cycle {V : Type*} {G : SimpleGraph V} {xs : List V}
    (h : HeptagonWalk.SimpleCycle G.Adj xs) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = xs.length := by
  obtain ⟨distinct, hlen, a, tail, rfl, edges⟩ := h
  obtain ⟨chain, closing⟩ := chain_and_last a tail edges
  exact cycle_of_cyclic_list _ (by simp) hlen distinct chain closing

/-- Six vertex-disjoint heptagons joined along the eight edges of K₂,₄.
The two hubs are rings 0 and 1. Ring i+2 links the two hubs via route i.
Additional edges of the host graph are unrestricted. -/
structure Configuration {V : Type*} (G : SimpleGraph V) where
  vertex : Fin 6 × Fin 7 → V
  distinct : Function.Injective vertex
  left : Fin 4 → Fin 7
  right : Fin 4 → Fin 7
  nearLeft : Fin 4 → Fin 7
  nearRight : Fin 4 → Fin 7
  leftDistinct : Function.Injective left
  rightDistinct : Function.Injective right
  middleDistinct : ∀ i, nearLeft i ≠ nearRight i
  ring : ∀ i a b, HeptagonWalk.RingEdge a b → G.Adj (vertex (i,a)) (vertex (i,b))
  leftLink : ∀ i, G.Adj (vertex (0,left i)) (vertex (HeptagonSix.middleRing i,nearLeft i))
  rightLink : ∀ i, G.Adj (vertex (1,right i)) (vertex (HeptagonSix.middleRing i,nearRight i))

/-- The cycle is a simple cycle in Mathlib's sense, as required by Erdős 64. -/
theorem cycle_eight_or_sixteen {V : Type*} {G : SimpleGraph V} (cfg : Configuration G) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length = 8 ∨ c.length = 16) := by
  obtain ⟨xs, simple, lengths⟩ := HeptagonSix.cycle_of_fan G.Adj (fun _ _ h => h.symm)
    cfg.vertex cfg.distinct cfg.left cfg.right cfg.nearLeft cfg.nearRight
    cfg.leftDistinct cfg.rightDistinct cfg.middleDistinct cfg.ring cfg.leftLink cfg.rightLink
  obtain ⟨v, c, cycle, hlen⟩ := mathlib_cycle simple
  exact ⟨v, c, cycle, hlen ▸ lengths⟩

end HeptagonFan
