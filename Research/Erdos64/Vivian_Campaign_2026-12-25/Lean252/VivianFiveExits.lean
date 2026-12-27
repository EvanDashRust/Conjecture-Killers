import VivianGateNetwork
import VivianDeficitPocket
import Mathlib.Data.Fintype.EquivFin

namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

lemma vertexBoundary_eq_cut_heads (G : SimpleGraph V) (S : Finset V) :
    vertexBoundary G S = (orientedCut G S).image Prod.snd := by
  classical
  ext v
  constructor
  · intro hv
    rcases mem_vertexBoundary.mp hv with ⟨hn,u,hu,hadj⟩
    exact Finset.mem_image.mpr ⟨(u,v),mem_orientedCut.mpr ⟨hu,hn,hadj⟩,rfl⟩
  · intro hv
    obtain ⟨⟨u,w⟩,he,rfl⟩ := Finset.mem_image.mp hv
    rcases mem_orientedCut.mp he with ⟨hu,hn,hadj⟩
    exact mem_vertexBoundary.mpr ⟨hn,u,hu,hadj⟩

lemma three_path_center_degrees (G : SimpleGraph V) (a b c : V)
    (hab : a ≠ b) (hbc : b ≠ c) (hac : a ≠ c)
    (heab : G.Adj a b) (hebc : G.Adj b c) (hnac : ¬ G.Adj a c) :
    degIn G {a,b,c} a = 1 ∧ degIn G {a,b,c} b = 2 ∧
      degIn G {a,b,c} c = 1 := by
  classical
  have ha : ({a,b,c} : Finset V).filter (fun v => G.Adj a v) = {b} := by
    ext v
    simp only [Finset.mem_filter,Finset.mem_insert,Finset.mem_singleton]
    constructor
    · rintro ⟨rfl|rfl|rfl,ha⟩
      · exact (G.loopless.irrefl _ ha).elim
      · rfl
      · exact (hnac ha).elim
    · rintro rfl
      exact ⟨Or.inr (Or.inl rfl),heab⟩
  have hb : ({a,b,c} : Finset V).filter (fun v => G.Adj b v) = {a,c} := by
    ext v
    simp only [Finset.mem_filter,Finset.mem_insert,Finset.mem_singleton]
    constructor
    · rintro ⟨rfl|rfl|rfl,hb⟩
      · exact Or.inl rfl
      · exact (G.loopless.irrefl _ hb).elim
      · exact Or.inr rfl
    · rintro (rfl|rfl)
      · exact ⟨Or.inl rfl,G.symm.1 _ _ heab⟩
      · exact ⟨Or.inr (Or.inr rfl),hebc⟩
  have hc : ({a,b,c} : Finset V).filter (fun v => G.Adj c v) = {b} := by
    ext v
    simp only [Finset.mem_filter,Finset.mem_insert,Finset.mem_singleton]
    constructor
    · rintro ⟨rfl|rfl|rfl,hc⟩
      · exact (hnac (G.symm.1 _ _ hc)).elim
      · rfl
      · exact (G.loopless.irrefl _ hc).elim
    · rintro rfl
      exact ⟨Or.inr (Or.inl rfl),G.symm.1 _ _ hebc⟩
  unfold degIn
  rw [ha,hb,hc]
  simp [Finset.card_pair hac]

/-- Exact physical five exiting incidences of an induced full-cubic
two-edge path. -/
theorem cubic_path_five_cut_edges (G : SimpleGraph V) (a b c : V)
    (hab : a ≠ b) (hbc : b ≠ c) (hac : a ≠ c)
    (heab : G.Adj a b) (hebc : G.Adj b c) (hnac : ¬ G.Adj a c)
    (hda : G.degree a=3) (hdb : G.degree b=3) (hdc : G.degree c=3) :
    (orientedCut G {a,b,c}).card = 5 := by
  classical
  have hd : ∀ v ∈ ({a,b,c} : Finset V), G.degree v=3 := by
    intro v hv
    simp only [Finset.mem_insert,Finset.mem_singleton] at hv
    rcases hv with rfl|rfl|rfl <;> assumption
  have hcut := full_cubic_deficit_eq_cut G {a,b,c} hd
  obtain ⟨ha,hb,hc⟩ := three_path_center_degrees G a b c hab hbc hac heab hebc hnac
  unfold deficit at hcut
  rw [Finset.sum_insert (by simp [hab,hac]),Finset.sum_insert (by simp [hbc]),Finset.sum_singleton,
    ha,hb,hc] at hcut
  omega

