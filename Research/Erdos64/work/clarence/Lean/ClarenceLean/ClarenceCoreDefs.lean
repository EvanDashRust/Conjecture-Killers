import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod

/-!
# Core Definitions and Vivian 262/263 Building Blocks

Standalone definitions and helper theorems in namespace `Clarence`, matching
`Vivian262`, `Vivian263`, and `VivianPortFlow` definitionally.
(Adapted from `VivianTruncatedPocket262.lean`, `VivianExactSubdivision.lean`,
`VivianWedge263.lean`, `VivianPocketDescent263.lean`, and
`VivianTwoDefectPocket263.lean`.)
-/

namespace Clarence
open Finset SimpleGraph
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

def HasSimpleCycleOfLen {V : Type*} (G : SimpleGraph V) (L : Nat) : Prop :=
  ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = L

def NoDyadic {A : Type*} (G : SimpleGraph A) : Prop :=
  ¬∃ k : Nat, 2 ≤ k ∧ ∃ v : A, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = 2 ^ k

def NoSmaller (n : Nat) : Prop :=
  ∀ m : Nat, 0 < m → m < n → ∀ J : SimpleGraph (Fin m),
    (∀ v, 3 ≤ J.degree v) → ¬NoDyadic J

section TruncatedPocket
variable {V : Type*} [DecidableEq V]

noncomputable def dIn (G : SimpleGraph V) (S : Finset V) (v : V) : Nat :=
  (S.filter (fun w => G.Adj v w)).card

noncomputable def bDef (G : SimpleGraph V) (S : Finset V) : Nat :=
  ∑ v ∈ S, (3 - dIn G S v)

theorem dIn_le (G : SimpleGraph V) {S T : Finset V} (h : S ⊆ T) (v : V) :
    dIn G S v ≤ dIn G T v := by
  unfold dIn
  exact Finset.card_le_card (fun x hx =>
    Finset.mem_filter.mpr ⟨h (Finset.mem_filter.mp hx).1, (Finset.mem_filter.mp hx).2⟩)

theorem dIn_partition (G : SimpleGraph V) {S T : Finset V} (h : S ⊆ T) (v : V) :
    dIn G S v + dIn G (T \ S) v = dIn G T v := by
  classical
  unfold dIn
  have he : S.filter (fun w => G.Adj v w) ∪ (T \ S).filter (fun w => G.Adj v w) =
      T.filter (fun w => G.Adj v w) := by
    ext w
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_sdiff]
    by_cases hh : w ∈ S
    · simp [hh, h hh]
    · simp [hh]
  have hd : Disjoint (S.filter (fun w => G.Adj v w)) ((T \ S).filter (fun w => G.Adj v w)) := by
    rw [Finset.disjoint_left]
    intro w hw hw'
    exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hw').1).2 (Finset.mem_filter.mp hw).1
  rw [← Finset.card_union_of_disjoint hd, he]

noncomputable def cross (G : SimpleGraph V) (S T : Finset V) : Nat :=
  ∑ v ∈ S, dIn G T v

theorem cross_comm (G : SimpleGraph V) (S T : Finset V) : cross G S T = cross G T S := by
  classical
  unfold cross dIn
  calc
    _ = ∑ a ∈ S, ∑ b ∈ T, if G.Adj a b then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro a _
      exact Finset.natCast_card_filter (R := ℕ) _ _
    _ = ∑ b ∈ T, ∑ a ∈ S, if G.Adj a b then 1 else 0 := Finset.sum_comm
    _ = ∑ b ∈ T, ∑ a ∈ S, if G.Adj b a then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro b _
      apply Finset.sum_congr rfl
      intro a _
      simp only [G.adj_comm a b]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro b _
      exact Finset.sum_boole (R := ℕ) _ _

noncomputable def paid (G : SimpleGraph V) (W U : Finset V) : Finset V :=
  (W \ U).filter (fun v => 2 ≤ dIn G U v)

noncomputable def weakContacts (G : SimpleGraph V) (W U : Finset V) : Finset V :=
  (W \ U).filter (fun v => 1 ≤ dIn G U v ∧ dIn G U v ≤ 2)

