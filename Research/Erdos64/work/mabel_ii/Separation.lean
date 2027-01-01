import Std

/-!
Core of separation.md in the graph after splitting the end incidences.
The ambient lists can be oriented arbitrarily. Both directions are usable.
Leaf and protected vertices are fixed. The forest result even forbids
deleting an arbitrary nonempty even subgraph, not only a cycle.

Exchange is expressed by the vertex map after deleting marked edges.
In each added arm, cut at one marked edge. Send the vertices before it
to one attachment, and the vertices after it to the other attachment.
The two new pieces may have the same attachment as pieces on other arms.
-/

namespace Erdos64.MabelII.Sep

universe u v

variable {V : Type u} {U : Type v}

inductive Travel (R : V → V → Prop) (x : V) : V → Prop where
  | here : Travel R x x
  | step {a b} : Travel R x a → R a b → Travel R x b

def Separate (R : V → V → Prop) (D : V → Prop) :=
  ∀ {x y}, D x → D y → Travel R x y → x = y

theorem project {R : V → V → Prop} {S : U → U → Prop}
    (p : U → V) (h : ∀ {x y}, S x y → p x = p y ∨ R (p x) (p y))
    {x y} (m : Travel S x y) : Travel R (p x) (p y) := by
  induction m with
  | here => exact .here
  | step _ e ih =>
    rcases h e with d | q
    · rw [← d]; exact ih
    · exact .step ih q

theorem exchange {R : V → V → Prop} {S : U → U → Prop}
    {D : V → Prop} {B : U → Prop}
    (p : U → V) (hsep : Separate R D)
    (respects : ∀ {x}, B x → D (p x))
    (injective : ∀ {x y}, B x → B y → p x = p y → x = y)
    (collapse : ∀ {x y}, S x y → p x = p y ∨ R (p x) (p y)) :
    Separate S B := by
  intro x y bx by' path
  exact injective bx by'
    (hsep (respects bx) (respects by') (project p collapse path))

-- This specialization handles a family of private attachments after the
-- cuts at their marked edges, with arbitrary reuse of the *old* vertices.
def attach (leg : U → V) : Sum V U → V
  | .inl x => x
  | .inr i => leg i

def oldSites (D : V → Prop) : Sum V U → Prop
  | .inl x => D x
  | .inr _ => False

theorem pieces {R : V → V → Prop} {D : V → Prop} (leg : U → V)
    (h : Separate R D)
    (S : Sum V U → Sum V U → Prop)
    (hs : ∀ {a b}, S a b →
          attach leg a = attach leg b ∨
          ∃ x y, a = .inl x ∧ b = .inl y ∧ R x y) :
    Separate S (oldSites D) := by
  apply exchange (attach leg) h
  · intro x hx
    cases x with
    | inl _ => exact hx
    | inr _ => contradiction
  · intro x y hx hy eq
    cases x with
    | inr _ => contradiction
    | inl x =>
      cases y with
      | inr _ => contradiction
      | inl y => exact congrArg Sum.inl eq
  · intro x y hxy
    rcases hs hxy with e | ⟨a,b,rfl,rfl,r⟩
    · exact Or.inl e
    · exact Or.inr r

abbrev Edges (V : Type u) := List (V × V)

def openEdge (F : V → V → Prop) (w : Edges V) (a b : V) : Prop :=
  ((a,b) ∈ w ∧ ¬ F a b) ∨ ((b,a) ∈ w ∧ ¬ F b a)

theorem delete {F : V → V → Prop} {w r : Edges V} {D : V → Prop}
    (h : Separate (openEdge F w) D) (sub : ∀ e ∈ r, e ∈ w) :
    Separate (openEdge F r) D := by
  apply exchange id h
  · exact fun hb => hb
  · exact fun _ _ he => he
  · intro x y hxy
    right
    rcases hxy with ⟨a,b⟩ | ⟨a,b⟩
    · exact Or.inl ⟨sub _ a,b⟩
    · exact Or.inr ⟨sub _ a,b⟩

variable [DecidableEq V]

def inc (x : V) (e : V × V) : Nat :=
  (if x = e.1 then 1 else 0) + (if x = e.2 then 1 else 0)

def degree (x : V) (w : Edges V) := (w.map (inc x)).sum

private theorem permSum {a b : List Nat} (h : List.Perm a b) : a.sum = b.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ ih jh => exact ih.trans jh

def Admissible (F : V → V → Prop) (D Leaf : V → Prop) (w : Edges V) :=
  Separate (openEdge F w) D ∧
  (∀ x, Leaf x → degree x w = 1) ∧
  (∀ x, ¬ Leaf x → degree x w % 2 = 0)

-- The degree of a leaf is exactly one. In a fixed ambient split graph
-- this forces its unique incident edge to be present.
theorem deleteEven {F : V → V → Prop} {D Leaf : V → Prop}
    {w c r : Edges V} (h : Admissible F D Leaf w)
    (split : List.Perm w (c ++ r)) (even : ∀ x, degree x c % 2 = 0) :
    Admissible F D Leaf r := by
  have account (x : V) : degree x w = degree x c + degree x r := by
    have eq := permSum (split.map (inc x))
    simpa [degree] using eq
  refine ⟨delete h.1 ?_, ?_, ?_⟩
  · intro e hr
    exact (split.mem_iff).mpr (List.mem_append_right _ hr)
  · intro x hx
    have := account x
    have hg := h.2.1 x hx
    have hu := even x
    omega
  · intro x hx
    have := account x
    have hg := h.2.2 x hx
    have hu := even x
    omega

theorem forest {F : V → V → Prop} {D Leaf : V → Prop}
    {w : Edges V} (h : Admissible F D Leaf w)
    (optimal : ∀ r : Edges V, (∀ e ∈ r, e ∈ w) →
                Admissible F D Leaf r → w.length ≤ r.length)
    {c r : Edges V} (split : List.Perm w (c ++ r))
    (even : ∀ x, degree x c % 2 = 0) : c = [] := by
  have sub (e : V × V) (he : e ∈ r) : e ∈ w :=
    split.mem_iff.mpr (List.mem_append_right _ he)
  have bound := optimal r sub (deleteEven h split even)
  have cnt := split.length_eq
  rw [List.length_append] at cnt
  exact List.length_eq_zero_iff.mp (by omega)

end Erdos64.MabelII.Sep

#print axioms Erdos64.MabelII.Sep.exchange
#print axioms Erdos64.MabelII.Sep.pieces
#print axioms Erdos64.MabelII.Sep.deleteEven
#print axioms Erdos64.MabelII.Sep.forest
