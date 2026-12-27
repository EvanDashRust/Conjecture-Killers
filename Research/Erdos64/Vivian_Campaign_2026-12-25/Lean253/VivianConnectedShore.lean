import VivianCubicCoverage

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC Filter
open scoped Classical
set_option maxRecDepth 4000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V]
variable {G Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin 5→Finset V}

def RootedConnected (G : SimpleGraph V) (K : Finset V) (b : V) : Prop :=
  b∈K ∧ ∀v∈K,∃p : G.Walk b v,∀w∈p.support,w∈K

lemma RootedConnected.absorb (G : SimpleGraph V) {K : Finset V} {b : V}
    (h : RootedConnected G K b) : RootedConnected G (K∪absorb G K) b := by
  refine ⟨Finset.mem_union_left _ h.1,?_⟩
  intro v hv
  rcases Finset.mem_union.mp hv with hv|hv
  · obtain ⟨p,hp⟩ := h.2 v hv
    exact ⟨p,fun w hw=>Finset.mem_union_left _ (hp w hw)⟩
  · obtain ⟨_,u,hu,huv⟩ := mem_vertexBoundary.mp (Finset.mem_filter.mp hv).1
    obtain ⟨p,hp⟩ := h.2 u hu
    refine ⟨p.append (.cons huv .nil),?_⟩
    intro w hw
    rcases walk_support_append_mem _ _ hw with hp'|hq
    · exact Finset.mem_union_left _ (hp w hp')
    · simp only [SimpleGraph.Walk.support_cons,SimpleGraph.Walk.support_nil,List.mem_cons,List.not_mem_nil,or_false] at hq
      rcases hq with rfl|rfl
      · exact Finset.mem_union_left _ hu
      · exact Finset.mem_union_right _ hv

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

def ConnectedCyclicShoreIn (G : SimpleGraph V) (R C : Finset V) (b : V) : Prop :=
  ∃ K : Finset V, C⊆K ∧ K⊆R ∧ RootedConnected G K b ∧ K.card≤5354 ∧
    (orientedCut G K).card≤4 ∧
    ∃ (v : ↥(↑K : Set V)) (p : (G.induce (↑K : Set V)).Walk v v),p.IsCycle

theorem initial_forward_phase_or_connected_shore
    (W R C : Finset V) (b : V) (hconn : RootedConnected G C b) (hW : MinimalCore G W)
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
    ConnectedCyclicShoreIn G R C b := by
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
      have hsubK : A t∪absorb G (A t)⊆R := by
        intro v hv
        rcases Finset.mem_union.mp hv with ha|hb
        · exact hsub t ha
        · exact hBR (Finset.mem_filter.mp hb).1
      exact Or.inr ⟨A t ∪ absorb G (A t),Finset.Subset.trans (hcent t) Finset.subset_union_left,
        hsubK,RootedConnected.absorb G (forwardSeq_rooted_connected F R C 0 b hconn t),hcert⟩

theorem initial_forward_connected_clean_ball
    (W R C : Finset V) (hW : MinimalCore G W)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val≤4)
    (b : V) (hconn : RootedConnected G C b) (hcenter : ∀ v ∈ C, ∃ p : G.Walk b v, p.length≤1)
    (hC : C⊆R) (hCsize : 3≤C.card) (hRsmall : R.card<W.card)
    (hRA : R⊆C∪Ord)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin 5, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀ u ∈ Ord, ∀ v ∈ Ord, G.Adj u v → Hnet.Adj u v)
    (hball : ∀ v, (∃ p : G.Walk b v, p.length≤s₀+1) → v∈R ∧ G.degree v=3) :
    (∃ A : Finset V, A⊆R ∧ C⊆A ∧ A⊆C∪multiReach F (2*s₀) ∧ s₀≤A.card) ∨
    ConnectedCyclicShoreIn G R C b := by
  apply initial_forward_phase_or_connected_shore W R C b hconn hW F hcf hval hC hCsize hRA
    huniqueExit hcover hordinary
  intro t ht
  dsimp only
  intro hsmall
  let A := forwardSeq F G R C 0 t
  have hinside : ∀ v ∈ A, v∈R ∧ G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := forwardSeq_physical_radius F R C 0 b hcenter t v hv
    exact hball v ⟨p,by omega⟩
  have hboundary : ∀ v ∈ vertexBoundary G A, v∈R ∧ G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := forwardSeq_boundary_radius F R C 0 b hcenter t v hv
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


