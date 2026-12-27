import Eastern.Minimum

/-!
The usual minimum-order, then minimum-size comparison implies the
finite-set comparison in Eastern.Least. The smaller carrier is allowed to
have arbitrary edges. Strict edge deletion is handled at fixed order.
-/

namespace Eastern

open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V W : Type}

/-- A counterexample, without any minimality or degree cap. -/
structure Counterexample [Fintype V] (G : SimpleGraph V) : Prop where
  pos : Nonempty V
  degree : ∀ v : V, 3 ≤ G.degree v
  clean : ¬ Dyadic G

/-- Lexicographic minimality among all finite counterexamples. -/
structure Standard [Fintype V] (G : SimpleGraph V) extends Counterexample G where
  minimal : ∀ {U : Type} [Fintype U] (K : SimpleGraph U), Counterexample K →
    Fintype.card V < Fintype.card U ∨
      (Fintype.card V = Fintype.card U ∧ G.edgeFinset.card ≤ K.edgeFinset.card)

namespace Standard

theorem mapDyadic {G : SimpleGraph V} {K : SimpleGraph W}
    (f : G →g K) (hinj : Function.Injective f) : Dyadic G → Dyadic K := by
  rintro ⟨k,hk,v,p,hc,hl⟩
  exact ⟨k,hk,f v,p.map f,Walk.IsCycle.map hinj hc,(Walk.length_map f p).trans hl⟩

theorem degreeOn (K : SimpleGraph V) (S : Finset V) (v : S) :
    (K.induce (S : Set V)).degree v = cnt K S v.val := by
  rw [← card_neighborFinset_eq_degree, neighborFinset_eq_filter]
  unfold cnt
  refine card_bij (fun x _ => x.val) ?_ ?_ ?_
  · intro x hx
    exact mem_filter.mpr ⟨x.property, induce_adj.mp (mem_filter.mp hx).2⟩
  · intro x _ y _ hxy
    exact Subtype.ext hxy
  · intro x hx
    obtain ⟨hmem,hadj⟩ := mem_filter.mp hx
    exact ⟨⟨x,hmem⟩, mem_filter.mpr ⟨mem_univ _,induce_adj.mpr hadj⟩,rfl⟩

private theorem degreeFull [Fintype V] (K : SimpleGraph V) (v : V) :
    K.degree v = cnt K univ v := by
  rw [← card_neighborFinset_eq_degree, neighborFinset_eq_filter]
  rfl

/-- The induced comparator has exactly |S| vertices. A dyadic cycle in it
would map injectively into K with the same length. -/
theorem small [Fintype V] {G : SimpleGraph V} (h : Standard G)
    (K : SimpleGraph V) (hk : ¬ Dyadic K) (S : Finset V)
    (hs : S.Nonempty) (hlt : S.card < Fintype.card V) :
    ∃ v ∈ S, cnt K S v ≤ 2 := by
  by_contra! hn
  let J := K.induce (S : Set V)
  have hj : Counterexample J := by
    constructor
    · obtain ⟨x,hx⟩ := hs
      exact ⟨⟨x,hx⟩⟩
    · intro u
      exact (degreeOn K S u).symm ▸ hn u u.property
    · intro hdy
      exact hk (mapDyadic (Embedding.induce (S : Set V)).toHom
        (fun _ _ hxy => Subtype.ext hxy) hdy)
  have hcomp := h.minimal J hj
  have hsize : Fintype.card (S : Set V) = S.card := Fintype.card_coe S
  omega

/-- A proper spanning subgraph has strictly fewer edges and inherits
dyadic avoidance by the inclusion homomorphism. -/
theorem fewer [Fintype V] {G : SimpleGraph V} (h : Standard G)
    (K : SimpleGraph V) (hk : K < G) : ∃ v : V, cnt K univ v ≤ 2 := by
  by_contra! hn
  have hc : Counterexample K := by
    refine ⟨h.pos, ?_, ?_⟩
    · intro v
      rw [degreeFull]
      exact hn v
    · intro hdy
      exact h.clean (mapDyadic (Hom.ofLE hk.le) (fun _ _ he => he) hdy)
  have hsize := (h.minimal K hc).resolve_left (lt_irrefl _)
  exact (not_le_of_gt (card_lt_card (edgeFinset_ssubset_edgeFinset.mpr hk))) hsize.2

/-- Bridge to the minimum hypotheses used throughout the density proof. -/
theorem toLeast [Fintype V] {G : SimpleGraph V} (h : Standard G) : Least G := by
  refine ⟨h.pos, ?_, h.clean, h.small, h.fewer⟩
  intro v
  rw [← degreeFull]
  exact h.degree v

/-- From any counterexample, first minimize order among all finite
counterexamples, then minimize edge count at that order. -/
theorem exists_of_counterexample [Fintype V] {G : SimpleGraph V}
    (hG : Counterexample G) :
    ∃ (U : Type) (_ : Fintype U) (K : SimpleGraph U), Standard K := by
  let atOrder : ℕ → Prop := fun n =>
    ∃ (U : Type) (_ : Fintype U) (K : SimpleGraph U),
      Counterexample K ∧ Fintype.card U = n
  have hasOrder : ∃ n, atOrder n := ⟨Fintype.card V, V, inferInstance, G, hG, rfl⟩
  let n := Nat.find hasOrder
  let atSize : ℕ → Prop := fun e =>
    ∃ (U : Type) (_ : Fintype U) (K : SimpleGraph U),
      Counterexample K ∧ Fintype.card U = n ∧ K.edgeFinset.card = e
  have hasSize : ∃ e, atSize e := by
    obtain ⟨U,inst,K,hK,hu⟩ := Nat.find_spec hasOrder
    exact ⟨K.edgeFinset.card,U,inst,K,hK,hu,rfl⟩
  obtain ⟨U,inst,K,hK,hu,he⟩ := Nat.find_spec hasSize
  refine ⟨U,inst,K,hK,?_⟩
  intro W iw J hJ
  have hle : n ≤ Fintype.card W := Nat.find_min' hasOrder ⟨W,iw,J,hJ,rfl⟩
  rcases Nat.lt_or_eq_of_le hle with hlt | heq
  · exact Or.inl (hu.trans_lt hlt)
  · refine Or.inr ⟨hu.trans heq, ?_⟩
    rw [he]
    exact Nat.find_min' hasSize ⟨W,iw,J,hJ,heq.symm,rfl⟩

end Standard

end
end Eastern
