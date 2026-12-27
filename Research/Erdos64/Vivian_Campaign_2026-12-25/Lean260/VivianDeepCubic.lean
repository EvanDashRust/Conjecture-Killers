import VivianSharpSparseThreshold
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Degree-three vertices, with the induced edges only.  Restricting
the halo to these vertices avoids any dependence on the host's
maximum degree. -/
noncomputable def fullCubicVertices (G : SimpleGraph V) : Finset V :=
  Finset.univ.filter (fun v=>G.degree v=3)

noncomputable def cubicRegionGraph (G : SimpleGraph V) : SimpleGraph V :=
  subG G (fullCubicVertices G)

theorem cubicRegionGraph_max_degree (G : SimpleGraph V) :
    ∀v,(cubicRegionGraph G).degree v≤3 := by
  classical
  intro v
  by_cases hv : v∈fullCubicVertices G
  · have hc : G.degree v=3 := (Finset.mem_filter.mp hv).2
    have hmono := degIn_mono G (Finset.subset_univ (fullCubicVertices G)) v
    rw [degIn_univ,hc,degIn_eq_degree_subG G _ hv] at hmono
    exact hmono
  · have hN : (cubicRegionGraph G).neighborFinset v=∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro w hw
      have ha := (SimpleGraph.mem_neighborFinset _ _ _).mp hw
      exact hv ha.1
    rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_empty]
    omega

/-- A deep cubic center has its entire radius ball inside W and every
vertex in that ball has degree three in the full host. -/
noncomputable def deepCubic (G : SimpleGraph V) (W : Finset V) (r : Nat) : Finset V :=
  W.filter (fun b=>∀v,(∃p : G.Walk b v,p.length≤r)→v∈W∧G.degree v=3)

theorem deepCubic_shift (G : SimpleGraph V) (W : Finset V) (r s : Nat)
    {b a : V} (hb : b∈deepCubic G W (r+s)) (p : G.Walk b a) (hp : p.length≤r) :
    a∈deepCubic G W s := by
  classical
  have h := (Finset.mem_filter.mp hb).2
  refine Finset.mem_filter.mpr ⟨(h a ⟨p,by omega⟩).1,?_⟩
  intro v hv
  obtain ⟨q,hq⟩ := hv
  exact h v ⟨p.append q,by rw [SimpleGraph.Walk.length_append];omega⟩

/-- The support of a short walk from a deep cubic center stays
entirely in the degree-three induced region. -/
theorem deepCubic_walk_region (G : SimpleGraph V) (W : Finset V) (r : Nat)
    {b a : V} (hb : b∈deepCubic G W r) (p : G.Walk b a) (hp : p.length≤r) :
    ∃q : (cubicRegionGraph G).Walk b a,q.length=p.length := by
  classical
  have h := (Finset.mem_filter.mp hb).2
  have hsub : ∀v∈p.support,v∈fullCubicVertices G := by
    intro v hv
    have hlen := p.length_takeUntil_le_length hv
    have hd := (h v ⟨p.takeUntil v hv,hlen.trans hp⟩).2
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,hd⟩
  obtain ⟨q,_,hq,_⟩ := lift_physical_walk G (fullCubicVertices G) p hsub
  exact ⟨q,hq⟩

/-- Count pruning damage only within the cubic region.  A deep
center outside this halo retains its entire ball in R. -/
theorem deepCubic_clean_after_prune (G : SimpleGraph V) (W R : Finset V) (r : Nat)
    {b : V} (hb : b∈deepCubic G W r)
    (hbad : b∉badHalo (cubicRegionGraph G) (W\R) r) :
    ∀v,(∃p : G.Walk b v,p.length≤r)→v∈R∧G.degree v=3 := by
  classical
  intro v hv
  obtain ⟨p,hp⟩ := hv
  obtain ⟨hvW,hvdeg⟩ := (Finset.mem_filter.mp hb).2 v ⟨p,hp⟩
  refine ⟨?_,hvdeg⟩
  by_contra hvR
  obtain ⟨q,hq⟩ := deepCubic_walk_region G W r hb p hp
  have hvbad : v∈W\R := Finset.mem_sdiff.mpr ⟨hvW,hvR⟩
  exact hbad (halo_monotone _ _ (show q.length≤r by omega) (walk_to_halo _ _ q hvbad))

