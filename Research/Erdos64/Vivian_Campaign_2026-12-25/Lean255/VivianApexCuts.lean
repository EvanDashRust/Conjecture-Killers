import VivianApexGraph
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

def SupportedOn (G : SimpleGraph V) (U : Finset V) : Prop :=
  ∀ {a b : V},G.Adj a b→a∈U∧b∈U

lemma cut_complement_in_support (G : SimpleGraph V) (U S : Finset V)
    (hU : SupportedOn G U) (hS : S⊆U) :
    (orientedCut G (U\S)).card=(orientedCut G S).card := by
  classical
  apply Finset.card_bij (fun p _=>(p.2,p.1))
  · rintro ⟨a,b⟩ he
    obtain ⟨ha,hb,hab⟩ := mem_orientedCut.mp he
    have hbS : b∈S := by
      by_contra hn
      exact hb (Finset.mem_sdiff.mpr ⟨(hU hab).2,hn⟩)
    exact mem_orientedCut.mpr ⟨hbS,(Finset.mem_sdiff.mp ha).2,G.symm.1 _ _ hab⟩
  · rintro ⟨a,b⟩ _ ⟨c,d⟩ _ h
    exact Prod.ext (congrArg Prod.snd h) (congrArg Prod.fst h)
  · rintro ⟨a,b⟩ he
    obtain ⟨ha,hb,hab⟩ := mem_orientedCut.mp he
    exact ⟨(b,a),mem_orientedCut.mpr ⟨Finset.mem_sdiff.mpr ⟨(hU hab).2,hb⟩,
      fun h=>(Finset.mem_sdiff.mp h).2 ha,G.symm.1 _ _ hab⟩,rfl⟩

lemma singleton_cut_eq_degree (G : SimpleGraph V) (u : V) :
    (orientedCut G {u}).card=G.degree u := by
  classical
  have h := outgoing_card_eq_sum G ({u}:Finset V)
  rw [outgoing_partition,Finset.sum_singleton] at h
  have hempty : internalArcs G ({u}:Finset V)=∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    rintro ⟨a,b⟩ ha
    have h : a=u∧b=u∧G.Adj a b := by
      simpa [internalArcs,Finset.product_eq_sprod,and_assoc] using ha
    obtain ⟨rfl,rfl,ha⟩ := h
    exact G.loopless.irrefl _ ha
  rw [hempty,Finset.card_empty,zero_add] at h
  exact h

/-- All nonempty proper cuts in the augmented module have at least
three edges for cut count 3 or 4. If both sides have at least two
vertices, the cut has at least the actual port count. -/
theorem apex_nontrivial_cut (G : SimpleGraph V) {W C S : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z : V) (hz : z∉C)
    (hports : 3≤(orientedCut G C).card)
    (hS : S⊆insert z C) (hne : S.Nonempty) (hprop : (insert z C\S).Nonempty) :
    3≤(orientedCut (apexGraph G C z hz) S).card ∧
    (2≤S.card→2≤(insert z C\S).card→
      (orientedCut G C).card≤(orientedCut (apexGraph G C z hz) S).card) := by
  classical
  let A := apexGraph G C z hz
  let U := insert z C
  have hU : SupportedOn A U := fun h=>apex_support G C z hz h
  have hlow : ∀T⊆C,T.Nonempty→
      3≤(orientedCut A T).card ∧
      (2≤T.card→(orientedCut G C).card≤(orientedCut A T).card) := by
    intro T hTC ht
    have hEq := apex_preserves_physical_cut G he hcubic hTC z hz
    change (orientedCut A T).card=(orientedCut G T).card at hEq
    have htwo : 2≤T.card→(orientedCut G C).card≤(orientedCut A T).card := by
      intro hn
      rw [hEq]
      exact eligible_subcut_ge_ports G he hcubic hTC hn
    refine ⟨?_,htwo⟩
    by_cases ht2 : 2≤T.card
    · exact hports.trans (htwo ht2)
    · have hc : T.card=1 := by have := Finset.card_pos.mpr ht;omega
      obtain ⟨u,rfl⟩ := Finset.card_eq_one.mp hc
      rw [singleton_cut_eq_degree]
      exact le_of_eq (apex_center_degree G he hcubic z hz u (hTC (Finset.mem_singleton_self _))).symm
  by_cases hzS : z∈S
  · have hTC : U\S⊆C := by
      intro v hv
      obtain ⟨hvU,hvn⟩ := Finset.mem_sdiff.mp hv
      exact (Finset.mem_insert.mp hvU).resolve_left (fun h=>hvn (h.symm ▸ hzS))
    have h := hlow _ hTC hprop
    have hEq := cut_complement_in_support A U S hU hS
    exact ⟨hEq ▸ h.1,fun _ hb=>hEq ▸ h.2 hb⟩
  · have hTC : S⊆C := by
      intro v hv
      exact (Finset.mem_insert.mp (hS hv)).resolve_left (fun h=>hzS (h ▸ hv))
    exact ⟨(hlow S hTC hne).1,fun ha _=>(hlow S hTC hne).2 ha⟩

