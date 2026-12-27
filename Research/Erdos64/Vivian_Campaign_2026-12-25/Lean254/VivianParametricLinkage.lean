/- Generic port count residual linkage from published Fangtang flow and Vivian passes 251–253. -/
import VivianParametricFlow
import VivianConnectedShore
namespace VivianPortFlow
open TheoremC Erdos64Vivian Finset SimpleGraph
open scoped Classical
set_option maxRecDepth 4000
set_option maxHeartbeats 2000000
section Early
variable {V : Type*} [Fintype V] [DecidableEq V] {portCount : Nat} [NeZero portCount]
variable {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}

/-- A blocked source exit used by a flow is its first ordinary vertex.
A zero-cost backward walk from it would need to cross its source gate;
a gate-free such walk is impossible. -/
theorem blocked_first_no_ordinary_reverse
    (F : Flow01 G Ord S T) {i : Fin portCount} {w v : V}
    (hfirst : (FNode.gateS i, FNode.vin w) ∈ F.arcs)
    (p : F.ResWalk (.vin w) (.vout v)) (hc : p.cost = 0)
    (ho : ∀ z ∈ p.verts, z.isOrd) : False := by
  cases p with
  | @cons x y z harc rest =>
    have hzero : F.resCost (.vin w) y = 0 := by
      simp only [Flow01.ResWalk.cost] at hc
      omega
    have hback : (y, FNode.vin w) ∈ F.arcs := by
      rcases harc with hforward | hback
      · have hcost := F.resCost_fwd hforward.1
        omega
      · exact hback
    have hy : y = FNode.gateS i := Flow01.in_arc_unique hback hfirst
    have hyord := ho y (by
      simp only [Flow01.ResWalk.verts, List.mem_cons]
      exact Or.inr (Flow01.ResWalk.start_mem_verts rest))
    rw [hy] at hyord
    exact hyord

/-- Reachability from the SET of unused source gates, rather than a
preselected one. The artificial supersource's first unit cost can be
added separately; here the walk begins at that gate. -/
noncomputable def multiReach (F : Flow01 G Ord S T) (c : Nat) : Finset V :=
  Ord.filter (fun v => ∃ i : Fin portCount, ¬ F.usedS i ∧
    ∃ p : F.ResWalk (.gateS i) (.vout v), p.cost ≤ c)

/-- Select a source-gate path of cost ≤c to an in-node. -/
def inReach (F : Flow01 G Ord S T) (c : Nat) (v : V) : Prop :=
  ∃ i : Fin portCount, ¬ F.usedS i ∧
    ∃ p : F.ResWalk (.gateS i) (.vin v), p.cost ≤ c

/-- The actual residual-growth cardinal bound, assuming that every
inaccessible boundary neighbor is a used first exit. This assumption is
proved by the next theorem for the one-exit-per-gate network. -/
theorem multi_source_growth_of_first
    (F : Flow01 G Ord S T) (hcf : F.IsCycleFree)
    (U : Finset V) (hOrd : U ⊆ Ord) (c : Nat)
    (hfirst : ∀ v ∈ U, ¬ inReach F (c+1) v →
      ∃ i : Fin portCount, (FNode.gateS i, FNode.vin v) ∈ F.arcs) :
    U.card ≤ (U ∩ multiReach F (c+2)).card + F.val := by
  classical
  have hbad_sub : U \ multiReach F (c+2) ⊆
      U.filter (fun v => F.usedOrd v ∧
        ¬ ∃ w ∈ U, ∃ p : F.ResWalk (.vin w) (.vout v),
          p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd) := by
    intro v hv
    rcases Finset.mem_sdiff.mp hv with ⟨hvU,hvnF⟩
    have hvOrd := hOrd hvU
    refine Finset.mem_filter.mpr ⟨hvU, ?_, ?_⟩
    · by_contra hnUsed
      have hvin : inReach F (c+1) v := by
        by_contra hn
        obtain ⟨i,hi⟩ := hfirst v hvU hn
        exact hnUsed ((F.in_vin_iff_usedOrd).mp ⟨.gateS i,hi⟩)
      obtain ⟨i,hi,pv,hpv⟩ := hvin
      have hb : BaseArc G Ord S T (.vin v) (.vout v) := ⟨rfl,hvOrd⟩
      have hres : F.ResArc (.vin v) (.vout v) :=
        Or.inl ⟨hb,fun v' h1 h2 => by cases h1; exact hnUsed⟩
      let pfull : F.ResWalk (.gateS i) (.vout v) := pv.append (.cons hres (.nil _))
      have hcost : pfull.cost ≤ c+2 := by
        change (pv.append (.cons hres (.nil _))).cost ≤ c+2
        rw [Flow01.ResWalk.cost_append]
        simp [Flow01.ResWalk.cost, F.resCost_fwd hb]
        omega
      exact hvnF (Finset.mem_filter.mpr ⟨hvOrd,i,hi,pfull,hcost⟩)
    · rintro ⟨w,hw,p,hpc,hpo⟩
      have hwIn : inReach F (c+1) w := by
        by_contra hn
        obtain ⟨i,hi⟩ := hfirst w hw hn
        exact blocked_first_no_ordinary_reverse F hi p hpc hpo
      obtain ⟨i,hi,pw,hpw⟩ := hwIn
      have hcost : (pw.append p).cost ≤ c+2 := by
        rw [Flow01.ResWalk.cost_append,hpc]
        omega
      exact hvnF (Finset.mem_filter.mpr ⟨hvOrd,i,hi,pw.append p,hcost⟩)
  have hbad := le_trans (Finset.card_le_card hbad_sub) (F.reversal_exceptions hcf U).1
  have hsplit := Finset.card_sdiff_add_card_inter U (multiReach F (c+2))
  omega

