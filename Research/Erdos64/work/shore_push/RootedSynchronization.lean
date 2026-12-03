import Mathlib.Combinatorics.SimpleGraph.Paths

namespace Erdos64.RootedSynchronization

open SimpleGraph

/-- A port-path charge counts its edges and one joining edge. -/
def Charged {V : Type*} (G : SimpleGraph V) (a b : V) (n : ℕ) : Prop :=
  ∃ p : G.Walk a b, p.IsPath ∧ p.length + 1 = n

private theorem swap_cycle {V : Type*} {G : SimpleGraph V} {x y : V}
    (p : G.Walk x y) (q : G.Walk y x) (hc : (p.append q).IsCycle) :
    (q.append p).IsCycle := by
  have hl : (q.append p).length = (p.append q).length := by simp [Nat.add_comm]
  apply (Walk.isCycle_def _).mpr
  refine ⟨(Walk.isTrail_def _).mpr ?_, ?_, ?_⟩
  · simpa only [Walk.edges_append] using
      (List.perm_append_comm (l₁ := p.edges) (l₂ := q.edges)).nodup_iff.mp
        (by simpa only [Walk.edges_append] using hc.edges_nodup)
  · intro h
    have len := hc.three_le_length
    rw [← hl, h] at len
    simp at len
  · rw [Walk.tail_support_append]
    exact List.perm_append_comm.nodup_iff.mp (by simpa only [Walk.tail_support_append] using hc.support_nodup)

private theorem cut_oriented {V : Type*} {G : SimpleGraph V} {a b z : V}
    (edge : G.Adj a b) {c : G.Walk z z} (hc : c.IsCycle) (useEdge : edge.toWalk.IsSubwalk c) :
    Charged (G.deleteEdges {s(a,b)}) b a c.length := by
  obtain ⟨pre, post, rfl⟩ := useEdge
  have rot := swap_cycle pre (edge.toWalk.append post) (by rwa [Walk.append_assoc])
  have hcons : (Walk.cons edge (post.append pre)).IsCycle := by
    simpa [Walk.append_assoc, SimpleGraph.Adj.toWalk] using rot
  obtain ⟨hp, hn⟩ := (Walk.cons_isCycle_iff _ _).mp hcons
  refine ⟨(post.append pre).toDeleteEdge s(a,b) hn, hp.transfer _, ?_⟩
  simp [Walk.toDeleteEdge, Walk.toDeleteEdges, Nat.add_comm, Nat.add_left_comm]

/-- Cutting any marked edge of a physical simple cycle preserves its length
as a charged simple path in the graph with that very edge deleted. -/
theorem cut_cycle {V : Type*} {G : SimpleGraph V} {a b z : V}
    (c : G.Walk z z) (hc : c.IsCycle) (mark : s(a,b) ∈ c.edges) :
    Charged (G.deleteEdges {s(a,b)}) a b c.length := by
  have edge := c.adj_of_mem_edges mark
  rcases (Walk.isSubwalk_toWalk_iff_mem_edges edge).mpr mark with forward | backward
  · obtain ⟨p, hp, len⟩ := cut_oriented edge hc forward
    exact ⟨p.reverse, hp.reverse, by simpa using len⟩
  · simpa only [Sym2.eq_swap] using cut_oriented edge.symm hc backward

