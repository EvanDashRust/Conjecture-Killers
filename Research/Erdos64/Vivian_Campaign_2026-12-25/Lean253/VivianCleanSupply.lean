import VivianReservoirStems

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def closedStep (G : SimpleGraph V) (U : Finset V) : Finset V :=
  U ∪ U.biUnion (fun v=>G.neighborFinset v)

noncomputable def badHalo (G : SimpleGraph V) (U : Finset V) : Nat→Finset V
  | 0 => U
  | k+1 => closedStep G (badHalo G U k)

lemma halo_succ_subset (G : SimpleGraph V) (U : Finset V) (k : Nat) :
    badHalo G U k ⊆ badHalo G U (k+1) := Finset.subset_union_left

lemma halo_monotone (G : SimpleGraph V) (U : Finset V) : Monotone (badHalo G U) :=
  monotone_nat_of_le_succ (halo_succ_subset G U)

lemma closedStep_card (G : SimpleGraph V) (U : Finset V)
    (hdeg : ∀v,G.degree v≤3) : (closedStep G U).card≤4*U.card := by
  classical
  have hB : (U.biUnion (fun v=>G.neighborFinset v)).card ≤ ∑v ∈ U,(G.neighborFinset v).card :=
    Finset.card_biUnion_le
  have hs : (∑v∈U,(G.neighborFinset v).card) ≤ ∑_v∈U,3 := by
    apply Finset.sum_le_sum
    intro v hv
    simpa [SimpleGraph.card_neighborFinset_eq_degree] using hdeg v
  have hs' : (∑_v∈U,3)=3*U.card := by simp [Nat.mul_comm]
  have hu := Finset.card_union_le U (U.biUnion (fun v=>G.neighborFinset v))
  unfold closedStep
  omega

theorem badHalo_card (G : SimpleGraph V) (U : Finset V)
    (hdeg : ∀v,G.degree v≤3) (k : Nat) :
    (badHalo G U k).card≤4^k*U.card := by
  induction k with
  | zero => simp [badHalo]
  | succ k ih =>
    rw [badHalo,pow_succ']
    exact (closedStep_card G _ hdeg).trans (by simpa [Nat.mul_assoc] using Nat.mul_le_mul_left 4 ih)

lemma halo_adj (G : SimpleGraph V) {U : Finset V} {u v : V} {k : Nat}
    (hv : v∈badHalo G U k) (ha : G.Adj u v) : u∈badHalo G U (k+1) := by
  apply Finset.mem_union_right
  exact Finset.mem_biUnion.mpr ⟨v,hv,(SimpleGraph.mem_neighborFinset G v u).mpr (G.symm.1 _ _ ha)⟩

/-- Walk from a clean starting point cannot cross from W to its exterior:
the first vertex outside R would belong to the forbidden base set. -/
theorem clean_walk_endpoint (G : SimpleGraph V) (W R U : Finset V)
    (hRW : R⊆W) (hbad : W\R⊆U) (hout : vertexBoundary G W⊆U) :
    ∀ {u v : V} (p : G.Walk u v), u∈W → u∉badHalo G U p.length → v∈R := by
  intro u v p
  induction p with
  | nil =>
    intro hu hn
    by_contra h
    exact hn (hbad (Finset.mem_sdiff.mpr ⟨hu,h⟩))
  | @cons u v w huv p ih =>
    intro hu hn
    have hvn : v∉badHalo G U p.length := fun hv=>hn (halo_adj G hv huv)
    have hvU : v∉U := fun hv=>hvn (halo_monotone G U (Nat.zero_le _) hv)
    have hvW : v∈W := by
      by_contra h
      exact hvU (hout (mem_vertexBoundary.mpr ⟨h,u,hu,huv⟩))
    exact ih hvW hvn

/-- Quantitative supply of radius-clean physical centers, excluding an
arbitrary additional forbidden set F. No girth assumption is used. -/
theorem clean_cubic_center_supply (G : SimpleGraph V) (W R F : Finset V)
    (hRW : R⊆W) (hcubic : ∀v,G.degree v=3)
    (r : Nat)
    (hsize : 4^r*((W\R).card+(vertexBoundary G W).card+F.card)<W.card) :
    ∃ b∈W,b∉F ∧ ∀v,(∃p : G.Walk b v,p.length≤r)→v∈R∧G.degree v=3 := by
  classical
  let U := (W\R)∪vertexBoundary G W∪F
  have hu : U.card≤(W\R).card+(vertexBoundary G W).card+F.card := by
    have h1 := Finset.card_union_le (W\R) (vertexBoundary G W)
    have h2 := Finset.card_union_le ((W\R)∪vertexBoundary G W) F
    dsimp [U];omega
  have hh := badHalo_card G U (fun v=>le_of_eq (hcubic v)) r
  have hlt : (badHalo G U r).card<W.card :=
    lt_of_le_of_lt (hh.trans (Nat.mul_le_mul_left _ hu)) hsize
  have hnon : ¬ W⊆badHalo G U r := fun h=>Nat.not_le_of_lt hlt (Finset.card_le_card h)
  obtain ⟨b,hb,hbn⟩ := Finset.not_subset.mp hnon
  refine ⟨b,hb,?_,?_⟩
  · intro hf
    exact hbn (halo_monotone G U (Nat.zero_le r) (Finset.mem_union_right _ hf))
  · intro v hv
    obtain ⟨p,hp⟩ := hv
    refine ⟨clean_walk_endpoint G W R U hRW
      (Finset.subset_union_left.trans Finset.subset_union_left)
      (Finset.subset_union_right.trans Finset.subset_union_left) p hb
      (fun hr=>hbn (halo_monotone G U hp hr)),hcubic v⟩

/-- The boundary contribution of W itself is at most its original deficit
in a cubic host. -/
theorem cubic_boundary_le_deficit (G : SimpleGraph V) (W : Finset V)
    (hcubic : ∀v,G.degree v=3) :
    (vertexBoundary G W).card≤deficit G W := by
  rw [vertexBoundary_eq_cut_heads,full_cubic_deficit_eq_cut G W (fun v _=>hcubic v)]
  exact Finset.card_image_le

#print axioms clean_cubic_center_supply
#print axioms cubic_boundary_le_deficit
end Erdos64Vivian
