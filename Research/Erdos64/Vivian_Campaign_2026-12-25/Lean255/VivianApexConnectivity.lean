import VivianApexCuts
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- If no edge joins two nonempty surviving parts, each has at least
two vertices when degrees are at least three and at most two vertices
were deleted. -/
lemma nonempty_part_not_singleton (G : SimpleGraph V) (U A B X : Finset V)
    (hU : SupportedOn G U) (hcover : U⊆A∪B∪X)
    (hA : A⊆U) (hB : B⊆U) (hdeg : ∀v∈U,3≤G.degree v)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hX : X.card≤2)
    (hNo : ∀a∈A,∀b∈B,¬G.Adj a b) :
    2≤A.card ∧ 2≤B.card := by
  classical
  have hsingle : ∀ a : V, a∈U→
      (∀v∈G.neighborFinset a,v∈X)→False := by
    intro a ha hn
    have hc := Finset.card_le_card (show G.neighborFinset a⊆X from hn)
    rw [SimpleGraph.card_neighborFinset_eq_degree] at hc
    have hd := hdeg a ha
    omega
  constructor
  · by_contra hn
    have he : A.card=1 := by have := Finset.card_pos.mpr hAn;omega
    obtain ⟨a,rfl⟩ := Finset.card_eq_one.mp he
    apply hsingle a (hA (Finset.mem_singleton_self _))
    intro v hv
    have hav := (SimpleGraph.mem_neighborFinset G a v).mp hv
    rcases Finset.mem_union.mp (hcover (hU hav).2) with hv|hv
    · rcases Finset.mem_union.mp hv with h|h
      · have he := Finset.mem_singleton.mp h
        exact (G.ne_of_adj hav he.symm).elim
      · exact (hNo a (Finset.mem_singleton_self _) v h hav).elim
    · exact hv
  · by_contra hn
    have he : B.card=1 := by have := Finset.card_pos.mpr hBn;omega
    obtain ⟨b,rfl⟩ := Finset.card_eq_one.mp he
    apply hsingle b (hB (Finset.mem_singleton_self _))
    intro v hv
    have hbv := (SimpleGraph.mem_neighborFinset G b v).mp hv
    rcases Finset.mem_union.mp (hcover (hU hbv).2) with hv|hv
    · rcases Finset.mem_union.mp hv with h|h
      · exact (hNo v h b (Finset.mem_singleton_self _) (G.symm.1 _ _ hbv)).elim
      · have he := Finset.mem_singleton.mp h
        exact (G.ne_of_adj hbv he.symm).elim
    · exact hv

