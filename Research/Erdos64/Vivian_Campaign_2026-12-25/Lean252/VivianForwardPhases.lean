import VivianFiveExits
import TheoremC.Linkage

/-! Multi-source forward recurrence in the PHYSICAL host, using the
dedicated routing graph only for residual reachability. -/
namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]
variable {G Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin 5 → Finset V}

lemma multiReach_mono (F : Flow01 Hnet Ord S T) {m n : Nat} (h : m≤n) :
    multiReach F m ⊆ multiReach F n := by
  intro v hv
  rcases Finset.mem_filter.mp hv with ⟨hvO,i,hi,p,hp⟩
  exact Finset.mem_filter.mpr ⟨hvO,i,hi,p,le_trans hp h⟩

/-- The physical ambient boundary equals the full boundary if all
physical external neighbors are in the chosen ambient set. -/
lemma extN_eq_vertexBoundary_of_subset (G : SimpleGraph V) (R A : Finset V)
    (h : vertexBoundary G A ⊆ R) :
    extN G R A = vertexBoundary G A := by
  ext v
  rw [mem_extN, mem_vertexBoundary]
  constructor
  · rintro ⟨_,hna,u,hu,ha⟩
    exact ⟨hna,u,hu,ha⟩
  · rintro ⟨hna,u,hu,ha⟩
    exact ⟨h (mem_vertexBoundary.mpr ⟨hna,u,hu,ha⟩),hna,u,hu,ha⟩

/-- Physical one-round growth from the full center set. -/
theorem ambient_multi_source_growth
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree)
    (R A C : Finset V) (hC : C ⊆ A) (hRA : R ⊆ C ∪ Ord)
    (c : Nat) (hA : A ⊆ C ∪ multiReach F c)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v) :
    (extN G R A).card ≤ (extN G R A ∩ multiReach F (c+2)).card + F.val := by
  have hOrd : extN G R A ⊆ Ord := by
    intro v hv
    rcases mem_extN.mp hv with ⟨hvR,hvnA,_,_,_⟩
    rcases Finset.mem_union.mp (hRA hvR) with hvc | hvo
    · exact (hvnA (hC hvc)).elim
    · exact hvo
  apply multi_source_growth_step F hcf _ hOrd c huniqueExit
  intro w hw
  rcases mem_extN.mp hw with ⟨_,_,u,hu,huw⟩
  rcases Finset.mem_union.mp (hA hu) with hcent | hreach
  · exact Or.inr (hcover u hcent w (hOrd hw) huw)
  · exact Or.inl ⟨u,hreach,hordinary u (Finset.mem_filter.mp hreach).1 w (hOrd hw) huw⟩

/-- Iteratively grow the *physical* set via multi-source reachable neighbors. -/
noncomputable def forwardSeq (F : Flow01 Hnet Ord S T)
    (G : SimpleGraph V) (R A₀ : Finset V) (c₀ : Nat) : Nat → Finset V
  | 0 => A₀
  | t+1 => (forwardSeq F G R A₀ c₀ t) ∪
      (extN G R (forwardSeq F G R A₀ c₀ t) ∩ multiReach F (c₀+2*(t+1)))

lemma forwardSeq_mono (F : Flow01 Hnet Ord S T) (R A₀ : Finset V) (c₀ t : Nat) :
    forwardSeq F G R A₀ c₀ t ⊆ forwardSeq F G R A₀ c₀ (t+1) :=
  Finset.subset_union_left

lemma forwardSeq_initial (F : Flow01 Hnet Ord S T) (R A₀ : Finset V) (c₀ : Nat) :
    ∀ t, A₀ ⊆ forwardSeq F G R A₀ c₀ t := by
  intro t
  induction t with
  | zero => exact Finset.Subset.refl _
  | succ k ih => exact Finset.Subset.trans ih (forwardSeq_mono F R A₀ c₀ k)

lemma forwardSeq_subset (F : Flow01 Hnet Ord S T) (R A₀ : Finset V) (c₀ : Nat)
    (h₀ : A₀⊆R) : ∀ t, forwardSeq F G R A₀ c₀ t ⊆ R := by
  intro t
  induction t with
  | zero => exact h₀
  | succ k ih =>
    exact Finset.union_subset ih (Finset.Subset.trans Finset.inter_subset_left (extN_subset G R _))

