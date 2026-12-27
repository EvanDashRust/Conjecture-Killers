import Eastern.RouteBinary
import Eastern.RouteWedge

/-!
Uniform flexible projections of any length 2^(d+1). A label of two or
three terminals supplies a simple physical route between each pair. The
different routes of one label may use common sites. Each label has its
own allowed interior disjoint from every terminal and all other interiors.

The proof selects a pair per retained label by binary incidence, builds
a graph on the terminal type, proves routes cannot be parallel, lifts
its cycles without repeated sites, and then uses the wedge comparison.
The walk induction generalizes the private-middle construction in Routes.
-/

namespace Eastern.RouteUniform
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V A B I : Type}

/-- A simple physical route whose interior is contained in R. -/
def Link (G : SimpleGraph V) (D : ℕ) (R : Set V) (x y : V) : Prop :=
  ∃ p : G.Walk x y, p.IsPath ∧ p.length = D ∧
    ∀ z ∈ p.support, z = x ∨ z = y ∨ z ∈ R

/-- An indexed collection of chosen pairs. Different indices may initially
    appear to represent the same edge. -/
structure System (G : SimpleGraph V) (D : ℕ) (A I : Type) where
  embed : A ↪ V
  x : I → A
  y : I → A
  diff : ∀ i, x i ≠ y i
  region : I → Set V
  outside : ∀ i a, embed a ∉ region i
  privateRegion : ∀ i j, i ≠ j → Disjoint (region i) (region j)
  link : ∀ i a b, s(a,b) = s(x i,y i) → Link G D (region i) (embed a) (embed b)

theorem appendTail {G : SimpleGraph V} {u v w : V} (p : G.Walk u v) (q : G.Walk v w) :
    (p.append q).support.tail = p.support.tail ++ q.support.tail := by
  rw [Walk.support_append, List.tail_append_of_ne_nil p.support_ne_nil]

theorem cycle_of_tail {G : SimpleGraph V} {u : V} (p : G.Walk u u)
    (nd : p.support.tail.Nodup) (len : 3 ≤ p.length) : p.IsCycle := by
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_, len⟩
  rw [Walk.isPath_def, Walk.support_tail_of_not_nil _]
  · exact nd
  · intro hn
    have := Walk.length_eq_zero_iff.mpr hn
    omega

namespace System
variable {G : SimpleGraph V} {D : ℕ} (P : System G D A I)