/-- Under a separation partition A₀,B₀,X, all edges crossing A₀ and B₀
land in X. The sum of their physical cut sizes cannot exceed the
total degrees of the separating vertices. -/
theorem separator_incidence_bound (G : SimpleGraph V) (U A B X : Finset V)
    (hU : SupportedOn G U) (hA : A⊆U) (hB : B⊆U)
    (hcover : U⊆A∪B∪X)
    (hAB : Disjoint A B)
    (hNo : ∀a∈A,∀b∈B,¬G.Adj a b) :
    (orientedCut G A).card+(orientedCut G B).card≤∑x∈X,G.degree x := by
  classical
  have hdisj : Disjoint (orientedCut G A) (orientedCut G B) := by
    rw [Finset.disjoint_left]
    rintro ⟨a,b⟩ h1 h2
    exact Finset.disjoint_left.mp hAB (mem_orientedCut.mp h1).1 (mem_orientedCut.mp h2).1
  have hmaps : Set.MapsTo Prod.swap
      (↑(orientedCut G A∪orientedCut G B):Set (V×V))
      (↑(outgoingArcs G X):Set (V×V)) := by
    rintro ⟨a,b⟩ h
    have hx : b∈X ∧ G.Adj a b := by
      rcases Finset.mem_union.mp h with ha|hb
      · obtain ⟨ha,hn,hab⟩ := mem_orientedCut.mp ha
        have hbU := (hU hab).2
        rcases Finset.mem_union.mp (hcover hbU) with hAB'|hx
        · rcases Finset.mem_union.mp hAB' with hA'|hB'
          · exact (hn hA').elim
          · exact (hNo a ha b hB' hab).elim
        · exact ⟨hx,hab⟩
      · obtain ⟨hb,hn,hab⟩ := mem_orientedCut.mp hb
        have hbU := (hU hab).2
        rcases Finset.mem_union.mp (hcover hbU) with hAB'|hx
        · rcases Finset.mem_union.mp hAB' with hA'|hB'
          · exact (hNo b hA' a hb (G.symm.1 _ _ hab)).elim
          · exact (hn hB').elim
        · exact ⟨hx,hab⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hx.1,Finset.mem_univ _⟩,G.symm.1 _ _ hx.2⟩
  have hcard := Finset.card_le_card_of_injOn Prod.swap hmaps Prod.swap_injective.injOn
  rw [Finset.card_union_of_disjoint hdisj,outgoing_card_eq_sum] at hcard
  exact hcard

/-- A separator vertex with two neighbours in a side reduces the cut
of that side when its own degree is three. The exact relation is
proved by counting the two changed oriented incidences per neighbour. -/
theorem add_vertex_cut_identity (G : SimpleGraph V) (S : Finset V) (x : V)
    (hx : x∉S) :
    (orientedCut G (insert x S)).card+2*(G.neighborFinset x∩S).card=
      (orientedCut G S).card+G.degree x := by
  classical
  let P := G.neighborFinset x∩S
  have hnew : internalArcs G (insert x S) =
      internalArcs G S ∪ (({x}:Finset V).product P) ∪ (P.product ({x}:Finset V)) := by
    ext e
    obtain ⟨a,b⟩ := e
    simp only [internalArcs,Finset.product_eq_sprod,Finset.mem_filter,Finset.mem_product,
      Finset.mem_insert,Finset.mem_union,Finset.mem_singleton,Finset.mem_inter,SimpleGraph.mem_neighborFinset,P]
    constructor
    · rintro ⟨⟨ha|ha,hb|hb⟩,hab⟩
      · subst a;subst b;exact (G.loopless.irrefl _ hab).elim
      · subst a;exact Or.inl (Or.inr ⟨rfl,hab,hb⟩)
      · subst b;exact Or.inr ⟨⟨G.symm.1 _ _ hab,ha⟩,rfl⟩
      · exact Or.inl (Or.inl ⟨⟨ha,hb⟩,hab⟩)
    · intro h
      rcases h with (⟨⟨ha,hb⟩,hab⟩|⟨rfl,hab,hb⟩)|⟨⟨hba,ha⟩,rfl⟩
      · exact ⟨⟨Or.inr ha,Or.inr hb⟩,hab⟩
      · exact ⟨⟨Or.inl rfl,Or.inr hb⟩,hab⟩
      · exact ⟨⟨Or.inr ha,Or.inl rfl⟩,G.symm.1 _ _ hba⟩
  have hd1 : Disjoint (internalArcs G S) (({x}:Finset V).product P) := by
    rw [Finset.disjoint_left]
    rintro ⟨a,b⟩ ha hb
    have haS := (Finset.mem_product.mp (Finset.mem_filter.mp ha).1).1
    have hax := Finset.mem_singleton.mp (Finset.mem_product.mp hb).1
    exact hx (hax ▸ haS)
  have hd2 : Disjoint (internalArcs G S∪(({x}:Finset V).product P)) (P.product ({x}:Finset V)) := by
    rw [Finset.disjoint_left]
    rintro ⟨a,b⟩ ha hb
    have hbx := Finset.mem_singleton.mp (Finset.mem_product.mp hb).2
    change b=x at hbx
    subst b
    rcases Finset.mem_union.mp ha with ha|ha
    · exact hx (Finset.mem_product.mp (Finset.mem_filter.mp ha).1).2
    · exact hx (Finset.mem_inter.mp (Finset.mem_product.mp ha).2).2
  have hc : (internalArcs G (insert x S)).card=(internalArcs G S).card+2*P.card := by
    rw [hnew,Finset.card_union_of_disjoint hd2,Finset.card_union_of_disjoint hd1,
      Finset.product_eq_sprod,Finset.product_eq_sprod,Finset.card_product,Finset.card_product,Finset.card_singleton]
    omega
  have h1 := outgoing_card_eq_sum G (insert x S)
  have h2 := outgoing_card_eq_sum G S
  rw [Finset.sum_insert hx,outgoing_partition] at h1
  rw [outgoing_partition] at h2
  rw [hc] at h1
  change (orientedCut G (insert x S)).card+2*P.card=(orientedCut G S).card+G.degree x
  omega

#print axioms apex_nontrivial_cut
#print axioms separator_incidence_bound
#print axioms add_vertex_cut_identity
end VivianPortFlow
