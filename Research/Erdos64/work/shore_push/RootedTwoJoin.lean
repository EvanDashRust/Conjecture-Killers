import RootedSynchronization

namespace Erdos64.RootedSynchronization
open SimpleGraph

private theorem side_of_avoid {V : Type*} {G : SimpleGraph V} {u v : V}
    (side : V → Bool) (e : Sym2 V)
    (separate : ∀ {i j}, G.Adj i j → s(i,j) ≠ e → side i = side j)
    (p : G.Walk u v) (avoid : e ∉ p.edges) : side u = side v := by
  induction p with
  | nil => rfl
  | @cons a b c h p ih =>
    simp only [Walk.edges_cons, List.mem_cons, not_or] at avoid
    exact (separate h (Ne.symm avoid.1)).trans (ih avoid.2)

private theorem split_at_step {V : Type*} {G : SimpleGraph V} {a b c d : V}
    (e : G.Adj b c) (pre : G.Walk a b) (post : G.Walk c d)
    (hp : ((pre.append e.toWalk).append post).IsPath) :
    (s(b,c) ∉ pre.edges ∧ s(b,c) ∉ post.edges) ∧ pre.IsPath ∧ post.IsPath := by
  have left := hp.of_append_left
  have right : (e.toWalk.append post).IsPath :=
    Walk.IsPath.of_append_right (p := pre) (by rwa [Walk.append_assoc])
  have he₁ := left.edges_nodup
  have he₂ := right.edges_nodup
  simp [Adj.toWalk, Walk.edges_append] at he₁ he₂
  have avoid₁ : s(b,c) ∉ pre.edges := fun h => (List.nodup_append'.mp he₁).2.2 h (by simp)
  exact ⟨⟨avoid₁, he₂.1⟩, left.of_append_left, hp.of_append_right⟩

/-- Delete the first join and then the second join. Edges of the latter
graph preserve the side. Any simple cycle through the first join decomposes
into an actual simple terminal path on each side, with the exact length sum. -/
theorem split_winding {V : Type*} {K : SimpleGraph V} {a b c d z : V}
    (side : V → Bool) (ad : side a ≠ side d) (ac : side a ≠ side c)
    (separate : ∀ {i j}, (K.deleteEdges {s(a,d)}).Adj i j →
      s(i,j) ≠ s(b,c) → side i = side j)
    (cycle : K.Walk z z) (hc : cycle.IsCycle) (hit : s(a,d) ∈ cycle.edges) :
    let H := (K.deleteEdges {s(a,d)}).deleteEdges {s(b,c)}
    ∃ (p : H.Walk a b) (q : H.Walk c d),
      p.IsPath ∧ q.IsPath ∧ (p.length+1)+(q.length+1) = cycle.length := by
  obtain ⟨p, hp, len⟩ := cut_cycle cycle hc hit
  have marked : s(b,c) ∈ p.edges := by
    by_contra missing
    exact ad (side_of_avoid side _ separate p missing)
  have e := p.adj_of_mem_edges marked
  rcases (Walk.isSubwalk_toWalk_iff_mem_edges e).mpr marked with h₁ | h₂
  · obtain ⟨pre, post, rfl⟩ := h₁
    obtain ⟨⟨avoid₁, avoid₂⟩, hp₁, hp₂⟩ := split_at_step e pre post hp
    refine ⟨pre.toDeleteEdge _ avoid₁, post.toDeleteEdge _ avoid₂,
      hp₁.transfer _, hp₂.transfer _, ?_⟩
    simpa [Walk.toDeleteEdge, Walk.toDeleteEdges, Nat.add_assoc, Nat.add_comm,
      Nat.add_left_comm] using len
  · obtain ⟨pre, post, rfl⟩ := h₂
    have avoid := (split_at_step e.symm pre post hp).1.1
    exact False.elim (ac (side_of_avoid side _ separate pre
      (by simpa only [Sym2.eq_swap] using avoid)))

#print axioms split_winding

/-- End-to-end synchronization from an actual smaller simple dyadic cycle
through the distinguished join, with no decomposition supplied as input. -/
theorem synchronize_cycle {V A B W : Type*} {K : SimpleGraph V}
    {P : SimpleGraph A} {Q : SimpleGraph B} {G : SimpleGraph W}
    {a b c d z : V} {p₀ p₁ : A} {q₀ q₁ : B}
    (side : V → Bool) (ad : side a ≠ side d) (ac : side a ≠ side c)
    (separate : ∀ {i j}, (K.deleteEdges {s(a,d)}).Adj i j →
      s(i,j) ≠ s(b,c) → side i = side j)
    (f : P →g G) (g : Q →g G) (hf : Function.Injective f) (hg : Function.Injective g)
    (disjoint : ∀ x y, f x ≠ g y) (join₁ : G.Adj (f p₁) (g q₀))
    (join₂ : G.Adj (g q₁) (f p₀)) (j k : ℕ) (hk : 2 ≤ k)
    (left : ∀ n, Charged ((K.deleteEdges {s(a,d)}).deleteEdges {s(b,c)}) a b n →
      Charged P p₀ p₁ (2^j*n))
    (right : ∀ n, Charged ((K.deleteEdges {s(a,d)}).deleteEdges {s(b,c)}) c d n →
      Charged Q q₀ q₁ (2^j*n))
    (small : K.Walk z z) (hc : small.IsCycle) (hit : s(a,d) ∈ small.edges)
    (length : small.length = 2^k) :
    ∃ cycle : G.Walk (g q₁) (g q₁), cycle.IsCycle ∧ cycle.length = 2^(j+k) := by
  obtain ⟨p,q,hp,hq,hs⟩ := split_winding side ad ac separate small hc hit
  exact synchronize f g hf hg disjoint join₁ join₂ j k hk left right p q hp hq (hs.trans length)

#print axioms synchronize_cycle
end Erdos64.RootedSynchronization
