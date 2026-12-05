import Detour
import Mathlib.Data.Finset.Max

open SimpleGraph

namespace TerminalCycles.ThreeConnectedEdgeExtraction
universe u
variable {V : Type u} [Fintype V]

/-- Distinct vertices outside a region that are physically adjacent to it. -/
noncomputable def boundary (G : SimpleGraph V) (S : Finset V) : Finset V := by
  classical
  exact Finset.univ.filter fun v => v ∉ S ∧ ∃ s ∈ S, G.Adj s v

@[simp] theorem mem_boundary {G : SimpleGraph V} {S : Finset V} {v : V} :
    v ∈ boundary G S ↔ v ∉ S ∧ ∃ s ∈ S, G.Adj s v := by
  classical
  simp [boundary]

/-- Retain all original edges and add just the missing pairs inside T. -/
def completeBoundary (G : SimpleGraph V) (T : Finset V) : SimpleGraph V where
  Adj x y := G.Adj x y ∨ (x ≠ y ∧ x ∈ T ∧ y ∈ T)
  symm := by
    rintro x y (h | ⟨ne,hx,hy⟩)
    · exact Or.inl h.symm
    · exact Or.inr ⟨ne.symm,hy,hx⟩
  loopless := by
    rintro x (h | ⟨ne,_,_⟩)
    · exact G.loopless x h
    · exact ne rfl

/-- The surviving vertices of the induced completed graph. U may contain outsiders. -/
def survivors (S T U : Finset V) : Set V := {x | (x ∈ S ∨ x ∈ T) ∧ x ∉ U}

abbrev remnant (G : SimpleGraph V) (S T U : Finset V) :=
  (completeBoundary G T).induce (survivors S T U)

omit [Fintype V] in
private theorem reach_inside_boundary {G : SimpleGraph V} {S T U : Finset V}
    (x y : survivors S T U) (hx : x.val ∈ T) (hy : y.val ∈ T) :
    (remnant G S T U).Reachable x y := by
  by_cases h : x = y
  · subst y
    exact .rfl
  · exact SimpleGraph.Adj.reachable (G := remnant G S T U)
      (Or.inr ⟨fun e => h (Subtype.ext e),hx,hy⟩)

private theorem component_without_boundary {G : SimpleGraph V} {S T U : Finset V}
    (hT : T = boundary G S) (hu : U.card ≤ 2)
    (minimal : ∀ A : Finset V, A.Nonempty → (boundary G A).card ≤ 2 → S.card ≤ A.card)
    (z : survivors S T U)
    (miss : ∀ t : survivors S T U, t.val ∈ T → ¬ (remnant G S T U).Reachable z t)
    (w : survivors S T U) : (remnant G S T U).Reachable z w := by
  classical
  let C := Finset.univ.filter fun v : V =>
    ∃ hv : v ∈ survivors S T U, (remnant G S T U).Reachable z ⟨v,hv⟩
  have memC (v : V) : v ∈ C ↔
      ∃ hv : v ∈ survivors S T U, (remnant G S T U).Reachable z ⟨v,hv⟩ := by simp [C]
  have cs : C ⊆ S := by
    intro v hv
    obtain ⟨hs,hr⟩ := (memC v).mp hv
    exact hs.1.resolve_right (fun ht => miss ⟨v,hs⟩ ht hr)
  have cb : boundary G C ⊆ U := by
    intro v hv
    obtain ⟨hn,s,hs,edge⟩ := mem_boundary.mp hv
    by_contra hnot
    have hvS : v ∈ S ∨ v ∈ T := by
      by_cases h : v ∈ S
      · exact Or.inl h
      · exact Or.inr (hT ▸ mem_boundary.mpr ⟨h,s,cs hs,edge⟩)
    obtain ⟨ss,hr⟩ := (memC s).mp hs
    let vv : survivors S T U := ⟨v,hvS,hnot⟩
    have e : (remnant G S T U).Adj ⟨s,ss⟩ vv := Or.inl edge
    exact hn ((memC v).mpr ⟨vv.property,hr.trans e.reachable⟩)
  have hz : z.val ∈ C := (memC _).mpr ⟨z.property,.rfl⟩
  have eqCS : C = S := Finset.eq_of_subset_of_card_le cs
    (minimal C ⟨_,hz⟩ ((Finset.card_le_card cb).trans hu))
  rcases w.property.1 with ws | wt
  · have wc : w.val ∈ C := by rwa [eqCS]
    obtain ⟨_,r⟩ := (memC _).mp wc
    exact r
  · have wb : w.val ∈ boundary G S := by simpa only [← hT] using wt
    obtain ⟨_,s,hs,e⟩ := mem_boundary.mp wb
    have sc : s ∈ C := by rwa [eqCS]
    obtain ⟨ss,r⟩ := (memC s).mp sc
    have adj : (remnant G S T U).Adj ⟨s,ss⟩ w := Or.inl e
    exact r.trans adj.reachable

