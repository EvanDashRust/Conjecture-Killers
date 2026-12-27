import VivianParametricLinkage
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V] {portCount : Nat} [NeZero portCount]
noncomputable def dedicatedGateGraph (G : SimpleGraph V) (s e : Fin portCount → V)
    (hsep : ∀ i j, s i ≠ e j) : SimpleGraph V where
  Adj u v := ((∀ i, u ≠ s i) ∧ (∀ i, v ≠ s i) ∧ G.Adj u v) ∨
    (∃ i, u = s i ∧ v = e i) ∨ (∃ i, v = s i ∧ u = e i)
  symm := ⟨by
    intro u v h
    rcases h with ⟨hu,hv,ha⟩ | h | h
    · exact Or.inl ⟨hv,hu,G.symm.1 _ _ ha⟩
    · exact Or.inr (Or.inr h)
    · exact Or.inr (Or.inl h)⟩
  loopless := ⟨by
    intro u h
    rcases h with ⟨_,_,h⟩ | ⟨i,hs,he⟩ | ⟨i,hs,he⟩
    · exact G.loopless.irrefl _ h
    · exact hsep i i (hs.symm.trans he)
    · exact hsep i i (hs.symm.trans he)⟩

theorem dedicated_ordinary_edge (G : SimpleGraph V) (s e : Fin portCount → V)
    (hsep : ∀ i j, s i ≠ e j) {u v : V}
    (hu : ∀ i, u ≠ s i) (hv : ∀ i, v ≠ s i) (h : G.Adj u v) :
    (dedicatedGateGraph G s e hsep).Adj u v :=
  Or.inl ⟨hu,hv,h⟩

theorem dedicated_gate_unique (G : SimpleGraph V) (s e : Fin portCount → V)
    (hsep : ∀ i j, s i ≠ e j) (hinj : Function.Injective s)
    (Ord : Finset V) (T : Fin portCount → Finset V)
    (hOrd : ∀ v ∈ Ord, ∀ i, v ≠ s i)
    (i : Fin portCount) (v w : V)
    (hv : BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
          (.gateS i) (.vin v))
    (hw : BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
          (.gateS i) (.vin w)) : v=w := by
  have hExit : ∀ z, BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
      (.gateS i) (.vin z) → z=e i := by
    intro z hz
    rcases hz with ⟨hzOrd,a,ha,haz⟩
    have ha' : a=s i := Finset.mem_singleton.mp ha
    subst a
    rcases haz with ⟨hn,_,_⟩ | ⟨j,hj,he⟩ | ⟨j,hj,he⟩
    · exact (hn i rfl).elim
    · have hij := hinj hj
      subst j
      exact he
    · exact (hOrd z hzOrd j hj).elim
  exact (hExit v hv).trans (hExit w hw).symm

theorem dedicated_gate_exit (G : SimpleGraph V) (s e : Fin portCount → V)
    (hsep : ∀ i j, s i ≠ e j) (Ord : Finset V) (T : Fin portCount → Finset V)
    (i : Fin portCount) (he : e i ∈ Ord) :
    BaseArc (dedicatedGateGraph G s e hsep) Ord (fun j => {s j}) T
      (.gateS i) (.vin (e i)) :=
  ⟨he,s i,Finset.mem_singleton_self _,Or.inr (Or.inl ⟨i,rfl,rfl⟩)⟩

