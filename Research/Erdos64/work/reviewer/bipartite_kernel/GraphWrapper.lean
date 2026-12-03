import GeneralDescent

namespace ParityDescent
open SimpleGraph BipartitePairing
universe u
variable {X : Type u}

open Classical in
private theorem smaller_of_partition [Fintype X] [Nonempty X] (G : SimpleGraph X)
    [DecidableRel G.Adj] (S T : Set X) (parts : G.IsBipartiteWith S T)
    (size : Fintype.card S ≤ Fintype.card T) (deg : ∀ x, 3 ≤ G.degree x)
    (free : ¬ HasDyadic G) :
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W) (_dec : DecidableRel H.Adj),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card X ∧
      (∀ w, 3 ≤ H.degree w) ∧ ¬ HasDyadic H := by
  classical
  have counted (z : X) : 3 ≤ degreeCount G z := by
    convert deg z using 1
    rw [← card_neighborFinset_eq_degree,neighborFinset_eq_filter]
    unfold degreeCount
    congr 1
    ext; simp
  let neighbors (y : T) := Finset.univ.filter (fun x : S => G.Adj y.val x.val)
  have three (y : T) : 3 ≤ (neighbors y).card := by
    have eq := one_side_count G S y.val (fun _ h => parts.symm.mem_of_mem_adj y.property h)
    convert (counted y.val).trans_eq eq.symm using 1
    congr 1
    ext; simp [neighbors]
  obtain ⟨vertex⟩ := ‹Nonempty X›
  obtain ⟨adjacent,h⟩ := (G.degree_pos_iff_exists_adj vertex).mp (by have := deg vertex; omega)
  have ex : Nonempty S ∧ Nonempty T := by
    rcases parts.mem_of_adj h with t|t
    · exact ⟨⟨⟨_,t.1⟩⟩,⟨⟨_,t.2⟩⟩⟩
    · exact ⟨⟨⟨_,t.2⟩⟩,⟨⟨_,t.1⟩⟩⟩
  obtain ⟨r⟩ := ex.1
  obtain ⟨y₀⟩ := ex.2
  have enough : 2 ≤ Fintype.card S := by
    have := Finset.card_le_univ (neighbors y₀)
    have := three y₀
    omega
  have witness (y : T) : ∃ t : Triple S, ∀ x, (x=t.a ∨ x=t.b ∨ x=t.c) → G.Adj x.val y.val := by
    obtain ⟨a,b,c,ha,hb,hc,ab,ac,bc⟩ := Finset.two_lt_card_iff.mp (three y)
    refine ⟨⟨a,b,c,ab,ac,bc⟩,?_⟩
    rintro x (rfl|rfl|rfl)
    · exact (Finset.mem_filter.mp ha).2.symm
    · exact (Finset.mem_filter.mp hb).2.symm
    · exact (Finset.mem_filter.mp hc).2.symm
  choose rows joins using witness
  let f : S ⊕ T → X := Sum.elim Subtype.val Subtype.val
  have inj : Function.Injective f := by
    intro a b eq
    cases a with
    | inl a =>
      cases b with
      | inl b => exact congrArg Sum.inl (Subtype.ext eq)
      | inr b =>
        change a.val = b.val at eq
        exact False.elim (Set.disjoint_left.mp parts.disjoint a.property (eq.symm ▸ b.property))
    | inr a =>
      cases b with
      | inl b =>
        change a.val = b.val at eq
        exact False.elim (Set.disjoint_left.mp parts.disjoint b.property (eq ▸ a.property))
      | inr b => exact congrArg Sum.inr (Subtype.ext eq)
  let G' := G.comap f
  let emb : G' ↪g G := ⟨⟨f,inj⟩,Iff.rfl⟩
  have clean : ¬ HasDyadic G' := by
    rintro ⟨z,p,k,hk,hc,hl⟩
    exact free ⟨_,p.map emb.toHom,k,hk,hc.map emb.injective,(Walk.length_map _ _).trans hl⟩
  obtain ⟨W,inst,H,pos,lt,reg,avoids⟩ := arbitrary_triple_descent rows r y₀ G' joins size enough clean
  let _ : Fintype W := inst
  let _ : DecidableRel H.Adj := Classical.decRel _
  refine ⟨W,inst,H,inferInstance,pos,lt.trans_le (Fintype.card_le_of_injective _ inj),?_,avoids⟩
  intro w
  rw [← card_neighborFinset_eq_degree,neighborFinset_eq_filter]
  exact reg w

open Classical in
/-- An arbitrary bipartite counterexample to Erdős 64 strictly descends to another
finite nonempty graph of minimum degree at least three. -/
theorem smaller_of_bipartite_min_degree_three [Fintype X] [Nonempty X] (G : SimpleGraph X)
    [DecidableRel G.Adj] (bip : G.IsBipartite) (deg : ∀ x, 3 ≤ G.degree x)
    (free : ¬ HasDyadic G) :
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W) (_dec : DecidableRel H.Adj),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card X ∧
      (∀ w, 3 ≤ H.degree w) ∧ ¬ HasDyadic H := by
  classical
  obtain ⟨S,T,parts⟩ := bip.exists_isBipartiteWith
  rcases Nat.le_total (Fintype.card S) (Fintype.card T) with h|h
  · exact smaller_of_partition G S T parts h deg free
  · exact smaller_of_partition G T S parts.symm h deg free

#print axioms smaller_of_bipartite_min_degree_three

/-- Unrestricted vertex types and the minimum-degree predicate of the upstream target. -/
theorem smaller_minDegree_counterexample [Fintype X] (G : SimpleGraph X)
    [DecidableRel G.Adj] (bip : G.IsBipartite) (deg : G.minDegree ≥ 3)
    (free : ¬ HasDyadic G) :
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W) (_dec : DecidableRel H.Adj),
      @Fintype.card W inst < Fintype.card X ∧ H.minDegree ≥ 3 ∧ ¬ HasDyadic H := by
  classical
  cases isEmpty_or_nonempty X with
  | inl empty => simp at deg
  | inr inhabited =>
    obtain ⟨W,inst,H,dec,pos,lt,reg,avoids⟩ := smaller_of_bipartite_min_degree_three G bip
      (fun x => deg.trans (G.minDegree_le_degree x)) free
    let _ : Fintype W := inst
    let _ : DecidableRel H.Adj := dec
    let _ : Nonempty W := Fintype.card_pos_iff.mp pos
    exact ⟨W,inst,H,dec,lt,H.le_minDegree_of_forall_le_degree 3 reg,avoids⟩

#print axioms smaller_minDegree_counterexample
end ParityDescent