/-- The graph on terminals reached by the selected pairs. -/
def graph : SimpleGraph A where
  Adj a b := ∃ i, s(a,b) = s(P.x i, P.y i)
  symm := ⟨by
    rintro a b ⟨i, hi⟩
    exact ⟨i, Sym2.eq_swap.trans hi⟩⟩
  loopless := ⟨by
    rintro a ⟨i, hi⟩
    rcases Sym2.eq_iff.mp hi with ⟨h, h'⟩ | ⟨h, h'⟩
    · exact P.diff i (h.symm.trans h')
    · exact P.diff i (h'.symm.trans h)⟩

def segment {a b : A} {i : I} (he : s(a,b) = s(P.x i,P.y i)) :
    G.Walk (P.embed a) (P.embed b) := Classical.choose (P.link i a b he)

theorem segmentPath {a b : A} {i : I} (he : s(a,b) = s(P.x i,P.y i)) :
    (P.segment he).IsPath := (Classical.choose_spec (P.link i a b he)).1

theorem segmentLength {a b : A} {i : I} (he : s(a,b) = s(P.x i,P.y i)) :
    (P.segment he).length = D := (Classical.choose_spec (P.link i a b he)).2.1

theorem segmentTail {a b : A} {i : I} (he : s(a,b) = s(P.x i,P.y i))
    {z : V} (hz : z ∈ (P.segment he).support.tail) : z = P.embed b ∨ z ∈ P.region i := by
  have hs := (P.segmentPath he).support_nodup
  rw [← (P.segment he).cons_tail_support] at hs
  have h := (Classical.choose_spec (P.link i a b he)).2.2 z (List.mem_of_mem_tail hz)
  exact h.resolve_left (fun eq => (List.nodup_cons.mp hs).1 (eq ▸ hz))

/-- Two labels cannot select the same pair in a dyadic-free host. -/
theorem unique {d : ℕ} (pow : D = 2^(d+1)) (h : ¬ Dyadic G) {i j : I}
    (he : s(P.x i,P.y i) = s(P.x j,P.y j)) : i = j := by
  by_contra hne
  let e₁ : s(P.x i,P.y i) = s(P.x i,P.y i) := rfl
  let e₂ : s(P.y i,P.x i) = s(P.x j,P.y j) := Sym2.eq_swap.trans he
  let p := P.segment e₁
  let q := P.segment e₂
  have hlen : (p.append q).length = 2^(d+2) := by
    rw [Walk.length_append, P.segmentLength, P.segmentLength, pow, pow_succ _ (d+1)]
    omega
  have two : 2 ≤ D := by
    rw [pow, pow_succ]
    have : 0 < 2^d := by positivity
    omega
  have hc : (p.append q).IsCycle := by
    apply cycle_of_tail
    · rw [appendTail]
      apply (P.segmentPath e₁).support_nodup.tail.append
        (P.segmentPath e₂).support_nodup.tail
      rw [List.disjoint_left]
      intro z hz hz'
      rcases P.segmentTail e₁ hz with h₁ | h₁ <;>
        rcases P.segmentTail e₂ hz' with h₂ | h₂
      · exact P.diff i (P.embed.injective (h₂.symm.trans h₁))
      · exact P.outside j _ (h₁ ▸ h₂)
      · exact P.outside i _ (h₂ ▸ h₁)
      · exact Set.disjoint_left.mp (P.privateRegion i j hne) h₁ h₂
    · rw [Walk.length_append, P.segmentLength, P.segmentLength]
      omega
  exact h ⟨d+2, by omega, _, p.append q, hc, hlen⟩

def pick {a b : A} (h : P.graph.Adj a b) : I :=
  Classical.choose (show ∃ i, s(a,b) = s(P.x i,P.y i) from h)

theorem pair {a b : A} (h : P.graph.Adj a b) :
    s(a,b) = s(P.x (P.pick h),P.y (P.pick h)) :=
  Classical.choose_spec (show ∃ i, s(a,b) = s(P.x i,P.y i) from h)

/-- Replace each directed step by a physical route of the fixed length D. -/
def lift {a b : A} : P.graph.Walk a b → G.Walk (P.embed a) (P.embed b)
  | .nil => .nil
  | .cons h p => (P.segment (P.pair h)).append (lift p)

theorem liftLength {a b : A} (p : P.graph.Walk a b) :
    (P.lift p).length = D*p.length := by
  induction p with
  | nil => simp [lift]
  | cons h p ih =>
    rw [lift, Walk.length_append, P.segmentLength, ih, Walk.length_cons, Nat.mul_succ,
      Nat.add_comm]

theorem liftTail {a b : A} (p : P.graph.Walk a b) {z : V}
    (hz : z ∈ (P.lift p).support.tail) :
    (∃ v ∈ p.support.tail, z = P.embed v) ∨
      (∃ i, s(P.x i,P.y i) ∈ p.edges ∧ z ∈ P.region i) := by
  induction p with
  | nil => simp [lift] at hz
  | @cons a c b h p ih =>
    rw [lift, appendTail] at hz
    rw [Walk.support_cons, List.tail_cons, ← p.cons_tail_support, Walk.edges_cons]
    rcases List.mem_append.mp hz with hz | hz
    · rcases P.segmentTail (P.pair h) hz with he | hi
      · exact Or.inl ⟨c, List.mem_cons.mpr (Or.inl rfl), he⟩
      · exact Or.inr ⟨P.pick h, List.mem_cons.mpr (Or.inl (P.pair h).symm), hi⟩
    rcases ih hz with ⟨v, hv, e⟩ | ⟨i, hi, hm⟩
    · exact Or.inl ⟨v, List.mem_cons.mpr (Or.inr hv), e⟩
    · exact Or.inr ⟨i, List.mem_cons.mpr (Or.inr hi), hm⟩

theorem liftNodup {a b : A} (p : P.graph.Walk a b)
    (ht : p.support.tail.Nodup) (he : p.edges.Nodup) :
    (P.lift p).support.tail.Nodup := by
  induction p with
  | nil => simp [lift]
  | @cons a c b h p ih =>
    rw [Walk.support_cons, List.tail_cons, ← p.cons_tail_support] at ht
    rw [Walk.edges_cons] at he
    obtain ⟨haven, ht'⟩ := List.nodup_cons.mp ht
    obtain ⟨fresh, he'⟩ := List.nodup_cons.mp he
    rw [lift, appendTail]
    apply (P.segmentPath (P.pair h)).support_nodup.tail.append (ih ht' he')
    rw [List.disjoint_left]
    intro z hz hz'
    rcases P.segmentTail (P.pair h) hz with hi | hi <;>
      rcases P.liftTail p hz' with ⟨v, hv, eq⟩ | ⟨i, hh, hm⟩
    · exact haven ((P.embed.injective (eq.symm.trans hi)) ▸ hv)
    · exact P.outside i _ (hi ▸ hm)
    · exact P.outside _ v (eq ▸ hi)
    · have ne : P.pick h ≠ i := by
        intro e
        subst i
        exact fresh ((P.pair h) ▸ hh)
      exact Set.disjoint_left.mp (P.privateRegion _ _ ne) hi hm

theorem clean {d : ℕ} (pow : D = 2^(d+1)) (h : ¬ Dyadic G) : ¬ Dyadic P.graph := by
  rintro ⟨k, hk, a, p, hc, hl⟩
  have len := P.liftLength p
  have two : 2 ≤ D := by
    rw [pow, pow_succ]
    have : 0 < 2^d := by positivity
    omega
  have long : 3 ≤ (P.lift p).length := by
    rw [len]
    exact Nat.le_trans hc.three_le_length (Nat.le_mul_of_pos_left _ (by omega))
  exact h ⟨d+1+k, by omega, _, P.lift p,
    cycle_of_tail _ (P.liftNodup p hc.support_nodup hc.isTrail.edges_nodup) long,
    by rw [len, hl, pow, ← pow_add]⟩

/-- Selected incidence counts. -/
def count [Fintype I] (a : A) : ℕ :=
  (univ.filter (fun i => a = P.x i ∨ a = P.y i)).card

/-- An actual lower bound on projected degree, including after deleting
    all isolated terminals. -/
theorem incident [Fintype I] {d : ℕ} (pow : D = 2^(d+1)) (h : ¬ Dyadic G)
    (S : Finset A) (ends : ∀ i, P.x i ∈ S ∧ P.y i ∈ S) (a : A) :
    P.count a ≤ cnt P.graph S a := by
  let other : I → A := fun i => if a = P.x i then P.y i else P.x i
  have info (i : I) (hi : a = P.x i ∨ a = P.y i) :
      s(a,other i) = s(P.x i,P.y i) := by
    unfold other
    split
    · rename_i hx
      rw [hx]
    · rename_i hx
      rw [hi.resolve_left hx]
      exact Sym2.eq_swap
  unfold cnt count
  apply Finset.card_le_card_of_injOn other
  · intro i hmem
    obtain ⟨_, hv⟩ := Finset.mem_filter.mp hmem
    refine Finset.mem_filter.mpr ⟨?_, i, info i hv⟩
    unfold other
    split
    · exact (ends i).2
    · exact (ends i).1
  · intro i hi j hj he
    apply P.unique pow h
    rw [← info i (Finset.mem_filter.mp hi).2, ← info j (Finset.mem_filter.mp hj).2, he]

/-- The terminal type may include unused elements. Restrict to the active
    subgraph and compare even when one used terminal has degree one or two. -/
theorem exclude [Fintype V] (g : Least G) [Fintype A] [Fintype I] [Nonempty I]
    {d : ℕ} (pow : D = 2^(d+1)) (half : 2*Fintype.card A ≤ Fintype.card V)
    (p : A) (deg : ∀ a, a ≠ p → P.count a = 0 ∨ 3 ≤ P.count a) : False := by
  let S := univ.filter (fun a => 1 ≤ P.count a)
  have ends (i : I) : P.x i ∈ S ∧ P.y i ∈ S := by
    constructor
    · exact mem_filter.mpr ⟨mem_univ _, Finset.card_pos.mpr
        ⟨i, mem_filter.mpr ⟨mem_univ _, Or.inl rfl⟩⟩⟩
    · exact mem_filter.mpr ⟨mem_univ _, Finset.card_pos.mpr
        ⟨i, mem_filter.mpr ⟨mem_univ _, Or.inr rfl⟩⟩⟩
  obtain ⟨i⟩ := ‹Nonempty I›
  have bound := P.incident pow g.clean S ends
  refine RouteWedge.oneException g P.graph (P.clean pow g.clean) S ?_
    ⟨_,(ends i).1⟩ p ?_ ?_
  · exact (Nat.mul_le_mul_left _ (Finset.card_le_univ S)).trans half
  · intro hp
    exact (Finset.mem_filter.mp hp).2.trans (bound p)
  · intro a ha ne
    have pos : 1 ≤ P.count a := (Finset.mem_filter.mp ha).2
    apply le_trans _ (bound a)
    rcases deg a ne with low | high
    · omega
    · exact high

end System

/-- The uniform flexible projection theorem. No branch minimum, defect
    minimum or separate extremal conjecture is assumed. All labels use
    the same length 2^(d+1), and regions are disjoint across labels only. -/
theorem budgetHalf [Fintype V] [Fintype A] [Fintype B]
    {G : SimpleGraph V} (g : Least G) (d : ℕ)
    (half : 2*Fintype.card A ≤ Fintype.card V)
    (embed : A ↪ V) (N : B → Finset A)
    (sizes : ∀ b, 2 ≤ (N b).card ∧ (N b).card ≤ 3)
    (region : B → Set V)
    (outside : ∀ b a, embed a ∉ region b)
    (privateRegion : ∀ b b', b ≠ b' → Disjoint (region b) (region b'))
    (routes : ∀ b x y, x ∈ N b → y ∈ N b → x ≠ y →
      Link G (2^(d+1)) (region b) (embed x) (embed y)) :
    (∑ b, ((N b).card-1)) ≤ 2*(Fintype.card A-1) := by
  apply RouteBinary.labelBudget N sizes
  intro p L x y hL good hd
  let P : System G (2^(d+1)) A ↥L := {
    embed := embed
    x := x
    y := y
    diff := fun i => (good i).2.2
    region := fun i => region i.val
    outside := fun i a => outside i.val a
    privateRegion := fun i j ne => privateRegion i.val j.val (fun eq => ne (Subtype.ext eq))
    link := by
      intro i a b eq
      obtain ⟨hi, hj, hne⟩ := good i
      rcases Sym2.eq_iff.mp eq with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
      · exact routes _ _ _ hi hj hne
      · exact routes _ _ _ hj hi hne.symm }
  have : Nonempty ↥L := by
    obtain ⟨i, hi⟩ := hL
    exact ⟨⟨i,hi⟩⟩
  exact P.exclude g (d := d) rfl half p hd

/-- Every route of length at least two has a genuine interior vertex. -/
theorem Link.nonempty {G : SimpleGraph V} {D : ℕ} {R : Set V} {x y : V}
    (link : Link G D R x y) (two : 2 ≤ D) : R.Nonempty := by
  obtain ⟨p,hp,hl,hr⟩ := link
  cases p with
  | nil =>
    rw [Walk.length_nil] at hl
    omega
  | @cons u v w h p =>
    have ne : v ≠ y := by
      intro eq
      have hz := Walk.length_eq_zero_iff.mpr (hp.of_cons.nil_iff_eq.mpr eq)
      rw [Walk.length_cons, hz] at hl
      omega
    have hm : v ∈ (Walk.cons h p).support := by
      rw [Walk.support_cons]
      exact List.mem_cons_of_mem _ p.start_mem_support
    exact ⟨v, ((hr _ hm).resolve_left h.ne.symm).resolve_left ne⟩

/-- Uniform flexible projections on an arbitrary terminal set. If its
    cardinality exceeds half the host order then a violation would require
    more private interiors than fit outside the terminal set. This counting
    step follows AstraCapacity, here with arbitrary route lengths 2^(d+1). -/
theorem budget [Fintype V] [Fintype A] [Fintype B]
    {G : SimpleGraph V} (g : Least G) (d : ℕ)
    (embed : A ↪ V) (N : B → Finset A)
    (sizes : ∀ b, 2 ≤ (N b).card ∧ (N b).card ≤ 3)
    (region : B → Set V)
    (outside : ∀ b a, embed a ∉ region b)
    (privateRegion : ∀ b b', b ≠ b' → Disjoint (region b) (region b'))
    (routes : ∀ b x y, x ∈ N b → y ∈ N b → x ≠ y →
      Link G (2^(d+1)) (region b) (embed x) (embed y)) :
    (∑ b, ((N b).card-1)) ≤ 2*(Fintype.card A-1) := by
  by_cases half : 2*Fintype.card A ≤ Fintype.card V
  · exact budgetHalf g d half embed N sizes region outside privateRegion routes
  have interior (b : B) : (region b).Nonempty := by
    obtain ⟨x,y,hx,hy,hne⟩ := Finset.one_lt_card_iff.mp (sizes b).1
    apply (routes b x y hx hy hne).nonempty
    rw [pow_succ]
    have : 0 < 2^d := by positivity
    omega
  choose z hz using interior
  let f : A ⊕ B → V := Sum.elim embed z
  have inj : Function.Injective f := by
    rintro (a|b) (x|y) h
    · exact congrArg Sum.inl (embed.injective h)
    · change embed a = z y at h
      exact (outside y a (h.symm ▸ hz y)).elim
    · change z b = embed x at h
      exact (outside b x (h ▸ hz b)).elim
    · change z b = z y at h
      apply congrArg Sum.inr
      by_contra ne
      exact Set.disjoint_left.mp (privateRegion b y ne) (hz b) (h.symm ▸ hz y)
  have fits := Fintype.card_le_of_injective f inj
  rw [Fintype.card_sum] at fits
  have bound := Finset.sum_le_card_nsmul univ (fun b => (N b).card-1) 2
    (fun b _ => by have := (sizes b).2; omega)
  simp only [card_univ, smul_eq_mul] at bound
  omega

end
end Eastern.RouteUniform