/-- Physical-host and routing-network separation. Unlike the earlier
specialized stall theorem, host degrees and deficits are never computed
in a graph containing artificial gate edges. -/
theorem physical_host_stall_certificate
    (G H : SimpleGraph V) (W A centers Ord : Finset V)
    (S T : Fin portCount → Finset V) (hW : MinimalCore G W)
    (F : Flow01 H Ord S T) (hcf : F.IsCycleFree) (c : Nat)
    (hval : F.val ≤ 4) (hsize : 3 ≤ A.card)
    (hsmall : (A ∪ absorb G A).card < W.card)
    (hdeg : ∀ v ∈ A ∪ absorb G A, G.degree v = 3)
    (hOrd : vertexBoundary G A ⊆ Ord)
    (hA : A ⊆ centers ∪ multiReach F c)
    (huniqueExit : ∀ (i : Fin portCount) (v w : V),
      BaseArc H Ord S T (.gateS i) (.vin v) →
      BaseArc H Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ centers, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin portCount, BaseArc H Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → H.Adj u v)
    (hstop : Disjoint (vertexBoundary G A) (multiReach F (c+2))) :
    (A ∪ absorb G A).card ≤ 5354 ∧
    (orientedCut G (A ∪ absorb G A)).card ≤ F.val ∧
    ∃ (v : ↥(↑(A ∪ absorb G A) : Set V))
      (q : (G.induce (↑(A ∪ absorb G A) : Set V)).Walk v v), q.IsCycle := by
  classical
  have hc := multi_source_growth_step F hcf (vertexBoundary G A) hOrd c huniqueExit ?_
  · have hempty := Finset.disjoint_iff_inter_eq_empty.mp hstop
    rw [hempty] at hc
    simp only [Finset.card_empty,zero_add] at hc
    obtain ⟨hs,_,hcyc⟩ := minimal_cubic_failed_round_certificate G W A hW hsize hsmall hdeg (le_trans hc hval)
    exact ⟨hs,(absorb_boundary_card G A (fun v hv=>le_of_eq (hdeg v (Finset.mem_union_right _ hv)))).trans hc,hcyc⟩
  · intro w hw
    rcases mem_vertexBoundary.mp hw with ⟨_,u,hu,huw⟩
    rcases Finset.mem_union.mp (hA hu) with hcent | hreach
    · exact Or.inr (hcover u hcent w (hOrd hw) huw)
    · have huOrd := (Finset.mem_filter.mp hreach).1
      exact Or.inl ⟨u,hreach,hordinary u huOrd w (hOrd hw) huw⟩

structure PortLinkageData (G Hnet : SimpleGraph V) (W : Finset V)
    (Ord : Finset V) (S T : Fin portCount→Finset V) where
  R : Finset V
  C : Finset V
  X : Finset V
  P₀ : Finset V
  Pq : Fin portCount→Finset V
  b : V
  radius : Nat
  hPortMax : portCount≤5
  hW : MinimalCore G W
  hOk : ParamsOk W.card
  hP₀ : (P₀.card:ℝ)≤(L W.card:ℝ)^150
  hPq : ∀q,( (Pq q).card:ℝ)≤(L W.card:ℝ)^150
  hR : R⊆pruneE G W P₀
  hRsmall : R.card<W.card
  hC : C⊆R
  hCsize : 3≤C.card
  hCmax : C.card≤5354
  hBackBudget : (L W.card:ℝ)^40+5358<ν W.card*(B W.card:ℝ)/4
  hX : (X.card:ℝ)≤(L W.card:ℝ)^40
  hRexp : ∀ A⊆R, s₀≤A.card → A.card≤M W.card → K<(extN G R A).card
  hE₀ : pruneE G W P₀⊆C∪Ord
  hEq : ∀q,pruneE G W (Pq q)⊆X∪C∪Ord∪T q
  hhalf : ∀q,(B W.card:ℝ)/2≤((T q∩pruneE G W (Pq q)).card:ℝ)
  hE₀T : ∀q,Disjoint (pruneE G W P₀) (T q)
  hCT : ∀q,Disjoint C (T q)
  hCOrd : Disjoint C Ord
  hcenter : ∀v∈C,∃ p : G.Walk b v,p.length≤radius
  hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+radius+1)→v∈R∧G.degree v=3
  hunique : ∀(i : Fin portCount)(v w : V),BaseArc Hnet Ord S T (.gateS i) (.vin v)→
    BaseArc Hnet Ord S T (.gateS i) (.vin w)→v=w
  hcover : ∀u∈C,∀v∈Ord,G.Adj u v→∃i : Fin portCount,BaseArc Hnet Ord S T (.gateS i) (.vin v)
  hordinary : ∀u∈Ord,∀v∈Ord,G.Adj u v→Hnet.Adj u v
  htarget : ∀q,∀u∈T q,∀v∈Ord,G.Adj u v→Hnet.Adj v u


section Growth
variable {G Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount→Finset V}
theorem forwardSeq_physical_radius
    (F : Flow01 Hnet Ord S T) (R C : Finset V) (c₀ : Nat) (b : V) (radius : Nat)
    (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤radius) :
    ∀ t v, v∈forwardSeq F G R C c₀ t → ∃ p : G.Walk b v, p.length≤t+radius := by
  intro t
  induction t with
  | zero =>
    intro v hv
    simpa only [Nat.zero_add] using hcenter v hv
  | succ k ih =>
    intro v hv
    rcases Finset.mem_union.mp hv with hvold | hvnew
    · obtain ⟨p,hp⟩ := ih v hvold
      exact ⟨p,by omega⟩
    · rcases mem_extN.mp (Finset.mem_inter.mp hvnew).1 with ⟨_,_,u,hu,huv⟩
      obtain ⟨p,hp⟩ := ih u hu
      let q : G.Walk b v := p.append (.cons huv .nil)
      refine ⟨q,?_⟩
      simp [q,SimpleGraph.Walk.length_append]
      omega