theorem clean_connected_five_linkage_augment
    {G Hnet : SimpleGraph V} {W Ord : Finset V} {S T : Fin 5→Finset V}
    (D : CleanLinkageData G Hnet W Ord S T) (hconn : RootedConnected G D.C D.b)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val<5) :
    (∃ F' : Flow01 Hnet Ord S T,F'.IsCycleFree ∧ F'.val=F.val+1 ∧
      F'.arcs.card≤F.arcs.card+augmentationBudget W.card)
    ∨ ConnectedCyclicShoreIn G D.R D.C D.b := by
  have hval4 : F.val≤4 := by omega
  rcases initial_forward_connected_clean_ball W D.R D.C D.hW F hcf hval4 D.b hconn D.hcenter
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
    have hq : ∃ q : Fin 5, ¬ F.usedT q := by
      by_contra hall
      push Not at hall
      have h5 : (Finset.univ.filter (fun q : Fin 5 => F.usedT q)).card=5 := by
        have htop : Finset.univ.filter (fun q : Fin 5 => F.usedT q)=Finset.univ :=
          Finset.filter_true_of_mem (fun q _ => hall q)
        rw [htop,Finset.card_univ,Fintype.card_fin]
      have hle := usedT_card_le_val_public F hcf
      omega
    obtain ⟨q,hq⟩ := hq
    obtain ⟨Ab,hAbE,hAbReach,hAbHalf⟩ :=
      large_backward_phase D.hW D.hOk (D.hPq q) F hcf hval4 q D.hX D.hCmax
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
theorem clean_connected_five_linkage_or_shore
    {G Hnet : SimpleGraph V} {W Ord : Finset V} {S T : Fin 5→Finset V}
    (D : CleanLinkageData G Hnet W Ord S T) (hconn : RootedConnected G D.C D.b) :
    (∃ F : Flow01 Hnet Ord S T,F.IsCycleFree ∧ F.val=5 ∧
      F.arcs.card≤5*augmentationBudget W.card) ∨ ConnectedCyclicShoreIn G D.R D.C D.b := by
  have hrec : ∀ n≤5,
    (∃ F : Flow01 Hnet Ord S T,F.IsCycleFree ∧ F.val=n ∧
      F.arcs.card≤n*augmentationBudget W.card) ∨ ConnectedCyclicShoreIn G D.R D.C D.b := by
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
      · rcases clean_connected_five_linkage_augment D hconn F hcf (by omega) with ⟨F',hcf',hv',hc'⟩ | hshore
        · refine Or.inl ⟨F',hcf',by omega,?_⟩
          rw [Nat.succ_mul]
          omega
        · exact Or.inr hshore
      · exact Or.inr hshore
  exact hrec 5 le_rfl

theorem clean_connected_physical_five_stems_or_shore
    (G : SimpleGraph V) (s e center : Fin 5→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (W Ord : Finset V) (T : Fin 5→Finset V)
    (D : CleanLinkageData G (dedicatedGateGraph G s e hsep) W Ord (fun i=>{s i}) T)
    (hconn : RootedConnected G D.C D.b)
    (hOrd : ∀v∈Ord,∀i,v≠s i)
    (hTOrd : ∀q,Disjoint (T q) Ord)
    (hTlabels : ∀q v,v∈T q→∀i,v≠s i)
    (hTdisj : ∀q r,q≠r→Disjoint (T q) (T r))
    (hcenterOrd : ∀i,center i∉Ord)
    (hcenterT : ∀i q,center i∉T q)
    (hphys : ∀i,G.Adj (center i) (e i)) :
    (∃ (perm : Equiv.Perm (Fin 5)) (tPt : Fin 5→V)
      (stems : ∀i : Fin 5,G.Walk (center i) (tPt i)),
        (∀ i,tPt i∈T (perm i)) ∧
        (∀ i,(stems i).IsPath) ∧
        (∀ i,2≤(stems i).length) ∧
        (∀ i z,z∈(stems i).support→z≠center i→z≠tPt i→z∈Ord) ∧
        (∀ i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→
          z=center i∧z=center j) ∧
        (∑ i : Fin 5,(stems i).length)≤5*augmentationBudget W.card)
    ∨ ConnectedCyclicShoreIn G D.R D.C D.b := by
  rcases clean_connected_five_linkage_or_shore D hconn with ⟨F,_,hval,hcost⟩ | hshore
  · obtain ⟨perm,tp,q,ht,hp,hl,hi,hd,hsum⟩ :=
      physical_five_paths_from_flow G s e center hsep hinj Ord T F hval hOrd hTOrd
        hTlabels hTdisj hcenterOrd hcenterT hphys
    exact Or.inl ⟨perm,tp,q,ht,hp,hl,hi,hd,le_trans hsum hcost⟩
  · exact Or.inr hshore

theorem reservoir_connected_clean_path_stems
    (G : SimpleGraph V) {W X R : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ) ≤ (L W.card:ℝ)^40)
    (hP : ((RS.allVerts ∪ X).card:ℝ) ≤ (L W.card:ℝ)^150)
    (hR : R ⊆ pruneE G W (RS.allVerts ∪ X))
    (hExp : ∀ A ⊆ R, s₀ ≤ A.card → A.card ≤ M W.card → K < (extN G R A).card)
    (tgt : Fin 5→Fin (tRes W.card)) (htgt : Function.Injective tgt)
    (spare : Fin (tRes W.card)) (hspare : ∀i,spare≠tgt i)
    (a b c : V) (hab : a≠b) (hbc : b≠c) (hac : a≠c)
    (heab : G.Adj a b) (hebc : G.Adj b c) (hnac : ¬G.Adj a c)
    (hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3) :
    ConnectedCyclicShoreIn G R {a,b,c} b ∨
    (∃ (center e : Fin 5→V) (perm : Equiv.Perm (Fin 5)) (tp : Fin 5→V)
      (stems : ∀i : Fin 5,G.Walk (center i) (tp i)),
      Function.Injective e ∧
      (∀i, e i∈vertexBoundary G {a,b,c}) ∧
      (∀v∈vertexBoundary G {a,b,c},∃i,e i=v) ∧
      (∀i, center i∈({a,b,c}:Finset V) ∧ G.Adj (center i) (e i)) ∧
      (∀i,tp i∈(RS.res (tgt (perm i))).verts) ∧
      (∀i,(stems i).IsPath) ∧
      (∀i,2≤(stems i).length) ∧
      (∀i z,z∈(stems i).support→z≠center i→z≠tp i→
        z∈W \ (X∪RS.allVerts∪{a,b,c})) ∧
      (∀i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→z=center i∧z=center j) ∧
      (∑i : Fin 5,(stems i).length)≤5*augmentationBudget W.card) := by
  classical
  let C : Finset V := {a,b,c}
  let P₀ := RS.allVerts ∪ X
  let T : Fin 5→Finset V := fun i=>(RS.res (tgt i)).verts
  let Pq : Fin 5→Finset V := fun q=>(Finset.univ.erase (tgt q)).biUnion (fun i=>(RS.res i).verts)
  let Ord := W \ (X∪RS.allVerts∪C)
  have hE := (pruneE_spec G W P₀ hW hOk hP).1
  have hRW : R⊆W := hR.trans (hE.trans Finset.sdiff_subset)
  have hRnot : ∀v∈R,v∉RS.allVerts ∧ v∉X := by
    intro v hv
    simpa [P₀,not_or] using (Finset.mem_sdiff.mp (hE (hR hv))).2
  have hRes : ∀j, (RS.res j).verts⊆RS.allVerts := by
    intro j v hv
    exact Finset.mem_biUnion.mpr ⟨j,Finset.mem_univ _,hv⟩
  have hB : 5≤B W.card := by
    unfold B
    have h := hOk.L_ge
    exact le_trans (by decide : 5≤100^100) (Nat.pow_le_pow_left (by omega : 100≤L W.card) _)
  have hspCard : 5≤(RS.res spare).verts.card := by rw [(RS.res spare).card_eq];exact hB
  have hRproper : R.card<W.card := by
    apply Finset.card_lt_card
    apply Finset.ssubset_iff_subset_ne.mpr
    refine ⟨hRW,?_⟩
    intro he
    obtain ⟨v,hv⟩ := Finset.card_pos.mp (by omega : 0<(RS.res spare).verts.card)
    exact (hRnot v (he ▸ (RS.res spare).verts_sub_W hv)).1 (hRes spare hv)
  have hcenter : ∀v∈C,∃p : G.Walk b v,p.length≤1 := by
    intro v hv
    simp only [C,Finset.mem_insert,Finset.mem_singleton] at hv
    rcases hv with rfl|rfl|rfl
    · exact ⟨.cons (G.symm.1 _ _ heab) .nil,by simp⟩
    · exact ⟨.nil,by simp⟩
    · exact ⟨.cons hebc .nil,by simp⟩
  have hconn : RootedConnected G C b := by
    refine ⟨by simp [C],?_⟩
    intro v hv
    simp only [C,Finset.mem_insert,Finset.mem_singleton] at hv
    rcases hv with rfl|rfl|rfl
    · exact ⟨.cons (G.symm.1 _ _ heab) .nil,by simp [C]⟩
    · exact ⟨.nil,by simp [C]⟩
    · exact ⟨.cons hebc .nil,by simp [C]⟩
  have hC : C⊆R := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).1
  have hCcard : C.card=3 := by simp [C,hab,hac,hbc]
  have hCdeg : ∀v∈C,G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).2
  have hbd : ∀v∈vertexBoundary G C,v∈R∧G.degree v=3 := by
    intro v hv
    obtain ⟨_,u,hu,huv⟩ := mem_vertexBoundary.mp hv
    obtain ⟨p,hp⟩ := hcenter u hu
    refine hball v ⟨p.append (.cons huv .nil),?_⟩
    simp [SimpleGraph.Walk.length_append]
    have hs : 1≤s₀ := by decide
    omega
  rcases cubic_path_exits_or_small_boundary G a b c hab hbc hac heab hebc hnac
      (hCdeg a (by simp [C])) (hCdeg b (by simp [C])) (hCdeg c (by simp [C]))
    with hsmall | ⟨e,heInj,heB,heSurj,heUnique⟩
  · have hSub : C∪absorb G C⊆R := by
      intro v hv
      rcases Finset.mem_union.mp hv with hc|ha
      · exact hC hc
      · exact (hbd v (Finset.mem_filter.mp ha).1).1
    have hDeg : ∀v∈C∪absorb G C,G.degree v=3 := by
      intro v hv
      rcases Finset.mem_union.mp hv with hc|ha
      · exact hCdeg v hc
      · exact (hbd v (Finset.mem_filter.mp ha).1).2
    obtain ⟨hsize,hcut,hcyc⟩ :=
      minimal_cubic_failed_round_certificate G W C hW (by omega)
        (lt_of_le_of_lt (Finset.card_le_card hSub) hRproper) hDeg hsmall
    exact Or.inl ⟨C∪absorb G C,Finset.subset_union_left,hSub,RootedConnected.absorb G hconn,hsize,hcut,hcyc⟩
  · choose center hcenterProp _ using heUnique
    obtain ⟨s,hsInj,hsRes⟩ := choose_five_dummy_labels (RS.res spare).verts hspCard
    have hOrdLabel : ∀v∈Ord,∀i,v≠s i := by
      intro v hv i heq
      exact (Finset.mem_sdiff.mp hv).2 (Finset.mem_union_left _ (Finset.mem_union_right _ (heq.symm ▸ hRes spare (hsRes i))))
    have heOrd : ∀i,e i∈Ord := by
      intro i
      have her := (hbd (e i) (heB i)).1
      exact Finset.mem_sdiff.mpr ⟨hRW her,by
        simp only [Finset.mem_union,not_or]
        exact ⟨⟨(hRnot _ her).2,(hRnot _ her).1⟩,(mem_vertexBoundary.mp (heB i)).1⟩⟩
    have hsep : ∀i j,s i≠e j := fun i j h=>hOrdLabel _ (heOrd j) i h.symm
    let Hnet := dedicatedGateGraph G s e hsep
    have hTOrd : ∀q,Disjoint (T q) Ord := by
      intro q
      rw [Finset.disjoint_left]
      intro v hv hvo
      exact (Finset.mem_sdiff.mp hvo).2 (Finset.mem_union_left _ (Finset.mem_union_right _ (hRes _ hv)))
    have hTlabels : ∀q v,v∈T q→∀i,v≠s i := by
      intro q v hv i h
      exact (Finset.disjoint_left.mp (RS.disjoint spare (tgt q) (hspare q)) (h ▸ hsRes i) hv)
    have hCT : ∀q,Disjoint C (T q) := by
      intro q
      rw [Finset.disjoint_left]
      intro v hvC hvT
      exact (hRnot v (hC hvC)).1 (hRes _ hvT)
    have hCO : Disjoint C Ord := by
      rw [Finset.disjoint_left]
      intro v hvC hvO
      exact (Finset.mem_sdiff.mp hvO).2 (Finset.mem_union_right _ hvC)
    let data : CleanLinkageData G Hnet W Ord (fun i=>{s i}) T :=
      { R := R, C := C, X := X, P₀ := P₀, Pq := Pq, b := b
        hW := hW, hOk := hOk, hP₀ := hP
        hPq := fun q=>(reservoir_backward_pruning G hOk RS (tgt q)).1
        hR := hR, hRsmall := hRproper, hC := hC
        hCsize := by omega, hCmax := by omega, hX := hX, hRexp := hExp
        hE₀ := by
          intro v hv
          rcases Finset.mem_sdiff.mp (hE hv) with ⟨hw,hn⟩
          by_cases hc : v∈C
          · exact Finset.mem_union_left _ hc
          · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hw,by simpa [P₀,not_or, and_comm, and_left_comm] using And.intro hn hc⟩)
        hEq := by
          intro q v hv
          have hh := (pruneE_spec G W (Pq q) hW hOk (reservoir_backward_pruning G hOk RS (tgt q)).1).1 hv
          rcases Finset.mem_sdiff.mp hh with ⟨hw,hn⟩
          by_cases hx : v∈X
          · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ hx))
          by_cases hc : v∈C
          · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ hc))
          by_cases hr : v∈RS.allVerts
          · obtain ⟨j,hj,hvj⟩ := Finset.mem_biUnion.mp hr
            have hjq : j=tgt q := by
              by_contra hneq
              exact hn (Finset.mem_biUnion.mpr ⟨j,Finset.mem_erase.mpr ⟨hneq,hj⟩,hvj⟩)
            subst j; exact Finset.mem_union_right _ hvj
          · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hw,by simp [hx,hc,hr]⟩))
        hhalf := fun q=>(reservoir_backward_pruning G hOk RS (tgt q)).2
        hE₀T := by
          intro q
          rw [Finset.disjoint_left]
          intro v hv ht
          exact (Finset.mem_sdiff.mp (hE hv)).2 (Finset.mem_union_left _ (hRes _ ht))
        hCT := hCT, hCOrd := hCO, hcenter := hcenter, hball := hball
        hunique := dedicated_gate_unique G s e hsep hsInj Ord T hOrdLabel
        hcover := by
          intro u hu v hv huv
          have hvB : v∈vertexBoundary G C := mem_vertexBoundary.mpr
            ⟨fun hc=>Finset.disjoint_left.mp hCO hc hv,u,hu,huv⟩
          obtain ⟨i,hi⟩ := heSurj v hvB
          exact ⟨i,hi ▸ dedicated_gate_exit G s e hsep Ord T i (heOrd i)⟩
        hordinary := fun u hu v hv hadj=>dedicated_ordinary_edge G s e hsep (hOrdLabel u hu) (hOrdLabel v hv) hadj
        htarget := fun q u hu v hv hadj=>dedicated_ordinary_edge G s e hsep (hOrdLabel v hv) (hTlabels q u hu) (G.symm.1 _ _ hadj) }
    rcases clean_connected_physical_five_stems_or_shore G s e center hsep hsInj W Ord T data hconn
      hOrdLabel hTOrd hTlabels
      (fun q r hqr=>RS.disjoint (tgt q) (tgt r) (fun h=>hqr (htgt h)))
      (fun i hi=>Finset.disjoint_left.mp hCO (hcenterProp i).1 hi)
      (fun i q hi=>Finset.disjoint_left.mp (hCT q) (hcenterProp i).1 hi)
      (fun i=>(hcenterProp i).2)
      with ⟨perm,tp,stems,ht,hp,hl,hi,hd,hsum⟩ | hshore
    · exact Or.inr ⟨center,e,perm,tp,stems,heInj,heB,heSurj,hcenterProp,ht,hp,hl,hi,hd,hsum⟩
    · exact Or.inl hshore

