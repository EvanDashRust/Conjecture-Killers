import Std

/-!
A binary parity argument for finite power-of-two weight witnesses.
Rows act by maps u on states. Each physical bit is unchanged or
complemented by u. No commutation hypothesis is needed for the
ordered sublist statement. The application uses binary cycle addition.
-/

namespace Erdos64.Support

variable {X : Type} {moves : (X → X) → Prop} {n : Nat}

def diff (u : X → X) (f : X → Bool) (x : X) : Bool := f x ^^ f (u x)

def Below (moves : (X → X) → Prop) : Nat → (X → Bool) → Prop
  | 0, f => ∀ x, f x = false
  | n+1, f => ∀ u, moves u → Below moves n (diff u f)

theorem raiseBound {f : X → Bool} (h : Below moves n f) :
    Below moves (n+1) f := by
  induction n generalizing f with
  | zero =>
    intro u _ x
    simp [diff, show ∀ z, f z = false from h]
  | succ n ih => exact fun u hu => ih (h u hu)

theorem addBound {f g : X → Bool} (h : Below moves n f) (k : Below moves n g) :
    Below moves n (fun x => f x ^^ g x) := by
  induction n generalizing f g with
  | zero =>
    intro x
    simp [show f x = false from h x, show g x = false from k x]
  | succ n ih =>
    intro u hu
    have id : diff u (fun x => f x ^^ g x) =
        fun x => diff u f x ^^ diff u g x := by
      funext x
      simp only [diff]
      cases f x <;> cases g x <;> cases f (u x) <;> cases g (u x) <;> decide
    rw [id]
    exact ih (h u hu) (k u hu)

def Affine (moves : (X → X) → Prop) (b : X → Bool) : Prop :=
  ∀ u, moves u → ∃ c, ∀ x, b (u x) = (b x ^^ c)

theorem mulBit {b f : X → Bool} (hb : Affine moves b) (h : Below moves n f) :
    Below moves (n+1) (fun x => b x && f x) := by
  induction n generalizing f with
  | zero =>
    intro u _ x
    simp [diff, show ∀ z, f z = false from h]
  | succ n ih =>
    intro u hu
    obtain ⟨c, hc⟩ := hb u hu
    have part := ih (h u hu)
    cases c with
    | false =>
      have eq : diff u (fun x => b x && f x) = fun x => b x && diff u f x := by
        funext x
        simp only [diff]
        rw [hc]
        cases b x <;> simp
      rw [eq]
      exact part
    | true =>
      have eq : diff u (fun x => b x && f x) =
          fun x => ((b x && diff u f x) ^^ (f x ^^ diff u f x)) := by
        funext x
        simp only [diff]
        rw [hc]
        cases b x <;> cases f x <;> cases f (u x) <;> decide
      rw [eq]
      exact addBound part (addBound h (raiseBound (h u hu)))

def step (g : Nat → Bool) (x : Nat) : Bool := g x ^^ g (x+1)
def steps : Nat → (Nat → Bool) → Nat → Bool
  | 0, g => g
  | n+1, g => steps n (step g)

theorem steps_add (m n : Nat) (g : Nat → Bool) :
    steps (m+n) g = steps m (steps n g) := by
  induction n generalizing g with
  | zero => rfl
  | succ n ih => exact ih (step g)

theorem powerStep (k : Nat) (g : Nat → Bool) (x : Nat) :
    steps (2^k) g x = (g x ^^ g (x + 2^k)) := by
  induction k generalizing g x with
  | zero => rfl
  | succ k ih =>
    rw [Nat.pow_succ, Nat.mul_two, steps_add, ih, ih, ih, Nat.add_assoc]
    cases g x <;> cases g (x+2^k) <;> cases g (x+(2^k+2^k)) <;> decide

def wt (edges : List (X → Bool)) (x : X) : Nat :=
  edges.countP (fun b => b x)

