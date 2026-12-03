import RoutedPairs

namespace ParityDescent
open SimpleGraph BipartitePairing
universe u v

open Classical in
theorem double_min_degree {W : Type*} [Fintype W] (Q : SimpleGraph W) (r : W)
    (near : ∀ v, 3 ≤ degreeCount Q v + (if v = r then 1 else 0)) :
    ∀ z, 3 ≤ degreeCount (bridgeDouble Q r) z := by
  classical
  intro z
  cases z with
  | inl v =>
    have eq : (Finset.univ.filter (fun u => (bridgeDouble Q r).Adj (.inl v) u)) =
        (Finset.univ.filter (fun u => Q.Adj v u)).disjSum
          (if v=r then {r} else ∅) := by
      ext u
      cases u <;> by_cases h : v = r <;> simp [bridgeDouble, edge_adj, h, eq_comm]
      grind
    unfold degreeCount
    rw [eq,Finset.card_disjSum]
    by_cases h : v=r <;> simpa [degreeCount,h] using near v
  | inr v =>
    have eq : (Finset.univ.filter (fun u => (bridgeDouble Q r).Adj (.inr v) u)) =
        (if v=r then {r} else ∅ : Finset W).disjSum
          (Finset.univ.filter (fun u => Q.Adj v u)) := by
      ext u
      cases u <;> by_cases h : v = r <;> simp [bridgeDouble, edge_adj, h, eq_comm]
      grind
    unfold degreeCount
    rw [eq,Finset.card_disjSum]
    by_cases h : v=r <;> simpa [degreeCount,h,Nat.add_comm] using near v

open Classical in
theorem routed_branch_card {V Y : Type*} [Fintype V] [Fintype Y] [DecidableEq V]
    (P : Y → Finset V) (r : V) (s : Finset V)
    (sizes : ∀ y, (P y).card ≤ 2)
    (minDeg : ∀ x ∈ s, 2 ≤ (Finset.univ.filter (fun y => x ∈ P y)).card)
    (regular : ∀ x ∈ s, x ≠ r → 3 ≤ (Finset.univ.filter (fun y => x ∈ P y)).card)
    (enough : 2 ≤ Fintype.card V) (side : Fintype.card V ≤ Fintype.card Y) :
    2 * s.card < Fintype.card V + Fintype.card Y := by
  classical
  by_contra! bad
  have small := Finset.card_le_univ s
  have full : s = Finset.univ := Finset.eq_univ_of_card _ (by omega)
  subst s
  let D (x : V) := (Finset.univ.filter (fun y => x ∈ P y)).card
  have lower : (Finset.univ.erase r).card * 3 ≤ ∑ x ∈ Finset.univ.erase r, D x := by
    apply le_trans _ (Finset.sum_le_sum (f := fun _ => 3) (g := D) ?_)
    · simp
    · intro x hx
      exact regular x (Finset.mem_univ _) (Finset.mem_erase.mp hx).1
  have hroot := minDeg r (Finset.mem_univ _)
  change 2 ≤ D r at hroot
  have total : (∑ x, D x) = ∑ y, (P y).card := by
    unfold D
    simp_rw [Finset.card_eq_sum_ones, Finset.sum_filter]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro y _
    rw [← Finset.sum_filter]
    simp
  have upper : (∑ y, (P y).card) ≤ Fintype.card Y * 2 := by
    exact (Finset.sum_le_sum (fun y _ => sizes y)).trans_eq (by simp)
  have split := Finset.sum_erase_add (Finset.univ : Finset V) D (Finset.mem_univ r)
  rw [Finset.card_erase_of_mem (Finset.mem_univ r), Finset.card_univ] at lower
  rw [Finset.card_univ] at bad
  omega