theorem clean_center_piece_or_connected_shore (G : SimpleGraph V) {W X R : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX_room : (X.card:ℝ)+(3*(D W.card:ℝ)+100)≤(L W.card:ℝ)^40)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (hP : ((RS.allVerts∪X).card:ℝ) ≤ (L W.card:ℝ)^150)
    (hR : R⊆pruneE G W (RS.allVerts∪X))
    (hExp : ∀A⊆R,s₀≤A.card→A.card≤M W.card→K<(extN G R A).card)
    (tgt : Fin 5→Fin (tRes W.card)) (htgt : Function.Injective tgt)
    (b : V) (hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3)
    (hNo4 : ¬ HasSimpleCycleOfLen G 4) :
    ConnectedCyclicShoreIn G W {b} b ∨
      ∃ P : Erdos64VivianAssembly.Piece G W RS,Disjoint P.thinVerts X ∧
      (∀i : Fin 5,∃j : Fin 5,P.resIdx i=tgt j) := by
  classical
  have hb := hball b ⟨.nil,by simp⟩
  obtain ⟨a,c,hab,hbc,hac,heab,hebc,hnac⟩ :=
    (cubic_center_induced_path_or_four_cycle G b hb.2).resolve_left hNo4
  have ha := hball a ⟨.cons (G.symm.1 _ _ heab) .nil,by simp⟩
  have hc := hball c ⟨.cons hebc .nil,by simp⟩
  have hX : (X.card:ℝ)≤(L W.card:ℝ)^40 := by
    have h : 0≤3*(D W.card:ℝ)+100 := by positivity
    linarith
  have ht : 5<tRes W.card := by
    have h := hOk.res_count_ok
    have hL : 1≤L W.card := by have := hOk.L_ge;omega
    have hp : 1≤L W.card^20 := Nat.one_le_pow _ _ (by omega)
    omega
  have hcard : (Finset.univ.image tgt).card=5 := by rw [Finset.card_image_of_injective _ htgt,Finset.card_univ,Fintype.card_fin]
  obtain ⟨spare,_,hsp⟩ := Finset.exists_mem_notMem_of_card_lt_card (s:=Finset.univ.image tgt) (t:=Finset.univ)
    (by rw [hcard,Finset.card_univ,Fintype.card_fin];exact ht)
  have hspare : ∀i,spare≠tgt i := fun i he=>hsp (Finset.mem_image.mpr ⟨i,Finset.mem_univ _,he.symm⟩)
  rcases reservoir_connected_clean_path_stems G hW hOk RS hX hP hR hExp tgt htgt spare hspare
    a b c hab hbc hac heab hebc hnac hball with hshore|⟨center,e,perm,tp,stems,heI,heB,_,hcent,htp,hp,hl,hi,hdisj,hsum⟩
  · obtain ⟨K,hK,hKR,hconn,hsize,hcut,hcyc⟩ := hshore
    exact Or.inl ⟨K,(by intro v hv;exact hK (by simp [Finset.mem_singleton.mp hv])),hKR.trans (hR.trans (pruneE_subset_W G W _ hW hOk hP)),hconn,hsize,hcut,hcyc⟩
  · obtain ⟨ρ,h0,h1,h2,h3,h4⟩ := cubic_exit_center_permutation G a b c
      hab hbc hac heab hebc hnac ha.2 hb.2 hc.2 center e heI heB hcent
    have hRsub : R⊆W\(RS.allVerts∪X) := hR.trans (pruneE_spec G W _ hW hOk hP).1
    have hcentR : ∀i,center i∈R := by
      intro i
      have h := (hcent i).1
      simp only [Finset.mem_insert,Finset.mem_singleton] at h
      rcases h with h|h|h
      · exact h.symm ▸ ha.1
      · exact h.symm ▸ hb.1
      · exact h.symm ▸ hc.1
    have hsuppW : ∀i w,w∈(stems i).support→w∈W := by
      intro i w hw
      by_cases hcent' : w=center i
      · exact hcent'.symm ▸ (Finset.mem_sdiff.mp (hRsub (hcentR i))).1
      by_cases htp' : w=tp i
      · exact htp'.symm ▸ (RS.res (tgt (perm i))).verts_sub_W (htp i)
      · exact (Finset.mem_sdiff.mp (hi i w hw hcent' htp')).1
    have hLift : ∀i,∃ q : (subG G W).Walk (center i) (tp i),
        q.support=(stems i).support ∧ q.length=(stems i).length ∧ q.IsPath := by
      intro i
      obtain ⟨q,hs,hl,hq⟩ := lift_physical_walk G W (stems i) (hsuppW i)
      exact ⟨q,hs,hl,hq (hp i)⟩
    choose q hqS hqL hqP using hLift
    let LT : Erdos64VivianAssembly.StemCenters G R :=
      ⟨a,b,c,ha.1,hb.1,hc.1,hab,hbc,hac,heab,hebc,center∘ρ,h0,h1,h2,h3,h4⟩
    have hthin : ∀i w,w∈(q i).support→w≠tp i→w∉X∧w∉RS.allVerts := by
      intro i w hw hn
      by_cases he : w=center i
      · have h := (Finset.mem_sdiff.mp (hRsub (hcentR i))).2
        simpa [he,Finset.mem_union,not_or,and_comm] using h
      · rw [hqS] at hw
        have h := (Finset.mem_sdiff.mp (hi i w hw he hn)).2
        simp only [Finset.mem_union,not_or] at h
        exact h.1
    have hsumq : (∑i : Fin 5,(q (ρ i)).length)≤5*augmentationBudget W.card := by
      simp only [hqL]
      rw [Equiv.sum_comp ρ (fun i=>(stems i).length)]
      exact hsum
    apply Or.inr
    apply Erdos64VivianAssembly.piece_from_five_stems G hW hOk RS hX_room hBudget tgt htgt LT hRsub
      (ρ.trans perm) (tp∘ρ) (fun i=>q (ρ i)) (fun i=>htp (ρ i)) (fun i=>hqP (ρ i))
      (fun i=>hthin (ρ i)) ?_ hsumq
    intro i j hij w hwi hwj
    exact hdisj (ρ i) (ρ j) (fun h=>hij (ρ.injective h)) w (by simpa only [hqS] using hwi) (by simpa only [hqS] using hwj)


