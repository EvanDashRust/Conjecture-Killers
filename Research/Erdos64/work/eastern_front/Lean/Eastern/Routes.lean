import Eastern.Core
import Eastern.Minimum

/-!
Power-of-two subdivisions with a fixed terminal set. The walk induction
builds on Vivian's Pass 263, in particular TwoSubdivision.lift_tail_nodup
in VivianExactSubdivision.lean and the square argument in
VivianPairCompression.lean. This version pads the projected graph with
isolated vertices, chooses the middle along each directed step, counts a
finite index set by vertex deletions, and composes two applications to
handle four-edge routes.
-/

namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

/-- A collection of two-edge routes through distinct private sites. -/
structure Pairs {V : Type} (G : SimpleGraph V) (H : Finset V) (ι : Type) where
  left : ι → V
  right : ι → V
  site : ι → V
  left_in : ∀ i, left i ∈ H
  right_in : ∀ i, right i ∈ H
  outside : ∀ i, site i ∉ H
  distinct : ∀ i, left i ≠ right i
  privateSite : Function.Injective site
  fst : ∀ i, G.Adj (left i) (site i)
  snd : ∀ i, G.Adj (site i) (right i)

/-- Savings from the final two vertices of a 2-degeneracy order. -/
def terminalSaving (m : ℕ) : ℕ := min 3 (min (m+1) (2*m))

theorem terminalSaving_of_two {m : ℕ} (hm : 2≤m) : terminalSaving m = 3 := by
  unfold terminalSaving
  omega

namespace Pairs

variable {V ι : Type} {G : SimpleGraph V} {H : Finset V} (P : Pairs G H ι)

