import VivianOneCutThreshold
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem low_shore_double_bound (G : SimpleGraph V) {W C : Finset V}
    (hc : ∀v,G.degree v=3) (hC : SmallShore G W C) (hcut : (orientedCut G C).card<2)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) :
    ∃ n : Nat,0<n∧n≤2*C.card∧∃ K : SimpleGraph (Fin n),
      (∀v,K.degree v=3)∧(¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k)) := by
  classical
  let A := ↥(↑C:Set V)
  let K := G.induce (↑C:Set V)
  have hcard : Fintype.card A=C.card := Fintype.card_coe C
  have hCpos : 0<C.card := by have := smallShore_card_ge_three G hC;omega
  have hKNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k) := by
    rintro ⟨k,hk,v,p,hp,hl⟩
    let f : K→g G := ⟨Subtype.val,fun h=>h⟩
    exact hNo ⟨k,hk,v.val,p.map f,hp.map Subtype.val_injective,by simpa using hl⟩
  by_cases hz : (orientedCut G C).card=0
  · have hzero : orientedCut G C=∅ := Finset.card_eq_zero.mp hz
    have hdeg : ∀v : A,K.degree v=3 := by
      intro v
      rw [degree_induced_finset]
      have h := degree_split_at G C v.val v.property
      rw [hc,hzero] at h
      simp at h
      omega
    let e := Fintype.equivFin A
    let K' := K.comap e.symm
    have hEquiv : K'≃g K := Iso.comap e.symm K
    refine ⟨Fintype.card A,by omega,by omega,K',?_,?_⟩
    · intro v
      rw [←hEquiv.degree_eq]
      exact hdeg _
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hEquiv v,p.map hEquiv.toHom,hp.map hEquiv.injective,by simpa using hl⟩
  · have h1 : (orientedCut G C).card=1 := by omega
    obtain ⟨⟨a,b⟩,hab⟩ := Finset.card_eq_one.mp h1
    have ha : a∈C := (mem_orientedCut.mp (hab.symm ▸ Finset.mem_singleton_self (a,b))).1
    let u : A := ⟨a,ha⟩
    have hu : K.degree u=2 := by
      rw [degree_induced_finset]
      have h := degree_split_at G C a ha
      rw [hc,hab] at h
      simp [Finset.filter_singleton] at h
      change degIn G C a=2
      omega
    have hv : ∀v : A,v≠u→K.degree v=3 := by
      intro v hv
      have hva : v.val≠a := fun h=>hv (Subtype.ext h)
      rw [degree_induced_finset]
      have h := degree_split_at G C v.val v.property
      rw [hc,hab] at h
      try simp [Finset.filter_singleton,hva.symm] at h
      omega
    let J := doubledShore K u
    have hJ := doubled_cubic K u hu hv
    have hJNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k) := by
      rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hl ▸ doubled_cycle K u p hp⟩
    let e := Fintype.equivFin (A⊕A)
    let J' := J.comap e.symm
    have hEquiv : J'≃g J := Iso.comap e.symm J
    have hcard' : Fintype.card (A⊕A)=2*C.card := by rw [Fintype.card_sum,hcard];omega
    refine ⟨Fintype.card (A⊕A),by omega,by omega,J',?_,?_⟩
    · intro v
      rw [←hEquiv.degree_eq]
      exact hJ _
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hJNo ⟨k,hk,hEquiv v,p.map hEquiv.toHom,hp.map hEquiv.injective,by simpa using hl⟩

theorem cubic_large_core_low_cut_alternative_sharp :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→
      (∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))∨
      (∃n : Nat,0<n∧n≤2222∧∃ K : SimpleGraph (Fin n),
        (∀v,K.degree v=3)∧(¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))) := by
  classical
  obtain ⟨N,hN⟩ := cubic_large_minimal_core_ceiling_local
  refine ⟨max N 5355,?_⟩
  intro V _ _ G W hn hW hc
  by_cases h : ∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)
  · exact Or.inl h
  by_cases hLow : ∀C,SmallShore G W C→2≤(orientedCut G C).card
  · exact Or.inl (hN G W ((le_max_left _ _).trans hn) hW hc hLow)
  · push Not at hLow
    obtain ⟨C,hC,hcut⟩ := hLow
    have hWbig : 5354<W.card := by have := (le_max_right N 5355).trans hn;omega
    have hproper : C.card<W.card := by have := hC.2.1;omega
    have hsmall := minimal_cubic_one_shore_order G W C hW hc hC hproper hcut
    obtain ⟨n,hn0,hnB,K,hdeg,hNo⟩ := low_shore_double_bound G hc hC hcut h
    exact Or.inr ⟨n,hn0,by omega,K,hdeg,hNo⟩
    
/-- The only extra finite verification needed to remove the global
edge-connectivity assumption from the large-core cubic theorem is
the explicit order-2222 cubic range. No claim that this finite
verification has already been performed. -/
theorem cubic_large_core_ceiling_if_finite_sharp (hFinite : CubicFiniteVerified 2222) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      (∀v,G.degree v=3)→∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k) := by
  obtain ⟨N,hN⟩ := cubic_large_core_low_cut_alternative_sharp
  refine ⟨N,?_⟩
  intro V _ _ G W hn hW hc
  rcases hN G W hn hW hc with h|⟨n,hn0,hnB,K,hdeg,hNo⟩
  · exact h
  · exact (hNo (hFinite n hn0 hnB K hdeg)).elim

/-- At any order-minimum cubic counterexample above the explicit
small-shore bound, the new local ceiling applies without assuming
the counterexample is bridgeless. -/
theorem cubic_minimum_counterexample_core_ceiling_sharp :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),
      2222<Fintype.card V→MinimalCore G W→(∀v,G.degree v=3)→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,K.degree v=3)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      W.card<N := by
  obtain ⟨N,hN⟩ := cubic_large_core_low_cut_alternative_sharp
  refine ⟨N,?_⟩
  intro V _ _ G W hcard hW hc hNo hMin
  by_contra h
  rcases hN G W (by omega) hW hc with h|⟨n,hn0,hnB,K,hdeg,hNo'⟩
  · exact hNo h
  · exact hNo' (hMin n hn0 (by omega) K hdeg)


#print axioms cubic_large_core_low_cut_alternative_sharp
#print axioms cubic_large_core_ceiling_if_finite_sharp
#print axioms cubic_minimum_counterexample_core_ceiling_sharp
end VivianPortFlow
