import Eastern.Minimum

/-! Layer counts at an unrestricted minimum. -/

namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type} {G : SimpleGraph V} {S T : Finset V} {v : V}

theorem cnt_mono (G : SimpleGraph V) (h : S ⊆ T) (v : V) : cnt G S v ≤ cnt G T v :=
  card_le_card (filter_subset_filter (G.Adj v) h)

theorem cnt_sdiff (G : SimpleGraph V) (h : T ⊆ S) (v : V) :
    cnt G (S \ T) v + cnt G T v = cnt G S v := by
  unfold cnt
  rw [show (S \ T).filter (G.Adj v) = S.filter (G.Adj v) \ T.filter (G.Adj v) by
    ext; simp; tauto]
  exact card_sdiff_add_card_eq_card (filter_subset_filter _ h)

theorem cnt_pos : 0 < cnt G S v ↔ ∃ w ∈ S, G.Adj v w := by
  simp [cnt, card_pos, filter_nonempty_iff]

theorem cnt_pair {a b : V} (ha : a ∈ S) (hb : b ∈ S) (na : G.Adj v a)
    (nb : G.Adj v b) (ab : a ≠ b) : 2 ≤ cnt G S v :=
  one_lt_card.mpr ⟨a, mem_filter.mpr ⟨ha, na⟩, b, mem_filter.mpr ⟨hb, nb⟩, ab⟩

theorem cnt_zero (h : ∀ w ∈ S, ¬ G.Adj v w) : cnt G S v = 0 := by
  by_contra! hne
  obtain ⟨w, hw, e⟩ := cnt_pos.mp (Nat.pos_of_ne_zero hne)
  exact h w hw e

theorem cnt_le (G : SimpleGraph V) (S : Finset V) (v : V) : cnt G S v ≤ S.card :=
  card_filter_le _ _

theorem cnt_swap (G : SimpleGraph V) (A B : Finset V) :
    ∑ v ∈ A, cnt G B v = ∑ v ∈ B, cnt G A v := by
  unfold cnt
  simp_rw [card_filter]
  rw [sum_comm]
  exact sum_congr rfl fun v _ => sum_congr rfl fun w _ => by rw [adj_comm]

variable [Fintype V]

theorem cnt_full (G : SimpleGraph V) (v : V) : cnt G univ v = G.degree v := by
  rw [← G.card_neighborFinset_eq_degree, neighborFinset_eq_filter]
  rfl

def high (G : SimpleGraph V) : Finset V := univ.filter fun v => 4 ≤ cnt G univ v
def low (G : SimpleGraph V) : Finset V := univ \ high G
def zero (G : SimpleGraph V) : Finset V := (low G).filter fun v => cnt G (high G) v = 0
def layer (G : SimpleGraph V) : Finset V := low G \ zero G
def both (G : SimpleGraph V) : Finset V := (layer G).filter fun v => 2 ≤ cnt G (high G) v

@[simp] theorem mem_high : v ∈ high G ↔ 4 ≤ cnt G univ v := by simp [high]
@[simp] theorem mem_low : v ∈ low G ↔ cnt G univ v < 4 := by simp [low]
@[simp] theorem mem_zero : v ∈ zero G ↔ v ∈ low G ∧ cnt G (high G) v = 0 :=
  mem_filter
@[simp] theorem mem_layer : v ∈ layer G ↔ v ∈ low G ∧ 0 < cnt G (high G) v := by
  rw [layer, mem_sdiff, mem_zero]
  rw [Nat.pos_iff_ne_zero]; tauto
@[simp] theorem mem_both : v ∈ both G ↔ v ∈ layer G ∧ 2 ≤ cnt G (high G) v :=
  mem_filter

theorem zero_low (G : SimpleGraph V) : zero G ⊆ low G := filter_subset _ _
theorem layer_low (G : SimpleGraph V) : layer G ⊆ low G := sdiff_subset
theorem both_layer (G : SimpleGraph V) : both G ⊆ layer G := filter_subset _ _
theorem sepHL (G : SimpleGraph V) : Disjoint (high G) (low G) :=
  disjoint_left.mpr fun _ hh hl => (not_lt_of_ge (mem_high.mp hh)) (mem_low.mp hl)
