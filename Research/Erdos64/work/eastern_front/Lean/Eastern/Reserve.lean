import Eastern.BasePacking
import Eastern.Accounting

/-!
Extra triples across the zero layer. Each positive-remainder piece touching
that layer has one previously reserved site. Its chosen center receives at
most three sites, and at load two or three contributes one extra triple.
-/
namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section
namespace Base
variable {V : Type} [Fintype V] {G : SimpleGraph V} {f : Finset V → V}
  {C D : Finset V} {x y : V} {t u : Triple V}
variable (P : Base G f)

def fiber (x : V) : Finset (Finset V) := (spare G).filter (fun C => P.z C = x)
def centers : Finset V := (zero G).filter fun x => 2 ≤ (P.fiber x).card

theorem in_fiber : C ∈ P.fiber x ↔ C ∈ spare G ∧ P.z C = x := mem_filter
theorem in_centers : x ∈ P.centers ↔ x ∈ zero G ∧ 2 ≤ (P.fiber x).card := mem_filter

theorem v_inj (hc : C ∈ spare G) (hd : D ∈ spare G) (eq : P.v C = P.v D) : C = D :=
  piece_same (spare_sub G hc) (spare_sub G hd) (P.reserve C hc).1
    (eq.symm ▸ (P.reserve D hd).1)

theorem v_mem (hc : C ∈ spare G) : P.v C ∈ layer G :=
  (mem_pieces.mp (spare_sub G hc)).1 (P.reserve C hc).1

theorem at_center (hc : C ∈ P.fiber x) :
    P.v C ∈ layer G ∧ G.Adj (P.v C) x := by
  obtain ⟨s,rfl⟩ := P.in_fiber.mp hc
  exact ⟨P.v_mem s,(P.reserve C s).2.2⟩

theorem max_load (g : Least G) (hx : x ∈ zero G) : (P.fiber x).card ≤ 3 := by
  rw [← g.cubic (zero_low G hx)]
  apply card_le_card_of_injOn P.v
  · intro C hc
    exact mem_filter.mpr ⟨mem_univ _,(P.at_center hc).2.symm⟩
  intro C hc D hd eq
  exact P.v_inj (P.in_fiber.mp hc).1 (P.in_fiber.mp hd).1 eq

theorem load (g : Least G) :
    2*(spare G).card ≤ 3*(zero G).card + 3*P.centers.card := by
  have total : ∑ x ∈ zero G, (P.fiber x).card = (spare G).card := by
    unfold fiber
    rw [sum_card_fiberwise_eq_card_filter (spare G) (zero G) P.z, filter_true_of_mem]
    exact fun C hc => (P.reserve C hc).2.1
  have each : ∀ x ∈ zero G, 2*(P.fiber x).card ≤
      3 + 3*(if 2 ≤ (P.fiber x).card then 1 else 0) := by
    intro x hx
    exact loadBudget (P.max_load g hx) le_rfl
  have h := sum_le_sum each
  rw [← mul_sum, total, sum_add_distrib, sum_const, ← mul_sum, sum_boole] at h
  simpa [centers, Nat.mul_comm] using h

/-- Precisely one triple centered at each receiving site of load at least two. -/
structure Chosen (P : Base G f) where
  extra : V → Triple V
  specification : ∀ x ∈ P.centers, ∃ C ∈ P.fiber x, ∃ D ∈ P.fiber x,
    C ≠ D ∧ extra x = ⟨P.v C,x,P.v D⟩

theorem choose_extra (g : Least G) : Nonempty (Chosen P) := by
  obtain ⟨v⟩ := g.pos
  have ex : ∀ x, ∃ t : Triple V, x ∈ P.centers → ∃ C ∈ P.fiber x,
      ∃ D ∈ P.fiber x, C ≠ D ∧ t = ⟨P.v C,x,P.v D⟩ := by
    intro x
    by_cases hx : x ∈ P.centers
    · obtain ⟨C,c,D,d,ne⟩ := one_lt_card.mp (P.in_centers.mp hx).2
      exact ⟨_, fun _ => ⟨C,c,D,d,ne,rfl⟩⟩
    exact ⟨⟨v,v,v⟩,fun h => (hx h).elim⟩
  choose extra he using ex
  exact ⟨⟨extra,he⟩⟩


namespace Chosen
variable {P : Base G f} (Q : Chosen P)

def additions : Finset (Triple V) := P.centers.image Q.extra
def full : Finset (Triple V) := P.all ∪ Q.additions

theorem center (hx : x ∈ P.centers) : (Q.extra x).m = x := by
  obtain ⟨_,_,_,_,_,e⟩ := Q.specification x hx
  rw [e]

theorem extra_number : Q.additions.card = P.centers.card := by
  apply card_image_of_injOn
  intro x hx y hy e
  exact (Q.center hx).symm.trans ((congrArg Triple.m e).trans (Q.center hy))

theorem extra_good (hx : x ∈ P.centers) : (Q.extra x).Good G (layer G) (low G) := by
  obtain ⟨C,c,D,d,ne,e⟩ := Q.specification x hx
  obtain ⟨l,h⟩ := P.at_center c
  obtain ⟨r,k⟩ := P.at_center d
  rw [e]
  refine ⟨l,r,?_,h,k.symm,fun eq =>
    ne (P.v_inj (P.in_fiber.mp c).1 (P.in_fiber.mp d).1 eq)⟩
  intro v hv
  simp only [Triple.sites,mem_insert,mem_singleton] at hv
  rcases hv with rfl|rfl|rfl
  · exact layer_low G l
  · exact zero_low G (P.in_centers.mp hx).1
  exact layer_low G r