/-- Every boundary neighbor is adjacent to some already-reachable ordinary
vertex, or is an exit of a source gate. If each source gate has at most one
ordinary exit, any inaccessible neighbor must be its used first exit.
No selection of the unused source gate is assumed in advance. -/
theorem multi_source_growth_step
    (F : Flow01 G Ord S T) (hcf : F.IsCycleFree) (U : Finset V)
    (hOrd : U ⊆ Ord) (c : Nat)
    (huniqueExit : ∀ (i : Fin portCount) (v w : V),
      BaseArc G Ord S T (.gateS i) (.vin v) →
      BaseArc G Ord S T (.gateS i) (.vin w) → v = w)
    (hcontact : ∀ w ∈ U,
      (∃ u ∈ multiReach F c, G.Adj u w) ∨
        ∃ i : Fin portCount, BaseArc G Ord S T (.gateS i) (.vin w)) :
    U.card ≤ (U ∩ multiReach F (c+2)).card + F.val := by
  classical
  apply multi_source_growth_of_first F hcf U hOrd c
  intro w hw hn
  rcases hcontact w hw with ⟨u,hu,huw⟩ | ⟨i,hb⟩
  · rcases Finset.mem_filter.mp hu with ⟨huOrd,i,hi,pu,hpu⟩
    have hb : BaseArc G Ord S T (.vout u) (.vin w) := ⟨huOrd,hOrd hw,huw⟩
    have hres : F.ResArc (.vout u) (.vin w) :=
      Or.inl ⟨hb,fun _ h => by cases h⟩
    have hcost : (pu.append (.cons hres (.nil _))).cost ≤ c+1 := by
      rw [Flow01.ResWalk.cost_append]
      simp [Flow01.ResWalk.cost,F.resCost_fwd hb]
      omega
    exact (hn ⟨i,hi,pu.append (.cons hres (.nil _)),hcost⟩).elim
  · by_cases hi : F.usedS i
    · obtain ⟨y,hy⟩ := hi
      have hb' := F.sub_base _ hy
      cases y with
      | vin v =>
        have hvw : v=w := huniqueExit i v w hb' hb
        subst v
        exact ⟨i,hy⟩
      | gateS j => simp [BaseArc] at hb'
      | gateT j => simp [BaseArc] at hb'
      | vout v => simp [BaseArc] at hb'
    · have hres : F.ResArc (.gateS i) (.vin w) :=
        Or.inl ⟨hb,fun _ h => by cases h⟩
      have hc : (Flow01.ResWalk.cons hres (.nil _)).cost ≤ c+1 := by
        simp [Flow01.ResWalk.cost,F.resCost_fwd hb]
      exact (hn ⟨i,hi,.cons hres (.nil _),hc⟩).elim


