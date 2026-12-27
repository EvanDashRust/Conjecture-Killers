import Mathlib.Combinatorics.Hall.Finite
import Eastern.RouteUniform
import Eastern.Witnesses

/-!
Two-edge flexible projections with additional terminals in the zero layer.
All graph comparisons are at an unrestricted host minimum. For T ⊆ L₀
use terminals H ∪ T, and one label at each remaining cubic vertex having
at least two terminal neighbors. The projection charges the internal edges
of T twice and only the distinct outside neighbors in L₀.
-/

namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type} {G : SimpleGraph V} {T : Finset V}

/-- A pair of distinct neighbors of a site gives a private two-edge path. -/
theorem RouteUniform.via {x y z : V} (xy : x ≠ y) (hx : G.Adj z x) (hy : G.Adj z y) :
    RouteUniform.Link G (2^(0+1)) {z} x y := by
  let p : G.Walk x y := .cons hx.symm (.cons hy .nil)
  refine ⟨p, ?_, by simp [p], ?_⟩
  · rw [Walk.isPath_def]
    simp [p, hx.ne.symm, hy.ne, xy]
  · intro v hv
    simp [p] at hv
    rcases hv with rfl | rfl | rfl <;> simp

/-- Two-edge labels on a terminal set R and disjoint center set S. A triple
    of terminal neighbors at one center has weight two. Every center with
    zero or one terminal neighbor contributes zero by truncated subtraction. -/