/-- Every exterior neighbor of a reached set is at most one further
physical edge from the center. -/
theorem forwardSeq_boundary_radius
    (F : Flow01 Hnet Ord S T) (R C : Finset V) (c₀ : Nat) (b : V) (radius : Nat)
    (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤radius) :
    ∀ t v, v∈vertexBoundary G (forwardSeq F G R C c₀ t) →
      ∃ p : G.Walk b v, p.length≤t+radius+1 := by
  intro t v hv
  rcases mem_vertexBoundary.mp hv with ⟨_,u,hu,huv⟩
  obtain ⟨p,hp⟩ := forwardSeq_physical_radius F R C c₀ b radius hcenter t u hu
  let q : G.Walk b v := p.append (.cons huv .nil)
  refine ⟨q,?_⟩
  simp [q,SimpleGraph.Walk.length_append]
  omega

theorem forwardSeq_rooted_connected (F : Flow01 Hnet Ord S T) (R C : Finset V)
    (c₀ : Nat) (b : V) (h : RootedConnected G C b) :
    ∀t,RootedConnected G (forwardSeq F G R C c₀ t) b := by
  intro t
  induction t with
  | zero => exact h
  | succ k ih =>
    refine ⟨Finset.mem_union_left _ ih.1,?_⟩
    intro v hv
    rcases Finset.mem_union.mp hv with hv|hv
    · obtain ⟨p,hp⟩ := ih.2 v hv
      exact ⟨p,fun w hw=>Finset.mem_union_left _ (hp w hw)⟩
    · obtain ⟨_,_,u,hu,huv⟩ := mem_extN.mp (Finset.mem_inter.mp hv).1
      obtain ⟨p,hp⟩ := ih.2 u hu
      refine ⟨p.append (.cons huv .nil),?_⟩
      intro w hw
      rcases walk_support_append_mem _ _ hw with hp'|hq
      · exact Finset.mem_union_left _ (hp w hp')
      · simp only [SimpleGraph.Walk.support_cons,SimpleGraph.Walk.support_nil,List.mem_cons,List.not_mem_nil,or_false] at hq
        rcases hq with rfl|rfl
        · exact Finset.mem_union_left _ hu
        · exact Finset.mem_union_right _ hv

def SmallerConnectedShore (G : SimpleGraph V) (R C : Finset V) (b : V) (ports : Nat) : Prop :=
  ∃ K : Finset V, C⊆K ∧ K⊆R ∧ RootedConnected G K b ∧ K.card≤5354 ∧
    (orientedCut G K).card<ports ∧
    ∃ (v : ↥(↑K : Set V)) (p : (G.induce (↑K : Set V)).Walk v v),p.IsCycle

theorem initial_forward_phase_or_connected_shore
    (W R C : Finset V) (b : V) (hconn : RootedConnected G C b) (hW : MinimalCore G W)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val<portCount) (hm : portCount≤5)
    (hC : C ⊆ R) (hCsize : 3≤C.card)
    (hRA : R ⊆ C ∪ Ord)
    (huniqueExit : ∀ (i : Fin portCount) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin portCount, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v)
    (hclean : ∀ t < s₀,
      let A := forwardSeq F G R C 0 t
      A.card < s₀ →
        vertexBoundary G A ⊆ R ∧
        (A ∪ absorb G A).card < W.card ∧
        (∀ v ∈ A ∪ absorb G A, G.degree v=3)) :
    (∃ A : Finset V, A ⊆ R ∧ C⊆A ∧ A⊆C∪multiReach F (2*s₀) ∧ s₀ ≤ A.card) ∨
    SmallerConnectedShore G R C b portCount := by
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
        (2*t) (by omega) (le_trans hCsize (Finset.card_le_card (hcent t))) hsmall hdeg
        hboundaryOrd (by simpa using hreach t) huniqueExit hcover hordinary (by
          have he : 0+2*(t+1)=2*t+2 := by omega
          rw [he] at hstop
          exact hstop)
      have hsubK : A t∪absorb G (A t)⊆R := by
        intro v hv
        rcases Finset.mem_union.mp hv with ha|hb
        · exact hsub t ha
        · exact hBR (Finset.mem_filter.mp hb).1
      exact Or.inr ⟨A t ∪ absorb G (A t),Finset.Subset.trans (hcent t) Finset.subset_union_left,
        hsubK,RootedConnected.absorb G (forwardSeq_rooted_connected F R C 0 b hconn t),hcert.1,lt_of_le_of_lt hcert.2.1 hval,hcert.2.2⟩

