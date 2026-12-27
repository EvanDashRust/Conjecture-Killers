import Eastern.Witnesses
import Eastern.Piece

/-!
Alice's packing with one protected site per piece. A site with two high
neighbors is lost to the first projection when fewer than two remain.
An endpoint is blocked in the second projection when none remain.
-/

namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type} [Fintype V] {G : SimpleGraph V} {f : Finset V → V}
  {C B : Finset V} {x : V} {T : Finset (Triple V)}

def lost (G : SimpleGraph V) (f : Finset V → V) (x : V) : Prop :=
  x ∈ both G ∧ cnt G (rest G f) x < 2

def blocked (G : SimpleGraph V) (f : Finset V → V) (x : V) : Prop :=
  cnt G (rest G f) x = 0

def bad (G : SimpleGraph V) (f : Finset V → V) (t : Triple V) : Prop :=
  blocked G f t.l ∨ blocked G f t.r

namespace Assignment
variable (hf : Assignment G f)
include hf

theorem site_contact (hc : C ∈ pieces G (layer G)) (hx : x ∈ C)
    (h : lost G f x ∨ blocked G f x) :
    C ∈ twins G f ∧ G.Adj (f C) x := by
  have count := cnt_sdiff G (doubles_sub G f) x
  have hpos := (mem_layer.mp ((mem_pieces.mp hc).1 hx)).2
  change cnt G (rest G f) x + _ = _ at count
  have hd : 0 < cnt G (doubles G f) x := by
    rcases h with h|h
    · have := (mem_both.mp h.1).2
      have := h.2
      omega
    · unfold blocked at h
      omega
  obtain ⟨v,hv,he⟩ := cnt_pos.mp hd
  obtain ⟨tc,eq⟩ := hf.localize hc hx hv he
  exact ⟨tc,eq.symm ▸ he.symm⟩

theorem at_most_one (hc : C ∈ pieces G (layer G)) (hx : x ∈ C) :
    cnt G (doubles G f) x ≤ 1 := by
  apply card_le_one.mpr
  intro u hu v hv
  obtain ⟨du,eu⟩ := mem_filter.mp hu
  obtain ⟨dv,ev⟩ := mem_filter.mp hv
  exact (hf.localize hc hx du eu).2.symm.trans (hf.localize hc hx dv ev).2

theorem distinct_costs (hc : C ∈ pieces G (layer G)) (hx : x ∈ C)
    (l : lost G f x) : ¬ blocked G f x := by
  intro e
  unfold blocked rest at e
  have := cnt_sdiff G (doubles_sub G f) x
  have := (mem_both.mp l.1).2
  have := hf.at_most_one hc hx
  omega

theorem local_budget (hc : C ∈ pieces G (layer G)) :
    (C.filter (lost G f)).card + (C.filter (blocked G f)).card ≤
      if C ∈ twins G f then 2 else 0 := by
  have dis : Disjoint (C.filter (lost G f)) (C.filter (blocked G f)) := by
    apply Finset.disjoint_left.mpr
    intro x hl hb
    exact hf.distinct_costs hc (mem_filter.mp hl).1 (mem_filter.mp hl).2 (mem_filter.mp hb).2
  let S := C.filter (lost G f) ∪ C.filter (blocked G f)
  have facts : ∀ x ∈ S, C ∈ twins G f ∧ x ∈ C.filter (G.Adj (f C)) := by
    intro x hx
    have h : x ∈ C ∧ (lost G f x ∨ blocked G f x) := by
      rcases mem_union.mp hx with h|h
      · exact ⟨(mem_filter.mp h).1,.inl (mem_filter.mp h).2⟩
      exact ⟨(mem_filter.mp h).1,.inr (mem_filter.mp h).2⟩
    obtain ⟨a,b⟩ := hf.site_contact hc h.1 h.2
    exact ⟨a,mem_filter.mpr ⟨h.1,b⟩⟩
  rw [← card_union_of_disjoint dis]
  split
  · rename_i tw
    rw [← hf.twin_count tw]
    exact card_le_card (fun _ hx => (facts _ hx).2)
  · rename_i ntw
    have empty : S = ∅ := eq_empty_iff_forall_notMem.mpr fun x hx => ntw (facts x hx).1
    change S.card ≤ 0
    simp [empty]