lemma forwardSeq_reachable (F : Flow01 Hnet Ord S T) (R A₀ C : Finset V) (c₀ : Nat)
    (h₀ : A₀⊆C∪ multiReach F c₀) :
    ∀ t, forwardSeq F G R A₀ c₀ t ⊆ C ∪ multiReach F (c₀+2*t) := by
  intro t
  induction t with
  | zero => simpa only [mul_zero,add_zero,forwardSeq] using h₀
  | succ k ih =>
    apply Finset.union_subset
    · exact Finset.Subset.trans ih (Finset.union_subset_union_right (multiReach_mono F (by omega)))
    · exact Finset.Subset.trans Finset.inter_subset_right Finset.subset_union_right

/-- Any increasing finite-set sequence either reaches a given cardinal
threshold by that many rounds or has a stagnant round before then. -/
theorem finite_growth_dichotomy (A : Nat → Finset V)
    (hmono : ∀ t, A t ⊆ A (t+1)) (m : Nat) :
    m ≤ (A m).card ∨ ∃ t < m, A t = A (t+1) := by
  classical
  by_cases h : ∃ t < m, A t=A (t+1)
  · exact Or.inr h
  · apply Or.inl
    have hcard : ∀ t ≤ m, t ≤ (A t).card := by
      intro t ht
      induction t with
      | zero => omega
      | succ k ih =>
        have hi := ih (by omega)
        have hne : A k ≠ A (k+1) := fun he => h ⟨k,by omega,he⟩
        have hlt : (A k).card < (A (k+1)).card :=
          Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hmono k,hne⟩)
        omega
    exact hcard m le_rfl

lemma forwardSeq_stall_disjoint (F : Flow01 Hnet Ord S T)
    (R A₀ : Finset V) (c₀ t : Nat)
    (h : forwardSeq F G R A₀ c₀ t = forwardSeq F G R A₀ c₀ (t+1)) :
    Disjoint (extN G R (forwardSeq F G R A₀ c₀ t))
      (multiReach F (c₀+2*(t+1))) := by
  rw [Finset.disjoint_left]
  intro v hv hr
  have hv' : v ∈ forwardSeq F G R A₀ c₀ (t+1) :=
    Finset.mem_union_right _ (Finset.mem_inter.mpr ⟨hv,hr⟩)
  exact (mem_extN.mp hv).2.1 (h.symm ▸ hv')

/-- Phase one, actual obstruction alternative. The clean-region premise
is deliberately stated only on the reached sets, rather than arbitrary
sets containing the centers. This is what later metric-ball lemmas supply. -/
theorem initial_forward_phase_or_small_shore
    (W R C : Finset V) (hW : MinimalCore G W)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val≤4)
    (hC : C ⊆ R) (hCsize : 3≤C.card)
    (hRA : R ⊆ C ∪ Ord)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v)
    (hclean : ∀ t < s₀,
      let A := forwardSeq F G R C 0 t
      A.card < s₀ →
        vertexBoundary G A ⊆ R ∧
        (A ∪ absorb G A).card < W.card ∧
        (∀ v ∈ A ∪ absorb G A, G.degree v=3)) :
    (∃ A : Finset V, A ⊆ R ∧ C⊆A ∧ A⊆C∪multiReach F (2*s₀) ∧ s₀ ≤ A.card) ∨
    (∃ K : Finset V, C⊆K ∧ K.card≤5354 ∧ (orientedCut G K).card≤4 ∧
      ∃ (v : ↥(↑K : Set V)) (p : (G.induce (↑K : Set V)).Walk v v), p.IsCycle) := by
  classical
  let A := forwardSeq F G R C 0
  have hsub := forwardSeq_subset (G:=G) F R C 0 hC
  have hcent := forwardSeq_initial F R C 0 (G:=G)
  have hreach := forwardSeq_reachable F R C C 0 (G:=G) Finset.subset_union_left
  rcases finite_growth_dichotomy A (forwardSeq_mono (G:=G) F R C 0) s₀ with hbig | ⟨t,ht,hstall⟩
  · exact Or.inl ⟨A s₀,hsub _,hcent _,by simpa using hreach s₀,hbig⟩
  · by_cases hbig : s₀≤(A t).card
    · exact Or.inl ⟨A t,hsub _,hcent _,Finset.Subset.trans (hreach t)
        (Finset.union_subset_union_right (multiReach_mono F (by omega))),hbig⟩
    · have hlt : (A t).card<s₀ := by omega
      rcases hclean t ht hlt with ⟨hBR,hsmall,hdeg⟩
      have hboundaryOrd : vertexBoundary G (A t) ⊆ Ord := by
        intro v hv
        rcases Finset.mem_union.mp (hRA (hBR hv)) with hvc | hvo
        · exact ((mem_vertexBoundary.mp hv).1 (hcent t hvc)).elim
        · exact hvo
      have hstop := forwardSeq_stall_disjoint F R C 0 t hstall
      rw [extN_eq_vertexBoundary_of_subset G R (A t) hBR] at hstop
      have hcert := physical_host_stall_certificate G Hnet W (A t) C Ord S T hW F hcf
        (2*t) hval (le_trans hCsize (Finset.card_le_card (hcent t))) hsmall hdeg
        hboundaryOrd (by simpa using hreach t) huniqueExit hcover hordinary (by
          have he : 0+2*(t+1)=2*t+2 := by omega
          rw [he] at hstop
          exact hstop)
      exact Or.inr ⟨A t ∪ absorb G (A t),Finset.Subset.trans (hcent t) Finset.subset_union_left,hcert⟩

