import VivianMinimalShore

/-! Arbitrary-degree variant of the absorption inequality. The deficit bound
does not imply a bound on the actual physical edge cut. -/
namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Edges from S to vertices omitted from T, with orientation fixed. -/
noncomputable def lostArcs (G : SimpleGraph V) (S T : Finset V) : Finset (V×V) :=
  (S.product (Finset.univ \ T)).filter (fun e => G.Adj e.1 e.2)

lemma mem_lostArcs {G : SimpleGraph V} {S T : Finset V} {u v : V} :
    (u,v) ∈ lostArcs G S T ↔ u ∈ S ∧ v ∉ T ∧ G.Adj u v := by
  simp [lostArcs,and_assoc]

lemma lostArcs_card_eq_sum (G : SimpleGraph V) (S T : Finset V) :
    (lostArcs G S T).card = ∑ u ∈ S, (G.neighborFinset u \ T).card := by
  classical
  have hmap : Set.MapsTo Prod.fst (↑(lostArcs G S T) : Set (V×V)) (↑S : Set V) := by
    intro e he
    exact (Finset.mem_product.mp (Finset.mem_filter.mp (Finset.mem_coe.mp he)).1).1
  rw [Finset.card_eq_sum_card_fiberwise hmap]
  apply Finset.sum_congr rfl
  intro u hu
  have heq : ((lostArcs G S T).filter (fun e => e.1 = u)) =
      ({u} : Finset V).product (G.neighborFinset u \ T) := by
    ext e
    obtain ⟨a,b⟩ := e
    simp only [lostArcs,Finset.product_eq_sprod,Finset.mem_filter,Finset.mem_product,
      Finset.mem_sdiff,Finset.mem_univ,true_and,Finset.mem_singleton,SimpleGraph.mem_neighborFinset]
    constructor
    · intro h
      have hb := h.1.1.2
      have hab := h.1.2
      have hau := h.2
      subst a
      exact ⟨rfl,hab,hb⟩
    · rintro ⟨rfl,hab,hb⟩
      exact ⟨⟨⟨hu,hb⟩,hab⟩,rfl⟩
  rw [heq,Finset.product_eq_sprod,Finset.card_product,Finset.card_singleton,one_mul]

/-- Even when degrees are unbounded, each lost edge of an OLD vertex
charges a distinct unabsorbed boundary vertex. -/
theorem lostArcs_after_absorption (G : SimpleGraph V) (S : Finset V) :
    (lostArcs G S (S ∪ absorb G S)).card ≤
      (vertexBoundary G S \ absorb G S).card := by
  classical
  let A := absorb G S
  let T := S ∪ A
  let L := lostArcs G S T
  change L.card ≤ (vertexBoundary G S \ A).card
  refine Finset.card_le_card_of_injOn Prod.snd ?_ ?_
  · rintro ⟨u,v⟩ he
    rcases mem_lostArcs.mp (Finset.mem_coe.mp he) with ⟨hu,hv,hadj⟩
    have hvS : v ∉ S := fun h => hv (Finset.mem_union_left _ h)
    have hvA : v ∉ A := fun h => hv (Finset.mem_union_right _ h)
    exact Finset.mem_coe.mpr (Finset.mem_sdiff.mpr
      ⟨mem_vertexBoundary.mpr ⟨hvS,u,hu,hadj⟩,hvA⟩)
  · rintro ⟨u,v⟩ h₁ ⟨x,y⟩ h₂ heq
    rcases mem_lostArcs.mp (Finset.mem_coe.mp h₁) with ⟨hu,hv,huv⟩
    rcases mem_lostArcs.mp (Finset.mem_coe.mp h₂) with ⟨hx,hy,hxy⟩
    change v=y at heq
    subst y
    have hvS : v ∉ S := fun h => hv (Finset.mem_union_left _ h)
    have hvA : v ∉ A := fun h => hv (Finset.mem_union_right _ h)
    have hvB := mem_vertexBoundary.mpr ⟨hvS,u,hu,huv⟩
    have hsmall : (G.neighborFinset v ∩ S).card ≤ 1 := by
      by_contra hn
      exact hvA (Finset.mem_filter.mpr ⟨hvB,by omega⟩)
    have hum : u ∈ G.neighborFinset v ∩ S :=
      Finset.mem_inter.mpr ⟨(G.mem_neighborFinset v u).mpr (G.symm.1 _ _ huv),hu⟩
    have hxm : x ∈ G.neighborFinset v ∩ S :=
      Finset.mem_inter.mpr ⟨(G.mem_neighborFinset v x).mpr (G.symm.1 _ _ hxy),hx⟩
    have hux := Finset.card_le_one.mp hsmall u hum x hxm
    subst x
    rfl