/-- All but a negligible number of deep cubic centers in an arbitrary
host must lie in connected small cyclic shores, or a dyadic cycle exists.
No bound on high-degree vertices or the ambient maximum degree. -/
theorem deep_cubic_uncovered_bound (G : SimpleGraph V) {W : Finset V}
    (r : Nat) (hr : s₀+1≤r) (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (hNo : ¬∃k : ℕ,2≤k∧HasSimpleCycleOfLen G (2^k)) :
    ((deepCubic G W r\shoreCoveredConnected G W).card:ℝ) ≤
      (4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) := by
  classical
  by_contra hlt
  push Not at hlt
  apply hNo
  have hNo4 : ¬HasSimpleCycleOfLen G 4 := fun h=>hNo ⟨2,by decide,h⟩
  apply dyadic_of_piece_supply G hW hOk
  intro RS X hX_room tgt htgt
  have hX : (X.card:ℝ)≤(L W.card:ℝ)^40 := by
    have h : 0≤3*(D W.card:ℝ)+100 := by positivity
    linarith
  obtain ⟨hP,R,hR,hExp,hLoss⟩ := reservoir_forward_pruning_with_loss G hW hOk RS hX
  let Bbad := badHalo (cubicRegionGraph G) (W\R) r
  have hh := badHalo_card (cubicRegionGraph G) (W\R) (cubicRegionGraph_max_degree G) r
  have hhR : (Bbad.card:ℝ)≤(4:ℝ)^r*((W\R).card:ℝ) := by exact_mod_cast hh
  have hU : ((W\R).card:ℝ)≤(L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
    have h0 : 0≤(W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
      have hpos : 0<W.card := Finset.card_pos.mpr hW.qual.1
      have hposR : (1:ℝ)≤(W.card:ℝ) := by exact_mod_cast hpos
      exact div_nonneg (by positivity) (mul_nonneg (by norm_num) (log2_nonneg (by linarith)))
    linarith
  have hB := hhR.trans (mul_le_mul_of_nonneg_left hU (by positivity : 0≤(4:ℝ)^r))
  have hcard : Bbad.card<(deepCubic G W r\shoreCoveredConnected G W).card :=
    (Nat.cast_lt (α:=ℝ)).mp (hB.trans_lt hlt)
  obtain ⟨b,hb,hbn⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
  have hbDeep := (Finset.mem_sdiff.mp hb).1
  have hbNot := (Finset.mem_sdiff.mp hb).2
  have hClean := deepCubic_clean_after_prune G W R r hbDeep hbn
  have hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hv
    exact hClean v ⟨p,hp.trans hr⟩
  rcases clean_center_piece_or_connected_shore G hW hOk RS hX_room hBudget hP hR hExp tgt htgt b hball hNo4 with hs|hp
  · exact (hbNot (Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp hbDeep).1,hs⟩)).elim
  · exact hp

theorem deep_cubic_near_coverage (r : Nat) (hr : s₀+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : Nat, ∀ {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      ((deepCubic G W r\shoreCoveredConnected G W).card:ℝ)<ε*(W.card:ℝ) := by
  let C : ℝ := 4^r/ε
  have hC : 0<C := by dsimp [C];positivity
  have hboth : ∀ᶠ n : Nat in atTop,
    (ParamsOk n ∧ C*((L n:ℝ)^130+smallDelBound n+(n:ℝ)/(100*log2 (2*(n:ℝ))))<(n:ℝ)) ∧
      5*augmentationBudget n+4*H n+2*(H n+1)+20≤D n :=
    (eventually_clean_loss C hC).and eventually_piece_budget
  obtain ⟨N,hN⟩ := Filter.eventually_atTop.mp hboth
  refine ⟨N,?_⟩
  intro T _ _ G W hn hW hNo
  obtain ⟨⟨hOk,hLoss⟩,hBudget⟩ := hN W.card hn
  have hbd := deep_cubic_uncovered_bound G r hr hW hOk hBudget hNo
  apply hbd.trans_lt
  dsimp [C] at hLoss
  rw [div_mul_eq_mul_div] at hLoss
  simpa only [mul_comm (W.card:ℝ) ε] using (div_lt_iff₀ hε).mp hLoss

#print axioms cubicRegionGraph_max_degree
#print axioms deepCubic_clean_after_prune
#print axioms deep_cubic_near_coverage
end VivianPortFlow