open Classical in
theorem arbitrary_triple_descent {V : Type u} {Y : Type v} [Fintype V] [Fintype Y]
    [DecidableEq V] (rows : Y → Triple V) (r : V) (y₀ : Y) (G : SimpleGraph (V ⊕ Y))
    (incident : ∀ y x, (x = (rows y).a ∨ x = (rows y).b ∨ x = (rows y).c) →
      G.Adj (.inl x) (.inr y))
    (side : Fintype.card V ≤ Fintype.card Y) (enough : 2 ≤ Fintype.card V)
    (free : ¬ HasDyadic G) :
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card (V ⊕ Y) ∧
      (∀ w, 3 ≤ @degreeCount W inst H w) ∧ ¬ HasDyadic H := by
  classical
  obtain ⟨z,nz,sol⟩ := triple_routing rows r side
  let P := chosenPair rows z
  let D (x : V) := (Finset.univ.filter (fun y => x ∈ P y)).card
  let s := Finset.univ.filter (fun x => 0 < D x)
  have sizes (y : Y) : (P y).card=0 ∨ (P y).card=2 := chosenPair_size rows z y
  have edge (y : Y) (x : V) (hx : x ∈ P y) := incident y x (chosenPair_ports rows z hx)
  have mem (y : Y) (x : V) (hx : x ∈ P y) : x ∈ s := by
    apply Finset.mem_filter.mpr
    refine ⟨Finset.mem_univ _, ?_⟩
    exact Finset.card_pos.mpr ⟨y, Finset.mem_filter.mpr ⟨Finset.mem_univ _,hx⟩⟩
  obtain ⟨y,x,hx⟩ := chosenPair_occupied rows z nz
  have pos := Finset.card_pos.mpr (show s.Nonempty from ⟨x,mem y x hx⟩)
  have unique (y t : Y) (ne : (P y).Nonempty) (eq : P y = P t) : y = t := by
    by_contra h
    have card := sizes y
    have positive := Finset.card_pos.mpr ne
    obtain ⟨a,b,ab,hp⟩ := Finset.card_eq_two.mp (show (P y).card = 2 by omega)
    have hp' := eq.symm.trans hp
    obtain ⟨v,p,hc,hl⟩ := square_of_repeated_pair ab h
      (edge y a (by rw [hp]; simp)) (edge y b (by rw [hp]; simp))
      (edge t a (by rw [hp']; simp)) (edge t b (by rw [hp']; simp))
    exact free ⟨v,p,2,by decide,hc,hl⟩
  have closed (a b : V) (h : (pairGraph P).Adj a b) : b ∈ s := by
    obtain ⟨_,y,hy⟩ := h
    exact mem y b (by rw [hy]; simp)
  let Q := (pairGraph P).induce (s : Set V)
  have deg (v : s) : degreeCount Q v = D v.val :=
    (degree_induce _ s closed v).trans (neighbor_count P sizes unique v.val)
  have stats (x : V) (hx : x ∈ s) : 2 ≤ D x ∧ (x ≠ r → 3 ≤ D x) := by
    have positive := (Finset.mem_filter.mp hx).2
    have solx := sol x
    dsimp only at solx
    rw [← chosenPair_count rows z x] at solx
    change (D x=0 ∨ 2≤D x) ∧ (x ≠ r → D x=0 ∨ 3≤D x) at solx
    change 0 < D x at positive
    exact ⟨by omega, fun h => by have := solx.2 h; omega⟩
  have strict := routed_branch_card P r s (fun y => by rcases sizes y with h|h <;> omega)
    (fun x hx => (stats x hx).1) (fun x hx => (stats x hx).2) enough side
  have badQ (h : HasDyadic Q) : False :=
    free (routed_dyadic (pairRouting P y₀ G edge) (dyadic_of_induce _ s h))
  have card : Fintype.card s = s.card := Fintype.card_coe _
  have whole := Fintype.card_sum (α := V) (β := Y)
  by_cases hr : r ∈ s
  · let root : s := ⟨r,hr⟩
    refine ⟨s ⊕ s, inferInstance, bridgeDouble Q root, ?_, ?_, ?_, fun h => badQ (dyadic_of_double h)⟩
    · rw [Fintype.card_sum,card]; omega
    · rw [Fintype.card_sum,card]; omega
    · apply double_min_degree
      intro v
      rw [deg]
      by_cases eq : v = root
      · rw [if_pos eq]
        have := (stats v.val v.property).1
        omega
      · rw [if_neg eq,Nat.add_zero]
        exact (stats v.val v.property).2 (fun h => eq (Subtype.ext h))
  · refine ⟨s,inferInstance,Q,by omega,by omega,?_,badQ⟩
    intro v
    rw [deg]
    exact (stats v.val v.property).2 (fun h => hr (h ▸ v.property))

end ParityDescent