theorem Least.twoFlexible [Fintype V] (g : Least G) (R S : Finset V)
    (sep : Disjoint R S) (cap : ∀ v ∈ S, cnt G R v ≤ 3) :
    (∑ v ∈ S, (cnt G R v - 1)) ≤ 2*(R.card-1) := by
  let B := S.filter (fun v => 2 ≤ cnt G R v)
  let embed : (↥R) ↪ V := ⟨Subtype.val, Subtype.val_injective⟩
  let N : ↥B → Finset ↥R :=
    fun i => univ.filter fun a => G.Adj i.val a.val
  have count (i : ↥B) : (N i).card = cnt G R i.val := by
    unfold cnt
    refine card_bij (fun x _ => x.val) ?_ ?_ ?_
    · intro x hx
      exact mem_filter.mpr ⟨x.property, (mem_filter.mp hx).2⟩
    · intro x _ y _ he
      exact Subtype.ext he
    · intro x hx
      obtain ⟨hR, he⟩ := mem_filter.mp hx
      exact ⟨⟨x,hR⟩,mem_filter.mpr ⟨mem_univ _,he⟩,rfl⟩
  have sizes (i : ↥B) : 2 ≤ (N i).card ∧ (N i).card ≤ 3 := by
    rw [count]
    obtain ⟨hi,lo⟩ := mem_filter.mp i.property
    exact ⟨lo,cap _ hi⟩
  have bound := RouteUniform.budget g 0 embed N sizes (fun i => {i.val})
    (by
      intro i a hm
      have he : a.val = i.val := Set.mem_singleton_iff.mp hm
      exact disjoint_left.mp sep a.property (he.symm ▸ (mem_filter.mp i.property).1))
    (by
      intro i j ne
      rw [Set.disjoint_left]
      intro x hx hx'
      exact ne (Subtype.ext ((Set.mem_singleton_iff.mp hx).symm.trans
        (Set.mem_singleton_iff.mp hx'))))
    (by
      intro i x y hx hy ne
      exact RouteUniform.via (embed.injective.ne ne)
        (mem_filter.mp hx).2 (mem_filter.mp hy).2)
  rw [Fintype.card_coe] at bound
  simp_rw [count] at bound
  change (∑ i ∈ B.attach, (cnt G R i.val-1)) ≤ _ at bound
  rw [sum_attach B (fun v => cnt G R v-1)] at bound
  have same : (∑ i ∈ B, (cnt G R i-1)) = ∑ i ∈ S, (cnt G R i-1) :=
    Finset.sum_filter_of_ne (fun _ _ ne => by omega)
  exact same ▸ bound

/-- The number of edges of the induced graph on T. -/
def insideEdges (G : SimpleGraph V) (T : Finset V) : ℕ :=
  (G.induce (T : Set V)).edgeFinset.card

theorem twiceInside (G : SimpleGraph V) (T : Finset V) :
    ∑ v ∈ T, cnt G T v = 2*insideEdges G T := by
  have eq := (G.induce (T : Set V)).sum_degrees_eq_twice_card_edges
  change (∑ v ∈ T.attach, (G.induce (T : Set V)).degree v) = _ at eq
  simp_rw [RouteWedge.degree_restrict] at eq
  rw [sum_attach] at eq
  exact eq

variable [Fintype V]

/-- The distinct outside neighbors of T that lie in the zero layer. -/
def zeroBoundary (G : SimpleGraph V) (T : Finset V) : Finset V :=
  (zero G \ T).filter (fun v => 0 < cnt G T v)

theorem mem_zeroBoundary {v : V} : v ∈ zeroBoundary G T ↔
    v ∈ zero G ∧ v ∉ T ∧ 0 < cnt G T v := by
  rw [zeroBoundary, mem_filter, mem_sdiff]
  tauto

namespace Least

/-- Exact count of the new label weight after adding arbitrary T ⊆ L₀
    to the terminal set. The boundary is counted without multiplicity. -/
theorem zeroWeight (g : Least G) (sub : T ⊆ zero G) :
    (∑ v ∈ low G \ T, (cnt G (high G ∪ T) v - 1)) +
      (zeroBoundary G T).card + 2*insideEdges G T =
      (both G).card + 3*T.card := by
  have lowT := sub.trans (zero_low G)
  have sep := disjoint_of_subset_right lowT (sepHL G)
  let S := low G \ T
  have b : both G ⊆ S := by
    intro v hv
    have hw := both_layer G hv
    exact mem_sdiff.mpr ⟨layer_low G hw, fun ht => disjoint_left.mp (sepLZ G) hw (sub ht)⟩
  have bd : zeroBoundary G T ⊆ S := by
    intro v hv
    obtain ⟨hz,hout,_⟩ := mem_zeroBoundary.mp hv
    exact mem_sdiff.mpr ⟨zero_low G hz,hout⟩
  have claim (v : V) (hv : v ∈ S) :
      cnt G (high G ∪ T) v - 1 + (if v ∈ zeroBoundary G T then 1 else 0) =
      (if v ∈ both G then 1 else 0) + cnt G T v := by
    obtain ⟨hl,ht⟩ := mem_sdiff.mp hv
    have hh := g.high_cap hl
    rw [cnt_union G v sep]
    simp only [mem_both, mem_layer, mem_zeroBoundary, mem_zero, hl, ht, not_false_eq_true,
      true_and]
    split_ifs <;> omega
  have count := sum_congr (s₁ := S) rfl claim
  rw [sum_add_distrib, sum_add_distrib] at count
  have bEq : S.filter (fun v => v ∈ both G) = both G := by
    ext v
    rw [mem_filter]
    exact and_iff_right_of_imp (fun h => b h)
  have bdEq : S.filter (fun v => v ∈ zeroBoundary G T) = zeroBoundary G T := by
    ext v
    rw [mem_filter]
    exact and_iff_right_of_imp (fun h => bd h)
  simp only [sum_boole, bEq, bdEq, Nat.cast_id] at count
  have total := sum_sdiff (f := cnt G T) lowT
  rw [twiceInside, cnt_swap G (low G) T] at total
  have full (v : V) (hv : v ∈ T) : cnt G (low G) v = 3 := by
    have h := g.low_count (lowT hv)
    rw [(mem_zero.mp (sub hv)).2, add_zero] at h
    exact h
  rw [Finset.sum_const_nat full, Nat.mul_comm T.card] at total
  rw [count, Nat.add_assoc]
  exact congrArg ((both G).card + ·) total

/-- The strong boundary inequality. When there is any terminal the
    subtraction by one inside the parenthesis saves two units. -/
theorem zeroBudget (g : Least G) (sub : T ⊆ zero G) :
    (both G).card + 3*T.card ≤
      2*((high G).card+T.card-1) + (zeroBoundary G T).card + 2*insideEdges G T := by
  have lowT := sub.trans (zero_low G)
  have sep : Disjoint (high G ∪ T) (low G \ T) := by
    rw [Finset.disjoint_left]
    intro v hv hv'
    obtain ⟨hl,ht⟩ := mem_sdiff.mp hv'
    exact (mem_union.mp hv).elim (fun hh => disjoint_left.mp (sepHL G) hh hl) ht
  have bound := g.twoFlexible _ _ sep (by
    intro v hv
    exact (cnt_mono G (subset_univ _) v).trans (g.cubic (mem_sdiff.mp hv).1).le)
  rw [card_union_of_disjoint (disjoint_of_subset_right lowT (sepHL G))] at bound
  rw [← g.zeroWeight sub]
  exact Nat.add_le_add_right (Nat.add_le_add_right bound _) _

theorem zeroSlack (g : Least G) (sub : T ⊆ zero G) :
    (both G).card + T.card ≤
      2*(high G).card + (zeroBoundary G T).card + 2*insideEdges G T := by
  have := g.zeroBudget sub
  omega

theorem zeroSlackPlus (g : Least G) (sub : T ⊆ zero G)
    (nonempty : (high G).Nonempty ∨ T.Nonempty) :
    (both G).card + T.card + 2 ≤
      2*(high G).card + (zeroBoundary G T).card + 2*insideEdges G T := by
  have := g.zeroBudget sub
  rw [← card_pos, ← card_pos] at nonempty
  omega

theorem highOnly (g : Least G) : (both G).card ≤ 2*((high G).card-1) := by
  have h := g.zeroBudget (empty_subset _)
  have e : 2*insideEdges G ∅ = 0 := by rw [← twiceInside, sum_empty]
  rw [e] at h
  simpa [zeroBoundary, cnt] using h

end Least

/-- All zero-layer neighbors, including neighbors that also lie in T. -/
def zeroNeighbors (G : SimpleGraph V) (T : Finset V) : Finset V :=
  (zero G).filter (fun v => 0 < cnt G T v)

theorem mem_zeroNeighbors {v : V} : v ∈ zeroNeighbors G T ↔
    v ∈ zero G ∧ 0 < cnt G T v := mem_filter

/-- Slack after removing the two-unit saving when the high layer is nonempty. -/
def zeroLoss (G : SimpleGraph V) : ℕ :=
  2*((high G).card - 1) - (both G).card

namespace Least

/-- The internal-edge charge can be replaced by a count of distinct internal
    neighbors. Apply the projection only to the vertices isolated inside T. -/
theorem zeroHall (g : Least G) (sub : T ⊆ zero G) :
    T.card ≤ (zeroNeighbors G T).card + zeroLoss G := by
  let N := zeroNeighbors G T
  let I := T \ N
  have inT : I ⊆ T := sdiff_subset
  have isolated (v : V) (hv : v ∈ I) : cnt G T v = 0 := by
    by_contra! ne
    exact (mem_sdiff.mp hv).2 (mem_zeroNeighbors.mpr
      ⟨sub (inT hv), Nat.pos_of_ne_zero ne⟩)
  have noEdges : 2*insideEdges G I = 0 := by
    rw [← twiceInside]
    exact sum_eq_zero fun v hv =>
      Nat.eq_zero_of_le_zero ((cnt_mono G inT v).trans (isolated v hv).le)
  have bound := g.zeroBudget (inT.trans sub)
  rw [noEdges] at bound
  have incl : zeroBoundary G I ⊆ N \ T := by
    intro v hv
    obtain ⟨hz, _, pos⟩ := mem_zeroBoundary.mp hv
    refine mem_sdiff.mpr ⟨mem_zeroNeighbors.mpr
      ⟨hz, pos.trans_le (cnt_mono G inT v)⟩, ?_⟩
    intro ht
    obtain ⟨w, hw, he⟩ := cnt_pos.mp pos
    have nonzero : 0 < cnt G T w := cnt_pos.mpr ⟨v,ht,he.symm⟩
    rw [isolated w hw] at nonzero
    omega
  have size := card_le_card incl
  have tSplit : I.card + (T ∩ N).card = T.card := card_sdiff_add_card_inter _ _
  have nSplit := card_sdiff_add_card_inter N T
  rw [inter_comm] at nSplit
  unfold zeroLoss
  have := g.highOnly
  change (both G).card ≤ _ at this
  change T.card ≤ N.card + _
  omega

/-- A matching in the bipartite double cover of the zero layer. Every
    zero vertex chooses a distinct adjacent zero vertex or one of at most
    zeroLoss exceptional slots. The two sides are copies of the same set,
    so this is not a claim of an ordinary matching in the original graph. -/
theorem zeroMatching (g : Least G) :
    ∃ f : ↥(zero G) → V ⊕ Fin (zeroLoss G), Function.Injective f ∧
      ∀ z v, f z = Sum.inl v → v ∈ zero G ∧ G.Adj z.val v := by
  let slots := (univ : Finset (Fin (zeroLoss G)))
  let R : ↥(zero G) → Finset (V ⊕ Fin (zeroLoss G)) :=
    fun z => ((zero G).filter (G.Adj z.val)).disjSum slots
  have hall (S : Finset ↥(zero G)) : S.card ≤ (S.biUnion R).card := by
    by_cases hs : S.Nonempty
    · let T := S.image Subtype.val
      have sub : T ⊆ zero G := by
        intro v hv
        obtain ⟨z,_,rfl⟩ := mem_image.mp hv
        exact z.property
      have incl : (zeroNeighbors G T).disjSum slots ⊆ S.biUnion R := by
        intro q hq
        cases q with
        | inl v =>
          obtain ⟨hv, hp⟩ := mem_zeroNeighbors.mp (inl_mem_disjSum.mp hq)
          obtain ⟨w,hw,he⟩ := cnt_pos.mp hp
          obtain ⟨z,hz,rfl⟩ := mem_image.mp hw
          exact mem_biUnion.mpr ⟨z,hz,inl_mem_disjSum.mpr (mem_filter.mpr ⟨hv,he.symm⟩)⟩
        | inr i =>
          obtain ⟨z,hz⟩ := hs
          exact mem_biUnion.mpr ⟨z,hz,inr_mem_disjSum.mpr (mem_univ _)⟩
      have size : T.card = S.card :=
        card_image_of_injective S Subtype.val_injective
      have bound := g.zeroHall sub
      rw [size] at bound
      refine bound.trans ?_
      simpa [slots] using card_le_card incl
    · rw [not_nonempty_iff_eq_empty.mp hs, card_empty]
      exact Nat.zero_le _
  obtain ⟨f,inj,hf⟩ := (Finset.all_card_le_biUnion_card_iff_existsInjective' R).mp hall
  refine ⟨f,inj,?_⟩
  intro z v eq
  have h := hf z
  rw [eq] at h
  exact mem_filter.mp (inl_mem_disjSum.mp h)

end Least
end
end Eastern