end Early
variable {V : Type*} [Fintype V] [DecidableEq V] {portCount : Nat} [NeZero portCount]
section Forward
variable {G Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}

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
    (huniqueExit : ∀ (i : Fin portCount) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin portCount, BaseArc Hnet Ord S T (.gateS i) (.vin v))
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
theorem second_forward_phase
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree)
    (R C A₀ : Finset V) (c₀ m : Nat)
    (hC : C⊆A₀) (hA₀ : A₀⊆R) (hRA : R⊆C∪Ord)
    (hA₀reach : A₀⊆C∪multiReach F c₀)
    (hboundary : ∀ A ⊆ R, A₀.card≤A.card → A.card≤m →
      F.val < (extN G R A).card)
    (huniqueExit : ∀ (i : Fin portCount) (v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v = w)
    (hcover : ∀ u ∈ C, ∀ v ∈ Ord, G.Adj u v →
      ∃ i : Fin portCount, BaseArc Hnet Ord S T (.gateS i) (.vin v))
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


end Forward
lemma usedT_card_le_val_public {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}
    (F : Flow01 G Ord S T) (hcf : F.IsCycleFree) :
    (Finset.univ.filter (fun q : Fin portCount => F.usedT q)).card ≤ F.val := by
  let activeS : Finset (Fin portCount) := Finset.univ.filter (fun i : Fin portCount => F.usedS i)
  let activeT : Finset (Fin portCount) := Finset.univ.filter (fun q : Fin portCount => F.usedT q)
  have hfind : ∀ q ∈ activeT, ∃ i ∈ activeS,
      (F.traceNodes (F.arcs.card + 1) (.gateS i)).getLast? = some (.gateT q) := by
    intro q hq
    rcases (Finset.mem_filter.mp hq).2 with ⟨x, hx⟩
    rcases hcf (x, .gateT q) hx with ⟨i, hi_used, hei⟩
    have hi_act : i ∈ activeS := Finset.mem_filter.mpr ⟨Finset.mem_univ i, hi_used⟩
    have hmem_T : FNode.gateT q ∈ F.traceNodes (F.arcs.card + 1) (.gateS i) := by
      have hsnd : ∀ ys : List (FNode V portCount), ∀ e ∈ Flow01.listArcs ys, e.2 ∈ ys := by
        intro ys; induction ys with
        | nil => simp [Flow01.listArcs]
        | cons a tl ihtl =>
            cases tl with
            | nil => simp [Flow01.listArcs]
            | cons b tl' =>
                intro e he; simp only [Flow01.listArcs, Finset.mem_insert] at he
                rcases he with rfl | he'
                · exact List.mem_cons_of_mem _ List.mem_cons_self
                · exact List.mem_cons_of_mem _ (ihtl e he')
      exact hsnd _ _ hei
    have hlast_eq : (F.traceNodes (F.arcs.card + 1) (.gateS i)).getLast? = some (.gateT q) := by
      set l := F.traceNodes (F.arcs.card + 1) (.gateS i)
      have hsub := Flow01.traceNodes_arcs_sub F (F.arcs.card + 1) (.gateS i)
      have haux : ∀ ys : List (FNode V portCount), Flow01.listArcs ys ⊆ F.arcs →
          FNode.gateT q ∈ ys → ys.getLast? = some (.gateT q) := by
        intro ys; induction ys with
        | nil => intro _ hm; cases hm
        | cons a rest ih =>
            intro hsub' hm
            cases rest with
            | nil =>
                simp only [List.mem_singleton] at hm
                simpa using hm.symm
            | cons b rest' =>
                rcases List.mem_cons.mp hm with rfl | hm'
                · exfalso
                  have hab : (.gateT q, b) ∈ F.arcs := hsub' (by simp [Flow01.listArcs])
                  exact F.no_out_gateT q b hab
                · have hsub'' : Flow01.listArcs (b :: rest') ⊆ F.arcs :=
                    Finset.Subset.trans (Finset.subset_insert _ _) hsub'
                  simpa using ih hsub'' hm'
      exact haux l hsub hmem_T
    exact ⟨i, hi_act, hlast_eq⟩
  let f : Fin portCount → Fin portCount := fun q => if h : q ∈ activeT then Classical.choose (hfind q h) else 0
  have hmaps : Set.MapsTo f (↑activeT : Set (Fin portCount)) (↑activeS : Set (Fin portCount)) := by
    intro q hq
    have hq' := Finset.mem_coe.mp hq
    simp only [f, hq', ↓reduceDIte, Finset.mem_coe]
    exact (Classical.choose_spec (hfind q hq')).1
  have hinj : Set.InjOn f (↑activeT : Set (Fin portCount)) := by
    intro q₁ hq₁ q₂ hq₂ heq
    have hq₁' := Finset.mem_coe.mp hq₁
    have hq₂' := Finset.mem_coe.mp hq₂
    simp only [f, hq₁', hq₂', ↓reduceDIte] at heq
    have h1 := (Classical.choose_spec (hfind q₁ hq₁')).2
    have h2 := (Classical.choose_spec (hfind q₂ hq₂')).2
    rw [← heq] at h2
    exact FNode.gateT.inj (Option.some.inj (h1.symm.trans h2))
  exact Finset.card_le_card_of_injOn f hmaps hinj

lemma resWalk_to_vin_of_unused_public {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}
    (F : Flow01 G Ord S T) {v : V} (hunused : ¬ F.usedOrd v) :
    ∀ {x : FNode V portCount} (p : F.ResWalk x (.vout v)), x ≠ .vout v →
      ∃ q : F.ResWalk x (.vin v), q.cost ≤ p.cost := by
  have haux : ∀ {x y : FNode V portCount} (p : F.ResWalk x y), y = .vout v → x ≠ .vout v →
      ∃ q : F.ResWalk x (.vin v), q.cost ≤ p.cost := by
    intro x y p
    induction p with
    | nil _ => intro hy hne; exact absurd hy hne
    | @cons a b c hab rest ih =>
        intro hc _
        subst hc
        by_cases hb : b = .vout v
        · subst hb
          have ha_eq : a = .vin v := by
            rcases hab with ⟨hbase, _⟩ | hbwd
            · cases a <;> simp [BaseArc] at hbase
              exact congrArg FNode.vin hbase.1
            · exact absurd ((F.out_vout_iff_usedOrd).mp ⟨a, hbwd⟩) hunused
          subst ha_eq
          exact ⟨.nil _, Nat.zero_le _⟩
        · rcases ih rfl hb with ⟨q, hqc⟩
          exact ⟨.cons hab q, by simp only [Flow01.ResWalk.cost]; omega⟩
  intro x p hne
  exact haux p rfl hne

/-- Join a forward walk `gateS i₀ ⇝ vout v` and a backward walk `vin v ⇝ gateT q₀` at any
    ordinary vertex `v ∈ Ord`, with total cost `≤ p₁.cost + p₂.cost`. -/
lemma join_at_ord_public {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}
    (F : Flow01 G Ord S T) {i₀ q₀ : Fin portCount} {v : V}
    (p₁ : F.ResWalk (.gateS i₀) (.vout v))
    (p₂ : F.ResWalk (.vin v) (.gateT q₀)) :
    ∃ p : F.ResWalk (.gateS i₀) (.gateT q₀), p.cost ≤ p₁.cost + p₂.cost := by
  by_cases hused : F.usedOrd v
  · have hres : F.ResArc (.vout v) (.vin v) := Or.inr hused
    refine ⟨p₁.append (.cons hres p₂), ?_⟩
    rw [Flow01.ResWalk.cost_append]
    simp [Flow01.ResWalk.cost, F.resCost_bwd hused]
  · rcases resWalk_to_vin_of_unused_public F hused p₁ (by intro h; cases h) with ⟨p₁', hp₁'⟩
    refine ⟨p₁'.append p₂, ?_⟩
    rw [Flow01.ResWalk.cost_append]
    omega

lemma residual_growth_exceeds_half_public {G : SimpleGraph V} {W P : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hP : (P.card : ℝ) ≤ (L W.card : ℝ) ^ 150)
    (A : ℕ → Finset V) (loss : ℝ)
    (hsub : ∀ t, A t ⊆ pruneE G W P)
    (hmono : ∀ t, A t ⊆ A (t + 1))
    (hne : (A 0).Nonempty)
    (hloss_init : loss ≤ ν W.card * ((A 0).card : ℝ) / 2)
    (hloss_half : loss ≤ ν W.card * (((pruneE G W P).card / 2 : ℕ) : ℝ) / 2)
    (hstep_gain : ∀ t (X : Finset V), X ⊆ A t →
      ((extN G (pruneE G W P) X).card : ℝ) - loss ≤ ((A (t + 1) \ A t).card : ℝ) + ((A t \ X).card : ℝ)) :
    (W.card : ℝ) / 2 < ((A (H W.card + 1)).card : ℝ) := by
  set E := pruneE G W P
  have hspec := pruneE_spec G W P hW hOk hP
  have hE_sub : E ⊆ W := pruneE_subset_W G W P hW hOk hP
  have hA0_le : ∀ t, A 0 ⊆ A t := by
    intro t; induction t with
    | zero => exact Finset.Subset.refl _
    | succ k ih => exact Finset.Subset.trans ih (hmono k)
  apply growth_exceeds_half hOk (Finset.card_le_card hE_sub)
    (pruneE_card_ge G W P hW hOk hP) (fun t => (A t).card)
    (fun t => Finset.card_le_card (hmono t)) hne.card_pos
  · intro t hhalf
    have h1 : 1 ≤ (A t).card := le_trans hne.card_pos (Finset.card_le_card (hA0_le t))
    have hexp : ν W.card * ((A t).card : ℝ) ≤ ((extN G E (A t)).card : ℝ) :=
      hspec.2.2 (A t) (hsub t) h1 hhalf
    have hgain := hstep_gain t (A t) (Finset.Subset.refl _)
    simp only [Finset.sdiff_self, Finset.card_empty, Nat.cast_zero, add_zero] at hgain
    have hcard_diff : (A t).card + (A (t + 1) \ A t).card = (A (t + 1)).card := by
      rw [Finset.card_sdiff_of_subset (hmono t)]
      have := Finset.card_le_card (hmono t); omega
    have hcast : ((A t).card : ℝ) + ((A (t + 1) \ A t).card : ℝ) = ((A (t + 1)).card : ℝ) := by
      exact_mod_cast hcard_diff
    have hA0t : ((A 0).card : ℝ) ≤ ((A t).card : ℝ) := by
      exact_mod_cast Finset.card_le_card (hA0_le t)
    have hloss_t : loss ≤ ν W.card * ((A t).card : ℝ) / 2 := by
      have := mul_le_mul_of_nonneg_left hA0t (le_of_lt (ν_pos W.card)); linarith
    linarith
  · intro t hover
    have hle_A : E.card / 2 ≤ (A t).card := by omega
    obtain ⟨X, hXA, hXcard⟩ := Finset.exists_subset_card_eq hle_A
    have hXE : X ⊆ E := Finset.Subset.trans hXA (hsub t)
    have hE2 : 2 ≤ E.card := by
      have hge := pruneE_card_ge G W P hW hOk hP
      have hn : (487 : ℝ) ≤ (W.card : ℝ) := by exact_mod_cast hOk.n_ge
      have : (2 : ℝ) ≤ (E.card : ℝ) := by linarith [hge, hOk.P_max_le, hn]
      exact_mod_cast this
    have hX1 : 1 ≤ X.card := by omega
    have hX2 : 2 * X.card ≤ E.card := by omega
    have hexp : ν W.card * (X.card : ℝ) ≤ ((extN G E X).card : ℝ) :=
      hspec.2.2 X hXE hX1 hX2
    have hgain := hstep_gain t X hXA
    have hcard1 : (A t).card + (A (t + 1) \ A t).card = (A (t + 1)).card := by
      rw [Finset.card_sdiff_of_subset (hmono t)]
      have := Finset.card_le_card (hmono t); omega
    have hcard2 : X.card + (A t \ X).card = (A t).card := by
      rw [Finset.card_sdiff_of_subset hXA]
      have := Finset.card_le_card hXA; omega
    have hcast : (X.card : ℝ) + ((A (t + 1) \ A t).card : ℝ) + ((A t \ X).card : ℝ) =
        ((A (t + 1)).card : ℝ) := by
      have : X.card + (A (t + 1) \ A t).card + (A t \ X).card = (A (t + 1)).card := by omega
      exact_mod_cast this
    rw [hXcard] at hexp hcast
    linarith

/-- Source-specific growth convention in a public form. -/
theorem large_residual_sequence
    (G : SimpleGraph V) {W P : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hP : (P.card : ℝ) ≤ (L W.card : ℝ)^150)
    (A : Nat → Finset V) (loss : ℝ)
    (hsub : ∀ t,A t⊆pruneE G W P)
    (hmono : ∀ t,A t⊆A (t+1))
    (hne : (A 0).Nonempty)
    (hinit : loss≤ν W.card * ((A 0).card : ℝ)/2)
    (hhalf : loss≤ν W.card * (((pruneE G W P).card/2 : Nat) : ℝ)/2)
    (hstep : ∀t, ((extN G (pruneE G W P) (A t)).card : ℝ) ≤
      ((A (t+1)\A t).card : ℝ)+loss) :
    (W.card : ℝ)/2 < ((A (H W.card+1)).card : ℝ) := by
  apply residual_growth_exceeds_half_public hW hOk hP A loss hsub hmono hne hinit hhalf
  intro t Y hY
  have hsplit : extN G (pruneE G W P) Y ⊆
      (extN G (pruneE G W P) (A t)) ∪ (A t\Y) := by
    intro v hv
    rcases mem_extN.mp hv with ⟨hvE,hvnY,u,huY,huv⟩
    by_cases hvA : v∈A t
    · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hvA,hvnY⟩)
    · exact Finset.mem_union_left _ (mem_extN.mpr ⟨hvE,hvA,u,hY huY,huv⟩)
  have hcard := le_trans (Finset.card_le_card hsplit) (Finset.card_union_le _ _)
  have hc : ((extN G (pruneE G W P) Y).card : ℝ) ≤
      ((extN G (pruneE G W P) (A t)).card : ℝ)+((A t\Y).card : ℝ) := by
    exact_mod_cast hcard
  linarith [hstep t]

/-- Phase three: grow the reached center set in the pruned expanding
ambient to more than half the actual core. -/
theorem third_forward_phase
    {G Hnet : SimpleGraph V} {W P Ord C A₀ : Finset V} {S T : Fin portCount→Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hP : (P.card : ℝ) ≤ (L W.card : ℝ)^150)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val≤4) (c₀ : Nat)
    (hC : C⊆A₀) (hA₀ : A₀⊆pruneE G W P)
    (hE : pruneE G W P ⊆ C∪Ord)
    (hbig : M W.card < A₀.card)
    (hReach : A₀⊆C∪multiReach F c₀)
    (hunique : ∀(i : Fin portCount)(v w : V),
      BaseArc Hnet Ord S T (.gateS i) (.vin v) →
      BaseArc Hnet Ord S T (.gateS i) (.vin w) → v=w)
    (hcover : ∀ u∈C, ∀v∈Ord, G.Adj u v →
      ∃i : Fin portCount, BaseArc Hnet Ord S T (.gateS i) (.vin v))
    (hordinary : ∀u∈Ord, ∀v∈Ord, G.Adj u v→Hnet.Adj u v) :
    ∃ A : Finset V, A⊆pruneE G W P ∧ C⊆A ∧
      A⊆C∪multiReach F (c₀+2*(H W.card+1)) ∧
      W.card<2*A.card := by
  let E := pruneE G W P
  let A := forwardSeq F G E A₀ c₀
  have hsub := forwardSeq_subset (G:=G) F E A₀ c₀ hA₀
  have hmono := forwardSeq_mono (G:=G) F E A₀ c₀
  have hcent : ∀t,C⊆A t := fun t =>
    Finset.Subset.trans hC (forwardSeq_initial (G:=G) F E A₀ c₀ t)
  have hreach := forwardSeq_reachable (G:=G) F E A₀ C c₀ hReach
  have hne : A₀.Nonempty := Finset.card_pos.mp (by omega)
  have hloss_init : (87:ℝ)≤ν W.card*(A₀.card:ℝ)/2 := by
    have hMC : (M W.card:ℝ)≤(A₀.card:ℝ) := by exact_mod_cast le_of_lt hbig
    nlinarith only [hOk.stage3_gain,hMC,ν_pos W.card]
  have hloss_half : (87:ℝ)≤ν W.card*((E.card/2:Nat):ℝ)/2 := by
    have hEge := pruneE_card_ge G W P hW hOk hP
    have hM_le_B : (M W.card:ℝ)≤(B W.card:ℝ) := by
      unfold M B
      exact_mod_cast Nat.pow_le_pow_right (by have := hOk.L_ge; omega) (by decide)
    have hM_le_half : (M W.card:ℝ)≤((E.card/2:Nat):ℝ) := by
      have h2M : 2*(M W.card:ℝ)+2≤(E.card:ℝ) := by
        have hn : (487:ℝ)≤(W.card:ℝ) := by exact_mod_cast hOk.n_ge
        linarith only [hEge,hOk.P_max_le,hOk.B_le_quarter,hM_le_B,hn]
      have hdiv : (E.card:ℝ)≤2*((E.card/2:Nat):ℝ)+1 := by
        have : E.card≤2*(E.card/2)+1 := by omega
        exact_mod_cast this
      linarith
    nlinarith only [hOk.stage3_gain,hM_le_half,ν_pos W.card]
  have hlarge : (W.card:ℝ)/2 < ((A (H W.card+1)).card:ℝ) := by
    apply large_residual_sequence G hW hOk hP A 87 hsub hmono hne hloss_init hloss_half
    intro t
    have hG := ambient_multi_source_growth F hcf E (A t) C (hcent t) hE
      (c₀+2*t) (hreach t) hunique hcover hordinary
    have heq : c₀+2*t+2=c₀+2*(t+1) := by omega
    rw [heq] at hG
    have hnew : extN G E (A t) ∩ multiReach F (c₀+2*(t+1)) ⊆ A (t+1)\A t := by
      intro v hv
      exact Finset.mem_sdiff.mpr ⟨Finset.mem_union_right _ hv,
        (mem_extN.mp (Finset.mem_inter.mp hv).1).2.1⟩
    have hnat := Finset.card_le_card hnew
    have hres : (extN G E (A t)).card ≤ (A (t+1)\A t).card+87 := by omega
    exact_mod_cast hres
  refine ⟨A (H W.card+1),hsub _,hcent _,hreach _,?_⟩
  have hh : (W.card:ℝ) < 2*((A (H W.card+1)).card:ℝ) := by linarith
  exact_mod_cast hh

/-- Backward reachability to an unused target gate. -/
noncomputable def backReach {Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount→Finset V}
    (F : Flow01 Hnet Ord S T) (q : Fin portCount) (c : Nat) : Finset V :=
  Ord.filter (fun v => ∃ p : F.ResWalk (.vin v) (.gateT q), p.cost≤c)

lemma backReach_mono {Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount→Finset V}
    (F : Flow01 Hnet Ord S T) (q : Fin portCount) {m n : Nat} (h : m≤n) :
    backReach F q m⊆backReach F q n := by
  intro v hv
  rcases Finset.mem_filter.mp hv with ⟨hv,p,hp⟩
  exact Finset.mem_filter.mpr ⟨hv,p,le_trans hp h⟩

/-- Actual backwards growth in a physical graph separate from the routing
graph. Every ordinary and target-incidence edge used is preserved. -/
theorem physical_back_growth {G Hnet : SimpleGraph V} {Ord : Finset V}
    {S T : Fin portCount→Finset V}
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (q : Fin portCount) (c : Nat)
    (Amb A : Finset V) (hA : A⊆T q∪backReach F q c)
    (hordinary : ∀u∈Ord, ∀v∈Ord, G.Adj u v→Hnet.Adj u v)
    (htarget : ∀u∈T q, ∀v∈Ord, G.Adj u v→Hnet.Adj v u) :
    let U := extN G Amb A ∩ Ord
    U.card≤(U∩backReach F q (c+2)).card+F.val := by
  intro U
  have hout : ∀v∈U, ∃p : F.ResWalk (.vout v) (.gateT q), p.cost≤c+1 := by
    intro v hv
    rcases Finset.mem_inter.mp hv with ⟨hvN,hvO⟩
    rcases mem_extN.mp hvN with ⟨_,_,u,hu,hAdj⟩
    rcases Finset.mem_union.mp (hA hu) with ht | hr
    · have hb : BaseArc Hnet Ord S T (.vout v) (.gateT q) :=
        ⟨hvO,u,ht,htarget u ht v hvO hAdj⟩
      have hres : F.ResArc (.vout v) (.gateT q) := Or.inl ⟨hb,fun _ h => by cases h⟩
      refine ⟨.cons hres (.nil _),?_⟩
      simp [Flow01.ResWalk.cost,F.resCost_fwd hb]
    · rcases Finset.mem_filter.mp hr with ⟨huO,pu,hpu⟩
      have hb : BaseArc Hnet Ord S T (.vout v) (.vin u) :=
        ⟨hvO,huO,hordinary v hvO u huO (G.symm.1 _ _ hAdj)⟩
      have hres : F.ResArc (.vout v) (.vin u) := Or.inl ⟨hb,fun _ h => by cases h⟩
      exact ⟨.cons hres pu,by simp [Flow01.ResWalk.cost,F.resCost_fwd hb]; omega⟩
  have hbsub : U\backReach F q (c+2) ⊆ U.filter (fun v =>
      F.usedOrd v ∧ ¬∃w∈U,∃p : F.ResWalk (.vin v) (.vout w),
        p.cost=0 ∧ ∀z∈p.verts,z.isOrd) := by
    intro v hv
    rcases Finset.mem_sdiff.mp hv with ⟨hvU,hvn⟩
    have hvO := (Finset.mem_inter.mp hvU).2
    refine Finset.mem_filter.mpr ⟨hvU,?_,?_⟩
    · by_contra hn
      obtain ⟨p,hp⟩ := hout v hvU
      have hb : BaseArc Hnet Ord S T (.vin v) (.vout v) := ⟨rfl,hvO⟩
      have hres : F.ResArc (.vin v) (.vout v) := Or.inl ⟨hb,fun _ h _ => by cases h;exact hn⟩
      exact hvn (Finset.mem_filter.mpr ⟨hvO,.cons hres p,by simp [Flow01.ResWalk.cost,F.resCost_fwd hb]; omega⟩)
    · rintro ⟨w,hw,p,hp,_⟩
      obtain ⟨qwalk,hq⟩ := hout w hw
      exact hvn (Finset.mem_filter.mpr ⟨hvO,p.append qwalk,by rw [Flow01.ResWalk.cost_append,hp];omega⟩)
  have hbad := le_trans (Finset.card_le_card hbsub) (F.reversal_exceptions hcf U).2
  have hsplit := Finset.card_sdiff_add_card_inter U (backReach F q (c+2))
  omega

noncomputable def backSeq {Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount→Finset V}
    (F : Flow01 Hnet Ord S T) (G : SimpleGraph V) (E A₀ : Finset V) (q : Fin portCount) : Nat→Finset V
  | 0 => A₀
  | t+1 => backSeq F G E A₀ q t ∪
    ((extN G E (backSeq F G E A₀ q t)∩Ord)∩backReach F q (2*(t+1)))

/-- Backward large-set growth. The ambient avoids other reservoirs and its
ordinary exclusions have the numerical source budget. -/
theorem large_backward_phase
    {G Hnet : SimpleGraph V} {W P Ord X C : Finset V} {S T : Fin portCount→Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hP : (P.card:ℝ)≤(L W.card:ℝ)^150)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val≤4)
    (q : Fin portCount)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40) (hC : C.card≤5354)
    (hBackBudget : (L W.card:ℝ)^40+5358<ν W.card*(B W.card:ℝ)/4)
    (hE : pruneE G W P ⊆ X∪C∪Ord∪T q)
    (hhalf : (B W.card:ℝ)/2≤((T q∩pruneE G W P).card:ℝ))
    (hordinary : ∀u∈Ord, ∀v∈Ord, G.Adj u v→Hnet.Adj u v)
    (htarget : ∀u∈T q, ∀v∈Ord, G.Adj u v→Hnet.Adj v u) :
    ∃ A : Finset V, A⊆pruneE G W P ∧
      A⊆T q∪backReach F q (2*(H W.card+1)) ∧ W.card<2*A.card := by
  let E := pruneE G W P
  let A₀ := T q∩E
  let A := backSeq F G E A₀ q
  have hmono : ∀t,A t⊆A (t+1) := fun _ => Finset.subset_union_left
  have hinit : ∀t,A₀⊆A t := by
    intro t; induction t with
    | zero => exact Finset.Subset.refl _
    | succ k ih => exact Finset.Subset.trans ih (hmono k)
  have hsub : ∀t,A t⊆E := by
    intro t; induction t with
    | zero => exact Finset.inter_subset_right
    | succ k ih =>
        exact Finset.union_subset ih
          (Finset.Subset.trans Finset.inter_subset_left
          (Finset.Subset.trans Finset.inter_subset_left (extN_subset G E _)))
  have hreach : ∀t,A t⊆T q∪backReach F q (2*t) := by
    intro t; induction t with
    | zero => exact Finset.Subset.trans Finset.inter_subset_left Finset.subset_union_left
    | succ k ih =>
        exact Finset.union_subset
          (Finset.Subset.trans ih (Finset.union_subset_union_right (backReach_mono F q (by omega))))
          (Finset.Subset.trans Finset.inter_subset_right Finset.subset_union_right)
  have hBpos : (0:ℝ)<(B W.card:ℝ) := by unfold B;have := hOk.L_ge;positivity
  have hne : A₀.Nonempty := Finset.card_pos.mp (by
    have : (0:ℝ)<(A₀.card:ℝ) := by linarith
    exact_mod_cast this)
  have hloss_lt : (X.card:ℝ)+5358<ν W.card*(B W.card:ℝ)/4 := by
    linarith only [hX,hBackBudget]
  have hLinit : (X.card:ℝ)+5358≤ν W.card*(A₀.card:ℝ)/2 := by
    nlinarith only [hloss_lt,hhalf,ν_pos W.card]
  have hLhalf : (X.card:ℝ)+5358≤ν W.card*((E.card/2:Nat):ℝ)/2 := by
    have hEge := pruneE_card_ge G W P hW hOk hP
    have hBhalf : (B W.card:ℝ)/2≤((E.card/2:Nat):ℝ) := by
      have h2B : (B W.card:ℝ)+2≤(E.card:ℝ) := by
        have hn : (487:ℝ)≤(W.card:ℝ) := by exact_mod_cast hOk.n_ge
        linarith only [hEge,hOk.P_max_le,hOk.B_le_quarter,hn]
      have hd : (E.card:ℝ)≤2*((E.card/2:Nat):ℝ)+1 := by
        have : E.card≤2*(E.card/2)+1 := by omega
        exact_mod_cast this
      linarith
    nlinarith only [hloss_lt,hBhalf,ν_pos W.card]
  have hlarge : (W.card:ℝ)/2 < ((A (H W.card+1)).card:ℝ) := by
    apply large_residual_sequence G hW hOk hP A ((X.card:ℝ)+5358) hsub hmono hne hLinit hLhalf
    intro t
    have hlost : extN G E (A t)\Ord ⊆ X∪C := by
      intro v hv
      rcases Finset.mem_sdiff.mp hv with ⟨hvN,hvO⟩
      rcases mem_extN.mp hvN with ⟨hvE,hvn,_,_,_⟩
      rcases Finset.mem_union.mp (hE hvE) with h1 | ht
      · exact (Finset.mem_union.mp h1).resolve_right hvO
      · exact (hvn (hinit t (Finset.mem_inter.mpr ⟨ht,hvE⟩))).elim
    have hbnd : (extN G E (A t)\Ord).card≤X.card+5354 :=
      le_trans (Finset.card_le_card hlost) (le_trans (Finset.card_union_le _ _) (by omega))
    have hparts := Finset.card_sdiff_add_card_inter (extN G E (A t)) Ord
    have hg := physical_back_growth F hcf q (2*t) E (A t) (hreach t) hordinary htarget
    have hnew : ((extN G E (A t)∩Ord)∩backReach F q (2*(t+1))).card≤
        (A (t+1)\A t).card := by
      apply Finset.card_le_card
      intro v hv
      exact Finset.mem_sdiff.mpr ⟨Finset.mem_union_right _ hv,
        (mem_extN.mp (Finset.mem_inter.mp (Finset.mem_inter.mp hv).1).1).2.1⟩
    have he : 2*t+2=2*(t+1) := by omega
    rw [he] at hg
    have hnat : (extN G E (A t)).card≤(A (t+1)\A t).card+X.card+5358 := by omega
    have hsum : (extN G E (A t)).card≤(A (t+1)\A t).card+(X.card+5358) := by simpa only [Nat.add_assoc] using hnat
    exact_mod_cast hsum
  refine ⟨A (H W.card+1),hsub _,hreach _,?_⟩
  have hh : (W.card:ℝ)<2*((A (H W.card+1)).card:ℝ) := by linarith
  exact_mod_cast hh

/-- Meeting of the two large reached sets gives an actual flow
augmentation. The forward search can choose any unused source gate. -/
theorem augment_from_large_reached_sets
    {Hnet : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount→Finset V}
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (q : Fin portCount) (hq : ¬F.usedT q)
    (W A B C : Finset V) (c d : Nat)
    (hAW : A⊆W) (hBW : B⊆W) (ha : W.card<2*A.card) (hb : W.card<2*B.card)
    (hA : A⊆C∪multiReach F c) (hB : B⊆T q∪backReach F q d)
    (hAT : Disjoint A (T q)) (hBC : Disjoint B C) :
    ∃ F' : Flow01 Hnet Ord S T, F'.IsCycleFree ∧
      F'.val=F.val+1 ∧ F'.arcs.card≤F.arcs.card+c+d := by
  have hinter : (A∩B).Nonempty := by
    apply Finset.card_pos.mp
    have hsum := Finset.card_union_add_card_inter A B
    have hu := Finset.card_le_card (Finset.union_subset hAW hBW)
    omega
  obtain ⟨v,hv⟩ := hinter
  rcases Finset.mem_inter.mp hv with ⟨hvA,hvB⟩
  have hvT : v∉T q := fun h => Finset.disjoint_left.mp hAT hvA h
  have hvC : v∉C := fun h => Finset.disjoint_left.mp hBC hvB h
  have hf := (Finset.mem_union.mp (hA hvA)).resolve_left hvC
  have hr := (Finset.mem_union.mp (hB hvB)).resolve_left hvT
  rcases (Finset.mem_filter.mp hf).2 with ⟨i,hi,p,hp⟩
  rcases (Finset.mem_filter.mp hr).2 with ⟨r,hrc⟩
  obtain ⟨walk,hwalk⟩ := join_at_ord_public F p r
  obtain ⟨F₁,hval,hcard⟩ := F.augment hi hq walk
  exact ⟨F₁.stripCycles,F₁.stripCycles_isCycleFree,by rw [F₁.stripCycles_val,hval],
    le_trans F₁.stripCycles_card_le (by omega)⟩


#print axioms third_forward_phase
#print axioms large_backward_phase
#print axioms augment_from_large_reached_sets
end VivianPortFlow