theorem pullback (edges : List (X → Bool)) (g : Nat → Bool)
    (aff : ∀ b ∈ edges, Affine moves b) (h : ∀ t, steps n g t = false) :
    Below moves n (fun x => g (wt edges x)) := by
  induction edges generalizing n g with
  | nil =>
    cases n with
    | zero => exact fun _ => h 0
    | succ n =>
      intro u _
      have z : ∀ k, Below moves k (fun _ => false) := by
        intro k
        induction k with
        | zero => exact fun _ => rfl
        | succ k ih => exact raiseBound ih
      have e : diff u (fun x => g (wt [] x)) = (fun _ => false) := by
        funext x
        simp [diff, wt]
      rw [e]
      exact z n
  | cons b edges ih =>
    cases n with
    | zero => exact fun x => h _
    | succ n =>
      have aff' : ∀ a ∈ edges, Affine moves a := fun a ha =>
        aff a (List.mem_cons_of_mem _ ha)
      have eq : (fun x => g (wt (b :: edges) x)) =
          fun x => g (wt edges x) ^^ (b x && step g (wt edges x)) := by
        funext x
        simp only [wt, List.countP_cons, step]
        cases b x <;> simp
      rw [eq]
      exact addBound (ih g aff' h)
        (mulBit (aff b (by simp)) (ih (n := n) (step g) aff' h))

def total : List (X → X) → (X → Bool) → X → Bool
  | [], f => f
  | u :: us, f => total us (diff u f)

theorem vanishes (us : List (X → X)) (f : X → Bool) (x : X)
    (use : ∀ u ∈ us, moves u) (many : n ≤ us.length) (h : Below moves n f) :
    total us f x = false := by
  induction us generalizing n f with
  | nil =>
    have e : n = 0 := by simpa using many
    subst n
    exact h x
  | cons u us ih =>
    have use' : ∀ t ∈ us, moves t := fun t ht => use _ (List.mem_cons_of_mem _ ht)
    cases n with
    | zero => exact ih _ use' (Nat.zero_le _) (raiseBound h u (use _ (by simp)))
    | succ n => exact ih _ use' (Nat.le_of_succ_le_succ many) (h u (use _ (by simp)))

def act (us : List (X → X)) (x : X) := us.foldr (fun u y => u y) x

theorem isolate (us : List (X → X)) (f : X → Bool) (x : X)
    (only : ∀ t, List.Sublist t us → t ≠ [] → f (act t x) = false) :
    total us f x = f x := by
  induction us generalizing f with
  | nil => rfl
  | cons u us ih =>
    have part : ∀ t, List.Sublist t us → t ≠ [] → diff u f (act t x) = false := by
      intro t ht hn
      have right : f (u (act t x)) = false := only (u :: t) (ht.cons_cons u) (by simp)
      simp [diff, only t (ht.cons u) hn, right]
    have head : f (u x) = false := only [u] ((List.nil_sublist us).cons_cons u) (by simp)
    rw [total, ih _ part]
    simp [diff, head]

/-- XOR over all sublist choices vanishes, including the empty choice. -/
theorem parity (k : Nat) (edges : List (X → Bool)) (us : List (X → X)) (x : X)
    (aff : ∀ b ∈ edges, Affine moves b) (use : ∀ u ∈ us, moves u)
    (many : 2^k ≤ us.length) :
    total us (fun y => decide (wt edges y % 2^k = 0)) x = false := by
  apply vanishes _ _ _ use many
  apply pullback (g := fun z => decide (z % 2^k = 0)) _ aff
  intro t
  rw [powerStep]
  simp [Nat.add_mod_right]

theorem twoMultiples {p w : Nat} (positive : 0 < w) (small : w < 3*p)
    (modZero : w % p = 0) : w = p ∨ w = 2*p := by
  obtain ⟨t, h⟩ := Nat.dvd_of_mod_eq_zero modZero
  have lt : t < 3 := by
    apply Classical.byContradiction
    intro bad
    have ge := Nat.mul_le_mul_left p (show 3 ≤ t by omega)
    omega
  have : t = 0 ∨ t = 1 ∨ t = 2 := by omega
  rcases this with e | e | e <;> subst t <;> (try simp at h) <;> omega

/-- The graph application supplies distinct nonzero row sums and a weight cap. -/
theorem witness (k : Nat) (edges : List (X → Bool)) (us : List (X → X)) (x : X)
    (aff : ∀ b ∈ edges, Affine moves b) (use : ∀ u ∈ us, moves u)
    (many : 2^k ≤ us.length) (zero : wt edges x = 0)
    (cap : ∀ t, List.Sublist t us → t ≠ [] →
      0 < wt edges (act t x) ∧ wt edges (act t x) < 3*2^k) :
    ∃ t, List.Sublist t us ∧ t ≠ [] ∧
      (wt edges (act t x) = 2^k ∨ wt edges (act t x) = 2*2^k) := by
  apply Classical.byContradiction
  intro no
  have only : ∀ t, List.Sublist t us → t ≠ [] →
      decide (wt edges (act t x) % 2^k = 0) = false := by
    intro t ht hn
    apply decide_eq_false
    intro divides
    obtain ⟨pos, lt⟩ := cap t ht hn
    exact no ⟨t, ht, hn, twoMultiples pos lt divides⟩
  have h := parity k edges us x aff use many
  rw [isolate _ _ _ only] at h
  simp [zero] at h

/-- Partial deletion at the last vertex of a connected prefix. -/
theorem partialCost (d h l extra : Int)
    (rounding : 2*h ≤ d ∧ d ≤ 2*h+1) (debit : 0 < l ∧ l < h)
    (before : 0 ≤ extra) :
    max 0 (d - 2*h + 2*l - 2 + extra) ≤ l + (d-2-h) + extra := by
  omega

/-- Final rank and weight comparisons once the connected deletion costs hold. -/
theorem retainedBudget (r p w c err loss w' : Int)
    (range : p ≤ r ∧ r < 2*p) (count : w = 2*r-2-c) (defects : err ≤ 1)
    (cost : loss ≤ (w-3*p+1)+1+c+err)
    (saved : w' ≤ w-(w-3*p+1)) :
    p ≤ 3*p-r-err ∧ 3*p-r-err ≤ r-loss ∧ w' < 3*p := by
  omega

#print axioms parity
#print axioms witness
#print axioms partialCost
#print axioms retainedBudget

end Erdos64.Support
