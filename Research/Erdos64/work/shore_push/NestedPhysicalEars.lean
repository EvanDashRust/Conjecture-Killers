import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Nodup

namespace Erdos64.NestedPhysicalEars

open SimpleGraph

variable {V : Type*} {G : SimpleGraph V} {a b c d : V}

/-- The four corners occur in cyclic order, with both ears oriented as used
by the circuit. Each tail omits only its starting corner. -/
structure FourPaths (G : SimpleGraph V) (a b c d : V) where
  firstEar : G.Walk a b
  firstRail : G.Walk b c
  secondEar : G.Walk c d
  secondRail : G.Walk d a
  path₁ : firstEar.IsPath
  path₂ : firstRail.IsPath
  path₃ : secondEar.IsPath
  path₄ : secondRail.IsPath
  disj₁₂ : firstEar.support.tail.Disjoint firstRail.support.tail
  disj₁₃ : firstEar.support.tail.Disjoint secondEar.support.tail
  disj₁₄ : firstEar.support.tail.Disjoint secondRail.support.tail
  disj₂₃ : firstRail.support.tail.Disjoint secondEar.support.tail
  disj₂₄ : firstRail.support.tail.Disjoint secondRail.support.tail
  disj₃₄ : secondEar.support.tail.Disjoint secondRail.support.tail

def FourPaths.circuit (F : FourPaths G a b c d) : G.Walk a a :=
  F.firstEar.append (F.firstRail.append (F.secondEar.append F.secondRail))

private theorem list_disjoint_append {α : Type*} {x y z : List α}
    (hxy : x.Disjoint y) (hxz : x.Disjoint z) : x.Disjoint (y ++ z) := by
  intro v hv h
  exact (List.mem_append.mp h).elim (hxy hv) (hxz hv)

