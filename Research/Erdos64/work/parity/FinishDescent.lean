namespace ParityDescent
open SimpleGraph
universe u v

/-- The simple-cycle conclusion with exactly the exponents in Erdős #64. -/
def HasDyadic {W : Type*} (G : SimpleGraph W) : Prop :=
  ∃ (z : W) (p : G.Walk z z) (k : Nat), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

private theorem routed_dyadic {V R : Type*} {Q : SimpleGraph V} {G : SimpleGraph (V ⊕ R)}
    (routing : Routing Q G) (h : HasDyadic Q) : HasDyadic G := by
  obtain ⟨v,p,k,hk,hc,hl⟩ := h
  refine ⟨_,routing.lift p,k+1,by omega,routing.cycle_lift hc,?_⟩
  rw [routing.length_lift,hl,pow_succ,Nat.mul_comm]

private theorem dyadic_of_double {W : Type*} {Q : SimpleGraph W} {r : W}
    (h : HasDyadic (bridgeDouble Q r)) : HasDyadic Q := by
  obtain ⟨v,p,k,hk,hc,hl⟩ := h
  obtain ⟨w,q,hq,length⟩ := cycle_of_double hc
  exact ⟨w,q,k,hk,hq,length.trans hl⟩

private theorem dyadic_of_induce {W : Type*} (Q : SimpleGraph W) (s : Finset W)
    (h : HasDyadic (Q.induce (s : Set W))) : HasDyadic Q := by
  obtain ⟨v,p,k,hk,hc,hl⟩ := h
  let emb := Embedding.induce (G := Q) (s : Set W)
  exact ⟨_,p.map emb.toHom,k,hk,hc.map emb.injective,(Walk.length_map _ _).trans hl⟩

private theorem degree_induce [Fintype V] (Q : SimpleGraph V) (s : Finset V)
    (closed : ∀ a b, Q.Adj a b → b ∈ s) (v : s) :
    degreeCount (Q.induce (s : Set V)) v = degreeCount Q v.val := by
  classical
  unfold degreeCount
  apply Finset.card_bij (fun (u : s) _ => u.val)
  · intro u h
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp h).2⟩
  · intro a _ b _ h
    exact Subtype.ext h
  · intro b hb
    have adj := (Finset.mem_filter.mp hb).2
    exact ⟨⟨b,closed _ _ adj⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,adj⟩,rfl⟩

open Classical in
/-- A square cubic bipartite incidence pattern either contains a dyadic
simple cycle, or its conclusion follows from one strictly smaller cubic
graph. Both outcome and order bound refer to actual finite simple graphs. -/
theorem cubic_bipartite_descent {V : Type u} {R : Type v} [Fintype R] [Fintype V]
    [DecidableEq V] (rows : R → Finset V) (exc : R) (G : SimpleGraph (V ⊕ R))
    (edges : ∀ r a, a ∈ rows r → G.Adj (.inl a) (.inr r))
    (size : Fintype.card R = Fintype.card V) (enough : 3 ≤ Fintype.card R)
    (row_degree : ∀ r, (rows r).card ≤ 3)
    (col_degree : ∀ a, (Finset.univ.filter (fun r => a ∈ rows r)).card = 3) :
    HasDyadic G ∨ ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card (V ⊕ R) ∧
      (∀ w, @degreeCount W inst H w = 3) ∧ (HasDyadic H → HasDyadic G) := by
  classical
  rcases incidence_descent rows exc G edges size.le row_degree col_degree with sq|packed
  · obtain ⟨v,p,hc,hl⟩ := sq
    exact Or.inl ⟨v,p,2,by decide,hc,hl⟩
  obtain ⟨s,P,d,hs,bound,small,subset,degrees,⟨routing⟩⟩ := packed
  let Q := (pairGraph P).induce (s : Set V)
  have closed (a b : V) (h : (pairGraph P).Adj a b) : b ∈ s := by
    obtain ⟨_,r,hr⟩ := h
    apply subset r
    simp [hr]
  have deg (v : s) : degreeCount Q v + (if v.val ∈ d then 1 else 0) = 3 := by
    rw [show degreeCount Q v = _ from degree_induce _ s closed v]
    exact degrees _ v.property
  have toHost (h : HasDyadic Q) : HasDyadic G := routed_dyadic routing (dyadic_of_induce _ s h)
  have card : Fintype.card s = s.card := Fintype.card_coe _
  have pos := Finset.card_pos.mpr hs
  have whole := Fintype.card_sum (α := V) (β := R)
  apply Or.inr
  by_cases hasRoot : ∃ w : s, w.val ∈ d
  · obtain ⟨w,hw⟩ := hasRoot
    have eq (v : s) : v.val ∈ d ↔ v = w := by
      constructor
      · intro hv
        exact Subtype.ext (Finset.card_le_one.mp small _ hv _ hw)
      · rintro rfl
        exact hw
    refine ⟨s ⊕ s,inferInstance,bridgeDouble Q w,?_,?_,?_,fun h => toHost (dyadic_of_double h)⟩
    · rw [Fintype.card_sum,card]; omega
    · rw [Fintype.card_sum,card]; omega
    · apply double_regular
      intro v
      simpa only [← eq] using deg v
  · refine ⟨s,inferInstance,Q,by omega,by omega,?_,toHost⟩
    intro v
    have absent : v.val ∉ d := fun hv => hasRoot ⟨v,hv⟩
    simpa only [if_neg absent,Nat.add_zero] using deg v

end ParityDescent