/-- Every pair of surviving vertices is joined by a real walk in the completed induced graph. -/
theorem minimizing_region_survives {G : SimpleGraph V} {S T U : Finset V}
    (hT : T = boundary G S) (hu : U.card ≤ 2)
    (minimal : ∀ A : Finset V, A.Nonempty → (boundary G A).card ≤ 2 → S.card ≤ A.card)
    (x y : survivors S T U) : (remnant G S T U).Reachable x y := by
  classical
  by_contra disconnected
  by_cases h : ∃ t : survivors S T U, t.val ∈ T ∧ (remnant G S T U).Reachable x t
  · obtain ⟨t,ht,rt⟩ := h
    have disj (v : survivors S T U) (hv : v.val ∈ T) (rv : (remnant G S T U).Reachable y v) :
        False := disconnected ((rt.trans (reach_inside_boundary t v ht hv)).trans rv.symm)
    exact disconnected (component_without_boundary hT hu minimal y disj x).symm
  · exact disconnected (component_without_boundary hT hu minimal x
      (fun v hv rv => h ⟨v,hv,rv⟩) y)

/-- Unconditional three-vertex-connected torso extraction, with at most two boundary vertices.
The three-connectivity assertion uses the vertex-deletion and walk-reachability definition.
All edges except possible pairs of boundary vertices are physical edges of G. -/
theorem extract [DecidableEq V] [Nonempty V] (G : SimpleGraph V) (degree : ∀ x, 3 ≤ valence G x) :
    ∃ S T : Finset V, S.Nonempty ∧ T = boundary G S ∧ T.card ≤ 2 ∧
      4 ≤ (S ∪ T).card ∧
      ∀ U : Finset V, U.card ≤ 2 → ∀ x y : survivors S T U, (remnant G S T U).Reachable x y := by
  classical
  let F := Finset.univ.filter fun A : Finset V => A.Nonempty ∧ (boundary G A).card ≤ 2
  have hb : boundary G Finset.univ = ∅ := by ext v; simp
  have eligible : Finset.univ ∈ F := by simp [F,hb,Finset.univ_nonempty]
  obtain ⟨S,hS,hm⟩ := Finset.exists_min_image F Finset.card ⟨_,eligible⟩
  have qual : S.Nonempty ∧ (boundary G S).card ≤ 2 := (Finset.mem_filter.mp hS).2
  let T := boundary G S
  refine ⟨S,T,qual.1,rfl,qual.2,?_,?_⟩
  · obtain ⟨x,hx⟩ := qual.1
    have inc : insert x (G.neighborFinset x) ⊆ S ∪ T := by
      intro v hv
      rcases Finset.mem_insert.mp hv with rfl | hv
      · exact Finset.mem_union_left _ hx
      · by_cases hs : v ∈ S
        · exact Finset.mem_union_left _ hs
        · exact Finset.mem_union_right _ (mem_boundary.mpr ⟨hs,x,hx,(G.mem_neighborFinset x v).mp hv⟩)
    have sz := Finset.card_le_card inc
    rw [Finset.card_insert_of_notMem (G.notMem_neighborFinset_self x),
      G.card_neighborFinset_eq_degree] at sz
    have base := degree x
    rw [valence_eq_degree] at base
    omega
  · intro U hu x y
    exact minimizing_region_survives rfl hu
      (fun A ne b => hm A (Finset.mem_filter.mpr ⟨Finset.mem_univ _,ne,b⟩)) x y