theorem separator_cut_bound (G : SimpleGraph V) (U A B X : Finset V)
    (hU : SupportedOn G U) (hcover : U⊆A∪B∪X)
    (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hNo : ∀a∈A,∀b∈B,¬G.Adj a b) :
    (orientedCut G A).card+(orientedCut G B).card≤(orientedCut G X).card := by
  classical
  have hdisj : Disjoint (orientedCut G A) (orientedCut G B) := by
    rw [Finset.disjoint_left]
    rintro ⟨a,b⟩ h1 h2
    exact Finset.disjoint_left.mp hAB (mem_orientedCut.mp h1).1 (mem_orientedCut.mp h2).1
  have hmaps : Set.MapsTo Prod.swap
      (↑(orientedCut G A∪orientedCut G B):Set (V×V)) (↑(orientedCut G X):Set (V×V)) := by
    rintro ⟨a,b⟩ h
    rcases Finset.mem_union.mp h with ha|hb
    · obtain ⟨ha,hn,hab⟩ := mem_orientedCut.mp ha
      have hbX : b∈X := by
        rcases Finset.mem_union.mp (hcover (hU hab).2) with hAB'|hx
        · rcases Finset.mem_union.mp hAB' with hA'|hB'
          · exact (hn hA').elim
          · exact (hNo a ha b hB' hab).elim
        · exact hx
      exact mem_orientedCut.mpr ⟨hbX,fun h=>Finset.disjoint_left.mp hAX ha h,G.symm.1 _ _ hab⟩
    · obtain ⟨hb,hn,hab⟩ := mem_orientedCut.mp hb
      have hbX : b∈X := by
        rcases Finset.mem_union.mp (hcover (hU hab).2) with hAB'|hx
        · rcases Finset.mem_union.mp hAB' with hA'|hB'
          · exact (hNo b hA' a hb (G.symm.1 _ _ hab)).elim
          · exact (hn hB').elim
        · exact hx
      exact mem_orientedCut.mpr ⟨hbX,fun h=>Finset.disjoint_left.mp hBX hb h,G.symm.1 _ _ hab⟩
  have hcard := Finset.card_le_card_of_injOn Prod.swap hmaps Prod.swap_injective.injOn
  rwa [Finset.card_union_of_disjoint hdisj] at hcard

/-- No separation of a supported cubic graph by at most two vertices
when all nonempty proper cuts have size at least three. -/
theorem cubic_three_cut_no_separator (G : SimpleGraph V) (U A B X : Finset V)
    (hU : SupportedOn G U) (hA : A⊆U) (hB : B⊆U) (hXU : X⊆U)
    (hcover : U⊆A∪B∪X) (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hdeg : ∀v∈U,G.degree v=3)
    (hcut : ∀S⊆U,S.Nonempty→(U\S).Nonempty→3≤(orientedCut G S).card)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hX : X.card≤2) :
    ∃a∈A,∃b∈B,G.Adj a b := by
  classical
  by_contra h
  push Not at h
  obtain ⟨a,ha⟩ := hAn
  obtain ⟨b,hb⟩ := hBn
  have haCut := hcut A hA ⟨a,ha⟩ ⟨b,Finset.mem_sdiff.mpr ⟨hB hb,fun hab=>Finset.disjoint_left.mp hAB hab hb⟩⟩
  have hbCut := hcut B hB ⟨b,hb⟩ ⟨a,Finset.mem_sdiff.mpr ⟨hA ha,fun hab=>Finset.disjoint_left.mp hAB ha hab⟩⟩
  have hsum := separator_cut_bound G U A B X hU hcover hAB hAX hBX h
  have hXdeg := outgoing_card_eq_sum G X
  rw [outgoing_partition,Finset.sum_congr rfl (fun v hv=>hdeg v (hXU hv)),Finset.sum_const] at hXdeg
  simp at hXdeg
  have hX2 : X.card=2 := by omega
  have hAc3 : (orientedCut G A).card=3 := by omega
  have hBc3 : (orientedCut G B).card=3 := by omega
  have hI0 : (internalArcs G X).card=0 := by omega
  obtain ⟨x,hx⟩ := Finset.card_pos.mp (by omega : 0<X.card)
  have hNsub : G.neighborFinset x⊆A∪B := by
    intro v hv
    have hxv := (SimpleGraph.mem_neighborFinset G x v).mp hv
    rcases Finset.mem_union.mp (hcover (hU hxv).2) with hAB'|hvX
    · exact hAB'
    · have hm : (x,v)∈internalArcs G X := Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hx,hvX⟩,hxv⟩
      have hpos := Finset.card_pos.mpr ⟨(x,v),hm⟩
      omega
  have hN : (G.neighborFinset x∩A)∪(G.neighborFinset x∩B)=G.neighborFinset x := by
    ext v
    simp only [Finset.mem_union,Finset.mem_inter]
    constructor
    · rintro (⟨hv,_⟩|⟨hv,_⟩) <;> assumption
    · intro hv
      rcases Finset.mem_union.mp (hNsub hv) with ha|hb
      · exact Or.inl ⟨hv,ha⟩
      · exact Or.inr ⟨hv,hb⟩
  have hd : Disjoint (G.neighborFinset x∩A) (G.neighborFinset x∩B) :=
    Finset.disjoint_left.mpr (fun v hv hw=>Finset.disjoint_left.mp hAB (Finset.mem_inter.mp hv).2 (Finset.mem_inter.mp hw).2)
  have hn := Finset.card_union_of_disjoint hd
  rw [hN,SimpleGraph.card_neighborFinset_eq_degree,hdeg x (hXU hx)] at hn
  have hxA : x∉A := fun h=>Finset.disjoint_left.mp hAX h hx
  have hxB : x∉B := fun h=>Finset.disjoint_left.mp hBX h hx
  by_cases htwo : 2≤(G.neighborFinset x∩A).card
  · have hnew := add_vertex_cut_identity G A x hxA
    have hcutNew := hcut (insert x A) (Finset.insert_subset (hXU hx) hA) ⟨x,Finset.mem_insert_self _ _⟩
      ⟨b,Finset.mem_sdiff.mpr ⟨hB hb,fun hmem=>by
        rcases Finset.mem_insert.mp hmem with hbx|hba
        · exact hxB (hbx ▸ hb)
        · exact Finset.disjoint_left.mp hAB hba hb⟩⟩
    rw [hAc3,hdeg x (hXU hx)] at hnew
    omega
  · have ht : 2≤(G.neighborFinset x∩B).card := by omega
    have hnew := add_vertex_cut_identity G B x hxB
    have hcutNew := hcut (insert x B) (Finset.insert_subset (hXU hx) hB) ⟨x,Finset.mem_insert_self _ _⟩
      ⟨a,Finset.mem_sdiff.mpr ⟨hA ha,fun hmem=>by
        rcases Finset.mem_insert.mp hmem with hax|hab
        · exact hxA (hax ▸ ha)
        · exact Finset.disjoint_left.mp hAB ha hab⟩⟩
    rw [hBc3,hdeg x (hXU hx)] at hnew
    omega

/-- The augmented eligible 3/4-port module has no vertex separator of
size at most two, expressed as a nonempty surviving partition. -/
theorem apex_no_small_separator (G : SimpleGraph V) {W C : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z : V) (hz : z∉C) (hports : 3≤(orientedCut G C).card)
    (A B X : Finset V)
    (hA : A⊆insert z C) (hB : B⊆insert z C) (hXU : X⊆insert z C)
    (hcover : insert z C⊆A∪B∪X)
    (hAB : Disjoint A B) (hAX : Disjoint A X) (hBX : Disjoint B X)
    (hAn : A.Nonempty) (hBn : B.Nonempty) (hX : X.card≤2) :
    ∃a∈A,∃b∈B,(apexGraph G C z hz).Adj a b := by
  classical
  let H := apexGraph G C z hz
  let U := insert z C
  let k := (orientedCut G C).card
  have hk4 : k≤4 := he.1.2.2.1
  have hU : SupportedOn H U := fun h=>apex_support G C z hz h
  have hdeg : ∀v∈U,H.degree v=if v=z then k else 3 := by
    intro v hv
    rcases Finset.mem_insert.mp hv with rfl|hv
    · simpa [H,k] using apex_degree G he hcubic v hz
    · have hne : v≠z := fun h=>hz (h ▸ hv)
      simpa [H,k,hne] using apex_center_degree G he hcubic z hz v hv
  have hcut : ∀S⊆U,S.Nonempty→(U\S).Nonempty→
      3≤(orientedCut H S).card ∧
       (2≤S.card→2≤(U\S).card→k≤(orientedCut H S).card) :=
    fun S hS hn hp=>apex_nontrivial_cut G he hcubic z hz hports hS hn hp
  by_cases hk3 : k=3
  · exact cubic_three_cut_no_separator H U A B X hU hA hB hXU hcover hAB hAX hBX
      (fun v hv=>by rw [hdeg v hv,hk3];split_ifs <;> rfl)
      (fun S hS hn hp=>(hcut S hS hn hp).1) hAn hBn hX
  · by_contra hNo
    push Not at hNo
    have hk : k=4 := by change 3≤k at hports;omega
    have hmin : ∀v∈U,3≤H.degree v := by intro v hv;rw [hdeg v hv,hk];split_ifs <;> omega
    obtain ⟨hAc,hBc⟩ := nonempty_part_not_singleton H U A B X hU hcover hA hB hmin hAn hBn hX hNo
    have hBS : B⊆U\A := fun v hv=>Finset.mem_sdiff.mpr ⟨hB hv,fun ha=>Finset.disjoint_left.mp hAB ha hv⟩
    have hAS : A⊆U\B := fun v hv=>Finset.mem_sdiff.mpr ⟨hA hv,fun hb=>Finset.disjoint_left.mp hAB hv hb⟩
    have ha := (hcut A hA hAn (hBn.mono hBS)).2 hAc (hBc.trans (Finset.card_le_card hBS))
    have hb := (hcut B hB hBn (hAn.mono hAS)).2 hBc (hAc.trans (Finset.card_le_card hAS))
    have hsum := separator_incidence_bound H U A B X hU hA hB hcover hAB hNo
    have hXdeg : ∑v∈X,H.degree v≤7 := by
      calc ∑v∈X,H.degree v = ∑v∈X,(if v=z then 4 else 3) :=
          Finset.sum_congr rfl (fun v hv=>by rw [hdeg v (hXU hv),hk])
        _ = (∑v∈X,3)+(∑v∈X,if v=z then 1 else 0) := by
          rw [←Finset.sum_add_distrib];apply Finset.sum_congr rfl;intro v hv;split_ifs <;> omega
        _ ≤ 7 := by
          rw [Finset.sum_const,Finset.sum_boole]
          have hfil : (X.filter (fun v=>v=z)).card≤1 :=
            (Finset.card_le_card (show X.filter (fun v=>v=z)⊆({z}:Finset V) from
              fun v hv=>Finset.mem_singleton.mpr (Finset.mem_filter.mp hv).2)).trans (by simp)
          simp only [smul_eq_mul, Nat.cast_id]
          omega
    omega

#print axioms cubic_three_cut_no_separator
#print axioms apex_no_small_separator
end VivianPortFlow