theorem spare_ok (hs : C ∈ spare G) (hx : x ∈ C) : ¬ blocked G f x := by
  intro bl
  have twin := (hf.site_contact (spare_sub G hs) hx (.inr bl)).1
  exact disjoint_left.mp (jobs_spare G) (mem_twins.mp twin).1 hs

end Assignment

/-- A blocked endpoint is protected when possible. At a positive remainder
    path touching the zero layer, choose a boundary site instead. -/
structure Plan (G : SimpleGraph V) (f : Finset V → V) where
  v : Finset V → V
  z : Finset V → V
  block : ∀ C ∈ pieces G (layer G), (C.filter (blocked G f)).Nonempty →
    v C ∈ C.filter (blocked G f)
  reserve : ∀ C ∈ spare G, v C ∈ C ∧ z C ∈ zero G ∧ G.Adj (v C) (z C)

theorem Assignment.plan (hf : Assignment G f) (g : Least G) : Nonempty (Plan G f) := by
  obtain ⟨y⟩ := g.pos
  have all : ∀ C : Finset V, ∃ x z : V,
      (C ∈ pieces G (layer G) → (C.filter (blocked G f)).Nonempty →
        x ∈ C.filter (blocked G f)) ∧
      (C ∈ spare G → x ∈ C ∧ z ∈ zero G ∧ G.Adj x z) := by
    intro C
    by_cases hs : C ∈ spare G
    · obtain ⟨x,xc,z,hz,e⟩ := (mem_spare.mp hs).2.2
      refine ⟨x,z,?_,fun _ => ⟨xc,hz,e⟩⟩
      rintro _ ⟨u,hu⟩
      exact (hf.spare_ok hs (mem_filter.mp hu).1 (mem_filter.mp hu).2).elim
    by_cases hb : (C.filter (blocked G f)).Nonempty
    · obtain ⟨x,hx⟩ := hb
      exact ⟨x,y,fun _ _ => hx,fun hc => (hs hc).elim⟩
    exact ⟨y,y,fun _ h => (hb h).elim,fun hc => (hs hc).elim⟩
  choose v z h using all
  exact ⟨⟨v,z,fun C => (h C).1,fun C => (h C).2⟩⟩


structure Base (G : SimpleGraph V) (f : Finset V → V) extends Plan G f where
  tile : Finset V → Finset (Triple V)
  localPack : ∀ C ∈ pieces G (layer G), Packed G C C (tile C)
  count : ∀ C ∈ pieces G (layer G), (tile C).card = C.card / 3
  protect : ∀ C ∈ pieces G (layer G), C.card % 3 ≠ 0 →
    ∀ t ∈ tile C, t.l ≠ v C ∧ t.r ≠ v C

theorem Assignment.base (hf : Assignment G f) (g : Least G) : Nonempty (Base G f) := by
  obtain ⟨P⟩ := hf.plan g
  have all : ∀ C : Finset V, ∃ T, C ∈ pieces G (layer G) →
      Packed G C C T ∧ T.card = C.card / 3 ∧
      (C.card % 3 ≠ 0 → ∀ t ∈ T, t.l ≠ P.v C ∧ t.r ≠ P.v C) := by
    intro C
    by_cases hc : C ∈ pieces G (layer G)
    · obtain ⟨sub,ne,_,conn⟩ := mem_pieces.mp hc
      obtain ⟨T,hT⟩ := packPiece G C ne conn
        (fun v hv => (cnt_mono G sub v).trans (g.layer_cap (sub hv))) (P.v C)
      exact ⟨T, fun _ => hT⟩
    exact ⟨∅,fun h => (hc h).elim⟩
  choose tile h using all
  exact ⟨⟨P,tile,fun C hc => (h C hc).1, fun C hc => (h C hc).2.1,
      fun C hc => (h C hc).2.2⟩⟩

namespace Base
variable (P : Base G f) {t u : Triple V}