/-- If all five exits of a cubic path go to distinct exterior vertices,
they admit an exact enumeration, each with exactly one adjacent center.
Otherwise at most four physical exterior vertices are present. -/
theorem cubic_path_exits_or_small_boundary (G : SimpleGraph V) (a b c : V)
    (hab : a ≠ b) (hbc : b ≠ c) (hac : a ≠ c)
    (heab : G.Adj a b) (hebc : G.Adj b c) (hnac : ¬ G.Adj a c)
    (hda : G.degree a=3) (hdb : G.degree b=3) (hdc : G.degree c=3) :
    (vertexBoundary G {a,b,c}).card ≤ 4 ∨
    (∃ e : Fin 5 → V, Function.Injective e ∧
      (∀ i, e i ∈ vertexBoundary G {a,b,c}) ∧
      (∀ v ∈ vertexBoundary G {a,b,c}, ∃ i, e i=v) ∧
      (∀ i, ∃! u, u ∈ ({a,b,c} : Finset V) ∧ G.Adj u (e i))) := by
  classical
  let C : Finset V := {a,b,c}
  let B := vertexBoundary G C
  let E := orientedCut G C
  have hE : E.card=5 :=
    cubic_path_five_cut_edges G a b c hab hbc hac heab hebc hnac hda hdb hdc
  have hImage : B = E.image Prod.snd := vertexBoundary_eq_cut_heads G C
  have hle : B.card ≤ E.card := by rw [hImage]; exact Finset.card_image_le
  by_cases hsmall : B.card≤4
  · exact Or.inl hsmall
  · have hB : B.card=5 := by omega
    let eqv := Finset.equivFinOfCardEq hB
    let e : Fin 5 → V := fun i => (eqv.symm i).val
    have hinj : Function.Injective e := by
      intro i j hij
      exact eqv.symm.injective (Subtype.ext hij)
    have heB : ∀ i, e i ∈ B := fun i => (eqv.symm i).property
    have hsurj : ∀ v ∈ B, ∃ i, e i=v := by
      intro v hv
      exact ⟨eqv ⟨v,hv⟩,by simp [e]⟩
    have hinjHead : Set.InjOn Prod.snd (↑E : Set (V×V)) := by
      apply Finset.card_image_iff.mp
      rw [←hImage,hB,hE]
    refine Or.inr ⟨e,hinj,heB,hsurj,?_⟩
    intro i
    rcases mem_vertexBoundary.mp (heB i) with ⟨hnot,u,hu,hadj⟩
    refine ⟨u,⟨hu,hadj⟩,?_⟩
    intro v hv
    have h₁ : (v,e i) ∈ E := mem_orientedCut.mpr ⟨hv.1,hnot,hv.2⟩
    have h₂ : (u,e i) ∈ E := mem_orientedCut.mpr ⟨hu,hnot,hadj⟩
    exact congrArg Prod.fst (hinjHead (Finset.mem_coe.mpr h₁) (Finset.mem_coe.mpr h₂) rfl)

/-- Choose distinct dummy labels from any protected set with at least five
vertices. If that reserve is disjoint from exits and ordinary vertices,
the resulting dedicated network satisfies the separation assumptions. -/
theorem choose_five_dummy_labels (D : Finset V) (hD : 5≤D.card) :
    ∃ s : Fin 5 → V, Function.Injective s ∧ ∀ i, s i ∈ D := by
  classical
  obtain ⟨D₅,hsub,hcard⟩ := Finset.exists_subset_card_eq hD
  let f := Finset.equivFinOfCardEq hcard
  let s : Fin 5 → V := fun i => (f.symm i).val
  refine ⟨s,?_,fun i => hsub (f.symm i).property⟩
  intro i j hij
  exact f.symm.injective (Subtype.ext hij)

#print axioms cubic_path_five_cut_edges
#print axioms cubic_path_exits_or_small_boundary
#print axioms choose_five_dummy_labels
end Erdos64Vivian