theorem initial_forward_connected_clean_ball
    (W R C : Finset V) (hW : MinimalCore G W)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val<portCount) (hm : portCount≤5)
    (b : V) (radius : Nat) (hconn : RootedConnected G C b) (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤radius)
    (hC : C⊆R) (hCsize : 3≤C.card) (hRsmall : R.card<W.card)
    (hRA : R⊆C∪Ord)
    (huniqueExit : ∀ (i : Fin portCount) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin portCount, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v)
    (hball : ∀ v, (∃ p : G.Walk b v, p.length≤s₀+radius+1) → v∈R ∧ G.degree v=3) :
    (∃ A : Finset V, A⊆R ∧ C⊆A ∧ A⊆C∪multiReach F (2*s₀) ∧ s₀≤A.card) ∨
    SmallerConnectedShore G R C b portCount := by
  apply initial_forward_phase_or_connected_shore W R C b hconn hW F hcf hval hm hC hCsize hRA
    huniqueExit hcover hordinary
  intro t ht
  dsimp only
  intro hsmall
  let A := forwardSeq F G R C 0 t
  have hinside : ∀ v ∈ A, v∈R ∧ G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := forwardSeq_physical_radius F R C 0 b radius hcenter t v hv
    exact hball v ⟨p,by omega⟩
  have hboundary : ∀ v ∈ vertexBoundary G A, v∈R ∧ G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := forwardSeq_boundary_radius F R C 0 b radius hcenter t v hv
    exact hball v ⟨p,by omega⟩
  have hfull : ∀ v ∈ A∪absorb G A, v∈R ∧ G.degree v=3 := by
    intro v hv
    rcases Finset.mem_union.mp hv with hvA | hvB
    · exact hinside v hvA
    · exact hboundary v (Finset.mem_filter.mp hvB).1
  have hsub : A∪absorb G A ⊆ R := fun v hv => (hfull v hv).1
  exact ⟨fun v hv => (hboundary v hv).1,
    lt_of_le_of_lt (Finset.card_le_card hsub) hRsmall,
    fun v hv => (hfull v hv).2⟩


