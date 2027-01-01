import Std

/-!
Finite cut lattice used in nested_linkage.md.  R is a proposed source
region.  The candidate separator is its external neighborhood together
with the unused sources.  We prove minimality among all vertex separators,
existence of a largest minimizer, monotonicity as the target shrinks, and
nesting of the closed regions.  No connectivity hypothesis is needed.
-/

namespace Erdos64.MabelII.Nested
universe u
variable {V : Type u}
abbrev Part (V : Type u) := V → Prop

def sub (R S : Part V) := ∀ x, R x → S x
def meet (R S : Part V) : Part V := fun x => R x ∧ S x
def join (R S : Part V) : Part V := fun x => R x ∨ S x

variable (E : V → V → Prop) (B : Part V)
def touches (R : Part V) (x : V) := B x ∨ ∃ y, R y ∧ E y x
def boundary (R : Part V) : Part V := fun x => ¬ R x ∧ touches E B R x
def closedSide (R : Part V) := join R (boundary E B R)

noncomputable section
open Classical

def bit (p : Prop) : Nat := if p then 1 else 0
def size (l : List V) (R : Part V) := (l.map (fun x => bit (R x))).sum
def cost (l : List V) (R : Part V) := size l (boundary E B R)

theorem size_cons (l : List V) (R : Part V) (x : V) :
    size (x::l) R = bit (R x) + size l R := by
  simp [size]

theorem size_mono (l : List V) {R S : Part V} (h : sub R S) :
    size l R ≤ size l S := by
  induction l with
  | nil => exact Nat.le_refl 0
  | cons x t ih =>
    rw [size_cons, size_cons]
    apply Nat.add_le_add _ ih
    by_cases hx : R x
    · simp [bit,hx,h x hx]
    · simp [bit,hx]

theorem size_strict (l : List V) {R S : Part V} (h : sub R S)
    {x : V} (hx : x ∈ l) (rx : ¬R x) (sx : S x) :
    size l R < size l S := by
  induction l with
  | nil => simp at hx
  | cons y t ih =>
    rw [size_cons, size_cons]
    rcases List.mem_cons.mp hx with rfl | hx
    · have q := size_mono t h
      simp [bit,rx,sx]
      omega
    · apply Nat.add_lt_add_of_le_of_lt _ (ih hx)
      by_cases hy : R y
      · simp [bit,hy,h y hy]
      · simp [bit,hy]

theorem touchesMono {R S : Part V} (h : sub R S) :
    sub (touches E B R) (touches E B S) := by
  rintro x (b | ⟨y,r,e⟩)
  · exact .inl b
  · exact .inr ⟨y,h y r,e⟩

theorem closedMono {R S : Part V} (h : sub R S) :
    sub (closedSide E B R) (closedSide E B S) := by
  rintro x (r | ⟨_,a⟩)
  · exact .inl (h x r)
  · by_cases s : S x
    · exact .inl s
    · exact .inr ⟨s,touchesMono E B h x a⟩

theorem vertexIneq (x : V) (R S : Part V) :
    bit (boundary E B (meet R S) x) + bit (boundary E B (join R S) x) ≤
    bit (boundary E B R x) + bit (boundary E B S x) := by
  have hr : touches E B (meet R S) x → touches E B R x :=
    touchesMono E B (fun _ h => h.1) x
  have hs : touches E B (meet R S) x → touches E B S x :=
    touchesMono E B (fun _ h => h.2) x
  have hu : touches E B (join R S) x → touches E B R x ∨ touches E B S x := by
    rintro (b | ⟨y,(r|s),e⟩)
    · exact .inl (.inl b)
    · exact .inl (.inr ⟨y,r,e⟩)
    · exact .inr (.inr ⟨y,s,e⟩)
  unfold bit boundary
  have m : meet R S x ↔ R x ∧ S x := Iff.rfl
  have j : join R S x ↔ R x ∨ S x := Iff.rfl
  grind

theorem submodular (l : List V) (R S : Part V) :
    cost E B l (meet R S) + cost E B l (join R S) ≤
    cost E B l R + cost E B l S := by
  unfold cost
  induction l with
  | nil => exact Nat.le_refl 0
  | cons x t ih =>
    simp only [size_cons]
    have h := vertexIneq E B x R S
    omega

