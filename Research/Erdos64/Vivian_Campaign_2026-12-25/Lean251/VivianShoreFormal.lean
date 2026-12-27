import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Data.Finset.Card

/-! Graph-theoretic obligations for Pass 249/250. All finite graph definitions
    use Mathlib SimpleGraph. These theorems are components, not the complete
    large-minimal-core theorem. -/
namespace Erdos64Vivian

open Finset
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Actual external vertex boundary in the full graph. -/
noncomputable def vertexBoundary (G : SimpleGraph V) (S : Finset V) : Finset V :=
  (Finset.univ \ S).filter (fun v => ∃ u ∈ S, G.Adj u v)

/-- Absorb boundary vertices with at least two neighbors in S. -/
noncomputable def absorb (G : SimpleGraph V) (S : Finset V) : Finset V :=
  (vertexBoundary G S).filter (fun v => 2 ≤ (G.neighborFinset v ∩ S).card)

/-- Count each crossing edge once, oriented out of S. -/
noncomputable def orientedCut (G : SimpleGraph V) (S : Finset V) : Finset (V × V) :=
  (S.product (Finset.univ \ S)).filter (fun e => G.Adj e.1 e.2)

lemma mem_vertexBoundary {G : SimpleGraph V} {S : Finset V} {v : V} :
    v ∈ vertexBoundary G S ↔ v ∉ S ∧ ∃ u ∈ S, G.Adj u v := by
  simp [vertexBoundary]

lemma mem_orientedCut {G : SimpleGraph V} {S : Finset V} {u v : V} :
    (u,v) ∈ orientedCut G S ↔ u ∈ S ∧ v ∉ S ∧ G.Adj u v := by
  simp [orientedCut, and_assoc]

/-- Actual graph lemma: the boundary absorption used to turn a failed
residual growth round into a small physical edge cut. The degree bound is
needed only on absorbed boundary vertices. -/
theorem absorb_boundary_card (G : SimpleGraph V) (S : Finset V)
    (hdeg : ∀ u ∈ absorb G S, G.degree u ≤ 3) :
    (orientedCut G (S ∪ absorb G S)).card ≤ (vertexBoundary G S).card := by
  classical
  let A := absorb G S
  let U := S ∪ A
  let C := orientedCut G U
  let f : V × V → V := fun e => if e.1 ∈ S then e.2 else e.1
  change C.card ≤ (vertexBoundary G S).card
  have hA : A ⊆ vertexBoundary G S := Finset.filter_subset _ _
  refine Finset.card_le_card_of_injOn f ?_ ?_
  · rintro ⟨u,v⟩ he
    have hend : (u,v) ∈ C := Finset.mem_coe.mp he
    rcases mem_orientedCut.mp hend with ⟨hu, hv, hadj⟩
    by_cases hs : u ∈ S
    · have hvS : v ∉ S := fun hh => hv (Finset.mem_union_left _ hh)
      exact Finset.mem_coe.mpr (by simpa [f, hs] using (mem_vertexBoundary.mpr ⟨hvS, u, hs, hadj⟩))
    · have huA : u ∈ A := (Finset.mem_union.mp hu).resolve_left hs
      exact Finset.mem_coe.mpr (by simpa [f, hs] using hA huA)
  · rintro ⟨u,v⟩ h₁ ⟨x,y⟩ h₂ hEq
    have e₁ : (u,v) ∈ C := Finset.mem_coe.mp h₁
    have e₂ : (x,y) ∈ C := Finset.mem_coe.mp h₂
    rcases mem_orientedCut.mp e₁ with ⟨hu,hv,huv⟩
    rcases mem_orientedCut.mp e₂ with ⟨hx,hy,hxy⟩
    by_cases huS : u ∈ S <;> by_cases hxS : x ∈ S
    · have hvy : v = y := by simpa [f,huS,hxS] using hEq
      subst y
      have hvS : v ∉ S := fun h => hv (Finset.mem_union_left _ h)
      have hvB : v ∈ vertexBoundary G S := mem_vertexBoundary.mpr ⟨hvS,u,huS,huv⟩
      have hvA : v ∉ A := fun h => hv (Finset.mem_union_right _ h)
      have hsmall : (G.neighborFinset v ∩ S).card ≤ 1 := by
        by_contra hn
        exact hvA (Finset.mem_filter.mpr ⟨hvB, by omega⟩)
      have hum : u ∈ G.neighborFinset v ∩ S :=
        Finset.mem_inter.mpr ⟨(G.mem_neighborFinset v u).mpr (G.symm.1 _ _ huv),huS⟩
      have hxm : x ∈ G.neighborFinset v ∩ S :=
        Finset.mem_inter.mpr ⟨(G.mem_neighborFinset v x).mpr (G.symm.1 _ _ hxy),hxS⟩
      have hux : u=x := Finset.card_le_one.mp hsmall u hum x hxm
      subst x
      rfl
    · have hvx : v=x := by simpa [f,huS,hxS] using hEq
      exact (hv (hvx ▸ hx)).elim
    · have huy : u=y := by simpa [f,huS,hxS] using hEq
      exact (hy (huy ▸ hu)).elim
    · have hux : u=x := by simpa [f,huS,hxS] using hEq
      subst x
      have huA : u ∈ A := (Finset.mem_union.mp hu).resolve_left huS
      have hlarge : 2 ≤ (G.neighborFinset u ∩ S).card := (Finset.mem_filter.mp huA).2
      have hdegree : (G.neighborFinset u).card ≤ 3 := by
        simpa only [SimpleGraph.card_neighborFinset_eq_degree] using hdeg u huA
      have hsum := Finset.card_sdiff_add_card_inter (G.neighborFinset u) S
      have hsmall : (G.neighborFinset u \ S).card ≤ 1 := by omega
      have hvS : v ∉ S := fun h => hv (Finset.mem_union_left _ h)
      have hyS : y ∉ S := fun h => hy (Finset.mem_union_left _ h)
      have hvm : v ∈ G.neighborFinset u \ S :=
        Finset.mem_sdiff.mpr ⟨(G.mem_neighborFinset u v).mpr huv,hvS⟩
      have hym : y ∈ G.neighborFinset u \ S :=
        Finset.mem_sdiff.mpr ⟨(G.mem_neighborFinset u y).mpr hxy,hyS⟩
      have hvy : v=y := Finset.card_le_one.mp hsmall v hvm y hym
      subst y
      rfl