lemma degIn_eq_card_inter (G : SimpleGraph V) (S : Finset V) (u : V) :
    degIn G S u = (G.neighborFinset u ∩ S).card := by
  unfold degIn
  congr 1
  ext v
  simp [and_comm]

/-- Arbitrary-degree truncated deficit inequality. -/
theorem absorbed_deficit_bound (G : SimpleGraph V) (S : Finset V) :
    deficit G (S ∪ absorb G S) ≤
      (∑ v ∈ S, (3 - min 3 (G.degree v))) + (vertexBoundary G S).card := by
  classical
  let A := absorb G S
  let T := S ∪ A
  have hA : A ⊆ vertexBoundary G S := Finset.filter_subset _ _
  have hdisj : Disjoint S A := by
    rw [Finset.disjoint_left]
    intro v hvS hvA
    exact (mem_vertexBoundary.mp (hA hvA)).1 hvS
  have hS : ∀ v ∈ S, 3 - min 3 (degIn G T v) ≤
      (3 - min 3 (G.degree v)) + (G.neighborFinset v \ T).card := by
    intro v _
    have hsum := Finset.card_sdiff_add_card_inter (G.neighborFinset v) T
    rw [← degIn_eq_card_inter,SimpleGraph.card_neighborFinset_eq_degree] at hsum
    omega
  have hnew : ∀ v ∈ A, 3 - min 3 (degIn G T v) ≤ 1 := by
    intro v hv
    have htwo : 2 ≤ (G.neighborFinset v ∩ S).card := (Finset.mem_filter.mp hv).2
    rw [← degIn_eq_card_inter] at htwo
    have hm : degIn G S v ≤ degIn G T v := degIn_mono G (Finset.subset_union_left (s₁:=S) (s₂:=A)) v
    omega
  change deficit G T ≤ _
  unfold deficit
  change ∑ v ∈ S ∪ A, (3 - min 3 (degIn G T v)) ≤ _
  rw [Finset.sum_union hdisj]
  have h₁ := Finset.sum_le_sum hS
  have h₂ := Finset.sum_le_sum hnew
  simp only [Finset.sum_const, smul_eq_mul, mul_one] at h₂
  rw [Finset.sum_add_distrib,←lostArcs_card_eq_sum] at h₁
  have h₃ := lostArcs_after_absorption G S
  change (lostArcs G S T).card ≤ (vertexBoundary G S \ A).card at h₃
  have h₄ := Finset.card_sdiff_add_card_eq_card hA
  omega

/-- The induced set is cyclic if its deficit is at most four and order at
least three, irrespective of maximum degree. -/
theorem small_deficit_has_cycle (G : SimpleGraph V) (T : Finset V)
    (hs : 3 ≤ T.card) (hb : deficit G T ≤ 4) :
    ∃ (v : ↥(↑T : Set V)) (c : (G.induce (↑T : Set V)).Walk v v), c.IsCycle := by
  classical
  let H := G.induce (↑T : Set V)
  have hpos : 0 < T.card := by omega
  haveI : Nonempty ↥(↑T : Set V) := by
    obtain ⟨v,hv⟩ := Finset.card_pos.mp hpos
    exact ⟨⟨v,hv⟩⟩
  have hsum := truncSum_add_deficit G T
  have hTr : truncSum G T ≤ 2*H.edgeFinset.card := by
    rw [← internal_arcs_card G T,internal_card_eq_sum_degIn]
    unfold truncSum
    exact Finset.sum_le_sum (fun _ _ => Nat.min_le_right _ _)
  by_contra hn
  have hacy : H.IsAcyclic := by
    intro v c hc
    exact hn ⟨v,c,hc⟩
  have hf := hacy.ncard_edgeSet_add_one_le_card
  have hcard : Nat.card ↥(↑T : Set V) = T.card := by simp [Nat.card_eq_fintype_card]
  have hedges : H.edgeSet.ncard = H.edgeFinset.card := Set.ncard_eq_toFinset_card' _
  rw [hcard,hedges] at hf
  omega

