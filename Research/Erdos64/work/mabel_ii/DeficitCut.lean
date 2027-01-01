import Std

/-! The exact multi-source separator equivalence from deficit.md, §2.
Here Y is the second list reflected about t. All counts are on [0,t].
No additive growth theorem, graph packing or asymptotic claim is assumed. -/

namespace Erdos64.MabelII

abbrev Menu := Nat → Prop

noncomputable def tally (P : Menu) (xs : List Nat) : Nat := by
  classical
  exact (xs.filter (fun x => decide (P x))).length

noncomputable def count (t : Nat) (P : Menu) := tally P (List.range (t+1))

def image (t : Nat) (C A : Menu) (y : Nat) : Prop :=
  y ≤ t ∧ ∃ x d, A x ∧ C d ∧ x + d = y

-- Allowing a zero step leaves reachability unchanged.
inductive Reach (t : Nat) (C S Z : Menu) : Nat → Prop where
  | start (x : Nat) : S x → x ≤ t → ¬ Z x → Reach t C S Z x
  | step (x d : Nat) : Reach t C S Z x → C d →
      x + d ≤ t → ¬ Z (x + d) → Reach t C S Z (x + d)

def Cut (t : Nat) (C S T Z : Menu) : Prop :=
  (∀ x, Z x → x ≤ t ∧ ¬ S x ∧ ¬ T x) ∧
  ∀ x, Reach t C S Z x → ¬ T x

def Miss (t : Nat) (C S T A Y : Menu) : Prop :=
  (∀ x, S x → A x) ∧ (∀ x, T x → Y x) ∧
  ∀ x, image t C A x → ¬ Y x

private theorem account (t : Nat) (A Y Z : Menu)
    (h : ∀ x, x ≤ t → (A x ∨ Y x ∨ Z x)) :
    t + 1 ≤ count t A + count t Y + count t Z := by
  classical
  have aux (l : List Nat) (hl : ∀ x ∈ l, x ≤ t) :
      l.length ≤ tally A l + tally Y l + tally Z l := by
    induction l with
    | nil => simp
    | cons x l ih =>
      have hi := ih (fun u hu => hl u (by simp [hu]))
      have hx := h x (hl x (by simp))
      by_cases a : A x <;> by_cases b : Y x <;> by_cases c : Z x <;>
        simp [tally, a, b, c] at hx hi ⊢ <;> omega
  have ha := aux (List.range (t+1)) (fun x hx => by
    have := List.mem_range.mp hx
    omega)
  simpa [count] using ha

private theorem separate (t : Nat) (A Y Z : Menu)
    (h : ∀ x, x ≤ t → (A x → ¬ Y x) ∧ (Z x → ¬ A x ∧ ¬ Y x)) :
    count t A + count t Y + count t Z ≤ t + 1 := by
  classical
  have aux (l : List Nat) (hl : ∀ x ∈ l, x ≤ t) :
      tally A l + tally Y l + tally Z l ≤ l.length := by
    induction l with
    | nil => simp [tally]
    | cons x l ih =>
      have hi := ih (fun u hu => hl u (by simp [hu]))
      have hx := h x (hl x (by simp))
      by_cases a : A x <;> by_cases b : Y x <;> by_cases c : Z x <;>
        simp [tally, a, b, c] at hx hi ⊢ <;> omega
  have ha := aux (List.range (t+1)) (fun x hx => by
    have := List.mem_range.mp hx
    omega)
  simpa [count] using ha

theorem missGivesCut {t : Nat} {C S T A Y : Menu} (zero : C 0)
    (m : Miss t C S T A Y) :
    ∃ Z, Cut t C S T Z ∧ count t A + count t Y + count t Z ≤ t+1 := by
  let Z : Menu := fun x => image t C A x ∧ ¬ A x
  obtain ⟨s, r, avoid⟩ := m
  refine ⟨Z, ⟨?_, ?_⟩, ?_⟩
  · intro x h
    exact ⟨h.1.1, fun v => h.2 (s x v), fun v => avoid x h.1 (r x v)⟩
  · intro x hx ht
    have inv (u : Nat) (hu : Reach t C S Z u) : A u ∧ u ≤ t := by
      induction hu with
      | start v hv hv' _ => exact ⟨s v hv, hv'⟩
      | step v d _ hd ub notPaid ih =>
        refine ⟨Classical.byContradiction (fun no => notPaid ?_), ub⟩
        exact ⟨⟨ub, v, d, ih.1, hd, rfl⟩, no⟩
    obtain ⟨ax, xt⟩ := inv x hx
    exact avoid x ⟨xt,x,0,ax,zero,rfl⟩ (r x ht)
  · apply separate
    intro x xt
    exact ⟨fun ax => avoid x ⟨xt,x,0,ax,zero,rfl⟩,
      fun paid => ⟨paid.2, avoid x paid.1⟩⟩

theorem cutGivesMiss {t : Nat} {C S T Z : Menu}
    (hs : ∀ x, S x → x ≤ t) (cut : Cut t C S T Z) :
    ∃ A Y, Miss t C S T A Y ∧ t+1 ≤ count t A + count t Y + count t Z := by
  let A := Reach t C S Z
  let Y : Menu := fun x => ¬ image t C A x
  have boundary (x : Nat) (e : image t C A x) (free : ¬ Z x) : A x := by
    obtain ⟨h, u, d, hu, hd, rfl⟩ := e
    exact Reach.step u d hu hd h free
  refine ⟨A,Y,⟨?_,?_,?_⟩,?_⟩
  · exact fun x v => Reach.start x v (hs x v) (fun h => (cut.1 x h).2.1 v)
  · intro x v h
    exact cut.2 x (boundary x h (fun u => (cut.1 x u).2.2 v)) v
  · exact fun _ h hy => hy h
  · apply account
    intro x _
    by_cases paid : Z x
    · exact Or.inr (Or.inr paid)
    by_cases e : image t C A x
    · exact Or.inl (boundary x e paid)
    · exact Or.inr (Or.inl e)

theorem exactCut {t budget : Nat} {C S T : Menu} (zero : C 0)
    (hs : ∀ x, S x → x ≤ t) :
    (∃ A Y, Miss t C S T A Y ∧ t+1 ≤ count t A + count t Y + budget) ↔
    (∃ Z, Cut t C S T Z ∧ count t Z ≤ budget) := by
  constructor
  · rintro ⟨A,Y,m,h⟩
    obtain ⟨Z,cut,sz⟩ := missGivesCut zero m
    exact ⟨Z,cut,by omega⟩
  · rintro ⟨Z,cut,h⟩
    obtain ⟨A,Y,m,sz⟩ := cutGivesMiss hs cut
    exact ⟨A,Y,m,by omega⟩

end Erdos64.MabelII

#print axioms Erdos64.MabelII.missGivesCut
#print axioms Erdos64.MabelII.cutGivesMiss
#print axioms Erdos64.MabelII.exactCut