theorem sepLZ (G : SimpleGraph V) : Disjoint (layer G) (zero G) :=
  disjoint_left.mpr fun _ hd => (mem_sdiff.mp hd).2

namespace Least
variable (g : Least G)
include g

theorem cubic (hv : v ∈ low G) : cnt G univ v = 3 :=
  le_antisymm (Nat.le_of_lt_succ (mem_low.mp hv)) (g.degree v)

theorem independent {u v : V} (hu : u ∈ high G) (hv : v ∈ high G) :
    ¬ G.Adj u v := by
  intro e
  let K := G.deleteEdges {s(u,v)}
  let : DecidableRel K.Adj := fun a b => Classical.propDecidable _
  have less : K < G := by
    refine lt_of_le_not_ge (deleteEdges_le _) (fun back => ?_)
    have h : K.Adj u v := back e
    exact (deleteEdges_adj.mp h).2 rfl
  obtain ⟨z,hz⟩ := g.fewer K less
  let N := univ.filter (K.Adj z)
  let t := if z = u then v else u
  have incl : univ.filter (G.Adj z) ⊆ insert t N := by
    intro w hw
    obtain ⟨_,adj⟩ := mem_filter.mp hw
    by_cases eq : s(z,w) = s(u,v)
    · rcases Sym2.eq_iff.mp eq with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
      · simp [t]
      · simp [t,e.ne.symm]
    · exact mem_insert_of_mem (mem_filter.mpr ⟨mem_univ _, deleteEdges_adj.mpr ⟨adj,eq⟩⟩)
  have hle : cnt G univ z ≤ cnt K univ z + 1 :=
    (card_le_card incl).trans (card_insert_le t N)
  by_cases zu : z = u
  · subst z
    have := mem_high.mp hu
    omega
  by_cases zv : z = v
  · subst z
    have := mem_high.mp hv
    omega
  have strong : cnt G univ z ≤ cnt K univ z := by
    apply card_le_card
    intro w hw
    exact mem_filter.mpr ⟨mem_univ _, deleteEdges_adj.mpr
      ⟨(mem_filter.mp hw).2, fun h => by
        rcases Sym2.eq_iff.mp h with h|h
        · exact zu h.1
        · exact zv h.1⟩⟩
  have := g.degree z
  omega

theorem lowNeighbor (v : V) : ∃ z ∈ low G, G.Adj v z := by
  let S := univ.erase v
  have hcard : S.card + 1 = Fintype.card V := by
    simpa [S] using card_erase_add_one (mem_univ v)
  have n : 3 ≤ Fintype.card V := by
    simpa using (g.degree v).trans (cnt_le G univ v)
  obtain ⟨z,hz,h⟩ := g.small G g.clean S (card_pos.mp (by omega)) (by omega)
  have lower : cnt G univ z ≤ cnt G S z + 1 := by
    have sub : univ.filter (G.Adj z) ⊆ insert v (S.filter (G.Adj z)) := by
      intro w hw
      by_cases eq : w = v
      · exact mem_insert.mpr (.inl eq)
      exact mem_insert_of_mem (mem_filter.mpr ⟨mem_erase.mpr ⟨eq,mem_univ _⟩,
        (mem_filter.mp hw).2⟩)
    exact (card_le_card sub).trans (card_insert_le _ _)
  refine ⟨z,mem_low.mpr (by omega),?_⟩
  by_contra no
  have all : cnt G univ z ≤ cnt G S z := by
    apply card_le_card
    intro w hw
    have e := (mem_filter.mp hw).2
    exact mem_filter.mpr ⟨mem_erase.mpr ⟨fun eq => no (eq ▸ e.symm),mem_univ _⟩,e⟩
  have := g.degree z
  omega