def all : Finset (Triple V) := (pieces G (layer G)).biUnion P.tile

theorem good (hc : C ∈ pieces G (layer G)) (ht : t ∈ P.tile C) :
    t.Good G C C := (P.localPack C hc).1 t ht

theorem disjoint (hc : C ∈ pieces G (layer G)) (hb : B ∈ pieces G (layer G))
    (ht : t ∈ P.tile C) (hu : u ∈ P.tile B) (ne : t ≠ u) :
    Disjoint t.sites u.sites := by
  by_cases h : C = B
  · subst B
    exact (P.localPack C hc).2 t ht u hu ne
  exact Disjoint.mono (P.good hc ht).2.2.1 (P.good hb hu).2.2.1 (piece_disjoint hc hb h)

theorem sep : (↑(pieces G (layer G)) : Set (Finset V)).PairwiseDisjoint P.tile := by
  intro C hc B hb ne
  apply Finset.disjoint_left.mpr
  intro t ht hu
  exact ne (piece_same hc hb (P.good hc ht).1 (P.good hb hu).1)

theorem all_packed : Packed G (layer G) (layer G) P.all := by
  constructor
  · intro t ht
    obtain ⟨C,hc,ht⟩ := mem_biUnion.mp ht
    obtain ⟨l,r,s,e,b,ne⟩ := P.good hc ht
    have h := (mem_pieces.mp hc).1
    exact ⟨h l,h r,s.trans h,e,b,ne⟩
  intro t ht u hu ne
  obtain ⟨C,hc,ht⟩ := mem_biUnion.mp ht
  obtain ⟨B,hb,hu⟩ := mem_biUnion.mp hu
  exact P.disjoint hc hb ht hu ne

/-- A reserved vertex has at most one neighbor in the layer, so the
    protection from being an outer site also keeps it out of the middle. -/
theorem unused (g : Least G) (hs : C ∈ spare G) (ht : t ∈ P.all) :
    P.v C ∉ t.sites := by
  obtain ⟨vc,z,e⟩ := P.reserve C hs
  obtain ⟨pc,res,_⟩ := mem_spare.mp hs
  obtain ⟨B,hb,ht⟩ := mem_biUnion.mp ht
  intro h
  have eq := piece_same pc hb vc ((P.good hb ht).2.2.1 h)
  subst B
  obtain ⟨l,r⟩ := P.protect C pc res t ht
  have mid : t.m = P.v C := by
    simp only [Triple.sites,mem_insert,mem_singleton] at h
    rcases h with h|h|h
    · exact (l h.symm).elim
    · exact h.symm
    exact (r h.symm).elim
  have sub := (mem_pieces.mp pc).1
  obtain ⟨lc,rc,_,e₁,e₂,ne⟩ := P.good pc ht
  have pair := cnt_pair (sub lc) (sub rc) e₁.symm e₂ ne
  rw [mid] at pair
  have := cnt_pos.mpr ⟨_,z,e⟩
  have := g.layer_count (sub vc)
  have := (mem_layer.mp (sub vc)).2
  omega


def pickBad (G : SimpleGraph V) (f : Finset V → V) (t : Triple V) : V :=
  if blocked G f t.l then t.l else t.r

theorem pick_spec (hb : bad G f t) :
    blocked G f (pickBad G f t) ∧ (pickBad G f t = t.l ∨ pickBad G f t = t.r) := by
  unfold pickBad
  split
  · exact ⟨by assumption, .inl rfl⟩
  rename_i hn
  exact ⟨hb.resolve_left hn,.inr rfl⟩

theorem pick_mem (hb : bad G f t) : pickBad G f t ∈ t.sites := by
  simp only [Triple.sites, mem_insert, mem_singleton]
  exact (pick_spec hb).2.imp_right Or.inr

