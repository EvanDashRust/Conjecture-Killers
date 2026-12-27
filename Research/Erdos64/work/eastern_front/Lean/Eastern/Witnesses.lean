import Eastern.Components

/-! The counting and localization of double witnesses. -/
namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type} {G : SimpleGraph V} {C D : Finset V} {v : V}

theorem cnt_union (G : SimpleGraph V) (v : V) (dis : Disjoint C D) :
    cnt G (C ∪ D) v = cnt G C v + cnt G D v := by
  unfold cnt
  rw [filter_union, card_union_of_disjoint (disjoint_filter_filter dis)]

variable [Fintype V] {f : Finset V → V}

def Assignment (G : SimpleGraph V) (f : Finset V → V) : Prop :=
  ∀ C ∈ jobs G, f C ∈ high G ∧ cnt G (univ \ C) (f C) ≤ 2

theorem Least.assign (g : Least G) : ∃ f, Assignment G f := by
  have all : ∀ C : Finset V, ∃ w : V, C ∈ jobs G →
      w ∈ high G ∧ cnt G (univ \ C) w ≤ 2 := by
    intro C
    by_cases hc : C ∈ jobs G
    · obtain ⟨w,h,k⟩ := g.witness hc
      exact ⟨w,fun _ => ⟨h,k⟩⟩
    obtain ⟨w⟩ := g.pos
    exact ⟨w,fun j => (hc j).elim⟩
  choose f hf using all
  exact ⟨f,hf⟩

def owned (G : SimpleGraph V) (f : Finset V → V) (v : V) : Finset (Finset V) :=
  (jobs G).filter (fun C => f C = v)

def doubles (G : SimpleGraph V) (f : Finset V → V) : Finset V :=
  (high G).filter fun v => 2 ≤ (owned G f v).card

def twins (G : SimpleGraph V) (f : Finset V → V) : Finset (Finset V) :=
  (jobs G).filter fun C => f C ∈ doubles G f

def rest (G : SimpleGraph V) (f : Finset V → V) : Finset V :=
  high G \ doubles G f

theorem mem_owned : C ∈ owned G f v ↔ C ∈ jobs G ∧ f C = v := mem_filter
theorem mem_twins : C ∈ twins G f ↔ C ∈ jobs G ∧ f C ∈ doubles G f := mem_filter
theorem mem_doubles : v ∈ doubles G f ↔ v ∈ high G ∧ 2 ≤ (owned G f v).card := mem_filter
theorem doubles_sub (G : SimpleGraph V) (f : Finset V → V) : doubles G f ⊆ high G :=
  filter_subset _ _
theorem twins_sub (G : SimpleGraph V) (f : Finset V → V) :
    twins G f ⊆ pieces G (layer G) := (filter_subset _ _).trans (jobs_sub G)
theorem rest_sub (G : SimpleGraph V) (f : Finset V → V) : rest G f ⊆ high G := sdiff_subset

namespace Assignment
variable (hf : Assignment G f)
include hf

theorem cost (h : C ∈ owned G f v) : v ∈ high G ∧ cnt G univ v ≤ cnt G C v + 2 := by
  obtain ⟨j,rfl⟩ := mem_owned.mp h
  obtain ⟨a,b⟩ := hf C j
  have := cnt_sdiff G (subset_univ C) (f C)
  exact ⟨a,by omega⟩

/-- No other contact is possible once two distinct pieces are assigned. -/
theorem two (c : C ∈ owned G f v) (d : D ∈ owned G f v) (ne : C ≠ D) :
    cnt G C v = 2 ∧ cnt G D v = 2 ∧ cnt G univ v = 4 ∧
      ∀ x, G.Adj v x → x ∈ C ∨ x ∈ D := by
  obtain ⟨a,b⟩ := hf.cost c
  have e := (hf.cost d).2
  have m := mem_high.mp a
  have dis := piece_disjoint (jobs_sub G (mem_owned.mp c).1)
      (jobs_sub G (mem_owned.mp d).1) ne
  have u := cnt_union G v dis
  have le := cnt_mono G (subset_univ (C ∪ D)) v
  refine ⟨by omega,by omega,by omega,?_⟩
  have eq : (C ∪ D).filter (G.Adj v) = univ.filter (G.Adj v) :=
    eq_of_subset_of_card_le (filter_subset_filter _ (subset_univ _))
      (show cnt G univ v ≤ cnt G (C ∪ D) v by omega)
  intro x hx
  have mem : x ∈ (C ∪ D).filter (G.Adj v) := eq.symm ▸ mem_filter.mpr ⟨mem_univ _,hx⟩
  exact mem_union.mp (mem_filter.mp mem).1

