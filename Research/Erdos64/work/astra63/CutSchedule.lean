import Std

/-!
Cutoff choices for the two reference levels. These are statements
about integer sequences. No graph assertion is assumed or verified.
-/

namespace Erdos64.Schedule

def Grows (u : Nat → Nat) : Prop :=
  ∀ k, ∃ n, ∀ i ≥ n, k ≤ u i

def Sparse (q m : Nat → Nat) : Prop :=
  ∀ k, ∃ n, ∀ i ≥ n, k * q i ≤ m i

/-- One fixed preparation at one fixed fractional budget. -/
theorem uniformize {P : Type} (m : Nat → Nat) (cost : Nat → P → Nat)
    (works : Nat → P → Nat → Prop)
    (h : ∀ (u : Nat → Nat) (q : Nat → P) (w : Nat → Nat),
      Grows u → Sparse (fun j => cost (u j) (q j)) (fun j => m (u j)) →
      Grows w → ∃ n, ∀ j ≥ n, works (u j) (q j) (w j)) :
    ∃ k ≥ 1, ∀ i ≥ k, ∀ p : P, k * cost i p ≤ m i →
         ∀ t ≥ k, works i p t := by
  classical
  apply Classical.byContradiction
  intro bad
  have contra (n : Nat) : ∃ z : Nat × P × Nat,
      n+1 ≤ z.1 ∧ (n+1) * cost z.1 z.2.1 ≤ m z.1 ∧
      n+1 ≤ z.2.2 ∧ ¬ works z.1 z.2.1 z.2.2 := by
    apply Classical.byContradiction
    intro no
    apply bad
    refine ⟨n+1, by omega, ?_⟩
    intro i hi p hp t ht
    exact Classical.byContradiction fun hno => no ⟨(i,p,t),hi,hp,ht,hno⟩
  let z := fun n => Classical.choose (contra n)
  have spec (n : Nat) := Classical.choose_spec (contra n)
  have hu : Grows (fun n => (z n).1) := by
    intro k
    exact ⟨k, fun j hj => Nat.le_trans (Nat.le_succ_of_le hj) (spec j).1⟩
  have hs : Sparse (fun n => cost (z n).1 (z n).2.1) (fun n => m (z n).1) := by
    intro k
    refine ⟨k, ?_⟩
    intro j hj
    exact Nat.le_trans (Nat.mul_le_mul_right _ (Nat.le_succ_of_le hj)) (spec j).2.1
  have hw : Grows (fun n => (z n).2.2) := by
    intro k
    exact ⟨k, fun j hj => Nat.le_trans (Nat.le_succ_of_le hj) (spec j).2.2.1⟩
  obtain ⟨n, hn⟩ := h (fun i => (z i).1) (fun i => (z i).2.1)
    (fun i => (z i).2.2) hu hs hw
  exact (spec n).2.2.2 (hn n (Nat.le_refl _))

private theorem best (p : Nat → Prop) (hp : p 0) (n : Nat) :
    ∃ x, x ≤ n ∧ p x ∧ ∀ y ≤ n, p y → y ≤ x := by
  classical
  induction n with
  | zero =>
    exact ⟨0, Nat.le_refl _, hp, fun _ hy _ => hy⟩
  | succ n ih =>
    by_cases h : p (n+1)
    · exact ⟨n+1, Nat.le_refl _, h, fun _ hy _ => hy⟩
    obtain ⟨x,hx,hp',hm⟩ := ih
    refine ⟨x, by omega, hp', ?_⟩
    intro y hy py
    have : y ≠ n+1 := fun eq => h (eq ▸ py)
    exact hm y (by omega) py

/-- A slowly diverging bound imposing all lower tests simultaneously. -/
theorem diagonal (p : Nat → Nat → Prop)
    (h : ∀ k, ∃ n, ∀ i ≥ n, p i k) :
    ∃ d : Nat → Nat, Grows d ∧
      ∀ i j, j < d i → p i j := by
  classical
  let q := fun i k => ∀ j < k, p i j
  have sat (k : Nat) : ∃ n, ∀ i ≥ n, q i k := by
    induction k with
    | zero =>
      exact ⟨0, fun _ _ j hj => False.elim (by omega)⟩
    | succ k ih =>
      obtain ⟨n0,h0⟩ := ih
      obtain ⟨n1,h1⟩ := h k
      refine ⟨max n0 n1, ?_⟩
      intro i hi j hj
      by_cases e : j = k
      · exact e.symm ▸ h1 i (by omega)
      · exact h0 i (by omega) j (by omega)
  have top (i : Nat) := best (q i) (fun j hj => False.elim (by omega)) i
  let d := fun i => Classical.choose (top i)
  refine ⟨d, ?_, ?_⟩
  · intro k
    obtain ⟨n, hn⟩ := sat k
    refine ⟨max k n, ?_⟩
    intro i hi
    exact (Classical.choose_spec (top i)).2.2 k (by omega) (hn i (by omega))
  · intro i
    exact (Classical.choose_spec (top i)).2.1