/-- The edges chosen in the projection. Vertices outside H are isolated. -/
def graph : SimpleGraph V where
  Adj a b := ∃ i, s(a,b) = s(P.left i, P.right i)
  symm := ⟨by
    rintro a b ⟨i, hi⟩
    exact ⟨i, Sym2.eq_swap.trans hi⟩⟩
  loopless := ⟨by
    rintro a ⟨i, hi⟩
    rcases Sym2.eq_iff.mp hi with ⟨h, h'⟩ | ⟨h, h'⟩
    · exact P.distinct i (h.symm.trans h')
    · exact P.distinct i (h'.symm.trans h)⟩

theorem route {a b : V} {i : ι} (he : s(a,b) = s(P.left i,P.right i)) :
    a ∈ H ∧ b ∈ H ∧ G.Adj a (P.site i) ∧ G.Adj (P.site i) b := by
  rcases Sym2.eq_iff.mp he with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact ⟨P.left_in i, P.right_in i, P.fst i, P.snd i⟩
  · exact ⟨P.right_in i, P.left_in i, (P.snd i).symm, (P.fst i).symm⟩

def pick {a b : V} (h : P.graph.Adj a b) : ι :=
  Classical.choose (show ∃ i, s(a,b) = s(P.left i,P.right i) from h)

theorem pair {a b : V} (h : P.graph.Adj a b) :
    s(a,b) = s(P.left (P.pick h),P.right (P.pick h)) :=
  Classical.choose_spec (show ∃ i, s(a,b) = s(P.left i,P.right i) from h)

theorem step {a b : V} (h : P.graph.Adj a b) :
    a ∈ H ∧ b ∈ H ∧ G.Adj a (P.site (P.pick h)) ∧ G.Adj (P.site (P.pick h)) b :=
  P.route (P.pair h)

/-- Directed choices need not agree under reversal. Repeated physical
    middles still force repeated *undirected* edges. -/
def lift {a b : V} : P.graph.Walk a b → G.Walk a b
  | .nil => .nil
  | .cons h p => .cons (P.step h).2.2.1 (.cons (P.step h).2.2.2 (lift p))

theorem lift_length {a b : V} (p : P.graph.Walk a b) :
    (P.lift p).length = 2*p.length := by
  induction p with
  | nil => rfl
  | cons h p ih => simp only [lift, Walk.length_cons, ih]; omega

theorem lift_mem {a b v : V} (p : P.graph.Walk a b)
    (hv : v ∈ (P.lift p).support.tail) :
    (v ∈ H ∧ v ∈ p.support.tail) ∨
      (∃ i, P.site i = v ∧ s(P.left i,P.right i) ∈ p.edges) := by
  induction p with
  | nil => simp [lift] at hv
  | @cons a c b h p ih =>
    simp only [lift, Walk.support_cons, List.tail_cons] at hv
    rw [← (P.lift p).cons_tail_support] at hv
    simp only [Walk.support_cons, List.tail_cons, Walk.edges_cons]
    rw [← p.cons_tail_support]
    rcases List.mem_cons.mp hv with hmid | hs
    · exact Or.inr ⟨P.pick h, hmid.symm, List.mem_cons.mpr (Or.inl (P.pair h).symm)⟩
    rcases List.mem_cons.mp hs with hc | ht
    · exact Or.inl ⟨hc ▸ (P.step h).2.1, List.mem_cons.mpr (Or.inl hc)⟩
    rcases ih ht with ⟨hH, hh⟩ | ⟨i, hi, he⟩
    · exact Or.inl ⟨hH, List.mem_cons.mpr (Or.inr hh)⟩
    · exact Or.inr ⟨i, hi, List.mem_cons.mpr (Or.inr he)⟩

theorem lift_nodup {a b : V} (p : P.graph.Walk a b)
    (ht : p.support.tail.Nodup) (he : p.edges.Nodup) :
    (P.lift p).support.tail.Nodup := by
  induction p with
  | nil => simp [lift]
  | @cons a c b h p ih =>
    have ht' : (c::p.support.tail).Nodup := by
      rw [p.cons_tail_support]
      simpa only [Walk.support_cons, List.tail_cons] using ht
    have he' : (s(a,c)::p.edges).Nodup := by simpa only [Walk.edges_cons] using he
    obtain ⟨hc, htail⟩ := List.nodup_cons.mp ht'
    obtain ⟨he₀, hedges⟩ := List.nodup_cons.mp he'
    have hcH := (P.step h).2.1
    simp only [lift, Walk.support_cons, List.tail_cons]
    rw [← (P.lift p).cons_tail_support]
    refine List.nodup_cons.mpr ⟨?_, List.nodup_cons.mpr ⟨?_, ih htail hedges⟩⟩
    · intro hm
      rcases List.mem_cons.mp hm with hmc | hm
      · exact P.outside _ (hmc ▸ hcH)
      rcases P.lift_mem p hm with ⟨hH, _⟩ | ⟨i, hi, hi'⟩
      · exact P.outside _ hH
      have eq := P.privateSite hi
      subst i
      exact he₀ ((P.pair h) ▸ hi')
    · intro hm
      rcases P.lift_mem p hm with ⟨_, ht⟩ | ⟨i, hi, _⟩
      · exact hc ht
      · exact P.outside i (hi ▸ hcH)

theorem lift_cycle {a : V} (p : P.graph.Walk a a) (hc : p.IsCycle) :
    (P.lift p).IsCycle := by
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  have hlen := P.lift_length p
  have hthree := hc.three_le_length
  constructor
  · rw [Walk.isPath_def, Walk.support_tail_of_not_nil _]
    · exact P.lift_nodup p hc.support_nodup hc.isTrail.edges_nodup
    · intro hn
      have := Walk.length_eq_zero_iff.mpr hn
      omega
  · omega

theorem clean (h : ¬ Dyadic G) : ¬ Dyadic P.graph := by
  rintro ⟨k, hk, a, p, hc, hl⟩
  exact h ⟨k+1, by omega, a, P.lift p, P.lift_cycle p hc,
    by rw [P.lift_length, hl, pow_succ, Nat.mul_comm]⟩

/-- The no-square condition also rules out a loss of indices to parallel edges. -/
theorem unique (h : ¬ Dyadic G) {i j : ι}
    (he : s(P.left i,P.right i) = s(P.left j,P.right j)) : i = j := by
  by_contra hne
  obtain ⟨_, _, h₁, h₂⟩ := P.route he
  let p : G.Walk (P.left i) (P.left i) :=
    .cons (P.fst i) (.cons (P.snd i) (.cons h₂.symm (.cons h₁.symm .nil)))
  have hsites : P.site i ≠ P.site j := fun eq => hne (P.privateSite eq)
  have hc : p.IsCycle := by
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    constructor
    · rw [Walk.isPath_def]
      simp [p, Walk.tail_cons, hsites, (P.distinct i).symm,
        (P.fst i).ne.symm, (P.snd i).ne, h₁.ne.symm, h₂.ne.symm]
    · simp [p]
  exact h ⟨2, by decide, _, p, hc, by simp [p]⟩

/-- The indices incident to v within S inject into v's actual neighborhood. -/
theorem incident (h : ¬ Dyadic G) (S : Finset V) (J : Finset ι) (v : V)
    (ends : ∀ i ∈ J, P.left i ∈ S ∧ P.right i ∈ S) :
    (J.filter (fun i => P.left i = v ∨ P.right i = v)).card ≤ cnt P.graph S v := by
  let other : ι → V := fun i => if P.left i = v then P.right i else P.left i
  have info (i : ι) (hi : P.left i = v ∨ P.right i = v) :
      s(v,other i) = s(P.left i, P.right i) := by
    unfold other
    split
    · rename_i hleft
      rw [hleft]
    · rename_i hleft
      rw [hi.resolve_left hleft]
      exact Sym2.eq_swap
  unfold cnt
  apply Finset.card_le_card_of_injOn other
  · intro i hmem
    obtain ⟨hi, hv⟩ := Finset.mem_filter.mp hmem
    refine Finset.mem_filter.mpr ⟨?_, i, info i hv⟩
    unfold other
    split
    · exact (ends i hi).2
    · exact (ends i hi).1
  · intro i hi j hj he
    apply P.unique h
    rw [← info i (Finset.mem_filter.mp hi).2, ← info j (Finset.mem_filter.mp hj).2, he]

/-- The graph containing the physical routes may itself have arisen from
    earlier projections. The ambient minimum is that of G₀ throughout. -/
theorem peelSharp [Fintype V] {G₀ : SimpleGraph V} (g : Least G₀) (h : ¬ Dyadic G)
    (S : Finset V) (lt : S.card < Fintype.card V) (J : Finset ι)
    (ends : ∀ i ∈ J, P.left i ∈ S ∧ P.right i ∈ S) :
    J.card + terminalSaving S.card ≤ 2*S.card := by
  induction S using Finset.strongInductionOn generalizing J with
  | _ S ih =>
    by_cases hs : S.Nonempty
    · obtain ⟨v, hv, hvsmall⟩ := g.small P.graph (P.clean h) S hs lt
      let hit : ι → Prop := fun i => P.left i = v ∨ P.right i = v
      have hhit : (J.filter hit).card ≤ 2 := (P.incident h S J v ends).trans hvsmall
      have small : cnt P.graph S v ≤ (S.erase v).card := by
        apply Finset.card_le_card
        intro u hu
        obtain ⟨us,vu⟩ := Finset.mem_filter.mp hu
        exact Finset.mem_erase.mpr ⟨vu.ne.symm,us⟩
      have finalHit : (J.filter hit).card ≤ (S.erase v).card := (P.incident h S J v ends).trans small
      rw [Finset.card_erase_of_mem hv] at finalHit
      have ht := Finset.erase_ssubset hv
      have hlt := (Finset.card_lt_card ht).trans lt
      have hrem := ih (S.erase v) ht hlt (J.filter (fun i => ¬ hit i)) (by
        intro i hi
        obtain ⟨hiJ, haway⟩ := Finset.mem_filter.mp hi
        exact ⟨Finset.mem_erase.mpr ⟨fun eq => haway (Or.inl eq), (ends i hiJ).1⟩,
          Finset.mem_erase.mpr ⟨fun eq => haway (Or.inr eq), (ends i hiJ).2⟩⟩)
      have splitCard := Finset.card_filter_add_card_filter_not (s := J) hit
      rw [Finset.card_erase_of_mem hv] at hrem
      have hp := Finset.card_pos.mpr hs
      unfold terminalSaving at *
      omega
    · have hJ : J = ∅ := by
        apply Finset.eq_empty_of_forall_notMem
        intro i hi
        exact hs ⟨P.left i, (ends i hi).1⟩
      rw [Finset.not_nonempty_iff_eq_empty.mp hs,hJ]
      simp [terminalSaving]

theorem peel [Fintype V] {G₀ : SimpleGraph V} (g : Least G₀) (h : ¬ Dyadic G)
    (S : Finset V) (lt : S.card < Fintype.card V) (J : Finset ι)
    (ends : ∀ i ∈ J, P.left i ∈ S ∧ P.right i ∈ S) :
    J.card ≤ 2*S.card := by
  exact (Nat.le_add_right _ _).trans (P.peelSharp g h S lt J ends)

include P in
theorem budgetSharp [Fintype V] [Fintype ι] {G₀ : SimpleGraph V}
    (g : Least G₀) (h : ¬ Dyadic G) (lt : H.card < Fintype.card V) :
    Fintype.card ι + terminalSaving H.card ≤ 2*H.card := by
  simpa using P.peelSharp g h H lt Finset.univ (fun i _ => ⟨P.left_in i, P.right_in i⟩)

include P in
theorem budget [Fintype V] [Fintype ι] {G₀ : SimpleGraph V}
    (g : Least G₀) (h : ¬ Dyadic G) (lt : H.card < Fintype.card V) :
    Fintype.card ι ≤ 2*H.card := by
  simpa using P.peel g h H lt Finset.univ (fun i _ => ⟨P.left_in i, P.right_in i⟩)

end Pairs

variable {V : Type} {G : SimpleGraph V}

/-- One private two-edge route for each member of B. -/
theorem twoBudgetSharp [Fintype V] (g : Least G) (H B : Finset V)
    (lt : H.card < Fintype.card V) (sep : Disjoint H B)
    (ends : ∀ v ∈ B, 2 ≤ cnt G H v) : B.card + terminalSaving H.card ≤ 2*H.card := by
  have hex : ∀ i : ↥B, ∃ a b, a ∈ H ∧ b ∈ H ∧ a ≠ b ∧ G.Adj a i.val ∧ G.Adj i.val b := by
    intro i
    obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.mp (ends i.val i.property)
    obtain ⟨haH, hia⟩ := Finset.mem_filter.mp ha
    obtain ⟨hbH, hib⟩ := Finset.mem_filter.mp hb
    exact ⟨a, b, haH, hbH, hab, hia.symm, hib⟩
  choose a b h using hex
  let P : Pairs G H ↥B :=
    { left := a
      right := b
      site := Subtype.val
      left_in := fun i => (h i).1
      right_in := fun i => (h i).2.1
      outside := fun i hi => Finset.disjoint_left.mp sep hi i.property
      distinct := fun i => (h i).2.2.1
      privateSite := Subtype.val_injective
      fst := fun i => (h i).2.2.2.1
      snd := fun i => (h i).2.2.2.2 }
  simpa using P.budgetSharp g g.clean lt

theorem twoBudget [Fintype V] (g : Least G) (H B : Finset V)
    (lt : H.card < Fintype.card V) (sep : Disjoint H B)
    (ends : ∀ v ∈ B, 2 ≤ cnt G H v) : B.card ≤ 2*H.card := by
  exact (Nat.le_add_right _ _).trans (twoBudgetSharp g H B lt sep ends)

/-- A choice of all terminals for private four-edge routes. The two
    terminal functions may initially agree on an index. Square avoidance
    will rule that out. -/
structure Fours {V : Type} (G : SimpleGraph V) (H : Finset V) (ι : Type) where
  path : ι → Triple V
  left : ι → V
  right : ι → V
  left_in : ∀ i, left i ∈ H
  right_in : ∀ i, right i ∈ H
  outside : ∀ i, Disjoint H (path i).sites
  privateSites : ∀ i j, i ≠ j → Disjoint (path i).sites (path j).sites
  distinct : ∀ i, (path i).l ≠ (path i).r
  first : ∀ i, G.Adj (left i) (path i).l
  second : ∀ i, G.Adj (path i).l (path i).m
  third : ∀ i, G.Adj (path i).m (path i).r
  last : ∀ i, G.Adj (path i).r (right i)

namespace Fours

variable {ι : Type} {H : Finset V} (P : Fours G H ι)

/-- The two halves of a route share its middle, made a terminal in the
    first projection. -/
def endpoint : ι × Bool → V
  | (i, false) => P.left i
  | (i, true) => P.right i

def via : ι × Bool → V
  | (i, false) => (P.path i).l
  | (i, true) => (P.path i).r

def center (i : ι) : V := (P.path i).m

theorem via_mem (s : ι × Bool) : P.via s ∈ (P.path s.1).sites := by
  rcases s with ⟨i, _ | _⟩ <;> simp [via, Triple.sites]

theorem center_mem (i : ι) : P.center i ∈ (P.path i).sites := by
  simp [center, Triple.sites]

theorem endpoint_in (s : ι × Bool) : P.endpoint s ∈ H := by
  rcases s with ⟨i, _ | _⟩
  · exact P.left_in i
  · exact P.right_in i

theorem via_injective : Function.Injective P.via := by
  rintro ⟨i, b⟩ ⟨j, c⟩ he
  have hij : i = j := by
    by_contra hn
    exact Finset.disjoint_left.mp (P.privateSites i j hn)
      (P.via_mem (i,b)) (he ▸ P.via_mem (j,c))
  subst j
  cases b <;> cases c
  · rfl
  · exact False.elim (P.distinct i he)
  · exact False.elim (P.distinct i he.symm)
  · rfl

theorem center_injective : Function.Injective P.center := by
  intro i j he
  by_contra hn
  exact Finset.disjoint_left.mp (P.privateSites i j hn)
    (P.center_mem i) (he ▸ P.center_mem j)

theorem via_to_center (s : ι × Bool) : G.Adj (P.via s) (P.center s.1) := by
  rcases s with ⟨i, _ | _⟩
  · exact P.second i
  · exact (P.third i).symm

theorem endpoint_to_via (s : ι × Bool) : G.Adj (P.endpoint s) (P.via s) := by
  rcases s with ⟨i, _ | _⟩
  · exact P.first i
  · exact (P.last i).symm

theorem via_ne_center (s : ι × Bool) (j : ι) : P.via s ≠ P.center j := by
  by_cases hj : s.1 = j
  · subst j
    exact (P.via_to_center s).ne
  · intro he
    exact Finset.disjoint_left.mp (P.privateSites _ _ hj)
      (P.via_mem s) (he ▸ P.center_mem j)

theorem center_outside (i : ι) : P.center i ∉ H :=
  fun hi => Finset.disjoint_left.mp (P.outside i) hi (P.center_mem i)

variable [Fintype V]

def expanded : Finset V := H ∪ Finset.univ.filter (fun v => ∃ i, P.center i = v)

/-- First projection, using all left and right halves. -/
def halves : Pairs G P.expanded (ι × Bool) where
  left := P.endpoint
  right := fun s => P.center s.1
  site := P.via
  left_in s := Finset.mem_union_left _ (P.endpoint_in s)
  right_in s := Finset.mem_union_right _ (Finset.mem_filter.mpr
    ⟨Finset.mem_univ _, s.1, rfl⟩)
  outside := by
    intro s hs
    rcases Finset.mem_union.mp hs with h | h
    · exact Finset.disjoint_left.mp (P.outside s.1) h (P.via_mem s)
    · obtain ⟨j, hj⟩ := (Finset.mem_filter.mp h).2
      exact P.via_ne_center s j hj.symm
  distinct s he := P.center_outside s.1 (he ▸ P.endpoint_in s)
  privateSite := P.via_injective
  fst := P.endpoint_to_via
  snd := P.via_to_center

theorem terminals_ne (h : ¬ Dyadic G) (i : ι) : P.left i ≠ P.right i := by
  intro he
  have same := P.halves.unique h (i := (i,false)) (j := (i,true))
    (Sym2.eq_iff.mpr (Or.inl ⟨he, rfl⟩))
  exact Bool.false_ne_true (Prod.mk.inj same).2

/-- Second projection. Every projected step now lifts twice, to a
    physical four-edge path. -/
def whole (h : ¬ Dyadic G) : Pairs P.halves.graph H ι where
  left := P.left
  right := P.right
  site := P.center
  left_in := P.left_in
  right_in := P.right_in
  outside := P.center_outside
  distinct := P.terminals_ne h
  privateSite := P.center_injective
  fst i := ⟨(i,false), rfl⟩
  snd i := ⟨(i,true), Sym2.eq_swap⟩

theorem clean (h : ¬ Dyadic G) : ¬ Dyadic (P.whole h).graph :=
  (P.whole h).clean (P.halves.clean h)

include P in
theorem budgetSharp [Fintype ι] {G₀ : SimpleGraph V} (g : Least G₀) (h : ¬ Dyadic G)
    (lt : H.card < Fintype.card V) : Fintype.card ι + terminalSaving H.card ≤ 2*H.card :=
  (P.whole h).budgetSharp g (P.halves.clean h) lt

include P in
theorem budget [Fintype ι] {G₀ : SimpleGraph V} (g : Least G₀) (h : ¬ Dyadic G)
    (lt : H.card < Fintype.card V) : Fintype.card ι ≤ 2*H.card :=
  (P.whole h).budget g (P.halves.clean h) lt

end Fours

/-- One private four-edge route for every packed triple. Neighbors at
    the two ends are chosen independently. -/
theorem fourBudgetSharp [Fintype V] (g : Least G) (H C : Finset V) (T : Finset (Triple V))
    (lt : H.card < Fintype.card V) (sep : Disjoint H C) (hp : Packed G C C T)
    (ends : ∀ t ∈ T, 1 ≤ cnt G H t.l ∧ 1 ≤ cnt G H t.r) :
    T.card + terminalSaving H.card ≤ 2*H.card := by
  have hex : ∀ i : ↥T, ∃ a b, a ∈ H ∧ b ∈ H ∧ G.Adj a i.val.l ∧ G.Adj i.val.r b := by
    intro i
    obtain ⟨ha, hb⟩ := ends i.val i.property
    obtain ⟨a, ha⟩ := Finset.card_pos.mp ha
    obtain ⟨b, hb⟩ := Finset.card_pos.mp hb
    obtain ⟨haH, hla⟩ := Finset.mem_filter.mp ha
    obtain ⟨hbH, hrb⟩ := Finset.mem_filter.mp hb
    exact ⟨a, b, haH, hbH, hla.symm, hrb⟩
  choose a b h using hex
  have good (i : ↥T) := hp.1 i.val i.property
  let P : Fours G H ↥T :=
    { path := Subtype.val
      left := a
      right := b
      left_in := fun i => (h i).1
      right_in := fun i => (h i).2.1
      outside := fun i => Disjoint.mono_right (good i).2.2.1 sep
      privateSites := fun i j hne =>
        hp.2 i.val i.property j.val j.property (fun he => hne (Subtype.ext he))
      distinct := fun i => (good i).2.2.2.2.2
      first := fun i => (h i).2.2.1
      second := fun i => (good i).2.2.2.1
      third := fun i => (good i).2.2.2.2.1
      last := fun i => (h i).2.2.2 }
  simpa using P.budgetSharp g g.clean lt

theorem fourBudget [Fintype V] (g : Least G) (H C : Finset V) (T : Finset (Triple V))
    (lt : H.card < Fintype.card V) (sep : Disjoint H C) (hp : Packed G C C T)
    (ends : ∀ t ∈ T, 1 ≤ cnt G H t.l ∧ 1 ≤ cnt G H t.r) :
    T.card ≤ 2*H.card := by
  exact (Nat.le_add_right _ _).trans (fourBudgetSharp g H C T lt sep hp ends)

end
end Eastern