-- The finite order is only needed for the second minimization.
theorem best {X : Type u} (ok : X → Prop) (w : X → Nat)
    (hx : ∃ x, ok x) : ∃ x, ok x ∧ ∀ y, ok y → w x ≤ w y := by
  suffices h : ∀ n : Nat, ∀ x, ok x → w x ≤ n →
      ∃ z, ok z ∧ ∀ y, ok y → w z ≤ w y by
    obtain ⟨x,a⟩ := hx
    exact h (w x) x a (Nat.le_refl _)
  intro n
  induction n with
  | zero =>
    intro x a b
    exact ⟨x,a,fun _ _ => by omega⟩
  | succ n ih =>
    intro x a b
    by_cases h : ∃ y, ok y ∧ w y ≤ n
    · obtain ⟨y,c,d⟩ := h
      exact ih y c d
    · refine ⟨x,a,?_⟩
      intro y c
      have q : ¬w y ≤ n := fun d => h ⟨y,c,d⟩
      omega

def legal (A R : Part V) := ∀ x, R x → ¬ A x
def optimal (l : List V) (A R : Part V) :=
  legal A R ∧ ∀ S, legal A S → cost E B l R ≤ cost E B l S
def largest (l : List V) (A R : Part V) :=
  optimal E B l A R ∧ ∀ S, optimal E B l A S → sub S R

theorem joinOpt (l : List V) {A A' R S : Part V}
    (rs : sub A' A) (hr : optimal E B l A R) (hs : optimal E B l A' S) :
    optimal E B l A' (join R S) := by
  have m : legal A (meet R S) := fun x r => hr.1 x r.1
  have j : legal A' (join R S) := by
    rintro x (r | s) a
    · exact hr.1 x r (rs x a)
    · exact hs.1 x s a
  refine ⟨j, ?_⟩
  intro T t
  have i := submodular E B l R S
  have z := hr.2 _ m
  have y := hs.2 _ t
  omega

theorem existsLargest (l : List V) (full : ∀ x, x ∈ l) (A : Part V) :
    ∃ R, largest E B l A R := by
  have h : ∃ R, optimal E B l A R :=
    best (legal A) (cost E B l) ⟨fun _ => False, fun _ h => h.elim⟩
  obtain ⟨R,q,t⟩ := best (optimal E B l A) (fun S => size l (fun x => ¬ S x)) h
  refine ⟨R,q,?_⟩
  intro S s x sx
  have j := joinOpt E B l (fun _ a => a) s q
  have k := t _ j
  apply Classical.byContradiction; intro rx
  have a : sub (fun y => ¬join S R y) (fun y => ¬R y) :=
    fun _ u v => u (.inr v)
  have b := size_strict l a (full x) (fun u => u (.inl sx)) rx
  exact (Nat.not_lt_of_ge k) b

theorem nested (l : List V) {A A' R S : Part V} (a : sub A' A)
    (r : largest E B l A R) (s : largest E B l A' S) :
    sub R S ∧ sub (closedSide E B R) (closedSide E B S) := by
  have u := s.2 _ (joinOpt E B l a r.1 s.1)
  have t : sub R S := fun x rx => u x (.inl rx)
  exact ⟨t,closedMono E B t⟩

inductive PathAvoid (D : Part V) : V → Prop where
  | start {x} : B x → ¬D x → PathAvoid D x
  | step {x y} : PathAvoid D x → E x y → ¬D y → PathAvoid D y

def blocks (D A : Part V) := ∀ x, PathAvoid E B D x → ¬A x

theorem reachesInside (R : Part V) :
    sub (PathAvoid E B (boundary E B R)) R := by
  intro x p
  induction p with
  | start b t =>
    apply Classical.byContradiction; intro rx
    exact t ⟨rx,.inl b⟩
  | @step x y _ e t ih =>
    apply Classical.byContradiction; intro ry
    exact t ⟨ry,.inr ⟨x,ih,e⟩⟩

theorem smallestCut (l : List V) {R A : Part V} (q : optimal E B l A R) :
    blocks E B (boundary E B R) A ∧
      ∀ D, blocks E B D A → cost E B l R ≤ size l D := by
  refine ⟨fun x h => q.1 x (reachesInside E B R x h),?_⟩
  intro D h
  have z := q.2 (PathAvoid E B D) h
  refine Nat.le_trans z (size_mono l ?_)
  rintro x ⟨nx,(b|⟨y,v,e⟩)⟩
  · apply Classical.byContradiction; intro nd
    exact nx (.start b nd)
  · apply Classical.byContradiction; intro nd
    exact nx (.step v e nd)

end
end Erdos64.MabelII.Nested

#print axioms Erdos64.MabelII.Nested.submodular
#print axioms Erdos64.MabelII.Nested.existsLargest
#print axioms Erdos64.MabelII.Nested.nested
#print axioms Erdos64.MabelII.Nested.smallestCut