theorem local_loss (hf : Assignment G f) (hc : C ∈ pieces G (layer G)) :
    (C.filter (lost G f)).card + 2*((P.tile C).filter (bad G f)).card ≤
      2 * (if C ∈ twins G f then 1 else 0) := by
  have budget := hf.local_budget hc
  by_cases pos : ((P.tile C).filter (bad G f)).Nonempty
  · obtain ⟨t,ht⟩ := pos
    obtain ⟨tm,bt⟩ := mem_filter.mp ht
    have ix := (P.good hc tm).2.2.1 (pick_mem bt)
    have blockedX := (pick_spec bt).1
    have twin := (hf.site_contact hc ix (.inr blockedX)).1
    have rem := (mem_jobs.mp (mem_twins.mp twin).1).2.1
    have vB := P.block C hc ⟨_,mem_filter.mpr ⟨ix,blockedX⟩⟩
    have count : ((P.tile C).filter (bad G f)).card ≤
        ((C.filter (blocked G f)).erase (P.v C)).card := by
      apply card_le_card_of_injOn (pickBad G f)
      · intro u hu
        obtain ⟨um,bu⟩ := mem_filter.mp hu
        have uv := P.protect C hc rem u um
        exact mem_erase.mpr ⟨fun eq => (pick_spec bu).2.elim
          (fun l => uv.1 (l.symm.trans eq)) (fun r => uv.2 (r.symm.trans eq)),
          mem_filter.mpr ⟨(P.good hc um).2.2.1 (pick_mem bu),(pick_spec bu).1⟩⟩
      intro u hu v hv eq
      obtain ⟨um,bu⟩ := mem_filter.mp hu
      obtain ⟨vm,bv⟩ := mem_filter.mp hv
      by_contra ne
      exact Finset.disjoint_left.mp ((P.localPack C hc).2 _ um _ vm ne)
        (pick_mem bu) (eq.symm ▸ pick_mem bv)
    simp only [twin, ↓reduceIte] at budget ⊢
    have := card_erase_add_one vB
    omega
  rw [not_nonempty_iff_eq_empty.mp pos, card_empty]
  by_cases tw : C ∈ twins G f <;> simp only [tw, ↓reduceIte] at budget ⊢ <;> omega

theorem losses (hf : Assignment G f) :
    ((layer G).filter (lost G f)).card + 2*(P.all.filter (bad G f)).card ≤
      4*(doubles G f).card := by
  have dis : (↑(pieces G (layer G)) : Set (Finset V)).PairwiseDisjoint
      (fun C => (P.tile C).filter (bad G f)) := by
    intro C hc B hb ne
    exact Disjoint.mono (filter_subset _ _) (filter_subset _ _) (P.sep hc hb ne)
  have h := sum_le_sum fun C hc => P.local_loss hf (C := C) hc
  rw [sum_add_distrib, piece_filter, ← mul_sum, ← mul_sum, sum_boole,
    filter_mem_eq_inter, inter_eq_right.mpr (twins_sub G f), hf.twins_card] at h
  rw [all, filter_biUnion,card_biUnion dis]
  simpa only [Nat.cast_id, ← Nat.mul_assoc] using h


theorem size :
    (layer G).card ≤ 3*P.all.card + 2*(jobs G).card + 2*(spare G).card := by
  have cost : ∀ C ∈ pieces G (layer G), C.card ≤
      3*(P.tile C).card + 2*(if C ∈ jobs G then 1 else 0) +
      2*(if C ∈ spare G then 1 else 0) := by
    intro C hc
    rw [P.count C hc]
    by_cases h : C.card % 3 = 0
    · omega
    by_cases touch : touches G C
    · have := mem_spare.mpr ⟨hc,h,touch⟩
      simp only [this, ↓reduceIte]
      omega
    have := mem_jobs.mpr ⟨hc,h,touch⟩
    simp only [this, ↓reduceIte]
    omega
  have sum := sum_le_sum cost
  rw [piece_cards,sum_add_distrib,sum_add_distrib,← mul_sum,← mul_sum,← mul_sum,
    sum_boole,sum_boole,filter_mem_eq_inter,filter_mem_eq_inter,
    inter_eq_right.mpr (jobs_sub G),inter_eq_right.mpr (spare_sub G)] at sum
  rw [all,card_biUnion P.sep]
  simpa using sum

end Base
end
end Eastern