noncomputable def shoreCoveredConnected (G : SimpleGraph V) (W : Finset V) : Finset V := W.filter (fun b=>ConnectedCyclicShoreIn G W {b} b)
theorem cubic_core_connected_uncovered_bound (G : SimpleGraph V) {W : Finset V}
    (r : Nat) (hr : s₀+1≤r) (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (hcubic : ∀v,G.degree v=3)
    (hNo : ¬∃k : ℕ,2≤k∧HasSimpleCycleOfLen G (2^k)) :
    ((W\shoreCoveredConnected G W).card:ℝ) ≤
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
  have hRW := hR.trans (pruneE_subset_W G W _ hW hOk hP)
  let U := (W\R)∪vertexBoundary G W
  let Bbad := badHalo G U r
  have hU : (U.card:ℝ)≤(L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ))) := by
    have hu := Finset.card_union_le (W\R) (vertexBoundary G W)
    have huR : (U.card:ℝ)≤((W\R).card:ℝ)+((vertexBoundary G W).card:ℝ) := by exact_mod_cast hu
    have hb := cubic_boundary_le_deficit G W hcubic
    have hbR : ((vertexBoundary G W).card:ℝ)≤(deficit G W:ℝ) := by exact_mod_cast hb
    have hd := hW.qual.2
    linarith
  have hh := badHalo_card G U (fun v=>le_of_eq (hcubic v)) r
  have hhR : (Bbad.card:ℝ)≤(4:ℝ)^r*(U.card:ℝ) := by exact_mod_cast hh
  have hB : (Bbad.card:ℝ)≤(4:ℝ)^r*((L W.card:ℝ)^130+smallDelBound W.card+
      (W.card:ℝ)/(100*log2 (2*(W.card:ℝ)))) :=
    hhR.trans (mul_le_mul_of_nonneg_left hU (by positivity))
  have hcard : Bbad.card<(W\shoreCoveredConnected G W).card := (Nat.cast_lt (α:=ℝ)).mp (hB.trans_lt hlt)
  obtain ⟨b,hb,hbn⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
  have hbW := (Finset.mem_sdiff.mp hb).1
  have hbNot := (Finset.mem_sdiff.mp hb).2
  have hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hv
    exact ⟨clean_walk_endpoint G W R U hRW Finset.subset_union_left Finset.subset_union_right p hbW
      (fun hReach=>hbn (show b∈Bbad from halo_monotone G U (hp.trans hr) hReach)),hcubic v⟩
  rcases clean_center_piece_or_connected_shore G hW hOk RS hX_room hBudget hP hR hExp tgt htgt b hball hNo4 with hs|hp
  · exact (hbNot (Finset.mem_filter.mpr ⟨hbW,hs⟩)).elim
  · exact hp

