import Mathlib.Combinatorics.SimpleGraph.Bipartite

namespace ParityDescent
open SimpleGraph
universe u
variable {X : Type u}

open Classical in
private theorem one_side_count [Fintype X] (G : SimpleGraph X) (W : Set X) (z : X)
    (inside : ∀ q, G.Adj z q → q ∈ W) :
    (Finset.univ.filter (fun q : W => G.Adj z q.val)).card = degreeCount G z := by
  classical
  unfold degreeCount
  apply Finset.card_bij (fun (q : W) _ => q.val)
  · intro q h
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp h).2⟩
  · intro a _ b _ h
    exact Subtype.ext h
  · intro q hq
    have adj := (Finset.mem_filter.mp hq).2
    exact ⟨⟨q,inside _ adj⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,adj⟩,rfl⟩

open Classical in
/-- In ordinary Mathlib terminology, every dyadic-free finite nonempty
cubic bipartite graph gives a smaller dyadic-free cubic graph. -/
theorem smaller_of_cubic_bipartite [Fintype X] [Nonempty X] (G : SimpleGraph X)
    [DecidableRel G.Adj] (bip : G.IsBipartite) (cubic : ∀ z, G.degree z = 3)
    (free : ¬ HasDyadic G) :
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W) (_dec : DecidableRel H.Adj),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card X ∧
      (∀ w, H.degree w = 3) ∧ ¬ HasDyadic H := by
  classical
  obtain ⟨S,T,parts⟩ := bip.exists_isBipartiteWith
  have counted (z : X) : degreeCount G z = 3 := by
    convert cubic z using 1
    rw [← card_neighborFinset_eq_degree,neighborFinset_eq_filter]
    unfold degreeCount
    congr 1
    ext; simp
  let rows (r : T) := Finset.univ.filter (fun a : S => G.Adj r.val a.val)
  have row3 (r : T) : (rows r).card = 3 := by
    convert (one_side_count G S _ (fun _ h =>
      parts.symm.mem_of_mem_adj r.property h)).trans (counted _) using 1
    congr 1
    ext; simp [rows]
  have col3 (a : S) : (Finset.univ.filter (fun r => a ∈ rows r)).card = 3 := by
    have eq : (Finset.univ.filter (fun r => a ∈ rows r)) =
        Finset.univ.filter (fun r : T => G.Adj a.val r.val) := by
      ext; simp [rows,G.adj_comm]
    rw [eq]
    convert (one_side_count G T _ (fun _ h => parts.mem_of_mem_adj a.property h)).trans (counted _) using 1
    congr 1
    ext; simp
  have sizes : Fintype.card T = Fintype.card S := by
    have sums : (∑ r, (rows r).card) = ∑ a : S, (Finset.univ.filter (fun r => a ∈ rows r)).card := by
      simp_rw [Finset.card_eq_sum_ones]
      simp only [rows,Finset.sum_filter,Finset.mem_filter,Finset.mem_univ,true_and]
      exact Finset.sum_comm
    simp only [row3,col3,Finset.sum_const,Finset.card_univ,smul_eq_mul] at sums
    omega
  obtain ⟨z⟩ := ‹Nonempty X›
  have pos : 0 < G.degree z := by
    rw [cubic]; decide
  obtain ⟨z',edge⟩ := (G.degree_pos_iff_exists_adj z).mp pos
  obtain cases := parts.mem_of_adj edge
  have ex : Nonempty T := by
    rcases cases with h|h
    · exact ⟨⟨_,h.2⟩⟩
    · exact ⟨⟨_,h.1⟩⟩
  obtain ⟨r⟩ := ex
  have n3 : 3 ≤ Fintype.card T := by
    have bound := Finset.card_le_univ (rows r)
    rwa [row3,← sizes] at bound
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
  have notIn : ¬HasDyadic G' := by
    rintro ⟨z,p,k,hk,hc,hl⟩
    exact free ⟨_,p.map emb.toHom,k,hk,hc.map emb.injective,(Walk.length_map _ _).trans hl⟩
  have real (r : T) (a : S) (h : a ∈ rows r) : G'.Adj (.inl a) (.inr r) :=
    (Finset.mem_filter.mp h).2.symm
  rcases cubic_bipartite_descent rows r G' real sizes n3 (fun x => (row3 x).le) col3 with yes|smaller
  · exact False.elim (notIn yes)
  obtain ⟨W,inst,H,pos,lt,reg,transfer⟩ := smaller
  let _ : Fintype W := inst
  let _ : DecidableRel H.Adj := Classical.decRel _
  refine ⟨W,inst,H,inferInstance,pos,lt.trans_le (Fintype.card_le_of_injective _ inj),?_,fun h => notIn (transfer h)⟩
  intro w
  rw [← card_neighborFinset_eq_degree,neighborFinset_eq_filter]
  exact reg w

end ParityDescent