/-- Unlike an edge cut, each exterior vertex touched 1 or 2 times costs one
truncated-degree unit; each touched three or more times costs zero. -/
theorem optimized_deficit_union (G : SimpleGraph V) (W U : Finset V) (hUW : U ⊆ W) :
    bDef G (U ∪ paid G W U) ≤ (∑ u ∈ U, (3 - dIn G W u)) + (weakContacts G W U).card := by
  classical
  let P := paid G W U
  let X := U ∪ P
  let C := W \ X
  have hP : P ⊆ W \ U := Finset.filter_subset _ _
  have hUX : U ⊆ X := Finset.subset_union_left
  have hXW : X ⊆ W := Finset.union_subset hUW (fun _ h => (Finset.mem_sdiff.mp (hP h)).1)
  have hdis : Disjoint U P := by
    rw [Finset.disjoint_left]
    intro v hv hp
    exact (Finset.mem_sdiff.mp (hP hp)).2 hv
  have hOld : (∑ u ∈ U, (3 - dIn G X u)) ≤ (∑ u ∈ U, (3 - dIn G W u)) + cross G U C := by
    unfold cross
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro u _
    have h := dIn_partition G hXW u
    change dIn G X u + dIn G C u = dIn G W u at h
    omega
  have hNew : (∑ v ∈ P, (3 - dIn G X v)) ≤ ∑ v ∈ P, (3 - dIn G U v) :=
    Finset.sum_le_sum (fun v _ => by have := dIn_le G hUX v; omega)
  have hC : C = (W \ U).filter (fun v => ¬2 ≤ dIn G U v) := by
    ext v
    simp only [C, X, P, paid, Finset.mem_sdiff, Finset.mem_union, Finset.mem_filter]
    tauto
  have hcost : cross G U C + (∑ v ∈ P, (3 - dIn G U v)) = (weakContacts G W U).card := by
    rw [cross_comm]
    unfold cross
    rw [hC]
    change (∑ v ∈ (W \ U).filter (fun v => ¬2 ≤ dIn G U v), dIn G U v) +
      (∑ v ∈ (W \ U).filter (fun v => 2 ≤ dIn G U v), (3 - dIn G U v)) = _
    rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib]
    have he : (∑ v ∈ W \ U,
        ((if ¬2 ≤ dIn G U v then dIn G U v else 0) +
          (if 2 ≤ dIn G U v then 3 - dIn G U v else 0))) =
        ∑ v ∈ W \ U, if 1 ≤ dIn G U v ∧ dIn G U v ≤ 2 then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro v _
      split_ifs <;> omega
    rw [he]
    exact Finset.sum_boole (R := ℕ) _ _
  change bDef G X ≤ _
  unfold bDef
  change (∑ v ∈ U ∪ P, (3 - dIn G X v)) ≤ _
  rw [Finset.sum_union hdis]
  omega

/-- No two exterior sites can spend the same unordered pair of old vertices
without making a physical four-cycle. -/
theorem no_four_common_pairs (G : SimpleGraph V)
    (hNo : ¬∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = 4)
    (U : Finset V) {a b y z : V} (ha : a ∈ U) (hb : b ∈ U)
    (hy : y ∉ U) (hz : z ∉ U) (hab : a ≠ b) (hyz : y ≠ z)
    (h1 : G.Adj y a) (h2 : G.Adj y b) (h3 : G.Adj z a) (h4 : G.Adj z b) : False := by
  let p : G.Walk y y := .cons h1 (.cons h3.symm (.cons h4 (.cons h2.symm .nil)))
  have hya : y ≠ a := fun h => hy (h.symm ▸ ha)
  have hyb : y ≠ b := fun h => hy (h.symm ▸ hb)
  have hza : z ≠ a := fun h => hz (h.symm ▸ ha)
  have hzb : z ≠ b := fun h => hz (h.symm ▸ hb)
  have hc : p.IsCycle := by
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    constructor
    · rw [Walk.isPath_def]
      simp [p, Walk.tail_cons, hza.symm, hya.symm, hab, hzb, hyz.symm, hyb.symm]
    · simp [p]
  exact hNo ⟨y, p, hc, by simp [p]⟩

end TruncatedPocket

section ExactSubdivision
variable {A V : Type*} (K : SimpleGraph A) (G : SimpleGraph V)