#print axioms extract

/-- The usual deletion definition of three-vertex-connectivity on a finite vertex type. -/
def ThreeConnected (H : SimpleGraph V) : Prop :=
  4 ≤ Fintype.card V ∧ ∀ U : Finset V, U.card ≤ 2 →
    (H.induce {v | v ∉ U}).Preconnected

omit [Fintype V] in
private theorem torso_threeConnected [DecidableEq V] {G : SimpleGraph V} {S T : Finset V}
    (order : 4 ≤ (S ∪ T).card)
    (reach : ∀ U : Finset V, U.card ≤ 2 → ∀ x y : survivors S T U,
      (remnant G S T U).Reachable x y) :
    ThreeConnected ((completeBoundary G T).induce (↑(S ∪ T) : Set V)) := by
  classical
  let R : Set V := ↑(S ∪ T)
  let H := (completeBoundary G T).induce R
  refine ⟨by simpa using order,?_⟩
  intro U small x y
  let A : Finset V := U.image Subtype.val
  have inU (v : R) : v.val ∈ A ↔ v ∈ U := by
    simp [A,Finset.mem_image]
  let f : (remnant G S T A) →g H.induce {v | v ∉ U} := {
    toFun z := ⟨⟨z.val,Finset.mem_union.mpr z.property.1⟩,fun h =>
      z.property.2 ((inU _).mpr h)⟩
    map_rel' := fun e => e }
  have incl (z : {v : R // v ∉ U}) : z.val.val ∈ survivors S T A :=
    ⟨Finset.mem_union.mp z.val.property,fun h => z.property ((inU _).mp h)⟩
  exact (reach A (Finset.card_image_le.trans small)
    ⟨x.val.val,incl x⟩ ⟨y.val.val,incl y⟩).map f

open scoped Sym2

omit [Fintype V] in
/-- If at most two sites received clique edges, one specified edge deletion removes all
nonphysical edges. In the absence of any new edge we can use any edge of the host. -/
private theorem strip_virtual_edge [DecidableEq V] {G : SimpleGraph V} {S T : Finset V}
    (small : T.card ≤ 2)
    (hasEdge : ∃ x y, ((completeBoundary G T).induce (↑(S ∪ T) : Set V)).Adj x y) :
    let H := (completeBoundary G T).induce (↑(S ∪ T) : Set V)
    ∃ x y, H.Adj x y ∧ ∀ a b, (H.deleteEdges {s(x,y)}).Adj a b → G.Adj a.val b.val := by
  classical
  let R : Set V := ↑(S ∪ T)
  let H := (completeBoundary G T).induce R
  by_cases fake : ∃ x y : R, H.Adj x y ∧ ¬ G.Adj x.val y.val
  · obtain ⟨x,y,edge,missing⟩ := fake
    have et : x.val ≠ y.val ∧ x.val ∈ T ∧ y.val ∈ T := edge.resolve_left missing
    have sub : {x.val,y.val} ⊆ T := by
      intro v hv
      simp only [Finset.mem_insert,Finset.mem_singleton] at hv
      rcases hv with rfl | rfl <;> tauto
    have eqT : {x.val,y.val} = T := Finset.eq_of_subset_of_card_le sub
      (by simpa [et.1] using small)
    refine ⟨x,y,edge,?_⟩
    intro a b ab
    obtain ⟨adj,avoid⟩ := SimpleGraph.deleteEdges_adj.mp ab
    rcases adj with real | ⟨hne,ha,hb⟩
    · exact real
    · have ends (v : V) (hv : v ∈ T) : v = x.val ∨ v = y.val := by
        have mem : v ∈ ({x.val,y.val} : Finset V) := eqT.symm ▸ hv
        simpa only [Finset.mem_insert,Finset.mem_singleton] using mem
      have key : s(a,b) = s(x,y) := by
        rw [Sym2.eq_iff]
        rcases ends _ ha with ha | ha <;> rcases ends _ hb with hb | hb
        · exact False.elim (hne (ha.trans hb.symm))
        · exact Or.inl ⟨Subtype.ext ha,Subtype.ext hb⟩
        · exact Or.inr ⟨Subtype.ext ha,Subtype.ext hb⟩
        · exact False.elim (hne (ha.trans hb.symm))
      exact False.elim (avoid (Set.mem_singleton_iff.mpr key))
  · obtain ⟨x,y,edge⟩ := hasEdge
    exact ⟨x,y,edge,fun a b h => by
      by_contra missing
      exact fake ⟨a,b,(SimpleGraph.deleteEdges_adj.mp h).1,missing⟩⟩

/-- The unrestricted conjecture follows if every specified edge of every three-connected
simple graph can be avoided by some simple dyadic cycle. -/
theorem erdos64_of_threeConnected_edgeDeletion
    (robust : ∀ (W : Type u) [Fintype W] (H : SimpleGraph W), ThreeConnected H →
      ∀ x y, H.Adj x y → hasPowerCycle (H.deleteEdges {s(x,y)})) :
    erdos64Statement.{u} := by
  intro W G inst dec degree
  classical
  cases isEmpty_or_nonempty W with
  | inl empty =>
    have := G.minDegree_of_isEmpty
    omega
  | inr nonempty =>
    have deg (v : W) : 3 ≤ valence G v := by
      rw [valence_eq_degree]
      exact degree.trans (G.minDegree_le_degree v)
    obtain ⟨S,T,nonS,bd,small,order,reach⟩ := extract G deg
    let R : Set W := ↑(S ∪ T)
    let H := (completeBoundary G T).induce R
    have tri : ThreeConnected H := torso_threeConnected order reach
    obtain ⟨v,hv⟩ := nonS
    have pos : 0 < (G.neighborFinset v).card := by
      rw [G.card_neighborFinset_eq_degree]
      exact lt_of_lt_of_le (by decide : 0 < 3) (degree.trans (G.minDegree_le_degree v))
    obtain ⟨w,hw⟩ := Finset.card_pos.mp pos
    have vw := (G.mem_neighborFinset v w).mp hw
    have wr : w ∈ R := by
      by_cases ws : w ∈ S
      · exact Finset.mem_union_left _ ws
      · exact Finset.mem_union_right _ (bd ▸ mem_boundary.mpr ⟨ws,v,hv,vw⟩)
    have hasEdge : ∃ x y, H.Adj x y :=
      ⟨⟨v,Finset.mem_union_left _ hv⟩,⟨w,wr⟩,Or.inl vw⟩
    obtain ⟨x,y,he,physical⟩ := strip_virtual_edge small hasEdge
    obtain ⟨k,z,c,hk,cy,len⟩ := robust R H tri x y he
    let f : H.deleteEdges {s(x,y)} →g G := {
      toFun := Subtype.val
      map_rel' := fun h => physical _ _ h }
    exact ⟨k,z.val,c.map f,hk,cy.map Subtype.val_injective,(SimpleGraph.Walk.length_map _ _).trans len⟩

#print axioms erdos64_of_threeConnected_edgeDeletion
end TerminalCycles.ThreeConnectedEdgeExtraction