/-- Two vertex-disjoint simple physical paths and two joins give an actual
Mathlib simple cycle, with the sum of the two charges as its length. -/
theorem glue_paths {V : Type*} {G : SimpleGraph V} {a b c d : V}
    (p : G.Walk a b) (q : G.Walk c d) (hp : p.IsPath) (hq : q.IsPath)
    (apart : p.support.Disjoint q.support) (join₁ : G.Adj b c) (join₂ : G.Adj d a)
    (enough : 3 ≤ (p.length+1)+(q.length+1)) :
    ∃ cycle : G.Walk d d, cycle.IsCycle ∧ cycle.length = (p.length+1)+(q.length+1) := by
  let path := p.append (.cons join₁ q)
  have simple : path.IsPath := by
    simpa [path, Walk.isPath_def, Walk.support_append, Walk.support_cons] using
      (List.nodup_append'.mpr ⟨hp.support_nodup, hq.support_nodup, apart⟩)
  have length : (Walk.cons join₂ path).length = (p.length+1)+(q.length+1) := by
    simp [path, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]
  refine ⟨.cons join₂ path, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_, ?_⟩, length⟩
  · rw [Walk.tail_cons]
    exact (Walk.isPath_copy path _ _).mpr simple
  · rwa [length]

/-- Geometric transfer for a winding given by its two smaller terminal paths.
The embeddings of the two physical shores have disjoint vertex images. -/
theorem synchronize {I J A B V : Type*}
    {R : SimpleGraph I} {S : SimpleGraph J} {P : SimpleGraph A} {Q : SimpleGraph B}
    {G : SimpleGraph V} {r₀ r₁ : I} {s₀ s₁ : J} {a b : A} {c d : B}
    (f : P →g G) (g : Q →g G) (hf : Function.Injective f) (hg : Function.Injective g)
    (apart : ∀ x y, f x ≠ g y) (join₁ : G.Adj (f b) (g c)) (join₂ : G.Adj (g d) (f a))
    (j k : ℕ) (hk : 2 ≤ k)
    (left : ∀ n, Charged R r₀ r₁ n → Charged P a b (2^j*n))
    (right : ∀ n, Charged S s₀ s₁ n → Charged Q c d (2^j*n))
    (u : R.Walk r₀ r₁) (v : S.Walk s₀ s₁) (hu : u.IsPath) (hv : v.IsPath)
    (winding : (u.length+1)+(v.length+1) = 2^k) :
    ∃ cycle : G.Walk (g d) (g d), cycle.IsCycle ∧ cycle.length = 2^(j+k) := by
  obtain ⟨p, hp, lenp⟩ := left _ ⟨u, hu, rfl⟩
  obtain ⟨q, hq, lenq⟩ := right _ ⟨v, hv, rfl⟩
  have disjoint : (p.map f).support.Disjoint (q.map g).support := by
    simp only [Walk.support_map]
    intro z h₁ h₂
    obtain ⟨x, _, rfl⟩ := List.mem_map.mp h₁
    obtain ⟨y, _, hy⟩ := List.mem_map.mp h₂
    exact apart x y hy.symm
  have total : ((p.map f).length+1)+((q.map g).length+1) = 2^(j+k) := by
    rw [Walk.length_map, Walk.length_map, lenp, lenq, ← Nat.mul_add, winding, Nat.pow_add]
  have big : (3 : ℕ) ≤ 2^(j+k) := by
    have h : (2:ℕ)^2 ≤ 2^(j+k) := Nat.pow_le_pow_right (by decide) (by omega)
    omega
  obtain ⟨cycle, hc, hl⟩ := glue_paths (p.map f) (q.map g) (hp.map hf) (hq.map hg)
    disjoint join₁ join₂ (total ▸ big)
  exact ⟨cycle, hc, hl.trans total⟩

/-- A uniform marked cycle lift yields the charged inclusion after deleting
the marked edge in each graph. Each side deletes precisely one physical edge. -/
theorem charged_of_marked_cycle_lift {V W : Type*} {K : SimpleGraph V} {H : SimpleGraph W}
    {a b : V} {x y : W} (edge : K.Adj a b) (d : ℕ)
    (lift : ∀ {z : V} (c : K.Walk z z), c.IsCycle → s(a,b) ∈ c.edges →
      ∃ (v : W) (C : H.Walk v v), C.IsCycle ∧ s(x,y) ∈ C.edges ∧ C.length = d*c.length)
    {n : ℕ} (h : Charged (K.deleteEdges {s(a,b)}) a b n) :
    Charged (H.deleteEdges {s(x,y)}) x y (d*n) := by
  obtain ⟨p, hp, len⟩ := h
  let q := p.mapLe (SimpleGraph.deleteEdges_le _)
  let c := Walk.cons edge.symm q
  have avoid : s(a,b) ∉ q.edges := by
    intro mem
    have mem' : s(a,b) ∈ p.edges := by simpa [q, Walk.edges_mapLe_eq_edges] using mem
    have hem := p.edges_subset_edgeSet mem'
    rw [SimpleGraph.edgeSet_deleteEdges] at hem
    exact hem.2 rfl
  have hc : c.IsCycle := (Walk.cons_isCycle_iff _ _).mpr
    ⟨hp.mapLe _, by simpa only [Sym2.eq_swap] using avoid⟩
  have mark : s(a,b) ∈ c.edges := by
    exact List.mem_cons.mpr (Or.inl Sym2.eq_swap)
  have clen : c.length = n := by simpa [c, q] using len
  obtain ⟨_, C, hC, hit, hlen⟩ := lift c hc mark
  simpa only [hlen, clen] using cut_cycle C hC hit

#print axioms cut_cycle
#print axioms glue_paths
#print axioms synchronize
#print axioms charged_of_marked_cycle_lift

end Erdos64.RootedSynchronization