/-- A physical exact two-edge subdivision: the internal vertex of an edge is
unique to that edge and is never a branch vertex. -/
structure TwoSubdivision where
  branch : A ↪ V
  mid : Sym2 A → V
  adjLeft : ∀ {a b}, K.Adj a b → G.Adj (branch a) (mid s(a, b))
  adjRight : ∀ {a b}, K.Adj a b → G.Adj (mid s(a, b)) (branch b)
  separate : ∀ {a : A} {e : Sym2 A}, e ∈ K.edgeSet → mid e ≠ branch a
  uniqueMid : ∀ {e e'}, e ∈ K.edgeSet → e' ∈ K.edgeSet → mid e = mid e' → e = e'

namespace TwoSubdivision
variable {K G} (S : TwoSubdivision K G)

def lift {a b : A} : K.Walk a b → G.Walk (S.branch a) (S.branch b)
  | .nil => .nil
  | .cons h p => .cons (S.adjLeft h) (.cons (S.adjRight h) (lift p))

theorem lift_length {a b : A} (p : K.Walk a b) : (S.lift p).length = 2 * p.length := by
  induction p with
  | nil => rfl
  | cons _ p ih => simp [lift, ih]; omega

theorem lift_tail_mem {a b : A} (p : K.Walk a b) (v : V) :
    v ∈ (S.lift p).support.tail ↔
      (∃ x ∈ p.support.tail, S.branch x = v) ∨ (∃ e ∈ p.edges, S.mid e = v) := by
  induction p with
  | nil => simp [lift]
  | @cons a c b h p ih =>
    simp only [lift, Walk.support_cons, List.tail_cons, Walk.edges_cons, List.mem_cons]
    rw [← p.cons_tail_support, ← (S.lift p).cons_tail_support]
    simp only [List.mem_cons, ih]
    constructor
    · rintro (hm | hb | hb' | he)
      · exact Or.inr ⟨_, Or.inl rfl, hm.symm⟩
      · exact Or.inl ⟨_, Or.inl rfl, hb.symm⟩
      · obtain ⟨x, hx, hv⟩ := hb'
        exact Or.inl ⟨x, Or.inr hx, hv⟩
      · obtain ⟨e, he, hv⟩ := he
        exact Or.inr ⟨e, Or.inr he, hv⟩
    · rintro (⟨x, hx, hv⟩ | ⟨e, he, hv⟩)
      · rcases hx with rfl | hx
        · exact Or.inr (Or.inl hv.symm)
        · exact Or.inr (Or.inr (Or.inl ⟨x, hx, hv⟩))
      · rcases he with rfl | he
        · exact Or.inl hv.symm
        · exact Or.inr (Or.inr (Or.inr ⟨e, he, hv⟩))

theorem lift_tail_nodup {a b : A} (p : K.Walk a b)
    (ht : p.support.tail.Nodup) (he : p.edges.Nodup) :
    (S.lift p).support.tail.Nodup := by
  induction p with
  | nil => simp [lift]
  | @cons a c b h p ih =>
    have hEdge : s(a, c) ∈ K.edgeSet := h
    have ht' : (c :: p.support.tail).Nodup := by
      rw [p.cons_tail_support]
      simpa only [Walk.support_cons, List.tail_cons] using ht
    have he' : (s(a, c) :: p.edges).Nodup := by simpa only [Walk.edges_cons] using he
    have hT := List.nodup_cons.mp ht'
    have hE := List.nodup_cons.mp he'
    have hLift := ih hT.2 hE.2
    simp only [lift, Walk.support_cons, List.tail_cons]
    rw [← (S.lift p).cons_tail_support]
    apply List.nodup_cons.mpr
    refine ⟨?_, List.nodup_cons.mpr ⟨?_, hLift⟩⟩
    · intro hm
      rcases List.mem_cons.mp hm with hm | hm
      · exact S.separate hEdge hm
      · rcases (S.lift_tail_mem p _).mp hm with ⟨x, _, hx⟩ | ⟨e, he, hx⟩
        · exact S.separate hEdge hx.symm
        · have heG : e ∈ K.edgeSet := p.edges_subset_edgeSet he
          exact hE.1 ((S.uniqueMid heG hEdge hx) ▸ he)
    · intro hm
      rcases (S.lift_tail_mem p _).mp hm with ⟨x, ht, hx⟩ | ⟨e, he, hx⟩
      · exact hT.1 ((S.branch.injective hx) ▸ ht)
      · exact S.separate (p.edges_subset_edgeSet he) hx

theorem lift_cycle {a : A} (p : K.Walk a a) (hc : p.IsCycle) :
    (S.lift p).IsCycle := by
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_, ?_⟩
  · rw [Walk.isPath_def]
    have hn := S.lift_tail_nodup p hc.support_nodup hc.isTrail.edges_nodup
    rw [Walk.support_tail_of_not_nil _]
    · exact hn
    · intro hn
      have hlen := S.lift_length p
      have hz := Walk.length_eq_zero_iff.mpr hn
      rw [hz] at hlen
      have := hc.three_le_length
      omega
  · rw [S.lift_length]
    have := hc.three_le_length
    omega

theorem lift_dyadic (S : TwoSubdivision K G) {k : Nat} (h : HasSimpleCycleOfLen K (2 ^ k)) :
    HasSimpleCycleOfLen G (2 ^ (k + 1)) := by
  obtain ⟨a, p, hc, hl⟩ := h
  exact ⟨S.branch a, S.lift p, S.lift_cycle p hc, by rw [S.lift_length, hl, pow_succ]; omega⟩

end TwoSubdivision

theorem TwoSubdivision.noDyadic_of_host {A V : Type*} {K : SimpleGraph A} {G : SimpleGraph V}
    (S : TwoSubdivision K G) (hNo : NoDyadic G) : NoDyadic K := by
  rintro ⟨k, hk, a, p, hc, hl⟩
  exact hNo ⟨k + 1, by omega, S.lift_dyadic ⟨a, p, hc, hl⟩⟩

end ExactSubdivision

section Wedge
variable {V : Type*} [DecidableEq V]

abbrev WedgeV (q : V) := Option (Bool × {v : V // v ≠ q})

def wedgeProj (q : V) : WedgeV q → V
  | none => q
  | some p => p.2.val

def wedgeSide (q : V) : WedgeV q → Option Bool
  | none => none
  | some p => some p.1

def wedge (G : SimpleGraph V) (q : V) : SimpleGraph (WedgeV q) where
  Adj x y := G.Adj (wedgeProj q x) (wedgeProj q y) ∧
    (x = none ∨ y = none ∨ wedgeSide q x = wedgeSide q y)
  symm := ⟨fun _ _ ⟨h, h'⟩ => ⟨h.symm, by rcases h' with h' | h' | h' <;> tauto⟩⟩
  loopless := ⟨fun _ h => G.loopless.irrefl _ h.1⟩

def wedgeHom (G : SimpleGraph V) (q : V) : wedge G q →g G :=
  ⟨wedgeProj q, fun h => h.1⟩

theorem wedge_proj_none_iff (q : V) (v : WedgeV q) : wedgeProj q v = q ↔ v = none := by
  cases v with
  | none => simp [wedgeProj]
  | some p => simp [wedgeProj, p.2.property]

theorem wedge_eq_of_proj_side (q : V) {x y : WedgeV q}
    (hp : wedgeProj q x = wedgeProj q y) (hs : wedgeSide q x = wedgeSide q y) : x = y := by
  cases x with
  | none => exact ((wedge_proj_none_iff q y).mp hp.symm).symm
  | some a =>
    cases y with
    | none => exact (wedge_proj_none_iff q (some a)).mp hp
    | some b =>
      congr 1
      exact Prod.ext (Option.some.inj hs) (Subtype.ext hp)

theorem wedge_walk_same_side (G : SimpleGraph V) (q : V) {x y : WedgeV q}
    (p : (wedge G q).Walk x y) (h : none ∉ p.support) :
    ∀ v ∈ p.support, wedgeSide q v = wedgeSide q x := by
  induction p with
  | nil => intro v hv; simp at hv; subst v; rfl
  | @cons a b c e p ih =>
    intro v hv
    have ha : a ≠ none := by intro ha; apply h; simp [ha]
    have hb : b ≠ none := by
      intro hb
      apply h
      exact List.mem_cons_of_mem _ (hb ▸ p.start_mem_support)
    have hp : none ∉ p.support := fun hn => h (by simp [hn])
    have hab : wedgeSide q a = wedgeSide q b := (e.2.resolve_left ha).resolve_left hb
    simp only [Walk.support_cons, List.mem_cons] at hv
    rcases hv with rfl | hv
    · rfl
    · exact (ih hp v hv).trans hab.symm

theorem wedge_path_to_apex (G : SimpleGraph V) (q : V) {x y : WedgeV q}
    (p : (wedge G q).Walk x y) (hy : y = none) (hp : p.IsPath) :
    ∀ v ∈ p.support, v ≠ none → wedgeSide q v = wedgeSide q x := by
  induction p with
  | nil => intro v hv hvn; simp at hv; exact False.elim (hvn (hv.trans hy))
  | @cons a b c e p ih =>
    intro v hv hvn
    have ha : a ≠ none := by
      intro ha
      have hpath := hp.support_nodup
      simp only [Walk.support_cons, List.nodup_cons] at hpath
      exact hpath.1 ((hy.trans ha.symm) ▸ p.end_mem_support)
    simp only [Walk.support_cons, List.mem_cons] at hv
    rcases hv with rfl | hv
    · rfl
    · have hb : b ≠ none := by
        intro hb
        have hnil := hp.of_cons.nil_iff_eq.mpr (hb.trans hy.symm)
        have hvb := p.nil_iff_support_eq.mp hnil
        rw [hvb] at hv
        simp at hv
        exact hvn (hv.trans hb)
      have hab : wedgeSide q a = wedgeSide q b := (e.2.resolve_left ha).resolve_left hb
      exact (ih hy hp.of_cons v hv hvn).trans hab.symm

theorem wedge_cycle_at_apex (G : SimpleGraph V) (q : V)
    (p : (wedge G q).Walk none none) (hc : p.IsCycle) :
    (p.map (wedgeHom G q)).IsCycle := by
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_, by rw [Walk.length_map]; exact hc.three_le_length⟩
  rw [Walk.isPath_def, Walk.support_tail_of_not_nil _]
  · rw [Walk.support_map, ← List.map_tail]
    apply List.Nodup.map_on _ hc.support_nodup
    intro a ha b hb he
    change wedgeProj q a = wedgeProj q b at he
    by_cases ha0 : a = none
    · subst a
      exact ((wedge_proj_none_iff q b).mp he.symm).symm
    · have hb0 : b ≠ none := by
        intro h; subst b; exact ha0 ((wedge_proj_none_iff q a).mp he)
      have ha' : a ∈ p.tail.support := by
        simpa only [p.support_tail_of_not_nil hc.not_nil] using ha
      have hb' : b ∈ p.tail.support := by
        simpa only [p.support_tail_of_not_nil hc.not_nil] using hb
      have h1 := wedge_path_to_apex G q p.tail rfl hc.isPath_tail a ha' ha0
      have h2 := wedge_path_to_apex G q p.tail rfl hc.isPath_tail b hb' hb0
      exact wedge_eq_of_proj_side q he (h1.trans h2.symm)
  · intro hn
    have hz := Walk.length_eq_zero_iff.mpr hn
    rw [Walk.length_map] at hz
    have := hc.three_le_length
    omega

theorem wedge_cycle (G : SimpleGraph V) (q : V) {v : WedgeV q}
    (p : (wedge G q).Walk v v) (hc : p.IsCycle) :
    ∃ v' : V, ∃ p' : G.Walk v' v', p'.IsCycle ∧ p'.length = p.length := by
  classical
  by_cases h : none ∈ p.support
  · let c := p.rotate none h
    have hcyc := hc.rotate h
    exact ⟨(wedgeHom G q) none, c.map (wedgeHom G q),
      wedge_cycle_at_apex G q c hcyc, by rw [Walk.length_map]; simp [c]⟩
  · have hs := wedge_walk_same_side G q p h
    refine ⟨(wedgeHom G q) v, p.map (wedgeHom G q), ?_, Walk.length_map _ _⟩
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    refine ⟨?_, by rw [Walk.length_map]; exact hc.three_le_length⟩
    rw [Walk.isPath_def, Walk.support_tail_of_not_nil _]
    · rw [Walk.support_map, ← List.map_tail]
      apply List.Nodup.map_on _ hc.support_nodup
      intro a ha b hb he
      apply wedge_eq_of_proj_side q he
      exact (hs a (List.mem_of_mem_tail ha)).trans (hs b (List.mem_of_mem_tail hb)).symm
    · intro hn
      have hz := Walk.length_eq_zero_iff.mpr hn
      rw [Walk.length_map] at hz
      have := hc.three_le_length
      omega

section WedgeFinite
variable [Fintype V]

def sideMap (q : V) (s : Bool) (v : V) : WedgeV q :=
  if h : v = q then none else some (s, ⟨v, h⟩)

@[simp] theorem sideMap_proj (q : V) (s : Bool) (v : V) :
    wedgeProj q (sideMap q s v) = v := by
  by_cases h : v = q <;> simp [sideMap, h, wedgeProj]

def sideEmb (q : V) (s : Bool) : V ↪ WedgeV q where
  toFun := sideMap q s
  inj' := by
    intro a b h
    change sideMap q s a = sideMap q s b at h
    exact (sideMap_proj q s a).symm.trans ((congrArg (wedgeProj q) h).trans (sideMap_proj q s b))

@[simp] theorem sideEmb_proj (q : V) (s : Bool) (v : V) :
    wedgeProj q (sideEmb q s v) = v := sideMap_proj q s v

theorem sideEmb_apex (q : V) (s : Bool) : sideEmb q s q = none := by
  change sideMap q s q = none; simp [sideMap]

theorem sideEmb_nonapex (q : V) (s : Bool) (v : {v : V // v ≠ q}) :
    sideEmb q s v.val = some (s, v) := by
  change sideMap q s v.val = some (s, v); simp [sideMap, v.property]

theorem wedge_nonapex_neighbors (G : SimpleGraph V) (q : V) (s : Bool) (v : {v : V // v ≠ q}) :
    (wedge G q).neighborFinset (some (s, v)) = (G.neighborFinset v.val).image (sideEmb q s) := by
  classical
  ext w
  rw [SimpleGraph.mem_neighborFinset, Finset.mem_image]
  constructor
  · intro h
    cases w with
    | none => exact ⟨q, (G.mem_neighborFinset _ _).mpr h.1, sideEmb_apex q s⟩
    | some a =>
      have hs : s = a.1 := Option.some.inj ((h.2.resolve_left (by simp)).resolve_left (by simp))
      exact ⟨a.2.val, (G.mem_neighborFinset _ _).mpr h.1, by rw [sideEmb_nonapex, hs]⟩
  · rintro ⟨a, ha, rfl⟩
    have h := (G.mem_neighborFinset _ _).mp ha
    refine ⟨by change G.Adj v.val (wedgeProj q (sideEmb q s a)); rw [sideEmb_proj]; exact h, ?_⟩
    by_cases he : a = q
    · subst a; exact Or.inr (Or.inl (sideEmb_apex q s))
    · exact Or.inr (Or.inr (by
        change some s = wedgeSide q (sideEmb q s a)
        rw [show sideEmb q s a = some (s, ⟨a, he⟩) from sideEmb_nonapex q s ⟨a, he⟩]
        rfl))

theorem wedge_apex_neighbors (G : SimpleGraph V) (q : V) :
    (wedge G q).neighborFinset none =
      (G.neighborFinset q).image (sideEmb q false) ∪ (G.neighborFinset q).image (sideEmb q true) := by
  classical
  ext w
  rw [SimpleGraph.mem_neighborFinset, Finset.mem_union]
  simp only [Finset.mem_image]
  constructor
  · intro h
    cases w with
    | none => exact False.elim (G.loopless.irrefl _ h.1)
    | some a =>
      cases hs : a.1
      · exact Or.inl ⟨a.2.val, (G.mem_neighborFinset _ _).mpr h.1, by rw [sideEmb_nonapex, ← hs]⟩
      · exact Or.inr ⟨a.2.val, (G.mem_neighborFinset _ _).mpr h.1, by rw [sideEmb_nonapex, ← hs]⟩
  · rintro (⟨a, ha, rfl⟩ | ⟨a, ha, rfl⟩)
    · refine ⟨?_, Or.inl rfl⟩
      change G.Adj q (wedgeProj q (sideEmb q false a))
      rw [sideEmb_proj]
      exact (G.mem_neighborFinset _ _).mp ha
    · refine ⟨?_, Or.inl rfl⟩
      change G.Adj q (wedgeProj q (sideEmb q true a))
      rw [sideEmb_proj]
      exact (G.mem_neighborFinset _ _).mp ha

theorem wedge_apex_neighbor_disjoint (G : SimpleGraph V) (q : V) :
    Disjoint ((G.neighborFinset q).image (sideEmb q false))
      ((G.neighborFinset q).image (sideEmb q true)) := by
  classical
  rw [Finset.disjoint_left]
  intro w hw hW
  obtain ⟨a, ha, he⟩ := Finset.mem_image.mp hw
  obtain ⟨b, hb, hE⟩ := Finset.mem_image.mp hW
  have hn : a ≠ q := (G.ne_of_adj ((G.mem_neighborFinset _ _).mp ha)).symm
  have hn' : b ≠ q := (G.ne_of_adj ((G.mem_neighborFinset _ _).mp hb)).symm
  have hEq : sideEmb q false a = sideEmb q true b := he.trans hE.symm
  have ha' := sideEmb_nonapex q false ⟨a, hn⟩
  have hb' := sideEmb_nonapex q true ⟨b, hn'⟩
  change sideEmb q false a = some (false, ⟨a, hn⟩) at ha'
  change sideEmb q true b = some (true, ⟨b, hn'⟩) at hb'
  rw [ha', hb'] at hEq
  exact Bool.false_ne_true (congrArg Prod.fst (Option.some.inj hEq))

theorem wedge_nonapex_degree (G : SimpleGraph V) (q : V) (s : Bool) (v : {v : V // v ≠ q}) :
    (wedge G q).degree (some (s, v)) = G.degree v.val := by
  classical
  rw [← SimpleGraph.card_neighborFinset_eq_degree, wedge_nonapex_neighbors,
    Finset.card_image_of_injective _ (sideEmb q s).injective,
    SimpleGraph.card_neighborFinset_eq_degree]

theorem wedge_apex_degree (G : SimpleGraph V) (q : V) :
    (wedge G q).degree none = 2 * G.degree q := by
  classical
  rw [← SimpleGraph.card_neighborFinset_eq_degree, wedge_apex_neighbors,
    Finset.card_union_of_disjoint (wedge_apex_neighbor_disjoint G q),
    Finset.card_image_of_injective _ (sideEmb q false).injective,
    Finset.card_image_of_injective _ (sideEmb q true).injective,
    SimpleGraph.card_neighborFinset_eq_degree]
  omega

theorem wedge_card (q : V) : Fintype.card (WedgeV q) = 2 * Fintype.card V - 1 := by
  classical
  have hc : Fintype.card {v : V // v ≠ q} = Fintype.card V - 1 := by
    rw [Fintype.card_subtype_compl (fun v : V => v = q), Fintype.card_subtype_eq]
  haveI : Nonempty V := ⟨q⟩
  have hpos := Fintype.card_pos (α := V)
  rw [Fintype.card_option, Fintype.card_prod, Fintype.card_bool, hc]
  omega

theorem one_defect_wedge (G : SimpleGraph V) (q : V)
    (hq : 2 ≤ G.degree q) (hd : ∀ v, v ≠ q → 3 ≤ G.degree v)
    (hNo : NoDyadic G) :
    ∃ n : Nat, 0 < n ∧ n = 2 * Fintype.card V - 1 ∧ ∃ J : SimpleGraph (Fin n),
      (∀ v, 3 ≤ J.degree v) ∧ NoDyadic J := by
  classical
  let K := wedge G q
  have hK : ∀ v, 3 ≤ K.degree v := by
    intro v
    cases v with
    | none => rw [wedge_apex_degree]; omega
    | some a => rw [wedge_nonapex_degree]; exact hd a.2.val a.2.property
  let e := Fintype.equivFin (WedgeV q)
  let J := K.comap e.symm
  have hIso : J ≃g K := Iso.comap e.symm K
  haveI : Nonempty (WedgeV q) := ⟨none⟩
  refine ⟨Fintype.card (WedgeV q), Fintype.card_pos, wedge_card q, J, ?_, ?_⟩
  · intro v
    rw [← hIso.degree_eq]
    exact hK _
  · rintro ⟨k, hk, v, p, hp, hl⟩
    obtain ⟨a, p', hcyc, hval⟩ := wedge_cycle G q (p.map hIso.toHom) (hp.map hIso.injective)
    exact hNo ⟨k, hk, a, p', hcyc, by rw [hval, Walk.length_map, hl]⟩

end WedgeFinite
end Wedge

section Descent
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem induced_degree_eq (G : SimpleGraph V) (X : Finset V) (v : X) :
    (G.induce (↑X : Set V)).degree v = dIn G X v.val := by
  classical
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  unfold dIn
  apply Finset.card_bij (fun u _ => u.val)
  · intro u hu
    exact Finset.mem_filter.mpr
      ⟨u.property, ((G.induce (↑X : Set V)).mem_neighborFinset _ _).mp hu⟩
  · intro _ _ _ _ he
    exact Subtype.ext he
  · intro u hu
    obtain ⟨hu, ha⟩ := Finset.mem_filter.mp hu
    exact ⟨⟨u, hu⟩, ((G.induce (↑X : Set V)).mem_neighborFinset _ _).mpr ha, rfl⟩

theorem noDyadic_induced (G : SimpleGraph V) (X : Finset V) (h : NoDyadic G) :
    NoDyadic (G.induce (↑X : Set V)) := by
  rintro ⟨k, hk, v, p, hp, hl⟩
  let f : G.induce (↑X : Set V) →g G := ⟨Subtype.val, fun h => h⟩
  exact h ⟨k, hk, v.val, p.map f, hp.map Subtype.val_injective, by rw [Walk.length_map, hl]⟩

theorem no_smaller_on_any_type {A : Type*} [Fintype A] [DecidableEq A]
    {n : Nat} (hMin : NoSmaller n) (hpos : 0 < Fintype.card A) (hsmall : Fintype.card A < n)
    (G : SimpleGraph A) (hNo : NoDyadic G) (hd : ∀ v, 3 ≤ G.degree v) : False := by
  classical
  let e := Fintype.equivFin A
  let J := G.comap e.symm
  have hIso : J ≃g G := Iso.comap e.symm G
  apply hMin _ hpos hsmall J (fun v => by rw [← hIso.degree_eq]; exact hd _)
  rintro ⟨k, hk, v, p, hp, hl⟩
  exact hNo ⟨k, hk, hIso v, p.map hIso.toHom, hp.map hIso.injective, by rw [Walk.length_map, hl]⟩

theorem small_deficit_comparison (G : SimpleGraph V) (X : Finset V)
    (hx : X.Nonempty) (hb : bDef G X ≤ 1) (hNo : NoDyadic G) :
    ∃ n : Nat, 0 < n ∧ n ≤ 2 * X.card - 1 ∧ ∃ J : SimpleGraph (Fin n),
      (∀ v, 3 ≤ J.degree v) ∧ NoDyadic J := by
  classical
  let K := G.induce (↑X : Set V)
  have hKNo : NoDyadic K := noDyadic_induced G X hNo
  have hKcard : Fintype.card X = X.card := Fintype.card_coe X
  have hpos := Finset.card_pos.mpr hx
  have hterm : ∀ v ∈ X, 3 - dIn G X v ≤ 1 := by
    intro v hv
    have hsum : 3 - dIn G X v ≤ ∑ u ∈ X, (3 - dIn G X u) :=
      Finset.single_le_sum (f := fun u => 3 - dIn G X u) (fun _ _ => Nat.zero_le _) hv
    exact hsum.trans hb
  by_cases h3 : ∀ v ∈ X, 3 ≤ dIn G X v
  · let e := Fintype.equivFin X
    let J := K.comap e.symm
    have hIso : J ≃g K := Iso.comap e.symm K
    refine ⟨Fintype.card X, by omega, by omega, J, ?_, ?_⟩
    · intro v
      rw [← hIso.degree_eq, induced_degree_eq]
      exact h3 _ (hIso v).property
    · rintro ⟨k, hk, v, p, hp, hl⟩
      exact hKNo ⟨k, hk, hIso v, p.map hIso.toHom, hp.map hIso.injective, by rw [Walk.length_map, hl]⟩
  · push Not at h3
    obtain ⟨v, hv, hvd⟩ := h3
    let q : X := ⟨v, hv⟩
    have hq : 2 ≤ K.degree q := by
      rw [induced_degree_eq]
      have := hterm v hv
      exact (by change 2 ≤ dIn G X v; omega)
    have hothers : ∀ w : X, w ≠ q → 3 ≤ K.degree w := by
      intro w hw
      rw [induced_degree_eq]
      have hne : w.val ≠ v := fun h => hw (Subtype.ext h)
      have hs := Finset.sum_erase_add (s := X) (f := fun u => 3 - dIn G X u) hv
      have ht := Finset.single_le_sum (s := X.erase v) (f := fun u => 3 - dIn G X u)
        (fun _ _ => Nat.zero_le _) (Finset.mem_erase.mpr ⟨hne, w.property⟩)
      change (∑ u ∈ X, (3 - dIn G X u)) ≤ 1 at hb
      omega
    obtain ⟨n, hn, hsize, J, hJ, hN⟩ := one_defect_wedge K q hq hothers hKNo
    have hKcard' : Fintype.card (↥(↑X : Set V)) = X.card := Fintype.card_coe X
    rw [hKcard'] at hsize
    exact ⟨n, hn, by omega, J, hJ, hN⟩

theorem dIn_erase (G : SimpleGraph V) (X : Finset V) {a : V} (ha : a ∈ X) (v : V) :
    dIn G (X.erase a) v = dIn G X v - (if G.Adj v a then 1 else 0) := by
  classical
  unfold dIn
  have he : (X.erase a).filter (fun x => G.Adj v x) = (X.filter (fun x => G.Adj v x)).erase a := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_erase]
    tauto
  rw [he]
  by_cases h : G.Adj v a
  · rw [Finset.card_erase_of_mem (Finset.mem_filter.mpr ⟨ha, h⟩)]
    simp [h]
  · have hn : a ∉ X.filter (fun x => G.Adj v x) := fun h' => h (Finset.mem_filter.mp h').2
    rw [Finset.erase_eq_of_notMem hn]
    simp [h]

theorem low_term_le_deficit (G : SimpleGraph V) (X : Finset V) {v : V} (hv : v ∈ X) :
    3 - dIn G X v ≤ bDef G X :=
  Finset.single_le_sum (f := fun u => 3 - dIn G X u) (fun _ _ => Nat.zero_le _) hv

theorem leaf_prune_deficit (G : SimpleGraph V) (X : Finset V) {a : V} (ha : a ∈ X)
    (hb : bDef G X ≤ 2) (hda : dIn G X a ≤ 1) :
    (X.erase a).Nonempty ∧ bDef G (X.erase a) ≤ 1 := by
  classical
  have hcharge := low_term_le_deficit G X ha
  have hpos : 0 < dIn G X a := by omega
  obtain ⟨w, hw⟩ := Finset.card_pos.mp hpos
  obtain ⟨hw, hav⟩ := Finset.mem_filter.mp hw
  refine ⟨⟨w, Finset.mem_erase.mpr ⟨hav.ne.symm, hw⟩⟩, ?_⟩
  have hOld : ∑ v ∈ X.erase a, (3 - dIn G X v) = 0 := by
    have hs := Finset.sum_erase_add (s := X) (f := fun v => 3 - dIn G X v) ha
    unfold bDef at hb
    omega
  have hd : ∀ v ∈ X.erase a, 3 ≤ dIn G X v := by
    intro v hv
    have hh := Finset.single_le_sum (s := X.erase a) (f := fun w => 3 - dIn G X w)
      (fun _ _ => Nat.zero_le _) hv
    omega
  have hsum : bDef G (X.erase a) ≤ (∑ v ∈ X.erase a, if G.Adj v a then (1 : Nat) else 0) := by
    unfold bDef
    apply Finset.sum_le_sum
    intro v hv
    rw [dIn_erase G X ha]
    have := hd v hv
    split_ifs <;> omega
  have he : (∑ v ∈ X.erase a, if G.Adj v a then (1 : Nat) else 0) = dIn G X a := by
    have hc : (X.erase a).filter (fun v => G.Adj v a) = X.filter (fun v => G.Adj a v) := by
      ext v
      simp only [Finset.mem_filter, Finset.mem_erase]
      exact ⟨fun ⟨⟨_, hx⟩, hadj⟩ => ⟨hx, hadj.symm⟩,
        fun ⟨hx, hadj⟩ => ⟨⟨hadj.ne.symm, hx⟩, hadj.symm⟩⟩
    unfold dIn
    rw [Finset.sum_boole (R := Nat), hc]
    rfl
  rw [he] at hsum
  exact hsum.trans hda

theorem minimum_two_deficit_classification (G : SimpleGraph V) (X : Finset V)
    (hx : X.Nonempty) (hb : bDef G X ≤ 2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (hsize : 2 * X.card - 1 < Fintype.card V) :
    (∀ v ∈ X, 2 ≤ dIn G X v) ∧ bDef G X = 2 ∧
      (X.filter (fun v => dIn G X v = 2)).card = 2 := by
  classical
  have hmin2 : ∀ v ∈ X, 2 ≤ dIn G X v := by
    intro v hv
    by_contra h
    obtain ⟨hn, hb'⟩ := leaf_prune_deficit G X hv hb (by omega)
    obtain ⟨n, hn0, hnB, J, hJ, hJNo⟩ := small_deficit_comparison G (X.erase v) hn hb' hNo
    have he := Finset.card_erase_of_mem hv
    exact hMin n hn0 (by omega) J hJ hJNo
  have hb2 : bDef G X = 2 := by
    by_contra h
    obtain ⟨n, hn0, hnB, J, hJ, hJNo⟩ := small_deficit_comparison G X hx (by omega) hNo
    exact hMin n hn0 (by omega) J hJ hJNo
  refine ⟨hmin2, hb2, ?_⟩
  have he : bDef G X = (X.filter (fun v => dIn G X v = 2)).card := by
    unfold bDef
    calc _ = ∑ v ∈ X, if dIn G X v = 2 then (1 : Nat) else 0 := by
          apply Finset.sum_congr rfl
          intro v hv
          have := hmin2 v hv
          split_ifs <;> omega
      _ = _ := Finset.sum_boole (R := Nat) _ _
  exact he.symm.trans hb2

end Descent

end Clarence