/-- For every epsilon > 0, all but epsilon of a sufficiently large
minimal core of a dyadic-free cubic graph are covered by cyclic shores
of order at most 5354 and boundary at most four. -/
theorem cubic_core_connected_near_coverage_at_radius (r : Nat) (hr : s₀+1≤r) (ε : ℝ) (hε : 0<ε) :
    ∃ N : ℕ, ∀ {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (∀v,G.degree v=3) → (¬∃k : ℕ,2≤k∧HasSimpleCycleOfLen G (2^k)) →
      ((W\shoreCoveredConnected G W).card:ℝ)< ε*(W.card:ℝ) := by
  let C : ℝ := 4^r/ε
  have hC : 0<C := by dsimp [C]; positivity
  have hboth : ∀ᶠ n : ℕ in atTop,
    (ParamsOk n ∧ C*((L n:ℝ)^130+smallDelBound n+(n:ℝ)/(100*log2 (2*(n:ℝ))))<(n:ℝ)) ∧
      5*augmentationBudget n+4*H n+2*(H n+1)+20≤D n :=
    (eventually_clean_loss C hC).and eventually_piece_budget
  obtain ⟨N,hN⟩ := Filter.eventually_atTop.mp hboth
  refine ⟨N,?_⟩
  intro T _ _ G W hn hW hdeg hNo
  obtain ⟨⟨hOk,hLoss⟩,hBudget⟩ := hN W.card hn
  have hbd := cubic_core_connected_uncovered_bound G r hr hW hOk hBudget hdeg hNo
  apply hbd.trans_lt
  dsimp [C] at hLoss
  rw [div_mul_eq_mul_div] at hLoss
  simpa only [mul_comm (W.card:ℝ) ε] using (div_lt_iff₀ hε).mp hLoss


/-- Root-walk connectivity is equivalent to actual induced connectivity
in the direction needed for every certified physical shore. -/
theorem rootedConnected_induce_connected (G : SimpleGraph V)
    {K : Finset V} {b : V} (h : RootedConnected G K b) :
    (G.induce (↑K : Set V)).Connected := by
  rw [SimpleGraph.connected_iff]
  refine ⟨?_,⟨⟨b,h.1⟩⟩⟩
  intro u v
  have hb : ∀x : ↥(↑K : Set V), (G.induce (↑K : Set V)).Reachable ⟨b,h.1⟩ x := by
    intro x
    obtain ⟨p,hp⟩ := h.2 x.val x.property
    exact (p.induce (↑K : Set V) hp).reachable
  exact (hb u).symm.trans (hb v)

#print axioms rootedConnected_induce_connected
#print axioms cubic_core_connected_near_coverage_at_radius
end Erdos64Vivian