theorem high_lt : (high G).card < Fintype.card V := by
  obtain ⟨x⟩ := g.pos
  obtain ⟨z,hz,_⟩ := g.lowNeighbor x
  have h := card_sdiff_add_card_eq_card (subset_univ (high G))
  change (low G).card + _ = _ at h
  rw [card_univ] at h
  have := card_pos.mpr (show (low G).Nonempty from ⟨_,hz⟩)
  omega

theorem low_count (hv : v ∈ low G) :
    cnt G (low G) v + cnt G (high G) v = 3 :=
  (cnt_sdiff G (subset_univ _) _).trans (g.cubic hv)

theorem high_cap (hv : v ∈ low G) : cnt G (high G) v ≤ 2 := by
  have := g.low_count hv
  have := cnt_pos.mpr (g.lowNeighbor v)
  omega

theorem layer_count (hv : v ∈ layer G) :
    cnt G (layer G) v + cnt G (zero G) v + cnt G (high G) v = 3 := by
  rw [show cnt G (layer G) v + cnt G (zero G) v = cnt G (low G) v from
    cnt_sdiff G (zero_low G) _]
  exact g.low_count (layer_low G hv)

theorem layer_cap (hv : v ∈ layer G) : cnt G (layer G) v ≤ 2 := by
  have := g.layer_count hv
  have := (mem_layer.mp hv).2
  omega


omit g in
theorem order_count : Fintype.card V = (high G).card + (zero G).card + (layer G).card := by
  have h := card_sdiff_add_card_eq_card (subset_univ (high G))
  have z := card_sdiff_add_card_eq_card (zero_low G)
  change (low G).card + _ = _ at h
  change (layer G).card + _ = _ at z
  rw [card_univ] at h
  omega

theorem degree_count :
    2 * G.edgeFinset.card + 4*(high G).card + (zero G).card =
      4 * Fintype.card V + (both G).card := by
  have L : ∑ v ∈ low G, cnt G univ v = (low G).card * 3 :=
    (sum_congr rfl fun _ h => g.cubic h).trans (by simp)
  have H : ∑ v ∈ high G, cnt G univ v = ∑ v ∈ low G, cnt G (high G) v := by
    rw [cnt_swap G (low G) (high G)]
    refine sum_congr rfl fun v hv => ?_
    have a := cnt_sdiff G (subset_univ (high G)) v
    rw [cnt_zero (fun w hw => g.independent hv hw),add_zero] at a
    exact a.symm
  have Z : ∑ v ∈ zero G, cnt G (high G) v = 0 :=
    sum_eq_zero fun _ hv => (mem_zero.mp hv).2
  have D : ∑ v ∈ layer G, cnt G (high G) v = (layer G).card + (both G).card := by
    have eq : ∀ v ∈ layer G, cnt G (high G) v =
        1 + if 2 ≤ cnt G (high G) v then (1:ℕ) else 0 := by
      intro v hv
      have := g.high_cap (layer_low G hv)
      have := (mem_layer.mp hv).2
      split <;> omega
    rw [sum_congr rfl eq, sum_add_distrib]
    simp [both, sum_boole]
  have LD := sum_sdiff (f:=cnt G (high G)) (zero_low G)
  change (∑ v ∈ layer G, cnt G (high G) v) + _ = _ at LD
  rw [Z, D, add_zero] at LD
  have tot : ∑ v, cnt G univ v = 2 * G.edgeFinset.card := by
    simp_rw [cnt_full]; exact G.sum_degrees_eq_twice_card_edges
  have splitAll := sum_sdiff (f:=cnt G univ) (subset_univ (high G))
  change (∑ v ∈ low G, cnt G univ v) + _ = _ at splitAll
  rw [tot, L, H, ← LD] at splitAll
  have z := card_sdiff_add_card_eq_card (zero_low G)
  change (layer G).card + _ = _ at z
  have := order_count (G:=G)
  omega

end Least
end
end Eastern