/-- Combinatorial part of the new multi-source residual argument. For each
ordinary vertex on a used path, record its path and position. Every
inaccessible neighbor must be the first ordinary vertex of its used path.
An accessible later vertex supplies reversal to each earlier vertex.
Under those explicitly stated physical-walk premises the bad-neighbor
set injects into the set of used flow paths. -/
theorem multi_source_exception_bound {P : Type*} [DecidableEq P]
    (U : Finset V) (active : Finset P)
    (used accessible reached : V → Prop) (path : V → P) (pos : V → Nat)
    (hun : ∀ v ∈ U, ¬ used v → accessible v → reached v)
    (hfirst : ∀ v ∈ U, ¬ accessible v → used v ∧ pos v = 0)
    (hactive : ∀ v ∈ U, used v → path v ∈ active)
    (hpos : ∀ v ∈ U, ∀ w ∈ U, used v → used w →
      path v = path w → pos v = pos w → v = w)
    (hrev : ∀ v ∈ U, ∀ w ∈ U, used v → used w →
      path v = path w → accessible w → pos v < pos w → reached v) :
    (U.filter (fun v => ¬ reached v)).card ≤ active.card := by
  classical
  let Bad := U.filter (fun v => ¬ reached v)
  have hbUsed : ∀ v ∈ Bad, used v := by
    intro v hv
    rcases Finset.mem_filter.mp hv with ⟨hu, hn⟩
    by_contra hnu
    by_cases ha : accessible v
    · exact hn (hun v hu hnu ha)
    · exact hnu (hfirst v hu ha).1
  refine Finset.card_le_card_of_injOn path ?_ ?_
  · intro v hv
    have hv' : v ∈ Bad := Finset.mem_coe.mp hv
    exact Finset.mem_coe.mpr (hactive v (Finset.mem_filter.mp hv').1 (hbUsed v hv'))
  · intro v hv w hw hp
    have hv' : v ∈ Bad := Finset.mem_coe.mp hv
    have hw' : w ∈ Bad := Finset.mem_coe.mp hw
    rcases Finset.mem_filter.mp hv' with ⟨hvU,hvBad⟩
    rcases Finset.mem_filter.mp hw' with ⟨hwU,hwBad⟩
    have hvUsed := hbUsed v hv'
    have hwUsed := hbUsed w hw'
    rcases lt_trichotomy (pos v) (pos w) with hlt | heq | hgt
    · have ha : accessible w := by
        by_contra hn
        have hz := (hfirst w hwU hn).2
        omega
      exact (hvBad (hrev v hvU w hwU hvUsed hwUsed hp ha hlt)).elim
    · exact hpos v hvU w hwU hvUsed hwUsed hp heq
    · have ha : accessible v := by
        by_contra hn
        have hz := (hfirst v hvU hn).2
        omega
      exact (hwBad (hrev w hwU v hvU hwUsed hvUsed hp.symm ha hgt)).elim

#print axioms absorb_boundary_card
#print axioms multi_source_exception_bound
end Erdos64Vivian
