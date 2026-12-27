import VivianFullLowShore
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Monotonicity in host edges: deleting edges can only increase
the truncated deficit on a fixed vertex set. -/
theorem deficit_anti_graph (G J : SimpleGraph V) (hJG : J≤G) (U : Finset V) :
    deficit G U≤deficit J U := by
  classical
  unfold deficit
  apply Finset.sum_le_sum
  intro v hv
  have h : degIn J U v≤degIn G U v :=
    Finset.card_le_card (by intro a ha;exact Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp ha).1,hJG (Finset.mem_filter.mp ha).2⟩)
  omega

theorem minimalCore_induced_host (G : SimpleGraph V) {W : Finset V}
    (hW : MinimalCore G W) : MinimalCore (subG G W) W := by
  refine ⟨⟨hW.qual.1,?_⟩,?_⟩
  · rw [deficit_subG_eq G W W (Finset.Subset.refl _)]
    exact hW.qual.2
  · intro U hU
    apply hW.minimal U
    refine ⟨hU.1,?_⟩
    have h := deficit_anti_graph G (subG G W) (subG_le G W) U
    exact (show (deficit G U:ℝ)≤(deficit (subG G W) U:ℝ) by exact_mod_cast h).trans hU.2

theorem induced_core_deep_fraction_small (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      ((deepCubic (subG G W) W cubicDeepRadius).card:ℝ)<ε*(W.card:ℝ) := by
  obtain ⟨N,hN⟩ := deep_cubic_large_core_ceiling_full ε hε
  refine ⟨max N 5355,?_⟩
  intro V _ _ G W hn hW horder hNo hMin
  let J := subG G W
  have hJW := minimalCore_induced_host G hW
  have hNoJ : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k) := by
    rintro ⟨k,hk,v,p,hp,hl⟩
    exact hNo ⟨k,hk,v,p.mapLe (subG_le G W),hp.mapLe _,by simpa using hl⟩
  by_contra h
  push Not at h
  have hbig : 5354<W.card := by have := (le_max_right N 5355).trans hn;omega
  unfold cubicDeepRadius at h
  exact hNoJ (hN J W ((le_max_left _ _).trans hn) hJW h
    (minimum_no_full_low_shore J hJW hbig hNoJ horder hMin))

/-- Low-degree core defects and their cubic contacts. -/
noncomputable def lowCore (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun v=>G.degree v<3)

noncomputable def lowContacts (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun v=>G.degree v=3∧∃u∈lowCore G W,G.Adj v u)

theorem lowCore_card_le_deficit (G : SimpleGraph V) (W : Finset V) :
    (lowCore G W).card≤deficit G W := by
  classical
  unfold lowCore deficit
  have hsum : (∑v∈W,if G.degree v<3 then (1:Nat) else 0)=(W.filter (fun v=>G.degree v<3)).card := by simp [Finset.sum_boole]
  rw [←hsum]
  apply Finset.sum_le_sum
  intro v hv
  split_ifs with h
  · have hh := degIn_mono G (Finset.subset_univ W) v
    rw [degIn_univ] at hh
    omega
  · omega

theorem lowContacts_card_le_twice_low (G : SimpleGraph V) (W : Finset V) :
    (lowContacts G W).card≤2*(lowCore G W).card := by
  classical
  have hSub : lowContacts G W⊆(lowCore G W).biUnion (fun u=>W.filter (fun v=>G.Adj u v)) := by
    intro v hv
    obtain ⟨hvW,_,u,hu,hvu⟩ := Finset.mem_filter.mp hv
    exact Finset.mem_biUnion.mpr ⟨u,hu,Finset.mem_filter.mpr ⟨hvW,G.symm.1 _ _ hvu⟩⟩
  calc (lowContacts G W).card≤∑u∈lowCore G W,degIn G W u :=
        (Finset.card_le_card hSub).trans Finset.card_biUnion_le
    _≤∑_u∈lowCore G W,2 := by
      apply Finset.sum_le_sum
      intro u hu
      have h := (Finset.mem_filter.mp hu).2
      have hmono := degIn_mono G (Finset.subset_univ W) u
      rw [degIn_univ] at hmono
      omega
    _=2*(lowCore G W).card := by simp [Nat.mul_comm]