/-- Combining sparse recuts. A region witness that survives every
further recut is recorded by the predicate loc. The hypothesis unite
is the finite union bound plus downward transfer of those witnesses. -/
theorem mergeRecuts {P : Type} (m : Nat → Nat) (cost : Nat → P → Nat)
    (loc : Nat → P → Nat → Prop)
    (unite : ∀ (i n : Nat) (q : Nat → P) (b : Nat),
      (∀ k < n, loc i (q k) k ∧ (n+1)*(n+1)*cost i (q k) ≤ b) →
      ∃ u : P, (n+1)*cost i u ≤ b ∧ ∀ k < n, loc i u k)
    (qs : Nat → Nat → P)
    (cheap : ∀ k, Sparse (fun i => cost i (qs i k)) m)
    (ready : ∀ k, ∃ a, ∀ i ≥ a, loc i (qs i k) k) :
    ∃ u : Nat → P, Sparse (fun i => cost i (u i)) m ∧
      ∀ k, ∃ a, ∀ i ≥ a, loc i (u i) k := by
  classical
  let p := fun i n => ∀ k < n, loc i (qs i k) k ∧
    (n+1)*(n+1)*cost i (qs i k) ≤ m i
  have eventual (n : Nat) : ∃ a, ∀ i ≥ a, p i n := by
    have one (k : Nat) : ∃ a, ∀ i ≥ a, loc i (qs i k) k ∧
        (n+1)*(n+1)*cost i (qs i k) ≤ m i := by
      obtain ⟨b, hb⟩ := cheap k ((n+1)*(n+1))
      obtain ⟨c, hc⟩ := ready k
      exact ⟨max b c, fun i hi => ⟨hc i (by omega), hb i (by omega)⟩⟩
    obtain ⟨f, hf, h⟩ := diagonal _ one
    obtain ⟨a, ha⟩ := hf n
    exact ⟨a, fun i hi k hk => h i k (Nat.lt_of_lt_of_le hk (ha i hi))⟩
  obtain ⟨f, hf, h⟩ := diagonal p eventual
  let d := fun i => f i - 1
  have hp (i : Nat) : p i (d i) := by
    by_cases hz : f i = 0
    · intro k hk
      unfold d at hk
      omega
    · exact h i (d i) (by unfold d; omega)
  have joined (i : Nat) := unite i (d i) (qs i) (m i) (hp i)
  let u := fun i => Classical.choose (joined i)
  have spec (i : Nat) := Classical.choose_spec (joined i)
  refine ⟨u, ?_, ?_⟩
  · intro k
    obtain ⟨a, ha⟩ := hf k
    refine ⟨a, ?_⟩
    intro i hi
    have : k ≤ d i + 1 := by have := ha i hi; unfold d; omega
    exact Nat.le_trans (Nat.mul_le_mul_right _ this) (spec i).1
  · intro k
    obtain ⟨a, ha⟩ := hf (k+2)
    refine ⟨a, ?_⟩
    intro i hi
    have := ha i hi
    exact (spec i).2 k (by unfold d; omega)

/-- Tightness of the middle lengths along a single late selection.
The hypothesis supplies small tails at each *fixed* upper end. The
predicate free can include growth limits, price bills, or prior cutoffs. -/
theorem middle (volume : Nat → Nat) (count : Nat → Nat → Nat → Nat)
    (free : Nat → Nat → Prop)
    (hist : ∀ k, ∃ b, ∀ j, ∃ n, ∀ i ≥ n, k * count i b j ≤ volume i)
    (late : ∀ j, ∃ n, ∀ i ≥ n, free i j) :
    ∃ d : Nat → Nat, Grows d ∧ (∃ n, ∀ i ≥ n, free i (d i)) ∧
      ∀ k, ∃ b, ∃ n, ∀ i ≥ n, k * count i b (d i) ≤ volume i := by
  classical
  let b := fun k => Classical.choose (hist k)
  let p := fun i j => free i j ∧ ∀ k ≤ j, k * count i (b k) j ≤ volume i
  have good (j : Nat) : ∃ n, ∀ i ≥ n, p i j := by
    obtain ⟨a, ha⟩ := late j
    obtain ⟨f, hf, hall⟩ := diagonal
      (fun i k => k * count i (b k) j ≤ volume i)
      (fun k => Classical.choose_spec (hist k) j)
    obtain ⟨c, hc⟩ := hf (j+1)
    refine ⟨max a c, ?_⟩
    intro i hi
    refine ⟨ha i (by omega), ?_⟩
    intro k hk
    apply hall i k
    have := hc i (by omega)
    omega
  obtain ⟨f, hf, h⟩ := diagonal p good
  let d := fun i => f i - 1
  refine ⟨d, ?_, ?_, ?_⟩
  · intro k
    obtain ⟨a, ha⟩ := hf (k+1)
    exact ⟨a, fun i hi => Nat.le_sub_one_of_lt (ha i hi)⟩
  · obtain ⟨a, ha⟩ := hf 1
    refine ⟨a, fun i hi => (h i (d i) ?_).1⟩
    have := ha i hi
    unfold d
    omega
  · intro k
    obtain ⟨a, ha⟩ := hf (k+1)
    refine ⟨b k, a, ?_⟩
    intro i hi
    have := ha i hi
    exact (h i (d i) (by unfold d; omega)).2 k (by unfold d; omega)

/-- The integer budget at the volume-recovery step. -/
theorem exposureBill (α ε δ f p e : Nat)
    (slack : 100 * ε < α) (small : δ < ε)
    (hf : f ≤ 3*ε + 2*δ) (hp : p ≤ ε) (he : e ≤ ε) :
    2 * (δ + f + p + e) < α := by omega

end Erdos64.Schedule

#print axioms Erdos64.Schedule.uniformize
#print axioms Erdos64.Schedule.diagonal
#print axioms Erdos64.Schedule.middle
#print axioms Erdos64.Schedule.exposureBill
#print axioms Erdos64.Schedule.mergeRecuts