theorem extra_site (hx : x ∈ P.centers) {v : V} (hv : v ∈ (Q.extra x).sites) :
    v = x ∨ ∃ C ∈ P.fiber x, v = P.v C := by
  obtain ⟨C,c,D,d,_,e⟩ := Q.specification x hx
  rw [e] at hv
  simp only [Triple.sites,mem_insert,mem_singleton] at hv
  rcases hv with h|h|h
  · exact .inr ⟨_,c,h⟩
  · exact .inl h
  exact .inr ⟨_,d,h⟩

theorem center_unique (hx : x ∈ P.centers) (hy : y ∈ P.centers)
    {v : V} (hv : v ∈ (Q.extra x).sites) (hw : v ∈ (Q.extra y).sites) : x = y := by
  rcases Q.extra_site hx hv with rfl|⟨C,c,rfl⟩
  · rcases Q.extra_site hy hw with eq|⟨D,d,h⟩
    · exact eq
    exact (Finset.disjoint_left.mp (sepLZ G) (P.at_center d).1
      (h ▸ (P.in_centers.mp hx).1)).elim
  rcases Q.extra_site hy hw with e|⟨D,d,h⟩
  · exact (Finset.disjoint_left.mp (sepLZ G) (P.at_center c).1
      (e.symm ▸ (P.in_centers.mp hy).1)).elim
  obtain ⟨sc,ec⟩ := P.in_fiber.mp c
  obtain ⟨sd,ed⟩ := P.in_fiber.mp d
  exact ec.symm.trans ((congrArg P.z (P.v_inj sc sd h)).trans ed)

theorem extra_packed : Packed G (layer G) (low G) Q.additions := by
  constructor
  · intro t ht
    obtain ⟨x,hx,rfl⟩ := mem_image.mp ht
    exact Q.extra_good hx
  intro t ht u hu ne
  obtain ⟨x,hx,rfl⟩ := mem_image.mp ht
  obtain ⟨y,hy,rfl⟩ := mem_image.mp hu
  exact Finset.disjoint_left.mpr fun _ hv hw =>
    ne (congrArg Q.extra (Q.center_unique hx hy hv hw))

theorem separate (g : Least G) (ht : t ∈ P.all) (hu : u ∈ Q.additions) :
    Disjoint t.sites u.sites := by
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hu
  apply Finset.disjoint_left.mpr
  intro v hv hw
  rcases Q.extra_site hx hw with rfl|⟨C,c,rfl⟩
  · exact Finset.disjoint_left.mp (sepLZ G) ((P.all_packed.1 _ ht).2.2.1 hv)
      (P.in_centers.mp hx).1
  exact P.unused g (P.in_fiber.mp c).1 ht hv


theorem disjoint (g : Least G) : Disjoint P.all Q.additions := by
  apply Finset.disjoint_left.mpr
  intro t ht hu
  have m : t.m ∈ t.sites := by simp [Triple.sites]
  exact Finset.disjoint_left.mp (Q.separate g ht hu) m m

theorem pack (g : Least G) : Packed G (layer G) (low G) Q.full := by
  constructor
  · intro t ht
    rcases mem_union.mp ht with h|h
    · obtain ⟨l,r,s,a,b,n⟩ := P.all_packed.1 _ h
      exact ⟨l,r,s.trans (layer_low G),a,b,n⟩
    exact Q.extra_packed.1 _ h
  intro t ht u hu ne
  rcases mem_union.mp ht with h|h <;> rcases mem_union.mp hu with k|k
  · exact P.all_packed.2 _ h _ k ne
  · exact Q.separate g h k
  · exact (Q.separate g k h).symm
  exact Q.extra_packed.2 _ h _ k ne

theorem extra_ok (hf : Assignment G f) (ht : t ∈ Q.additions) : ¬ bad G f t := by
  obtain ⟨x,hx,rfl⟩ := mem_image.mp ht
  obtain ⟨C,c,D,d,_,e⟩ := Q.specification x hx
  rw [e]
  have a := (P.in_fiber.mp c).1
  have b := (P.in_fiber.mp d).1
  exact fun h => h.elim (hf.spare_ok a (P.reserve C a).1) (hf.spare_ok b (P.reserve D b).1)

theorem losses (hf : Assignment G f) :
    ((layer G).filter (lost G f)).card + 2*(Q.full.filter (bad G f)).card ≤
      4*(doubles G f).card := by
  have h : Q.additions.filter (bad G f) = ∅ := by
    apply eq_empty_iff_forall_notMem.mpr
    intro t h
    exact Q.extra_ok hf (mem_filter.mp h).1 (mem_filter.mp h).2
  rw [full,filter_union,h,union_empty]
  exact P.losses hf

theorem order (g : Least G) :
    Fintype.card V ≤ (high G).card + 4*(zero G).card + 3*Q.full.card + 2*(jobs G).card := by
  rw [Least.order_count (G := G),full,card_union_of_disjoint (Q.disjoint g),Q.extra_number]
  have := P.size
  have := P.load g
  omega

end Chosen
end Base
end
end Eastern