theorem twoPieces (d : v ∈ doubles G f) :
    ∃ A ∈ owned G f v, ∃ B ∈ owned G f v, A ≠ B ∧
      (∀ x, G.Adj v x → x ∈ A ∨ x ∈ B) ∧ owned G f v = {A,B} := by
  obtain ⟨A,a,B,b,ne⟩ := one_lt_card.mp (mem_doubles.mp d).2
  have localized := (hf.two a b ne).2.2.2
  refine ⟨A,a,B,b,ne,localized,Subset.antisymm ?_ ?_⟩
  · intro C c
    obtain ⟨hi,charge⟩ := hf.cost c
    have highV := mem_high.mp hi
    obtain ⟨x,xc,hx⟩ := cnt_pos.mp (show 0 < cnt G C v by omega)
    have pc := jobs_sub G (mem_owned.mp c).1
    rcases localized x hx with xa|xb
    · exact mem_insert.mpr (.inl (piece_same pc (jobs_sub G (mem_owned.mp a).1) xc xa))
    exact mem_insert.mpr (.inr (mem_singleton.mpr
      (piece_same pc (jobs_sub G (mem_owned.mp b).1) xc xb)))
  · intro C c
    simp only [mem_insert,mem_singleton] at c
    rcases c with rfl|rfl
    · exact a
    · exact b

theorem two_card (d : v ∈ doubles G f) : (owned G f v).card = 2 := by
  obtain ⟨A,_,B,_,ne,_,eq⟩ := hf.twoPieces d
  rw [eq,card_pair ne]

theorem twin_count (c : C ∈ twins G f) : cnt G C (f C) = 2 := by
  obtain ⟨j,d⟩ := mem_twins.mp c
  have own := mem_owned.mpr (show C ∈ jobs G ∧ f C = f C from ⟨j,rfl⟩)
  obtain ⟨A,a,B,b,ne,_,_⟩ := hf.twoPieces d
  by_cases eq : C = A
  · exact (hf.two own b (eq.symm ▸ ne)).1
  exact (hf.two own a eq).1

theorem localize (c : C ∈ pieces G (layer G)) {x : V} (xc : x ∈ C)
    (d : v ∈ doubles G f) (e : G.Adj x v) :
    C ∈ twins G f ∧ f C = v := by
  obtain ⟨A,a,B,b,_,h,_⟩ := hf.twoPieces d
  have own : C ∈ owned G f v := by
    rcases h x e.symm with xa|xb
    · exact (piece_same c (jobs_sub G (mem_owned.mp a).1) xc xa).symm ▸ a
    exact (piece_same c (jobs_sub G (mem_owned.mp b).1) xc xb).symm ▸ b
  obtain ⟨j,eq⟩ := mem_owned.mp own
  exact ⟨mem_twins.mpr ⟨j,eq.symm ▸ d⟩,eq⟩

theorem jobs_bound : (jobs G).card ≤ (high G).card + (doubles G f).card := by
  have eq : ∑ v ∈ high G, (owned G f v).card = (jobs G).card := by
    unfold owned
    rw [sum_card_fiberwise_eq_card_filter (jobs G) (high G) f, filter_true_of_mem]
    exact fun C hc => (hf C hc).1
  rw [← eq]
  calc
    _ ≤ ∑ v ∈ high G, (1 + if 2 ≤ (owned G f v).card then 1 else 0) := by
      refine sum_le_sum fun v hv => ?_
      split
      · rename_i h
        exact (hf.two_card (mem_doubles.mpr ⟨hv,h⟩)).le
      · omega
    _ = _ := by simp [sum_add_distrib, sum_boole, doubles]

theorem twins_card : (twins G f).card = 2 * (doubles G f).card := by
  unfold twins
  rw [← sum_card_fiberwise_eq_card_filter]
  calc
    _ = ∑ _ ∈ doubles G f, (2 : ℕ) := sum_congr rfl fun v hv => hf.two_card hv
    _ = _ := by simp [Nat.mul_comm]

end Assignment
end
end Eastern
