import Eastern.Core

/-!
Triple packing in a connected finite set of maximum internal degree two.

A longest simple path covers the whole set, including in the cycle case.
Use the first available slack vertex, if needed, to shift a suffix of the
packing by one. A protected left end is skipped, while a protected right
end becomes the middle of a shifted triple.
-/

namespace Eastern

open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type}

namespace Piece

/-- A simple path on the first n indices. -/
structure Chain (G : SimpleGraph V) (C : Finset V) (n : ℕ) (f : ℕ → V) : Prop where
  mem : ∀ i, i < n → f i ∈ C
  inj : ∀ i j, i < n → j < n → f i = f j → i = j
  step : ∀ i, i + 1 < n → G.Adj (f i) (f (i+1))

variable {G : SimpleGraph V} {C : Finset V} {n : ℕ} {f : ℕ → V}

theorem Chain.sub (h : Chain G C n f) : (range n).image f ⊆ C := by
  intro x hx
  obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
  exact h.mem i (mem_range.mp hi)

theorem Chain.card (h : Chain G C n f) : ((range n).image f).card = n := by
  have hinj : Set.InjOn f ↑(range n) := by
    intro i hi j hj
    exact h.inj i j (mem_range.mp hi) (mem_range.mp hj)
  rw [card_image_of_injOn hinj, card_range]

theorem Chain.le (h : Chain G C n f) : n ≤ C.card := by
  have hle := card_le_card h.sub
  rwa [h.card] at hle

theorem Chain.rev (h : Chain G C n f) :
    Chain G C n (fun i => f (n-1-i)) := by
  constructor
  · intro i hi
    exact h.mem _ (by omega)
  · intro i j hi hj he
    have := h.inj (n-1-i) (n-1-j) (by omega) (by omega) he
    omega
  · intro i hi
    have hstep := h.step (n-1-(i+1)) (by omega)
    rw [show n-1-(i+1)+1 = n-1-i by omega] at hstep
    exact hstep.symm

theorem Chain.append (h : Chain G C n f) {x : V} (hx : x ∈ C)
    (hout : ∀ i, i < n → f i ≠ x) (ha : G.Adj (f (n-1)) x) :
    ∃ g, Chain G C (n+1) g := by
  refine ⟨fun i => if i = n then x else f i, ?_⟩
  constructor
  · intro i hi
    split
    · exact hx
    · exact h.mem i (by omega)
  · intro i j hi hj he
    split at he <;> split at he
    · omega
    · exact False.elim (hout j (by omega) he.symm)
    · exact False.elim (hout i (by omega) he)
    · exact h.inj i j (by omega) (by omega) he
  · intro i hi
    have hne : i ≠ n := by omega
    simp only [ite_eq_right hne]
    split
    · rwa [show i = n-1 by omega]
    · exact h.step i (by omega)

