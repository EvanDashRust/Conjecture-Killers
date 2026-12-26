import Std

/-!
The finite separator step after the two marked-path transversals.
The graph can be directed. Terminal deletion and the choice of the
transversals are external to this lemma.
-/

namespace Erdos64.TwoCuts

variable {V I : Type}

inductive Reach (E : V → V → Prop) (T allowed : V → Prop) : V → Prop where
  | first {x} : T x → allowed x → Reach E T allowed x
  | step {x y} : Reach E T allowed x → E x y → allowed y → Reach E T allowed y

def Separates (E : V → V → Prop) (T B : V → Prop) (z : V) : Prop :=
  ¬ Reach E T (fun x => ¬ B x) z

/-- A route through a patch may use its center on its last step. -/
theorem continueThrough {E : V → V → Prop} {T B M : V → Prop} {x z : V}
    (arrived : Reach E T (fun t => ¬ M t) x)
    (route : Reach E (fun t => t = x) (fun t => B t ∨ t = z) z)
    (avoid : ∀ t, B t → ¬ M t) (endFree : ¬ M z) :
    Reach E T (fun t => ¬ M t) z := by
  have extendRoute : ∀ w, Reach E (fun t => t = x) (fun t => B t ∨ t = z) w →
      Reach E T (fun t => ¬ M t) w := by
    intro w hw
    induction hw with
    | @first a heq _ =>
      change a = x at heq
      subst a
      exact arrived
    | @step a b _ edge legal ih =>
      apply Reach.step ih edge
      rcases legal with hb | hb
      · exact avoid b hb
      · exact hb.symm ▸ endFree
  exact extendRoute z route

/-- If every good center is separated in each color by a patch which
also separates its own center, all terminal routes to good centers
meet a patch with a bad center. -/
theorem obstruction (E : V → V → Prop) (T : V → Prop)
    (center : I → V) (good : I → Prop) (B : I → Bool → V → Prop)
    (apart : ∀ i j c x, B i c x → ¬ B j (!c) x)
    (free : ∀ i j c, ¬ B i c (center j))
    (internal : ∀ i c x, B i c x →
      Reach E (fun t => t = x) (fun t => B i c t ∨ t = center i) (center i))
    (shadow : ∀ i, good i → ∀ c, ∃ j, Separates E T (B j c) (center i) ∧
                                         Separates E T (B j c) (center j))
    (i : I) (hi : good i) :
    ¬ Reach E T (fun x => ∀ j c, B j c x → good j) (center i) := by
  let ok := fun x => ∀ j c, B j c x → good j
  let clear := fun x => ∀ j c, Separates E T (B j c) (center j) →
    Reach E T (fun t => ¬ B j c t) x
  have atSite : ∀ x, ok x →
      (∀ j c, Separates E T (B j c) (center j) → ¬ B j c x → Reach E T (fun t => ¬ B j c t) x) → clear x := by
    intro x admissible extend j c _sep
    apply extend j c _sep
    intro h
    obtain ⟨k, cut, selfK⟩ := shadow j (admissible j c h) (!c)
    exact cut (continueThrough (extend k (!c) selfK (apart j k c x h))
      (internal j c x h) (apart j k c) (free k j (!c)))
  have reachable : ∀ x, Reach E T ok x → clear x := by
    intro x path
    induction path with
    | first ht ho =>
      exact atSite _ ho (fun _ _ _ hn => Reach.first ht hn)
    | step _ edge ho ih =>
      apply atSite _ ho
      intro j c sep hn
      exact Reach.step (ih j c sep) edge hn
  intro path
  obtain ⟨j, cut, self⟩ := shadow i hi true
  exact cut (reachable (center i) path j true self)

/-- Two separately selectable end changes with the same residue. -/
theorem chooseAccess (g target di dj : Int)
    (g34 : g = 3 ∨ g = 4) (same : di % g = dj % g)
    (nz : di % g ≠ 0) (even : target % 2 = 0) :
    ∃ a b : Int, (a = 0 ∨ a = di) ∧ (b = 0 ∨ b = dj) ∧
        (target - a - b) % g = 0 := by
  by_cases zero : target % g = 0
  · exact ⟨0, 0, Or.inl rfl, Or.inl rfl, by simpa using zero⟩
  by_cases one : (target - di) % g = 0
  · exact ⟨di, 0, Or.inr rfl, Or.inl rfl, by simpa using one⟩
  refine ⟨di, dj, Or.inr rfl, Or.inr rfl, ?_⟩
  rcases g34 with h | h <;> subst g
  · have pair : di % 3 = 1 ∨ di % 3 = 2 := by omega
    have remn : target % 3 = 1 ∨ target % 3 = 2 := by omega
    rcases pair with h | h <;> rcases remn with h' | h' <;> omega
  · have remn : target % 4 = 2 := by omega
    have pair : di % 4 = 1 ∨ di % 4 = 2 ∨ di % 4 = 3 := by omega
    rcases pair with h | h | h <;> omega

/-- Once the straight-residue connector is present, the two accesses
lead to the exact price twice the common comparison power. -/
theorem closeAtPower (g Q ti tj ei ej di dj straight : Int)
    (g34 : g = 3 ∨ g = 4) (same : di % g = dj % g)
    (nz : di % g ≠ 0) (even : (ti + tj - ei - ej - straight) % 2 = 0) :
    ∃ a b k : Int, (a = 0 ∨ a = di) ∧ (b = 0 ∨ b = dj) ∧
      (k - straight) % g = 0 ∧
      (Q-ti) + (ei+a) + k + (ej+b) + (Q-tj) = 2*Q := by
  obtain ⟨a, b, ha, hb, h⟩ := chooseAccess g _ di dj g34 same nz even
  refine ⟨a, b, ti + tj - (ei+a) - (ej+b), ha, hb, ?_, by omega⟩
  rw [show ti + tj - (ei+a) - (ej+b) - straight =
      ti + tj - ei - ej - straight - a - b by omega]
  exact h

end Erdos64.TwoCuts

#print axioms Erdos64.TwoCuts.continueThrough
#print axioms Erdos64.TwoCuts.obstruction

#print axioms Erdos64.TwoCuts.chooseAccess
#print axioms Erdos64.TwoCuts.closeAtPower