theorem FourPaths.circuit_simple (F : FourPaths G a b c d)
    (hthree : 3 ≤ F.circuit.length) : F.circuit.IsCycle := by
  have hpos : ¬F.circuit.Nil := Walk.not_nil_iff_lt_length.mpr (by omega)
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_, hthree⟩
  rw [Walk.isPath_def, Walk.support_tail_of_not_nil _ hpos]
  simp only [FourPaths.circuit, Walk.tail_support_append, List.nodup_append']
  exact ⟨F.path₁.support_nodup.tail,
    ⟨F.path₂.support_nodup.tail,
      ⟨F.path₃.support_nodup.tail, F.path₄.support_nodup.tail, F.disj₃₄⟩,
      list_disjoint_append F.disj₂₃ F.disj₂₄⟩,
    list_disjoint_append F.disj₁₂ (list_disjoint_append F.disj₁₃ F.disj₁₄)⟩

/-- The two physical rail sections may have unequal lengths. -/
structure AtIndices (F : FourPaths G a b c d) (i j u v : ℕ) : Prop where
  lt : i < j
  pos₁ : 0 < u
  pos₂ : 0 < v
  length₁ : F.firstEar.length = 2 * u
  length₂ : F.secondEar.length = 2 * v
  railSum : F.firstRail.length + F.secondRail.length = 2 * (j - i)

theorem physical_length (F : FourPaths G a b c d) {i j u v : ℕ}
    (H : AtIndices F i j u v) :
    F.circuit.IsCycle ∧ (F.circuit.length : ℤ) = 2 * (u + v + (j : ℤ) - i) := by
  obtain ⟨hi, hu, hv, h₁, h₂, hr⟩ := H
  have he : F.circuit.length = 2 * (u + v + (j - i)) := by
    simp only [FourPaths.circuit, Walk.length_append]
    omega
  exact ⟨F.circuit_simple (by omega), by omega⟩

/-- A collision of left offsets gives four times the second half-length. -/
theorem left_collision (F : FourPaths G a b c d) {i j u v k : ℕ}
    (H : AtIndices F i j u v) (hv : v = 2 ^ k)
    (hit : (i : ℤ) - u = (j : ℤ) - v) :
    F.circuit.IsCycle ∧ 2 ≤ k + 2 ∧ F.circuit.length = 2 ^ (k + 2) := by
  obtain ⟨hs, he⟩ := physical_length F H
  have hn : F.circuit.length = 4 * v := by omega
  refine ⟨hs, by omega, ?_⟩
  rw [hn, hv, pow_add]
  omega

/-- A collision of right offsets gives four times the first half-length. -/
theorem right_collision (F : FourPaths G a b c d) {i j u v k : ℕ}
    (H : AtIndices F i j u v) (hu : u = 2 ^ k)
    (hit : (i : ℤ) + u = (j : ℤ) + v) :
    F.circuit.IsCycle ∧ 2 ≤ k + 2 ∧ F.circuit.length = 2 ^ (k + 2) := by
  obtain ⟨hs, he⟩ := physical_length F H
  have hn : F.circuit.length = 4 * u := by omega
  refine ⟨hs, by omega, ?_⟩
  rw [hn, hu, pow_add]
  omega

/-- A translated left offset equal to a right offset gives twice the shift. -/
theorem shifted_collision (F : FourPaths G a b c d) {i j u v k : ℕ}
    (H : AtIndices F i j u v)
    (hit : (i : ℤ) - u + ((2 ^ k : ℕ) : ℤ) = (j : ℤ) + v) :
    F.circuit.IsCycle ∧ 2 ≤ k + 1 ∧ F.circuit.length = 2 ^ (k + 1) := by
  obtain ⟨hs, he⟩ := physical_length F H
  have hn : F.circuit.length = 2 * (2 ^ k) := by omega
  have hk : 1 ≤ k := by
    by_contra! h
    have : k = 0 := by omega
    subst k
    simp at hit
    have := H.lt
    have := H.pos₁
    have := H.pos₂
    omega
  refine ⟨hs, by omega, ?_⟩
  rw [hn, pow_succ]
  omega

/-- Both translated endpoint images fit in the same n+D+1 integer slots.
Their overlap must have the earlier index on the left. -/
theorem short_teeth_overlap (I : Finset ℕ) (t : ℕ → ℕ) (n T D : ℕ)
    (cols : ∀ i ∈ I, i ≤ n) (short : ∀ i ∈ I, t i ≤ T) (separate : 2 * T < D)
    (leftInj : Set.InjOn (fun i : ℕ => (i : ℤ) - t i) I)
    (rightInj : Set.InjOn (fun i : ℕ => (i : ℤ) + t i) I)
    (dense : n + D + 1 < 2 * I.card) :
    ∃ i ∈ I, ∃ j ∈ I, i < j ∧ (i : ℤ) - t i + D = (j : ℤ) + t j := by
  let f (i : ℕ) := i + D - t i
  let g (i : ℕ) := i + t i
  have hf (i) (hi : i ∈ I) : (f i : ℤ) = (i : ℤ) - t i + D := by
    dsimp [f]
    have := short i hi
    omega
  have hg (i) : (g i : ℤ) = (i : ℤ) + t i := by simp [g]
  have fi : Set.InjOn f I := by
    intro i hi j hj h
    apply leftInj hi hj
    change (i : ℤ) - t i = (j : ℤ) - t j
    have := hf i hi
    have := hf j hj
    omega
  have gi : Set.InjOn g I := by
    intro i hi j hj h
    apply rightInj hi hj
    change (i : ℤ) + t i = (j : ℤ) + t j
    have := hg i
    have := hg j
    omega
  have within : I.image f ∪ I.image g ⊆ Finset.range (n + D + 1) := by
    intro x hx
    apply Finset.mem_range.mpr
    rcases Finset.mem_union.mp hx with h | h
    · obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp h
      have := cols i hi
      dsimp [f]
      omega
    · obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp h
      have := cols i hi
      have := short i hi
      dsimp [g]
      omega
  have overlap : ∃ i ∈ I, ∃ j ∈ I, f i = g j := by
    by_contra h
    have dis : Disjoint (I.image f) (I.image g) := by
      apply Finset.disjoint_left.mpr
      intro x hx hy
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨j, hj, eq⟩ := Finset.mem_image.mp hy
      exact h ⟨i, hi, j, hj, eq.symm⟩
    have tall := Finset.card_le_card within
    rw [Finset.card_union_of_disjoint dis, Finset.card_image_of_injOn fi,
      Finset.card_image_of_injOn gi, Finset.card_range] at tall
    omega
  obtain ⟨i, hi, j, hj, eq⟩ := overlap
  have := hf i hi
  have := hg j
  have := short i hi
  have := short j hj
  exact ⟨i, hi, j, hj, by omega, by omega⟩

/-- A dense set of short dyadic ears forces a simple dyadic cycle in the
same physical graph. A four-path witness is supplied for each ordered pair
of indices; no mutual disjointness of witnesses for different pairs is needed. -/
theorem short_teeth_force (G : SimpleGraph V) (top bot : ℕ → V)
    (I : Finset ℕ) (t : ℕ → ℕ) (n T k : ℕ)
    (cols : ∀ i ∈ I, i ≤ n) (short : ∀ i ∈ I, t i ≤ T)
    (separate : 2 * T < 2 ^ k) (dense : n + 2 ^ k + 1 < 2 * I.card)
    (powers : ∀ i ∈ I, ∃ e : ℕ, t i = 2 ^ e)
    (physical : ∀ i ∈ I, ∀ j ∈ I, i < j →
      ∃ F : FourPaths G (top i) (bot i) (bot j) (top j), AtIndices F i j (t i) (t j)) :
    ∃ (v : V) (w : G.Walk v v) (e : ℕ), w.IsCycle ∧ 2 ≤ e ∧ w.length = 2 ^ e := by
  by_contra dry
  have distinct (i : ℕ) (hi : i ∈ I) (j : ℕ) (hj : j ∈ I) (hij : i < j) :
      (i : ℤ) - t i ≠ (j : ℤ) - t j ∧ (i : ℤ) + t i ≠ (j : ℤ) + t j := by
    obtain ⟨F, hh⟩ := physical i hi j hj hij
    obtain ⟨p, hp⟩ := powers i hi
    obtain ⟨q, hq⟩ := powers j hj
    exact ⟨fun eq => dry ⟨top i, F.circuit, q + 2, left_collision F hh hq eq⟩,
      fun eq => dry ⟨top i, F.circuit, p + 2, right_collision F hh hp eq⟩⟩
  have li : Set.InjOn (fun i : ℕ => (i : ℤ) - t i) I := by
    intro i hi j hj eq
    rcases lt_trichotomy i j with h | h | h
    · exact False.elim ((distinct i hi j hj h).1 eq)
    · exact h
    · exact False.elim ((distinct j hj i hi h).1 eq.symm)
  have ri : Set.InjOn (fun i : ℕ => (i : ℤ) + t i) I := by
    intro i hi j hj eq
    rcases lt_trichotomy i j with h | h | h
    · exact False.elim ((distinct i hi j hj h).2 eq)
    · exact h
    · exact False.elim ((distinct j hj i hi h).2 eq.symm)
  obtain ⟨i, hi, j, hj, hij, eq⟩ := short_teeth_overlap I t n T (2 ^ k)
    cols short separate li ri dense
  obtain ⟨F, hh⟩ := physical i hi j hj hij
  exact dry ⟨top i, F.circuit, k + 1, shifted_collision F hh eq⟩

#print axioms FourPaths.circuit_simple
#print axioms physical_length
#print axioms left_collision
#print axioms right_collision
#print axioms shifted_collision
#print axioms short_teeth_overlap
#print axioms short_teeth_force

end Erdos64.NestedPhysicalEars