/-- Phase two: if the ambient small-set boundary exceeds the flow value
on the whole relevant order range, no stalled round is possible before M. -/
theorem second_forward_phase
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree)
    (R C A₀ : Finset V) (c₀ m : Nat)
    (hC : C⊆A₀) (hA₀ : A₀⊆R) (hRA : R⊆C∪Ord)
    (hA₀reach : A₀⊆C∪multiReach F c₀)
    (hboundary : ∀ A ⊆ R, A₀.card≤A.card → A.card≤m →
      F.val < (extN G R A).card)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v) :
    ∃ A : Finset V, A⊆R ∧ C⊆A ∧ A⊆C∪multiReach F (c₀+2*(m+1)) ∧ m<A.card := by
  classical
  let A := forwardSeq F G R A₀ c₀
  have hsub := forwardSeq_subset (G:=G) F R A₀ c₀ hA₀
  have hinit := forwardSeq_initial F R A₀ c₀ (G:=G)
  have hcent : ∀ t, C⊆A t := fun t => Finset.Subset.trans hC (hinit t)
  have hreach := forwardSeq_reachable F R A₀ C c₀ (G:=G) hA₀reach
  rcases finite_growth_dichotomy A (forwardSeq_mono (G:=G) F R A₀ c₀) (m+1) with hbig | ⟨t,ht,hstall⟩
  · exact ⟨A (m+1),hsub _,hcent _,hreach _,by omega⟩
  · by_cases hbig : m<(A t).card
    · exact ⟨A t,hsub _,hcent _,Finset.Subset.trans (hreach t)
        (Finset.union_subset_union_right (multiReach_mono F (by omega))),hbig⟩
    · have hbd := hboundary (A t) (hsub t) (Finset.card_le_card (hinit t)) (by omega)
      have hgrow := ambient_multi_source_growth F hcf R (A t) C (hcent t) hRA
        (c₀+2*t) (hreach t) huniqueExit hcover hordinary
      have hstop := forwardSeq_stall_disjoint F R A₀ c₀ t hstall
      have hempty := Finset.disjoint_iff_inter_eq_empty.mp hstop
      have he : c₀+2*t+2=c₀+2*(t+1) := by omega
      rw [he,hempty] at hgrow
      simp at hgrow
      omega

#print axioms ambient_multi_source_growth
#print axioms initial_forward_phase_or_small_shore
#print axioms second_forward_phase
end Erdos64Vivian