/-- The cubic-region halo argument now works on a graph supported
inside W with low-degree defects: a cubic neighbor of a defect is
explicitly included in the seed, rather than allowing traversal
through the defect in the restricted graph. -/
theorem supported_away_from_contacts_is_deep (G : SimpleGraph V) (W : Finset V)
    (hSupp : SupportedOn G W) (r : Nat) {b : V}
    (hb : b∈W) (hdeg : G.degree b=3)
    (hbad : b∉badHalo (cubicRegionGraph G) (lowContacts G W∪highContacts G W) r) :
    b∈deepCubic G W r := by
  classical
  let U := lowContacts G W∪highContacts G W
  have hstep : ∀ {u v : V} (p : G.Walk u v),u∈W→G.degree u=3→
      u∉badHalo (cubicRegionGraph G) U p.length→v∈W∧G.degree v=3 := by
    intro u v p
    induction p with
    | nil => intro hu hd _;exact ⟨hu,hd⟩
    | @cons u a v ha tail ih =>
      intro hu hd hn
      have hU : u∉U := fun h=>hn (halo_monotone _ _ (Nat.zero_le _) h)
      have haW := (hSupp ha).2
      have haD : G.degree a=3 := by
        by_contra h
        rcases lt_or_gt_of_ne h with hlow|hhigh
        · have hlow' : a∈lowCore G W := Finset.mem_filter.mpr ⟨haW,hlow⟩
          exact hU (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hu,hd,a,hlow',ha⟩))
        · have hhigh' : a∈highCore G W := Finset.mem_filter.mpr ⟨haW,by omega⟩
          exact hU (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hu,hd,a,hhigh',ha⟩))
      have hRegion : (cubicRegionGraph G).Adj u a := by
        exact ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _,hd⟩,
          Finset.mem_filter.mpr ⟨Finset.mem_univ _,haD⟩,ha⟩
      have hnext : a∉badHalo (cubicRegionGraph G) U tail.length := fun h=>hn (halo_adj _ h hRegion)
      exact ih haW haD hnext
  refine Finset.mem_filter.mpr ⟨hb,?_⟩
  intro v ⟨p,hp⟩
  exact hstep p hb hdeg (fun h=>hbad (halo_monotone _ _ hp h))

theorem supported_core_high_contact_cover (G : SimpleGraph V) (W : Finset V)
    (hSupp : SupportedOn G W) (r : Nat) :
    W.card≤(lowCore G W).card+(highCore G W).card+(deepCubic G W r).card+
      4^r*((lowContacts G W).card+(highContacts G W).card) := by
  classical
  let U := lowContacts G W∪highContacts G W
  have hCov : W⊆lowCore G W∪highCore G W∪deepCubic G W r∪badHalo (cubicRegionGraph G) U r := by
    intro v hv
    by_cases hd : G.degree v=3
    · by_cases h : v∈badHalo (cubicRegionGraph G) U r
      · exact Finset.mem_union_right _ h
      · exact Finset.mem_union_left _ (Finset.mem_union_right _ (supported_away_from_contacts_is_deep G W hSupp r hv hd h))
    · rcases lt_or_gt_of_ne hd with h|h
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hv,h⟩)))
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hv,by omega⟩)))
  have h1 := Finset.card_le_card hCov
  have h2 := Finset.card_union_le (lowCore G W∪highCore G W∪deepCubic G W r) (badHalo (cubicRegionGraph G) U r)
  have h3 := Finset.card_union_le (lowCore G W∪highCore G W) (deepCubic G W r)
  have h4 := Finset.card_union_le (lowCore G W) (highCore G W)
  have h5 := badHalo_card (cubicRegionGraph G) U (cubicRegionGraph_max_degree G) r
  have h6 := Finset.card_union_le (lowContacts G W) (highContacts G W)
  have h7 : 4^r*U.card≤4^r*((lowContacts G W).card+(highContacts G W).card) :=
    Nat.mul_le_mul_left _ h6
  omega

#print axioms induced_core_deep_fraction_small
#print axioms supported_core_high_contact_cover
end VivianPortFlow