/-- An interior vertex has no further neighbor in the piece. -/
theorem Chain.no_extra (h : Chain G C n f)
    (hd : ∀ v ∈ C, cnt G C v ≤ 2) {i : ℕ} (hi : 0 < i) (hj : i+1 < n)
    {x : V} (hx : x ∈ C) (hout : ∀ j, j < n → f j ≠ x) (ha : G.Adj (f i) x) :
    False := by
  have hprev := (h.step (i-1) (by omega)).symm
  rw [show i-1+1 = i by omega] at hprev
  have hsub : ({f (i-1), f (i+1), x} : Finset V) ⊆ C.filter (G.Adj (f i)) := by
    intro y hy
    simp only [mem_insert, mem_singleton] at hy
    rcases hy with rfl | rfl | rfl
    · exact mem_filter.mpr ⟨h.mem _ (by omega), hprev⟩
    · exact mem_filter.mpr ⟨h.mem _ hj, h.step _ hj⟩
    · exact mem_filter.mpr ⟨hx, ha⟩
  have hdiff : f (i-1) ≠ f (i+1) := by
    intro he
    have := h.inj _ _ (by omega) hj he
    omega
  have hbound := (card_le_card hsub).trans (hd _ (h.mem i (by omega)))
  have hmem : f (i-1) ∉ ({f (i+1), x} : Finset V) := by
    simp [hdiff, hout _ (show i-1<n by omega)]
  have hmem' : f (i+1) ∉ ({x} : Finset V) := by simp [hout _ hj]
  rw [card_insert_of_notMem hmem, card_insert_of_notMem hmem', card_singleton] at hbound
  omega

/-- A longest path covers a connected graph of maximum degree two. -/
theorem spanning (hC : C.Nonempty) (hc : Joined G C)
    (hd : ∀ v ∈ C, cnt G C v ≤ 2) : ∃ f, Chain G C C.card f := by
  let P : ℕ → Prop := fun l => ∃ g, Chain G C l g
  have hp : P 1 := by
    obtain ⟨x,hx⟩ := hC
    exact ⟨fun _ => x, fun _ _ => hx, fun i j hi hj _ => by omega,
      fun i hi => by omega⟩
  let m := Nat.findGreatest P C.card
  have hle : 1 ≤ C.card := card_pos.mpr hC
  have hpos : 1 ≤ m := Nat.le_findGreatest hle hp
  have hmax : ¬ P (m+1) := by
    intro hm
    obtain ⟨g, hg⟩ := hm
    have hbad : m+1 ≤ m := Nat.le_findGreatest hg.le ⟨g, hg⟩
    omega
  obtain ⟨g,h⟩ : P m := Nat.findGreatest_spec hle hp
  have hne : ((range m).image g).Nonempty :=
    ⟨g 0, mem_image.mpr ⟨0, mem_range.mpr hpos, rfl⟩⟩
  have heq : (range m).image g = C := by
    apply hc _ h.sub hne
    intro y hy x hx ha
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hy
    have hi' := mem_range.mp hi
    by_contra hn
    have hout : ∀ j, j < m → g j ≠ x := by
      intro j hj hjx
      exact hn (mem_image.mpr ⟨j, mem_range.mpr hj, hjx⟩)
    by_cases hend : i = m-1
    · rw [hend] at ha
      exact hmax (h.append hx hout ha)
    by_cases hstart : i = 0
    · rw [hstart] at ha
      apply hmax
      apply h.rev.append hx
      · intro j hj
        exact hout _ (by omega)
      · simpa using ha
    exact h.no_extra hd (by omega) (by omega) hx hout ha
  have hcard := h.card
  rw [heq] at hcard
  rw [hcard]
  exact ⟨g,h⟩

/-- Shift a suffix by one if the unshifted packing would use v as an end. -/
def start (n : ℕ) (f : ℕ → V) (v : V) (i : ℕ) : ℕ :=
  3*i + if n%3 ≠ 0 ∧ ∃ j ≤ i, f (3*j) = v ∨ f (3*j+2) = v then 1 else 0

def block (n : ℕ) (f : ℕ → V) (v : V) (i : ℕ) : Triple V :=
  let b := start n f v i
  ⟨f b, f (b+1), f (b+2)⟩

theorem last_lt (v : V) {i : ℕ} (hi : i < n/3) : start n f v i + 2 < n := by
  unfold start
  split
  · rename_i hs
    have := hs.1
    omega
  · omega

theorem apart (n : ℕ) (f : ℕ → V) (v : V) {i j : ℕ} (hij : i < j) :
    start n f v i + 2 < start n f v j := by
  unfold start
  split
  · rename_i hs
    obtain ⟨hr,k,hk,he⟩ := hs
    split
    · omega
    · rename_i hn
      exact False.elim (hn ⟨hr,k,by omega,he⟩)
  · split <;> omega

theorem Chain.protect (h : Chain G C n f) (v : V) {i : ℕ} (hi : i < n/3)
    (hr : n%3 ≠ 0) : (block n f v i).l ≠ v ∧ (block n f v i).r ≠ v := by
  show f (start n f v i) ≠ v ∧ f (start n f v i+2) ≠ v
  unfold start
  split
  · rename_i hs
    obtain ⟨-, j, hj, he⟩ := hs
    have unique : ∀ m, m < n → f m = v → m = 3*j ∨ m = 3*j+2 := by
      intro m hm hv
      rcases he with he | he
      · exact Or.inl (h.inj _ _ hm (by omega) (hv.trans he.symm))
      · exact Or.inr (h.inj _ _ hm (by omega) (hv.trans he.symm))
    constructor
    · intro ha
      have := unique _ (by omega) ha
      omega
    · intro ha
      have := unique _ (by omega) ha
      omega
  · rename_i hn
    simp only [Nat.add_zero]
    exact ⟨fun ha => hn ⟨hr,i,le_rfl,Or.inl ha⟩, fun ha => hn ⟨hr,i,le_rfl,Or.inr ha⟩⟩

theorem Chain.good (h : Chain G C n f) (v : V) {i : ℕ} (hi : i < n/3) :
    (block n f v i).Good G C C := by
  let b := start n f v i
  have hb : b+2 < n := last_lt v hi
  have hl := h.mem b (by omega)
  have hm := h.mem (b+1) (by omega)
  have hr := h.mem (b+2) hb
  refine ⟨hl,hr,?_,h.step b (by omega),h.step (b+1) hb,?_⟩
  · intro x hx
    change x ∈ ({f b, f (b+1), f (b+2)} : Finset V) at hx
    simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl | rfl
    · exact hl
    · exact hm
    · exact hr
  · intro he
    have := h.inj b (b+2) (by omega) hb he
    omega

theorem site_index {v x : V} {i : ℕ} (hx : x ∈ (block n f v i).sites) :
    ∃ k, start n f v i ≤ k ∧ k ≤ start n f v i + 2 ∧ f k = x := by
  let b := start n f v i
  change x ∈ ({f b, f (b+1), f (b+2)} : Finset V) at hx
  simp only [mem_insert, mem_singleton] at hx
  rcases hx with rfl | rfl | rfl
  · exact ⟨b,le_rfl,by omega,rfl⟩
  · exact ⟨b+1,by omega,by omega,rfl⟩
  · exact ⟨b+2,by omega,le_rfl,rfl⟩

theorem Chain.separate (h : Chain G C n f) (v : V) {i j : ℕ}
    (hi : i < n/3) (hj : j < n/3) (hne : i ≠ j) :
    Disjoint (block n f v i).sites (block n f v j).sites := by
  apply Finset.disjoint_left.mpr
  intro x hxi hxj
  obtain ⟨k,hki,hik,hke⟩ := site_index hxi
  obtain ⟨l,hlj,hjl,hle⟩ := site_index hxj
  have hkl := h.inj k l (lt_of_le_of_lt hik (last_lt v hi))
    (lt_of_le_of_lt hjl (last_lt v hj)) (hke.trans hle.symm)
  rcases lt_or_gt_of_ne hne with hij | hji
  · have := apart n f v hij
    omega
  · have := apart n f v hji
    omega

theorem Chain.inj_block (h : Chain G C n f) (v : V) :
    Set.InjOn (block n f v) ↑(range (n/3)) := by
  intro i hi j hj he
  by_contra hne
  have hdis := h.separate v (mem_range.mp hi) (mem_range.mp hj) hne
  rw [he] at hdis
  have hl : (block n f v j).l ∈ (block n f v j).sites := by simp [Triple.sites]
  exact Finset.disjoint_left.mp hdis hl hl

end Piece

/-- On any finite connected piece of maximum internal degree two, pack the
optimal number of triples. Whenever there is a positive remainder, keep a
prescribed vertex off the ends of every packed triple. -/
theorem packPiece (G : SimpleGraph V) (C : Finset V) (hC : C.Nonempty)
    (hc : Joined G C) (hd : ∀ v ∈ C, cnt G C v ≤ 2) (v : V) :
    ∃ T : Finset (Triple V), Packed G C C T ∧ T.card = C.card / 3 ∧
      (C.card % 3 ≠ 0 → ∀ t ∈ T, t.l ≠ v ∧ t.r ≠ v) := by
  obtain ⟨f,h⟩ := Piece.spanning hC hc hd
  refine ⟨(range (C.card/3)).image (Piece.block C.card f v), ⟨?_,?_⟩,?_,?_⟩
  · intro t ht
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ht
    exact h.good v (mem_range.mp hi)
  · intro t ht u hu hne
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ht
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hu
    apply h.separate v (mem_range.mp hi) (mem_range.mp hj)
    exact fun he => hne (congrArg _ he)
  · rw [card_image_of_injOn (h.inj_block v), card_range]
  · intro hr t ht
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ht
    exact h.protect v (mem_range.mp hi) hr

end
end Eastern
