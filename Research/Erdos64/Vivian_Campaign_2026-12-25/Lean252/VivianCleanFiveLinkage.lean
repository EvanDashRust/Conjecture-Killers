import VivianLatePhases

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Physical and reservoir interface for one clean three-center linkage.
The entire repeated augmentation is formalized for this interface. The
global existence of such clean source centers is a separate obligation. -/
structure CleanLinkageData (G Hnet : SimpleGraph V) (W : Finset V)
    (Ord : Finset V) (S T : Fin 5→Finset V) where
  R : Finset V
  C : Finset V
  X : Finset V
  P₀ : Finset V
  Pq : Fin 5→Finset V
  b : V
  hW : MinimalCore G W
  hOk : ParamsOk W.card
  hP₀ : (P₀.card:ℝ)≤(L W.card:ℝ)^150
  hPq : ∀q,( (Pq q).card:ℝ)≤(L W.card:ℝ)^150
  hR : R⊆pruneE G W P₀
  hRsmall : R.card<W.card
  hC : C⊆R
  hCsize : 3≤C.card
  hCmax : C.card≤83
  hX : (X.card:ℝ)≤(L W.card:ℝ)^40
  hRexp : ∀ A⊆R, s₀≤A.card → A.card≤M W.card → K<(extN G R A).card
  hE₀ : pruneE G W P₀⊆C∪Ord
  hEq : ∀q,pruneE G W (Pq q)⊆X∪C∪Ord∪T q
  hhalf : ∀q,(B W.card:ℝ)/2≤((T q∩pruneE G W (Pq q)).card:ℝ)
  hE₀T : ∀q,Disjoint (pruneE G W P₀) (T q)
  hCT : ∀q,Disjoint C (T q)
  hCOrd : Disjoint C Ord
  hcenter : ∀v∈C,∃ p : G.Walk b v,p.length≤1
  hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3
  hunique : ∀(i : Fin 5)(v w : V),BaseArc Hnet Ord S T (.gateS i) (.vin v)→
    BaseArc Hnet Ord S T (.gateS i) (.vin w)→v=w
  hcover : ∀u∈C,∀v∈Ord,G.Adj u v→∃i : Fin 5,BaseArc Hnet Ord S T (.gateS i) (.vin v)
  hordinary : ∀u∈Ord,∀v∈Ord,G.Adj u v→Hnet.Adj u v
  htarget : ∀q,∀u∈T q,∀v∈Ord,G.Adj u v→Hnet.Adj v u

def SmallCyclicShore (G : SimpleGraph V) (C : Finset V) : Prop :=
  ∃ K : Finset V, C⊆K ∧ K.card≤5354 ∧ (orientedCut G K).card≤4 ∧
    ∃ (v : ↥(↑K : Set V)) (p : (G.induce (↑K : Set V)).Walk v v), p.IsCycle

noncomputable def augmentationBudget (n : Nat) : Nat :=
  2*s₀ + 2*(M n+1) + 4*(H n+1)

/-- Every extra augmentation either succeeds with bounded physical
forward cost, or the initial clean growth gives the promised small
cyclic shore. All late growth and augmentation work in the actual
source Flow01 network and are formally linked here. -/
theorem clean_five_linkage_augment
    {G Hnet : SimpleGraph V} {W Ord : Finset V} {S T : Fin 5→Finset V}
    (D : CleanLinkageData G Hnet W Ord S T)
    (F : Flow01 Hnet Ord S T) (hcf : F.IsCycleFree) (hval : F.val<5) :
    (∃ F' : Flow01 Hnet Ord S T,F'.IsCycleFree ∧ F'.val=F.val+1 ∧
      F'.arcs.card≤F.arcs.card+augmentationBudget W.card)
    ∨ SmallCyclicShore G D.C := by
  have hval4 : F.val≤4 := by omega
  rcases initial_forward_clean_ball W D.R D.C D.hW F hcf hval4 D.b D.hcenter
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
theorem clean_five_linkage_or_shore
    {G Hnet : SimpleGraph V} {W Ord : Finset V} {S T : Fin 5→Finset V}
    (D : CleanLinkageData G Hnet W Ord S T) :
    (∃ F : Flow01 Hnet Ord S T,F.IsCycleFree ∧ F.val=5 ∧
      F.arcs.card≤5*augmentationBudget W.card) ∨ SmallCyclicShore G D.C := by
  have hrec : ∀ n≤5,
    (∃ F : Flow01 Hnet Ord S T,F.IsCycleFree ∧ F.val=n ∧
      F.arcs.card≤n*augmentationBudget W.card) ∨ SmallCyclicShore G D.C := by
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
      · rcases clean_five_linkage_augment D F hcf (by omega) with ⟨F',hcf',hv',hc'⟩ | hshore
        · refine Or.inl ⟨F',hcf',by omega,?_⟩
          rw [Nat.succ_mul]
          omega
        · exact Or.inr hshore
      · exact Or.inr hshore
  exact hrec 5 le_rfl

#print axioms clean_five_linkage_augment
#print axioms clean_five_linkage_or_shore
end Erdos64Vivian