theorem clean_connected_port_linkage_augment
    {G Hnet : SimpleGraph V} {W Ord : Finset V} {S T : Fin portCount→Finset V}
    (D : PortLinkageData G Hnet W Ord S T) (hconn : RootedConnected G D.C D.b)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val<portCount) :
    (∃ F' : Flow01 Hnet Ord S T,F'.IsCycleFree ∧ F'.val=F.val+1 ∧
      F'.arcs.card≤F.arcs.card+augmentationBudget W.card)
    ∨ SmallerConnectedShore G D.R D.C D.b portCount := by
  have hval4 : F.val≤4 := by have := D.hPortMax; omega
  rcases initial_forward_connected_clean_ball W D.R D.C D.hW F hcf hval D.hPortMax D.b D.radius hconn D.hcenter
      D.hC D.hCsize D.hRsmall (D.hR.trans D.hE₀) D.hunique D.hcover D.hordinary D.hball
    with hlarge | hshore
  · obtain ⟨A₀,hA₀R,hC₀,hA₀reach,hA₀s⟩ := hlarge
    have hbound : ∀ A ⊆ D.R, A₀.card≤A.card → A.card≤M W.card →
        F.val<(extN G D.R A).card := by
      intro A hAR hAs hAm
      have he := D.hRexp A hAR (le_trans hA₀s hAs) hAm
      have hK : K=100 := rfl
      omega
    obtain ⟨A₁,hA₁R,hC₁,hA₁reach,hA₁big⟩ :=
      second_forward_phase F hcf D.R D.C A₀ (2*s₀) (M W.card) hC₀ hA₀R
        (D.hR.trans D.hE₀) hA₀reach hbound D.hunique D.hcover D.hordinary
    obtain ⟨Af,hAfE,hCA,hAfReach,hAfHalf⟩ :=
      third_forward_phase D.hW D.hOk D.hP₀ F hcf hval4
        (2*s₀+2*(M W.card+1)) hC₁ (hA₁R.trans D.hR) D.hE₀ hA₁big
        hA₁reach D.hunique D.hcover D.hordinary
    have hq : ∃ q : Fin portCount, ¬ F.usedT q := by
      by_contra hall
      push Not at hall
      have h5 : (Finset.univ.filter (fun q : Fin portCount => F.usedT q)).card=portCount := by
        have htop : Finset.univ.filter (fun q : Fin portCount => F.usedT q)=Finset.univ :=
          Finset.filter_true_of_mem (fun q _ => hall q)
        rw [htop,Finset.card_univ,Fintype.card_fin]
      have hle := usedT_card_le_val_public F hcf
      omega
    obtain ⟨q,hq⟩ := hq
    obtain ⟨Ab,hAbE,hAbReach,hAbHalf⟩ :=
      large_backward_phase D.hW D.hOk (D.hPq q) F hcf hval4 q D.hX D.hCmax D.hBackBudget
        (D.hEq q) (D.hhalf q) D.hordinary (D.htarget q)
    have hAW : Af⊆W := hAfE.trans (pruneE_subset_W G W D.P₀ D.hW D.hOk D.hP₀)
    have hBW : Ab⊆W := hAbE.trans (pruneE_subset_W G W (D.Pq q) D.hW D.hOk (D.hPq q))
    have hAfT : Disjoint Af (T q) := Disjoint.mono_left hAfE (D.hE₀T q)
    have hAbC : Disjoint Ab D.C := by
      rw [Finset.disjoint_left]
      intro v hv hvC
      rcases Finset.mem_union.mp (hAbReach hv) with hvt | hvr
      · exact (Finset.disjoint_left.mp (D.hCT q) hvC hvt)
      · exact (Finset.disjoint_left.mp D.hCOrd hvC (Finset.mem_filter.mp hvr).1)
    obtain ⟨F',hcf',hval',hcost⟩ :=
      augment_from_large_reached_sets F hcf q hq W Af Ab D.C
        (2*s₀+2*(M W.card+1)+2*(H W.card+1)) (2*(H W.card+1))
        hAW hBW hAfHalf hAbHalf hAfReach hAbReach hAfT hAbC
    exact Or.inl ⟨F',hcf',hval',by unfold augmentationBudget; omega⟩
  · exact Or.inr hshore

/-- Five bounded augmentations or one physical small cyclic shore. -/
theorem clean_connected_port_linkage_or_shore
    {G Hnet : SimpleGraph V} {W Ord : Finset V} {S T : Fin portCount→Finset V}
    (D : PortLinkageData G Hnet W Ord S T) (hconn : RootedConnected G D.C D.b) :
    (∃ F : Flow01 Hnet Ord S T,F.IsCycleFree ∧ F.val=portCount ∧
      F.arcs.card≤portCount*augmentationBudget W.card) ∨ SmallerConnectedShore G D.R D.C D.b portCount := by
  have hrec : ∀ n≤portCount,
    (∃ F : Flow01 Hnet Ord S T,F.IsCycleFree ∧ F.val=n ∧
      F.arcs.card≤n*augmentationBudget W.card) ∨ SmallerConnectedShore G D.R D.C D.b portCount := by
    intro n hn
    induction n with
    | zero =>
      let F := Flow01.empty (G:=Hnet) (Ord:=Ord) (S:=S) (T:=T)
      have hcf : F.IsCycleFree := by
        intro e he
        simp [F,Flow01.empty] at he
      exact Or.inl ⟨F,hcf,Flow01.val_empty,by simp [F,Flow01.empty]⟩
    | succ k ih =>
      rcases ih (by omega) with ⟨F,hcf,hv,hcard⟩ | hshore
      · rcases clean_connected_port_linkage_augment D hconn F hcf (by omega) with ⟨F',hcf',hv',hc'⟩ | hshore
        · refine Or.inl ⟨F',hcf',by omega,?_⟩
          rw [Nat.succ_mul]
          omega
        · exact Or.inr hshore
      · exact Or.inr hshore
  exact hrec portCount le_rfl


end Growth
#print axioms clean_connected_port_linkage_or_shore
end VivianPortFlow