lemma deficit_subG_eq (G : SimpleGraph V) (W T : Finset V) (hsub : T ⊆ W) :
    deficit (subG G W) T = deficit G T := by
  unfold deficit
  apply Finset.sum_congr rfl
  intro v hv
  have hvW := hsub hv
  have heq : degIn (subG G W) T v = degIn G T v := by
    unfold degIn
    congr 1
    ext z
    simp only [Finset.mem_filter]
    change (z ∈ T ∧ v ∈ W ∧ z ∈ W ∧ G.Adj v z) ↔ (z ∈ T ∧ G.Adj v z)
    constructor
    · rintro ⟨hz,_,_,ha⟩; exact ⟨hz,ha⟩
    · rintro ⟨hz,ha⟩; exact ⟨hz,hvW,hsub hz,ha⟩
  rw [heq]

/-- Actual arbitrary-degree pocket within a minimal core, with only a
deficit bound (not an edge-cut bound). -/
theorem arbitrary_degree_deficit_pocket (G : SimpleGraph V) (W S : Finset V)
    (hW : MinimalCore G W)
    (hsize : 3 ≤ S.card)
    (hdeg : ∀ v ∈ S, 3 ≤ (subG G W).degree v)
    (hsub : S ∪ absorb (subG G W) S ⊆ W)
    (hsmall : (S ∪ absorb (subG G W) S).card < W.card)
    (hboundary : (vertexBoundary (subG G W) S).card ≤ 4) :
    (S ∪ absorb (subG G W) S).card ≤ 5354 ∧
    deficit G (S ∪ absorb (subG G W) S) ≤ 4 ∧
    ∃ (v : ↥(↑(S ∪ absorb (subG G W) S) : Set V))
      (c : (G.induce (↑(S ∪ absorb (subG G W) S) : Set V)).Walk v v), c.IsCycle := by
  classical
  let J := subG G W
  let T := S ∪ absorb J S
  have hsum : ∑ v ∈ S, (3 - min 3 (J.degree v)) = 0 := by
    apply Finset.sum_eq_zero
    intro v hv
    have hd : 3 ≤ J.degree v := hdeg v hv
    omega
  have hb := absorbed_deficit_bound J S
  rw [hsum,zero_add] at hb
  have hbd : deficit G T ≤ 4 := by
    rw [← deficit_subG_eq G W T hsub]
    exact le_trans hb hboundary
  have hTsize : S.card ≤ T.card := Finset.card_le_card Finset.subset_union_left
  have hTpos : 0 < T.card := by omega
  have hne := Finset.card_pos.mp hTpos
  have hbound : T.card ≤ 5354 := by
    by_contra hn
    have ht := threshold_gt_four T.card (by omega)
    have hq : Qualifies G T := by
      refine ⟨hne, ?_⟩
      have hc : (deficit G T : ℝ) ≤ 4 := by exact_mod_cast hbd
      linarith
    exact (not_le.mpr hsmall) (hW.minimal T hq)
  exact ⟨hbound,hbd,small_deficit_has_cycle G T (by omega) hbd⟩

#print axioms absorbed_deficit_bound
#print axioms small_deficit_has_cycle
#print axioms arbitrary_degree_deficit_pocket
end Erdos64Vivian
