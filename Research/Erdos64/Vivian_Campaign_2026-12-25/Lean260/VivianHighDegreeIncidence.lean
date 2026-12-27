import VivianGeneralLowShore
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Minimum unrestricted counterexamples over the explicit small
order bound cannot contain a small low-cut shore inside a large core. -/
theorem minimum_no_low_shore (G : SimpleGraph V) {W : Finset V}
    (hW : MinimalCore G W) (hbig : 5354<W.card)
    (hc : ∀v,3≤G.degree v) (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (horder : 2222<Fintype.card V)
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
      (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k)) :
    ∀C,SmallShore G W C→2≤(orientedCut G C).card := by
  intro C hC
  by_contra hn
  have hproper : C.card<W.card := by have := hC.2.1;omega
  have hsize := minimal_general_one_shore_order G W C hW hc hC hproper (by omega)
  obtain ⟨n,hn0,hnB,K,hdeg,hNo'⟩ := general_low_shore_double_bound G hc hC (by omega) hNo
  exact hNo' (hMin n hn0 (by omega) K hdeg)

noncomputable def highCore (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun v=>4≤G.degree v)

noncomputable def defectiveCubic (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun v=>G.degree v=3∧degIn G W v<3)

noncomputable def highContacts (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun v=>G.degree v=3∧∃u∈highCore G W,G.Adj v u)

theorem defectiveCubic_card_le_deficit (G : SimpleGraph V) (W : Finset V) :
    (defectiveCubic G W).card≤deficit G W := by
  classical
  unfold defectiveCubic deficit
  have hsum : (∑v∈W,if G.degree v=3∧degIn G W v<3 then (1:Nat) else 0)=(W.filter (fun v=>G.degree v=3∧degIn G W v<3)).card := by simp [Finset.sum_boole]
  rw [←hsum]
  apply Finset.sum_le_sum
  intro v hv
  split_ifs with h
  · exact show 1≤3-min 3 (degIn G W v) from by have hh := h.2;omega
  · omega

/-- A cubic vertex with an edge leaving W has a genuine deficit. -/
theorem exterior_neighbor_defect (G : SimpleGraph V) (W : Finset V)
    {v u : V} (hv : v∈W) (hd : G.degree v=3) (hu : u∉W) (ha : G.Adj v u) :
    v∈defectiveCubic G W := by
  have he : (v,u)∈(orientedCut G W).filter (fun e=>e.1=v) :=
    Finset.mem_filter.mpr ⟨mem_orientedCut.mpr ⟨hv,hu,ha⟩,rfl⟩
  have hpos := Finset.card_pos.mpr ⟨(v,u),he⟩
  have h := degree_split_at G W v hv
  rw [hd] at h
  exact Finset.mem_filter.mpr ⟨hv,hd,by omega⟩

/-- No short walk can first leave the full-cubic region if its start
misses the cubic halo of defective vertices and high-degree contacts. -/
theorem away_from_defect_and_high_is_deep (G : SimpleGraph V) (W : Finset V)
    (hc : ∀v,3≤G.degree v) (r : Nat) {b : V}
    (hb : b∈W) (hdeg : G.degree b=3)
    (hbad : b∉badHalo (cubicRegionGraph G) (defectiveCubic G W∪highContacts G W) r) :
    b∈deepCubic G W r := by
  classical
  let U := defectiveCubic G W∪highContacts G W
  have hstep : ∀ {u v : V} (p : G.Walk u v),u∈W→G.degree u=3→
      u∉badHalo (cubicRegionGraph G) U p.length→v∈W∧G.degree v=3 := by
    intro u v p
    induction p with
    | nil =>
      intro hu hd _
      exact ⟨hu,hd⟩
    | @cons u a v ha tail ih =>
      intro hu hd hn
      have hU : u∉U := fun h=>hn (halo_monotone _ _ (Nat.zero_le _) h)
      have haW : a∈W := by
        by_contra h
        exact hU (Finset.mem_union_left _ (exterior_neighbor_defect G W hu hd h ha))
      have haD : G.degree a=3 := by
        by_contra h
        have hhigh : a∈highCore G W := Finset.mem_filter.mpr ⟨haW,by have := hc a;omega⟩
        exact hU (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hu,hd,a,hhigh,ha⟩))
      have hRegion : (cubicRegionGraph G).Adj u a := by
        exact ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _,hd⟩,
          Finset.mem_filter.mpr ⟨Finset.mem_univ _,haD⟩,ha⟩
      have hnext : a∉badHalo (cubicRegionGraph G) U tail.length := fun h=>
        hn (halo_adj _ h hRegion)
      exact ih haW haD hnext
  refine Finset.mem_filter.mpr ⟨hb,?_⟩
  intro v hv
  obtain ⟨p,hp⟩ := hv
  exact hstep p hb hdeg (fun h=>hbad (halo_monotone _ _ hp h))

/-- At any radius, every core vertex is high-degree, deep cubic, or
counts toward the bounded cubic halo of high contacts and defects. -/
theorem core_high_contact_cover (G : SimpleGraph V) (W : Finset V)
    (hc : ∀v,3≤G.degree v) (r : Nat) :
    W.card≤(highCore G W).card+(deepCubic G W r).card+
      4^r*((defectiveCubic G W).card+(highContacts G W).card) := by
  classical
  let U := defectiveCubic G W∪highContacts G W
  have hCov : W⊆highCore G W∪deepCubic G W r∪badHalo (cubicRegionGraph G) U r := by
    intro v hv
    by_cases hd : G.degree v=3
    · by_cases h : v∈badHalo (cubicRegionGraph G) U r
      · exact Finset.mem_union_right _ h
      · exact Finset.mem_union_left _ (Finset.mem_union_right _ (away_from_defect_and_high_is_deep G W hc r hv hd h))
    · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hv,by have := hc v;omega⟩))
  have h1 := Finset.card_le_card hCov
  have h2 := Finset.card_union_le (highCore G W∪deepCubic G W r) (badHalo (cubicRegionGraph G) U r)
  have h3 := Finset.card_union_le (highCore G W) (deepCubic G W r)
  have h4 := badHalo_card (cubicRegionGraph G) U (cubicRegionGraph_max_degree G) r
  have h5 := Finset.card_union_le (defectiveCubic G W) (highContacts G W)
  have h6 : 4^r*U.card≤4^r*((defectiveCubic G W).card+(highContacts G W).card) :=
    Nat.mul_le_mul_left _ h5
  omega

/-- Each contact has a genuine internal edge to a high-degree vertex;
this bounds contact count by internal high-degree incidences. -/
theorem high_contact_card_le_internal_degrees (G : SimpleGraph V) (W : Finset V) :
    (highContacts G W).card≤∑u∈highCore G W,degIn G W u := by
  classical
  have hSub : highContacts G W⊆(highCore G W).biUnion (fun u=>W.filter (fun v=>G.Adj u v)) := by
    intro v hv
    obtain ⟨hvW,_,u,hu,hvu⟩ := Finset.mem_filter.mp hv
    exact Finset.mem_biUnion.mpr ⟨u,hu,Finset.mem_filter.mpr ⟨hvW,G.symm.1 _ _ hvu⟩⟩
  exact (Finset.card_le_card hSub).trans Finset.card_biUnion_le

#print axioms minimum_no_low_shore
#print axioms core_high_contact_cover
#print axioms high_contact_card_le_internal_degrees
end VivianPortFlow
