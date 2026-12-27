/- Generalization of RA fangtang TheoremC/ResidualFlow.lean, pinned tag eg-large-girth-v1.0, commit 96e26f1f10ba1de172888af933c39a299ab52c5a; replace fixed five gates with a port-count parameter. -/
import TheoremC.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

open SimpleGraph
open scoped Classical

namespace VivianPortFlow
open TheoremC

section ResidualFlow

variable {V : Type*} [DecidableEq V] {portCount : Nat}

/-- Nodes of the split-vertex routing network for 5 seed gates and 5 target gates. -/
inductive FNode (V : Type*) (portCount : Nat)
  | gateS (i : Fin portCount) : FNode V portCount
  | gateT (q : Fin portCount) : FNode V portCount
  | vin (v : V) : FNode V portCount
  | vout (v : V) : FNode V portCount
  deriving DecidableEq

/-- Predicate for non-gate (ordinary split) nodes. -/
def FNode.isOrd : FNode V portCount → Prop
  | .vin _ => True
  | .vout _ => True
  | .gateS _ => False
  | .gateT _ => False

/-- Directed arcs of the split-vertex network. -/
def BaseArc (G : SimpleGraph V) (Ord : Finset V) (S T : Fin portCount → Finset V) :
    FNode V portCount → FNode V portCount → Prop
  | .gateS i, .vin v => v ∈ Ord ∧ ∃ s ∈ S i, G.Adj s v
  | .vin u, .vout v => u = v ∧ u ∈ Ord
  | .vout u, .vin v => u ∈ Ord ∧ v ∈ Ord ∧ G.Adj u v
  | .vout v, .gateT q => v ∈ Ord ∧ ∃ t ∈ T q, G.Adj v t
  | _, _ => False

omit [DecidableEq V] in
/-- `BaseArc` is strictly asymmetric (no pair of nodes has base arcs in both directions). -/
lemma baseArc_asymm {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}
    {x y : FNode V portCount} (h : BaseArc G Ord S T x y) : ¬ BaseArc G Ord S T y x := by
  cases x <;> cases y <;> simp only [BaseArc] at h ⊢
  all_goals first
    | exact id
    | (rintro ⟨_, _, hadj⟩; rcases h with ⟨rfl, _⟩; exact G.loopless.irrefl _ hadj)
    | (rintro ⟨heq, _⟩; subst heq; exact G.loopless.irrefl _ h.2.2)

omit [DecidableEq V] in
lemma baseArc_ne {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}
    {x y : FNode V portCount} (h : BaseArc G Ord S T x y) : x ≠ y := by
  rintro rfl
  exact baseArc_asymm h h

/-- A 0/1 flow in the split-vertex network (no arc can ever exceed capacity 1). -/
structure Flow01 (G : SimpleGraph V) (Ord : Finset V) (S T : Fin portCount → Finset V) where
  arcs : Finset (FNode V portCount × FNode V portCount)
  sub_base : ∀ e ∈ arcs, BaseArc G Ord S T e.1 e.2
  inDeg_le : ∀ x, (arcs.filter (fun e => e.2 = x)).card ≤ 1
  outDeg_le : ∀ x, (arcs.filter (fun e => e.1 = x)).card ≤ 1
  conserve_in : ∀ v ∈ Ord,
    (arcs.filter (fun e => e.2 = .vin v)).card = (arcs.filter (fun e => e.1 = .vin v)).card
  conserve_out : ∀ v ∈ Ord,
    (arcs.filter (fun e => e.2 = .vout v)).card = (arcs.filter (fun e => e.1 = .vout v)).card

namespace Flow01

variable {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount → Finset V}

/-- Empty (zero) flow. -/
def empty : Flow01 G Ord S T where
  arcs := ∅
  sub_base := by simp
  inDeg_le := by simp
  outDeg_le := by simp
  conserve_in := by simp
  conserve_out := by simp

/-- Whether source gate `i` currently carries a unit of flow. -/
def usedS (F : Flow01 G Ord S T) (i : Fin portCount) : Prop :=
  ∃ y, (.gateS i, y) ∈ F.arcs

/-- Whether target gate `q` currently receives a unit of flow. -/
def usedT (F : Flow01 G Ord S T) (q : Fin portCount) : Prop :=
  ∃ x, (x, .gateT q) ∈ F.arcs

/-- Whether ordinary vertex `v` is used by `F` (`(vin v, vout v) ∈ F.arcs`). -/
def usedOrd (F : Flow01 G Ord S T) (v : V) : Prop :=
  (FNode.vin v, FNode.vout v) ∈ F.arcs

/-- Value of `F`: number of active source gates. -/
noncomputable def val (F : Flow01 G Ord S T) : ℕ :=
  (Finset.univ.filter (fun i : Fin portCount => F.usedS i)).card

lemma val_empty : (empty (G := G) (Ord := Ord) (S := S) (T := T)).val = 0 := by
  simp [val, usedS, empty]

/-- Unique outgoing neighbor of a node in `F`, if any. -/
noncomputable def nextNode (F : Flow01 G Ord S T) (x : FNode V portCount) : Option (FNode V portCount) :=
  if h : ∃ y, (x, y) ∈ F.arcs then some (Classical.choose h) else none

lemma nextNode_mem {F : Flow01 G Ord S T} {x y : FNode V portCount} (h : F.nextNode x = some y) :
    (x, y) ∈ F.arcs := by
  unfold nextNode at h
  split_ifs at h with hex
  · cases h; exact Classical.choose_spec hex

lemma nextNode_eq_some {F : Flow01 G Ord S T} {x y : FNode V portCount} (h : (x, y) ∈ F.arcs) :
    F.nextNode x = some y := by
  have hex : ∃ z, (x, z) ∈ F.arcs := ⟨y, h⟩
  unfold nextNode
  simp only [hex, ↓reduceDIte]
  congr 1
  have h1 := Classical.choose_spec hex
  have hle := F.outDeg_le x
  by_contra hne
  have hpair : ({(x, Classical.choose hex), (x, y)} : Finset (FNode V portCount × FNode V portCount)) ⊆
      F.arcs.filter (fun e => e.1 = x) := by
    intro e he
    simp only [Finset.mem_insert, Finset.mem_singleton] at he
    rcases he with rfl | rfl
    · exact Finset.mem_filter.mpr ⟨h1, rfl⟩
    · exact Finset.mem_filter.mpr ⟨h, rfl⟩
  have hcard2 : ({(x, Classical.choose hex), (x, y)} : Finset (FNode V portCount × FNode V portCount)).card = 2 :=
    Finset.card_pair (by intro hc; exact hne (Prod.mk.inj hc).2)
  have := Finset.card_le_card hpair
  omega

lemma in_arc_unique {F : Flow01 G Ord S T} {x₁ x₂ y : FNode V portCount}
    (h1 : (x₁, y) ∈ F.arcs) (h2 : (x₂, y) ∈ F.arcs) : x₁ = x₂ := by
  by_contra hne
  have hpair : ({(x₁, y), (x₂, y)} : Finset (FNode V portCount × FNode V portCount)) ⊆
      F.arcs.filter (fun e => e.2 = y) := by
    intro e he
    simp only [Finset.mem_insert, Finset.mem_singleton] at he
    rcases he with rfl | rfl
    · exact Finset.mem_filter.mpr ⟨h1, rfl⟩
    · exact Finset.mem_filter.mpr ⟨h2, rfl⟩
  have hcard2 : ({(x₁, y), (x₂, y)} : Finset (FNode V portCount × FNode V portCount)).card = 2 :=
    Finset.card_pair (by intro hc; exact hne (Prod.mk.inj hc).1)
  have := le_trans (le_of_eq hcard2.symm) (Finset.card_le_card hpair)
  have := F.inDeg_le y
  omega

lemma out_arc_unique {F : Flow01 G Ord S T} {x y₁ y₂ : FNode V portCount}
    (h1 : (x, y₁) ∈ F.arcs) (h2 : (x, y₂) ∈ F.arcs) : y₁ = y₂ := by
  have e1 := nextNode_eq_some h1
  have e2 := nextNode_eq_some h2
  exact Option.some.inj (e1.symm.trans e2)

lemma no_in_gateS (F : Flow01 G Ord S T) (i : Fin portCount) (x : FNode V portCount) :
    (x, .gateS i) ∉ F.arcs := by
  intro h
  have hb := F.sub_base _ h
  cases x <;> simp [BaseArc] at hb

lemma no_out_gateT (F : Flow01 G Ord S T) (q : Fin portCount) (y : FNode V portCount) :
    (.gateT q, y) ∉ F.arcs := by
  intro h
  have hb := F.sub_base _ h
  cases y <;> simp [BaseArc] at hb

lemma in_vin_iff_usedOrd (F : Flow01 G Ord S T) {v : V} :
    (∃ x, (x, .vin v) ∈ F.arcs) ↔ F.usedOrd v := by
  constructor
  · rintro ⟨x, hx⟩
    have hvOrd : v ∈ Ord := by
      have hb := F.sub_base _ hx
      cases x <;> simp [BaseArc] at hb
      · exact hb.1
      · exact hb.2.1
    have hpos : 0 < (F.arcs.filter (fun e => e.1 = .vin v)).card := by
      rw [← F.conserve_in v hvOrd]
      exact Finset.card_pos.mpr ⟨(x, .vin v), Finset.mem_filter.mpr ⟨hx, rfl⟩⟩
    obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
    rcases Finset.mem_filter.mp he with ⟨heF, he1⟩
    rcases e with ⟨a, b⟩
    dsimp only at he1; subst he1
    have hb := F.sub_base _ heF
    cases b <;> simp [BaseArc] at hb
    rcases hb with ⟨rfl, _⟩
    exact heF
  · intro hused
    have hvOrd : v ∈ Ord := (F.sub_base _ hused).2
    have hpos : 0 < (F.arcs.filter (fun e => e.2 = .vin v)).card := by
      rw [F.conserve_in v hvOrd]
      exact Finset.card_pos.mpr ⟨(.vin v, .vout v), Finset.mem_filter.mpr ⟨hused, rfl⟩⟩
    obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
    rcases Finset.mem_filter.mp he with ⟨heF, he2⟩
    exact ⟨e.1, by rwa [← he2]⟩

lemma out_vout_iff_usedOrd (F : Flow01 G Ord S T) {v : V} :
    (∃ y, (.vout v, y) ∈ F.arcs) ↔ F.usedOrd v := by
  constructor
  · rintro ⟨y, hy⟩
    have hvOrd : v ∈ Ord := by
      have hb := F.sub_base _ hy
      cases y <;> simp [BaseArc] at hb
      · exact hb.1
      · exact hb.1
    have hpos : 0 < (F.arcs.filter (fun e => e.2 = .vout v)).card := by
      rw [F.conserve_out v hvOrd]
      exact Finset.card_pos.mpr ⟨(.vout v, y), Finset.mem_filter.mpr ⟨hy, rfl⟩⟩
    obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
    rcases Finset.mem_filter.mp he with ⟨heF, he2⟩
    rcases e with ⟨a, b⟩
    dsimp only at he2; subst he2
    have hb := F.sub_base _ heF
    cases a <;> simp [BaseArc] at hb
    rcases hb with ⟨rfl, _⟩
    exact heF
  · intro hused
    have hvOrd : v ∈ Ord := (F.sub_base _ hused).2
    have hpos : 0 < (F.arcs.filter (fun e => e.1 = .vout v)).card := by
      rw [← F.conserve_out v hvOrd]
      exact Finset.card_pos.mpr ⟨(.vin v, .vout v), Finset.mem_filter.mpr ⟨hused, rfl⟩⟩
    obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
    rcases Finset.mem_filter.mp he with ⟨heF, he1⟩
    exact ⟨e.2, by rwa [← he1]⟩

/-- Every arc leaving `vin v` must be `(vin v, vout v)`. -/
lemma out_vin_eq_vout (F : Flow01 G Ord S T) {v : V} {y : FNode V portCount} (h : (.vin v, y) ∈ F.arcs) :
    y = .vout v := by
  have hb := F.sub_base _ h
  cases y <;> simp [BaseArc] at hb
  exact congrArg FNode.vout hb.1.symm

/-- Every arc entering `vout v` must be `(vin v, vout v)`. -/
lemma in_vout_eq_vin (F : Flow01 G Ord S T) {v : V} {x : FNode V portCount} (h : (x, .vout v) ∈ F.arcs) :
    x = .vin v := by
  have hb := F.sub_base _ h
  cases x <;> simp [BaseArc] at hb
  exact congrArg FNode.vin hb.1

/-! ### Residual Arcs, Residual Walks, and Augmentation -/

/-- Residual arc: either a base arc (with internal vertex arc `vin v → vout v` requiring unused
    capacity, while edge/gate arcs are always available forward) of cost 1, or the reversal of
    a flow arc (backward, cost 0). -/
def ResArc (F : Flow01 G Ord S T) (x y : FNode V portCount) : Prop :=
  (BaseArc G Ord S T x y ∧ ∀ v, x = .vin v → y = .vout v → (x, y) ∉ F.arcs) ∨
  (y, x) ∈ F.arcs

/-- Forward cost of a residual arc: 1 for forward base arcs, 0 for backward flow arcs. -/
noncomputable def resCost (_F : Flow01 G Ord S T) (x y : FNode V portCount) : ℕ :=
  if BaseArc G Ord S T x y then 1 else 0

lemma resCost_bwd (F : Flow01 G Ord S T) {x y : FNode V portCount} (h : (y, x) ∈ F.arcs) :
    F.resCost x y = 0 := by
  unfold resCost
  have hnb : ¬ BaseArc G Ord S T x y := baseArc_asymm (F.sub_base _ h)
  simp [hnb]

lemma resCost_fwd (F : Flow01 G Ord S T) {x y : FNode V portCount} (h : BaseArc G Ord S T x y) :
    F.resCost x y = 1 := by
  unfold resCost; simp [h]

/-- Directed walk in the residual network of `F`, keeping only non-gate interior nodes. -/
inductive ResWalk (F : Flow01 G Ord S T) : FNode V portCount → FNode V portCount → Type _
  | nil (x : FNode V portCount) : ResWalk F x x
  | cons {x y z : FNode V portCount} (h : F.ResArc x y) (rest : ResWalk F y z) : ResWalk F x z

def ResWalk.verts {F : Flow01 G Ord S T} : ∀ {x y}, F.ResWalk x y → List (FNode V portCount)
  | x, _, .nil _ => [x]
  | x, _, .cons _ rest => x :: rest.verts

noncomputable def ResWalk.cost {F : Flow01 G Ord S T} : ∀ {x y}, F.ResWalk x y → ℕ
  | _, _, .nil _ => 0
  | x, _, .cons (y := y) _ rest => F.resCost x y + rest.cost

def ResWalk.append {F : Flow01 G Ord S T} :
    ∀ {x y z}, F.ResWalk x y → F.ResWalk y z → F.ResWalk x z
  | _, _, _, .nil _, q => q
  | _, _, _, .cons h r, q => .cons h (r.append q)

lemma ResWalk.cost_append {F : Flow01 G Ord S T} {x y z : FNode V portCount}
    (p : F.ResWalk x y) (q : F.ResWalk y z) :
    (p.append q).cost = p.cost + q.cost := by
  induction p with
  | nil _ => simp [ResWalk.append, ResWalk.cost]
  | cons h r ih => simp [ResWalk.append, ResWalk.cost, ih, add_assoc]

lemma ResWalk.verts_ne_nil {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    p.verts ≠ [] := by
  cases p <;> simp [ResWalk.verts]

lemma ResWalk.start_mem_verts {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    x ∈ p.verts := by
  cases p <;> simp [ResWalk.verts]

lemma ResWalk.end_mem_verts {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    y ∈ p.verts := by
  induction p with
  | nil _ => simp [ResWalk.verts]
  | cons _ r ih => exact List.mem_cons_of_mem _ ih

lemma ResWalk.verts_append_subset {F : Flow01 G Ord S T} {x y z : FNode V portCount}
    (p : F.ResWalk x y) (q : F.ResWalk y z) :
    ∀ w ∈ (p.append q).verts, w ∈ p.verts ∨ w ∈ q.verts := by
  induction p with
  | nil _ => intro w hw; exact Or.inr hw
  | cons _ r ih =>
      intro w hw
      simp only [ResWalk.append, ResWalk.verts, List.mem_cons] at hw ⊢
      rcases hw with rfl | hwr
      · exact Or.inl (Or.inl rfl)
      · rcases ih q w hwr with h1 | h2
        · exact Or.inl (Or.inr h1)
        · exact Or.inr h2

/-- Shorten any residual walk to a simple (vertex-nodup) residual path without increasing cost
    and using only a subset of its original vertices. -/
lemma ResWalk.exists_simple {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    ∃ q : F.ResWalk x y,
      q.verts.Nodup ∧ q.cost ≤ p.cost ∧ ∀ w ∈ q.verts, w ∈ p.verts := by
  induction p with
  | nil x => exact ⟨.nil x, List.nodup_singleton x, le_refl 0, fun _ h => h⟩
  | @cons a b c hab rest ih =>
      rcases ih with ⟨q, hq_nd, hq_cost, hq_sub⟩
      by_cases ha : a ∈ q.verts
      · -- Drop prefix of `q` up to `a`!
        suffices ∀ {u v : FNode V portCount} (r : F.ResWalk u v), r.verts.Nodup → a ∈ r.verts →
            ∃ s : F.ResWalk a v, s.verts.Nodup ∧ s.cost ≤ r.cost ∧ ∀ w ∈ s.verts, w ∈ r.verts by
          rcases this q hq_nd ha with ⟨s, hs_nd, hs_cost, hs_sub⟩
          refine ⟨s, hs_nd, by simp only [ResWalk.cost]; omega, ?_⟩
          intro w hw
          exact List.mem_cons_of_mem _ (hq_sub w (hs_sub w hw))
        intro u v r
        induction r with
        | nil u =>
            intro _ hmem
            simp only [ResWalk.verts, List.mem_singleton] at hmem
            subst hmem
            exact ⟨.nil _, List.nodup_singleton _, le_refl 0, fun _ h => h⟩
        | @cons u₁ u₂ v h1 r1 ihr =>
            intro hnd hmem
            simp only [ResWalk.verts, List.mem_cons] at hmem
            rcases hmem with rfl | hmem'
            · exact ⟨.cons h1 r1, hnd, le_refl _, fun _ h => h⟩
            · simp only [ResWalk.verts, List.nodup_cons] at hnd
              rcases ihr hnd.2 hmem' with ⟨s, hs_nd, hs_cost, hs_sub⟩
              refine ⟨s, hs_nd, by simp only [ResWalk.cost]; omega, ?_⟩
              intro w hw
              exact List.mem_cons_of_mem _ (hs_sub w hw)
      · refine ⟨.cons hab q, List.nodup_cons.mpr ⟨ha, hq_nd⟩,
          by simp only [ResWalk.cost]; omega, ?_⟩
        intro w hw
        simp only [ResWalk.verts, List.mem_cons] at hw ⊢
        rcases hw with rfl | hwq
        · exact Or.inl rfl
        · exact Or.inr (hq_sub w hwq)

/-- Forward arcs traversed by a residual walk. -/
noncomputable def ResWalk.fwdArcs {F : Flow01 G Ord S T} :
    ∀ {x y}, F.ResWalk x y → Finset (FNode V portCount × FNode V portCount)
  | _, _, .nil _ => ∅
  | x, _, .cons (y := y) _ rest =>
      if BaseArc G Ord S T x y then insert (x, y) rest.fwdArcs else rest.fwdArcs

/-- Backward arcs (reversed flow arcs) cancelled by a residual walk. -/
noncomputable def ResWalk.bwdArcs {F : Flow01 G Ord S T} :
    ∀ {x y}, F.ResWalk x y → Finset (FNode V portCount × FNode V portCount)
  | _, _, .nil _ => ∅
  | x, _, .cons (y := y) _ rest =>
      if BaseArc G Ord S T x y then rest.bwdArcs else insert (y, x) rest.bwdArcs

lemma ResWalk.fwdArcs_card_le_cost {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    p.fwdArcs.card ≤ p.cost := by
  induction p with
  | nil _ => simp [ResWalk.fwdArcs, ResWalk.cost]
  | @cons a b c hab rest ih =>
      simp only [ResWalk.fwdArcs, ResWalk.cost]
      by_cases hb : BaseArc G Ord S T a b
      · rw [F.resCost_fwd hb]; simp only [hb, ↓reduceIte]
        have := Finset.card_insert_le (a, b) rest.fwdArcs; omega
      · have hba : (b, a) ∈ F.arcs := hab.resolve_left (fun h => hb h.1)
        rw [F.resCost_bwd hba]; simp only [hb, ↓reduceIte]; omega

lemma ResWalk.fwdArcs_spec {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    ∀ e ∈ p.fwdArcs, BaseArc G Ord S T e.1 e.2 ∧ e.1 ∈ p.verts ∧ e.2 ∈ p.verts := by
  induction p with
  | nil _ => simp [ResWalk.fwdArcs]
  | @cons a b c hab rest ih =>
      intro e he
      simp only [ResWalk.fwdArcs] at he
      by_cases hb : BaseArc G Ord S T a b
      · simp only [hb, ↓reduceIte, Finset.mem_insert] at he
        rcases he with rfl | her
        · exact ⟨hb, by simp [ResWalk.verts], List.mem_cons_of_mem _ rest.start_mem_verts⟩
        · rcases ih e her with ⟨h1, h3, h4⟩
          exact ⟨h1, List.mem_cons_of_mem _ h3, List.mem_cons_of_mem _ h4⟩
      · simp only [hb, ↓reduceIte] at he
        rcases ih e he with ⟨h1, h3, h4⟩
        exact ⟨h1, List.mem_cons_of_mem _ h3, List.mem_cons_of_mem _ h4⟩

/-- Key 4-line theorem: a simple (vertex-nodup) residual path starting from an unused source gate
    NEVER traverses an arc already in `F.arcs` forward! -/
lemma ResWalk.simple_fwdArcs_disj_F {F : Flow01 G Ord S T}
    {i₀ : Fin portCount} (hi₀ : ¬ F.usedS i₀) {y : FNode V portCount}
    (p : F.ResWalk (.gateS i₀) y) (hp_nd : p.verts.Nodup) :
    Disjoint F.arcs p.fwdArcs := by
  -- Generalize with optional predecessor `prev` of the start node `u` (none at `gateS i₀`,
  -- or `some z` with `ResArc z u` and `z ∉ r.verts` after stepping past `z`).
  suffices ∀ {u y : FNode V portCount} (r : F.ResWalk u y), r.verts.Nodup →
      (u = .gateS i₀ ∨ ∃ z, F.ResArc z u ∧ z ∉ r.verts) →
      ∀ e ∈ r.fwdArcs, e ∉ F.arcs by
    rw [Finset.disjoint_left]
    intro e heF heFwd
    exact this p hp_nd (Or.inl rfl) e heFwd heF
  intro u y r
  induction r with
  | nil _ => intro _ _ e he; simp [ResWalk.fwdArcs] at he
  | @cons a b c hab rest ih =>
      intro hnd hprev e he heF
      simp only [ResWalk.verts, List.nodup_cons] at hnd
      simp only [ResWalk.fwdArcs] at he
      by_cases hb : BaseArc G Ord S T a b
      · simp only [hb, ↓reduceIte, Finset.mem_insert] at he
        rcases he with rfl | her
        · -- Step `(a, b)` is forward AND `(a, b) ∈ F.arcs`! Derive contradiction in all 4 cases:
          rcases hprev with rfl | ⟨z, hza, hz_not⟩
          · exact hi₀ ⟨b, heF⟩
          · -- Show `ResArc z a` cannot be forward, hence `(a, z) ∈ F.arcs`, forcing `z = b ∈ rest.verts`!
            have haz : (a, z) ∈ F.arcs := by
              rcases hza with ⟨hzb, hcap⟩ | haz
              · exfalso
                cases a with
                | gateS j => cases z <;> simp [BaseArc] at hzb
                | gateT q => exact F.no_out_gateT q b heF
                | vin v =>
                    have hbe : b = .vout v := F.out_vin_eq_vout heF
                    subst hbe
                    rcases hab with ⟨_, hcap_ab⟩ | hba
                    · exact hcap_ab v rfl rfl heF
                    · exact baseArc_asymm hb (F.sub_base _ hba)
                | vout v =>
                    cases z with
                    | vin u =>
                        rcases hzb with ⟨rfl, _⟩
                        exact hcap u rfl rfl ((F.out_vout_iff_usedOrd).mp ⟨b, heF⟩)
                    | _ => simp [BaseArc] at hzb
              · exact haz
            have hzb : z = b := F.out_arc_unique haz heF
            exact hz_not (List.mem_cons_of_mem _ (hzb ▸ rest.start_mem_verts))
        · exact ih hnd.2 (Or.inr ⟨a, hab, hnd.1⟩) e her heF
      · simp only [hb, ↓reduceIte] at he
        exact ih hnd.2 (Or.inr ⟨a, hab, hnd.1⟩) e he heF

lemma ResWalk.bwdArcs_spec {F : Flow01 G Ord S T} {x y : FNode V portCount} (p : F.ResWalk x y) :
    ∀ e ∈ p.bwdArcs, e ∈ F.arcs ∧ e.1 ∈ p.verts ∧ e.2 ∈ p.verts := by
  induction p with
  | nil _ => simp [ResWalk.bwdArcs]
  | @cons a b c hab rest ih =>
      intro e he
      simp only [ResWalk.bwdArcs] at he
      by_cases hb : BaseArc G Ord S T a b
      · simp only [hb, ↓reduceIte] at he
        rcases ih e he with ⟨h1, h2, h3⟩
        exact ⟨h1, List.mem_cons_of_mem _ h2, List.mem_cons_of_mem _ h3⟩
      · simp only [hb, ↓reduceIte, Finset.mem_insert] at he
        rcases he with rfl | her
        · have hba : (b, a) ∈ F.arcs := hab.resolve_left (fun h => hb h.1)
          exact ⟨hba, List.mem_cons_of_mem _ rest.start_mem_verts, by simp [ResWalk.verts]⟩
        · rcases ih e her with ⟨h1, h2, h3⟩
          exact ⟨h1, List.mem_cons_of_mem _ h2, List.mem_cons_of_mem _ h3⟩

/-- Signed degree-delta bookkeeping for a single step `a → b` along a simple augmenting path:
    proves exact `(inDeg, outDeg)` preservation and `≤ 1` capacity bounds for `F' = (F \ bwd) ∪ fwd`. -/
private lemma augment_step_degrees (F : Flow01 G Ord S T)
    {i₀ q₀ : Fin portCount} (hi₀ : ¬ F.usedS i₀) (hq₀ : ¬ F.usedT q₀)
    (p : F.ResWalk (.gateS i₀) (.gateT q₀))
    (hp_nd : p.verts.Nodup) :
    let F' : Finset (FNode V portCount × FNode V portCount) := (F.arcs \ p.bwdArcs) ∪ p.fwdArcs
    (∀ x, (F'.filter (fun e => e.2 = x)).card ≤ 1) ∧
    (∀ x, (F'.filter (fun e => e.1 = x)).card ≤ 1) ∧
    (∀ v ∈ Ord, (F'.filter (fun e => e.2 = .vin v)).card = (F'.filter (fun e => e.1 = .vin v)).card) ∧
    (∀ v ∈ Ord, (F'.filter (fun e => e.2 = .vout v)).card = (F'.filter (fun e => e.1 = .vout v)).card) ∧
    (∃ y, (.gateS i₀, y) ∈ F') ∧
    (∀ i : Fin portCount, i ≠ i₀ → ((∃ y, (.gateS i, y) ∈ F') ↔ F.usedS i)) := by
  intro F'
  have hfwd_disj_F : Disjoint F.arcs p.fwdArcs := p.simple_fwdArcs_disj_F hi₀ hp_nd
  have hbwd_sub_F : p.bwdArcs ⊆ F.arcs := fun e he => (p.bwdArcs_spec e he).1
  have hdisj_parts : Disjoint (F.arcs \ p.bwdArcs) p.fwdArcs :=
    Disjoint.mono_left Finset.sdiff_subset hfwd_disj_F
  -- Exact local characterization of arcs in `p.fwdArcs` and `p.bwdArcs` incident to any node `z`:
  -- Helper: on any nodup `ResWalk r : ResWalk u v`, count `fwd` and `bwd` entering/leaving `z`.
  have hlocal : ∀ {u v : FNode V portCount} (r : F.ResWalk u v), r.verts.Nodup →
      ∀ z : FNode V portCount,
        let fi := (r.fwdArcs.filter (fun e => e.2 = z)).card
        let fo := (r.fwdArcs.filter (fun e => e.1 = z)).card
        let bi := (r.bwdArcs.filter (fun e => e.2 = z)).card
        let bo := (r.bwdArcs.filter (fun e => e.1 = z)).card
        (z ∉ r.verts → fi = 0 ∧ fo = 0 ∧ bi = 0 ∧ bo = 0) ∧
        (z = u → z ≠ v → fi = 0 ∧ bo = 0 ∧ fo + bi = 1) ∧
        (z = v → z ≠ u → fo = 0 ∧ bi = 0 ∧ fi + bo = 1) ∧
        (z ∈ r.verts → z ≠ u → z ≠ v →
          fi ≤ 1 ∧ fo ≤ 1 ∧ bi ≤ 1 ∧ bo ≤ 1 ∧ fi + bo = 1 ∧ fo + bi = 1) := by
    intro u v r
    induction r with
    | nil x =>
        intro _ z
        refine ⟨fun _ => by simp [ResWalk.fwdArcs, ResWalk.bwdArcs],
          fun h1 h2 => absurd h1 h2,
          fun h1 h2 => absurd h1 h2,
          fun hz h1 _ => absurd (List.mem_singleton.mp hz) h1⟩
    | @cons a b c hab rest ih =>
        intro hnd z
        simp only [ResWalk.verts, List.nodup_cons] at hnd
        have ha_not : a ∉ rest.verts := hnd.1
        have hrest := ih hnd.2 z
        have hab_ne : a ≠ b := fun heq => ha_not (heq ▸ rest.start_mem_verts)
        have hac_ne : a ≠ c := fun heq => ha_not (heq ▸ rest.end_mem_verts)
        -- Step arc `(a, b)` is disjoint from `rest.fwdArcs` and `rest.bwdArcs` because `a ∉ rest.verts`!
        have hab_not_fwd : (a, b) ∉ rest.fwdArcs := fun h => ha_not (rest.fwdArcs_spec _ h).2.1
        have hba_not_bwd : (b, a) ∉ rest.bwdArcs := fun h => ha_not (rest.bwdArcs_spec _ h).2.2
        have hfi_eq : ((ResWalk.cons hab rest).fwdArcs.filter (fun e => e.2 = z)).card =
            (rest.fwdArcs.filter (fun e => e.2 = z)).card +
              if BaseArc G Ord S T a b ∧ b = z then 1 else 0 := by
          simp only [ResWalk.fwdArcs]
          by_cases hb : BaseArc G Ord S T a b
          · simp only [hb, ↓reduceIte, true_and, Finset.filter_insert]
            by_cases hbz : b = z
            · subst hbz; simp only [↓reduceIte]
              rw [Finset.card_insert_of_notMem (fun h => hab_not_fwd (Finset.mem_filter.mp h).1)]
            · simp only [hbz, ↓reduceIte, add_zero]
          · simp only [hb, ↓reduceIte, false_and, add_zero]
        have hfo_eq : ((ResWalk.cons hab rest).fwdArcs.filter (fun e => e.1 = z)).card =
            (rest.fwdArcs.filter (fun e => e.1 = z)).card +
              if BaseArc G Ord S T a b ∧ a = z then 1 else 0 := by
          simp only [ResWalk.fwdArcs]
          by_cases hb : BaseArc G Ord S T a b
          · simp only [hb, ↓reduceIte, true_and, Finset.filter_insert]
            by_cases haz : a = z
            · subst haz; simp only [↓reduceIte]
              rw [Finset.card_insert_of_notMem (fun h => hab_not_fwd (Finset.mem_filter.mp h).1)]
            · simp only [haz, ↓reduceIte, add_zero]
          · simp only [hb, ↓reduceIte, false_and, add_zero]
        have hbi_eq : ((ResWalk.cons hab rest).bwdArcs.filter (fun e => e.2 = z)).card =
            (rest.bwdArcs.filter (fun e => e.2 = z)).card +
              if ¬ BaseArc G Ord S T a b ∧ a = z then 1 else 0 := by
          simp only [ResWalk.bwdArcs]
          by_cases hb : BaseArc G Ord S T a b
          · simp only [hb, ↓reduceIte, not_true_eq_false, false_and, add_zero]
          · simp only [hb, ↓reduceIte, not_false_eq_true, true_and, Finset.filter_insert]
            by_cases haz : a = z
            · subst haz; simp only [↓reduceIte]
              rw [Finset.card_insert_of_notMem (fun h => hba_not_bwd (Finset.mem_filter.mp h).1)]
            · simp only [haz, ↓reduceIte, add_zero]
        have hbo_eq : ((ResWalk.cons hab rest).bwdArcs.filter (fun e => e.1 = z)).card =
            (rest.bwdArcs.filter (fun e => e.1 = z)).card +
              if ¬ BaseArc G Ord S T a b ∧ b = z then 1 else 0 := by
          simp only [ResWalk.bwdArcs]
          by_cases hb : BaseArc G Ord S T a b
          · simp only [hb, ↓reduceIte, not_true_eq_false, false_and, add_zero]
          · simp only [hb, ↓reduceIte, not_false_eq_true, true_and, Finset.filter_insert]
            by_cases hbz : b = z
            · subst hbz; simp only [↓reduceIte]
              rw [Finset.card_insert_of_notMem (fun h => hba_not_bwd (Finset.mem_filter.mp h).1)]
            · simp only [hbz, ↓reduceIte, add_zero]
        dsimp only at hrest ⊢
        rw [hfi_eq, hfo_eq, hbi_eq, hbo_eq]
        refine ⟨?_, ?_, ?_, ?_⟩
        · intro hnot
          simp only [ResWalk.verts, List.mem_cons, not_or] at hnot
          rcases hrest.1 hnot.2 with ⟨h1, h2, h3, h4⟩
          have hbz : b ≠ z := fun h => hnot.2 (h ▸ rest.start_mem_verts)
          simp [h1, h2, h3, h4, Ne.symm hnot.1, hbz]
        · intro hza _
          subst hza
          rcases hrest.1 ha_not with ⟨h1, h2, h3, h4⟩
          by_cases hb : BaseArc G Ord S T z b <;> simp [h1, h2, h3, h4, hb, Ne.symm hab_ne]
        · intro hzc hza
          subst hzc
          by_cases hbc : b = z
          · subst hbc
            cases rest with
            | nil _ =>
                by_cases hb : BaseArc G Ord S T a b <;>
                  simp [ResWalk.fwdArcs, ResWalk.bwdArcs, hb, Ne.symm hza]
            | cons _ r' =>
                exfalso; simp only [ResWalk.verts, List.nodup_cons] at hnd
                exact hnd.2.1 r'.end_mem_verts
          · rcases hrest.2.2.1 rfl (Ne.symm hbc) with ⟨h1, h2, h3⟩
            by_cases hb : BaseArc G Ord S T a b <;>
              simp [h1, h2, hb, Ne.symm hza, hbc] <;> omega
        · intro hz hza hzc
          simp only [ResWalk.verts, List.mem_cons] at hz
          have hz_rest : z ∈ rest.verts := hz.resolve_left hza
          by_cases hzb : z = b
          · subst hzb
            rcases hrest.2.1 rfl hzc with ⟨h1, h2, h3⟩
            by_cases hb : BaseArc G Ord S T a z <;>
              simp [h1, h2, hb, Ne.symm hza] <;> omega
          · rcases hrest.2.2.2 hz_rest hzb hzc with ⟨h1, h2, h3, h4, h5, h6⟩
            by_cases hb : BaseArc G Ord S T a b <;>
              simp [h1, h2, h3, h4, hb, Ne.symm hza, Ne.symm hzb] <;> omega
  -- Helper expressing `F'` filtered in/out degrees via `F`, `bwd`, `fwd`:
  have hdeg_in : ∀ x, (F'.filter (fun e => e.2 = x)).card + (p.bwdArcs.filter (fun e => e.2 = x)).card =
      (F.arcs.filter (fun e => e.2 = x)).card + (p.fwdArcs.filter (fun e => e.2 = x)).card := by
    intro x
    have hf : F'.filter (fun e => e.2 = x) =
        ((F.arcs.filter (fun e => e.2 = x)) \ (p.bwdArcs.filter (fun e => e.2 = x))) ∪
        (p.fwdArcs.filter (fun e => e.2 = x)) := by
      ext e; simp [F', Finset.mem_union, Finset.mem_sdiff, Finset.mem_filter]; tauto
    have hd : Disjoint ((F.arcs.filter (fun e => e.2 = x)) \ (p.bwdArcs.filter (fun e => e.2 = x)))
        (p.fwdArcs.filter (fun e => e.2 = x)) :=
      Disjoint.mono (Finset.Subset.trans Finset.sdiff_subset (Finset.filter_subset _ _))
        (Finset.filter_subset _ _) hfwd_disj_F
    have hsub : p.bwdArcs.filter (fun e => e.2 = x) ⊆ F.arcs.filter (fun e => e.2 = x) :=
      Finset.filter_subset_filter _ hbwd_sub_F
    rw [hf, Finset.card_union_of_disjoint hd, Finset.card_sdiff_of_subset hsub]
    have hle := Finset.card_le_card hsub
    omega
  have hdeg_out : ∀ x, (F'.filter (fun e => e.1 = x)).card + (p.bwdArcs.filter (fun e => e.1 = x)).card =
      (F.arcs.filter (fun e => e.1 = x)).card + (p.fwdArcs.filter (fun e => e.1 = x)).card := by
    intro x
    have hf : F'.filter (fun e => e.1 = x) =
        ((F.arcs.filter (fun e => e.1 = x)) \ (p.bwdArcs.filter (fun e => e.1 = x))) ∪
        (p.fwdArcs.filter (fun e => e.1 = x)) := by
      ext e; simp [F', Finset.mem_union, Finset.mem_sdiff, Finset.mem_filter]; tauto
    have hd : Disjoint ((F.arcs.filter (fun e => e.1 = x)) \ (p.bwdArcs.filter (fun e => e.1 = x)))
        (p.fwdArcs.filter (fun e => e.1 = x)) :=
      Disjoint.mono (Finset.Subset.trans Finset.sdiff_subset (Finset.filter_subset _ _))
        (Finset.filter_subset _ _) hfwd_disj_F
    have hsub : p.bwdArcs.filter (fun e => e.1 = x) ⊆ F.arcs.filter (fun e => e.1 = x) :=
      Finset.filter_subset_filter _ hbwd_sub_F
    rw [hf, Finset.card_union_of_disjoint hd, Finset.card_sdiff_of_subset hsub]
    have hle := Finset.card_le_card hsub
    omega
  have hloc := hlocal p hp_nd
  have hST_ne : (FNode.gateS i₀ : FNode V portCount) ≠ .gateT q₀ := by intro h; cases h
  -- Note: no `gateS i` ever has incoming arcs, no `gateT q` ever has outgoing arcs!
  have hno_in_S : ∀ i, (F.arcs.filter (fun e => e.2 = .gateS i)).card = 0 ∧
      (p.fwdArcs.filter (fun e => e.2 = .gateS i)).card = 0 ∧
      (p.bwdArcs.filter (fun e => e.2 = .gateS i)).card = 0 := by
    intro i
    refine ⟨Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h2 =>
        F.no_in_gateS i e.1 (by rwa [← h2])),
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h2 => by
        have hb := (p.fwdArcs_spec e he).1; rw [h2] at hb; cases e.1 <;> simp [BaseArc] at hb),
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h2 =>
        F.no_in_gateS i e.1 (by rw [← h2]; exact hbwd_sub_F he))⟩
  have hno_out_T : ∀ q, (F.arcs.filter (fun e => e.1 = .gateT q)).card = 0 ∧
      (p.fwdArcs.filter (fun e => e.1 = .gateT q)).card = 0 ∧
      (p.bwdArcs.filter (fun e => e.1 = .gateT q)).card = 0 := by
    intro q
    refine ⟨Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h1 =>
        F.no_out_gateT q e.2 (by rwa [← h1])),
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h1 => by
        have hb := (p.fwdArcs_spec e he).1; rw [h1] at hb; cases e.2 <;> simp [BaseArc] at hb),
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h1 =>
        F.no_out_gateT q e.2 (by rw [← h1]; exact hbwd_sub_F he))⟩
  -- Key capacity lemma: if `fo = 1` at `vin v`, then `F` has `outDeg (vin v) = 0` (since the unique
  -- base arc `(vin v, vout v)` is in `p.fwdArcs`, hence NOT in `F.arcs`!).
  have hvin_fwd_out : ∀ v, 1 ≤ (p.fwdArcs.filter (fun e => e.1 = .vin v)).card →
      (F.arcs.filter (fun e => e.1 = .vin v)).card = 0 ∧
      (F.arcs.filter (fun e => e.2 = .vin v)).card = 0 := by
    intro v hpos
    obtain ⟨e, he⟩ := Finset.card_pos.mp (by omega : 0 < (p.fwdArcs.filter (fun e => e.1 = .vin v)).card)
    rcases Finset.mem_filter.mp he with ⟨hefwd, he1⟩
    rcases e with ⟨a, b⟩; dsimp only at he1; subst he1
    have hsp := p.fwdArcs_spec _ hefwd
    have hb : b = .vout v ∧ v ∈ Ord := by
      have := hsp.1; cases b <;> simp [BaseArc] at this; exact ⟨congrArg FNode.vout this.1.symm, this.2⟩
    have hnotUsed : ¬ F.usedOrd v := by
      unfold usedOrd; rw [← hb.1]; exact Finset.disjoint_right.mp hfwd_disj_F hefwd
    have h1 : (F.arcs.filter (fun e => e.1 = .vin v)).card = 0 :=
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e' he' h1' => by
        rcases e' with ⟨a', b'⟩; dsimp only at h1'; subst h1'
        have := F.out_vin_eq_vout he'; subst this; exact hnotUsed he')
    have h2 : (F.arcs.filter (fun e => e.2 = .vin v)).card = 0 := by
      rw [F.conserve_in v hb.2]; exact h1
    exact ⟨h1, h2⟩
  have hvout_fwd_in : ∀ v, 1 ≤ (p.fwdArcs.filter (fun e => e.2 = .vout v)).card →
      (F.arcs.filter (fun e => e.2 = .vout v)).card = 0 ∧
      (F.arcs.filter (fun e => e.1 = .vout v)).card = 0 := by
    intro v hpos
    obtain ⟨e, he⟩ := Finset.card_pos.mp (by omega : 0 < (p.fwdArcs.filter (fun e => e.2 = .vout v)).card)
    rcases Finset.mem_filter.mp he with ⟨hefwd, he2⟩
    rcases e with ⟨a, b⟩; dsimp only at he2; subst he2
    have hsp := p.fwdArcs_spec _ hefwd
    have ha : a = .vin v ∧ v ∈ Ord := by
      have := hsp.1; cases a <;> simp [BaseArc] at this; exact ⟨congrArg FNode.vin this.1, this.1 ▸ this.2⟩
    have hnotUsed : ¬ F.usedOrd v := by
      unfold usedOrd; rw [← ha.1]; exact Finset.disjoint_right.mp hfwd_disj_F hefwd
    have h1 : (F.arcs.filter (fun e => e.2 = .vout v)).card = 0 :=
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e' he' h2' => by
        rcases e' with ⟨a', b'⟩; dsimp only at h2'; subst h2'
        have := F.in_vout_eq_vin he'; subst this; exact hnotUsed he')
    have h2 : (F.arcs.filter (fun e => e.1 = .vout v)).card = 0 := by
      rw [← F.conserve_out v ha.2]; exact h1
    exact ⟨h1, h2⟩
  -- For any non-start `gateS i` (`i ≠ i₀`), `gateS i` cannot even be on `p` (since `fi = bi = 0`, contradicting `fi + bo = 1` or `fo + bi = 1`? Wait: `bo` could be 1 if `gateS i` is used, and `fo` could be 1!).
  -- Wait: if `gateS i` (`i ≠ i₀`) IS on `p`, `fi = bi = 0` forces `bo = 1` and `fo = 1`!
  -- Then `inDeg = 0` and `outDeg = 1 - 1 + 1 = 1`, STILL `≤ 1` and STILL `usedS i`!!
  -- Symmetrically for `gateT q` (`q ≠ q₀`): `fo = bo = 0` forces `bi = 1` and `fi = 1`, so `inDeg = 1 - 1 + 1 = 1`!
  -- Now prove all 6 goals cleanly!
  have hmain : ∀ x : FNode V portCount,
      (F'.filter (fun e => e.2 = x)).card ≤ 1 ∧ (F'.filter (fun e => e.1 = x)).card ≤ 1 := by
    intro x
    have hdin := hdeg_in x
    have hdout := hdeg_out x
    have hinF := F.inDeg_le x
    have houtF := F.outDeg_le x
    by_cases hxp : x ∈ p.verts
    · by_cases hxS : x = .gateS i₀
      · subst hxS
        rcases (hloc (.gateS i₀)).2.1 rfl hST_ne with ⟨hfi, hbo, hfobi⟩
        rcases hno_in_S i₀ with ⟨hF0, _, hbi0⟩
        have hFout0 : (F.arcs.filter (fun e => e.1 = .gateS i₀)).card = 0 :=
          Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h1 =>
            hi₀ ⟨e.2, by rwa [← h1]⟩)
        omega
      · by_cases hxT : x = .gateT q₀
        · subst hxT
          rcases (hloc (.gateT q₀)).2.2.1 rfl hST_ne.symm with ⟨hfo, hbi, hfibo⟩
          rcases hno_out_T q₀ with ⟨hF0, _, hbo0⟩
          have hFin0 : (F.arcs.filter (fun e => e.2 = .gateT q₀)).card = 0 :=
            Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun e he h2 =>
              hq₀ ⟨e.1, by rwa [← h2]⟩)
          omega
        · rcases (hloc x).2.2.2 hxp hxS hxT with ⟨hfi1, hfo1, hbi1, hbo1, hfibo, hfobi⟩
          cases x with
          | gateS i =>
              rcases hno_in_S i with ⟨hF0, hfi0, hbi0⟩
              omega
          | gateT q =>
              rcases hno_out_T q with ⟨hF0, hfo0, hbo0⟩
              omega
          | vin v =>
              by_cases hfo0 : (p.fwdArcs.filter (fun e => e.1 = .vin v)).card = 0
              · omega
              · rcases hvin_fwd_out v (by omega) with ⟨hFo0, hFi0⟩
                omega
          | vout v =>
              by_cases hfi0 : (p.fwdArcs.filter (fun e => e.2 = .vout v)).card = 0
              · omega
              · rcases hvout_fwd_in v (by omega) with ⟨hFi0, hFo0⟩
                omega
    · rcases (hloc x).1 hxp with ⟨h1, h2, h3, h4⟩
      omega
  refine ⟨fun x => (hmain x).1, fun x => (hmain x).2, ?_, ?_, ?_, ?_⟩
  · intro v hv
    have hdin := hdeg_in (.vin v)
    have hdout := hdeg_out (.vin v)
    have hcons := F.conserve_in v hv
    by_cases hvp : FNode.vin v ∈ p.verts
    · rcases (hloc (.vin v)).2.2.2 hvp (by intro h; cases h) (by intro h; cases h) with
        ⟨_, _, _, _, hfibo, hfobi⟩
      omega
    · rcases (hloc (.vin v)).1 hvp with ⟨h1, h2, h3, h4⟩
      omega
  · intro v hv
    have hdin := hdeg_in (.vout v)
    have hdout := hdeg_out (.vout v)
    have hcons := F.conserve_out v hv
    by_cases hvp : FNode.vout v ∈ p.verts
    · rcases (hloc (.vout v)).2.2.2 hvp (by intro h; cases h) (by intro h; cases h) with
        ⟨_, _, _, _, hfibo, hfobi⟩
      omega
    · rcases (hloc (.vout v)).1 hvp with ⟨h1, h2, h3, h4⟩
      omega
  · have hdout := hdeg_out (.gateS i₀)
    rcases (hloc (.gateS i₀)).2.1 rfl hST_ne with ⟨_, hbo, hfobi⟩
    rcases hno_in_S i₀ with ⟨_, _, hbi0⟩
    have hpos : 0 < (F'.filter (fun e => e.1 = .gateS i₀)).card := by omega
    obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
    rcases Finset.mem_filter.mp he with ⟨heF', he1⟩
    exact ⟨e.2, by rwa [← he1]⟩
  · intro i hi
    have hneS : (FNode.gateS i : FNode V portCount) ≠ .gateS i₀ := fun h => hi (FNode.gateS.inj h)
    have hneT : (FNode.gateS i : FNode V portCount) ≠ .gateT q₀ := by intro h; cases h
    have hdout := hdeg_out (.gateS i)
    rcases hno_in_S i with ⟨_, hfi0, hbi0⟩
    have hsame : (F'.filter (fun e => e.1 = .gateS i)).card =
        (F.arcs.filter (fun e => e.1 = .gateS i)).card := by
      by_cases hmem : FNode.gateS i ∈ p.verts
      · rcases (hloc (.gateS i)).2.2.2 hmem hneS hneT with ⟨_, _, _, _, hfibo, hfobi⟩
        omega
      · rcases (hloc (.gateS i)).1 hmem with ⟨_, h2, _, h4⟩
        omega
    constructor
    · rintro ⟨y, hy⟩
      have hpos : 0 < (F.arcs.filter (fun e => e.1 = .gateS i)).card := by
        rw [← hsame]; exact Finset.card_pos.mpr ⟨(.gateS i, y), Finset.mem_filter.mpr ⟨hy, rfl⟩⟩
      obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
      rcases Finset.mem_filter.mp he with ⟨heF, he1⟩
      exact ⟨e.2, by rwa [← he1]⟩
    · rintro ⟨y, hy⟩
      have hpos : 0 < (F'.filter (fun e => e.1 = .gateS i)).card := by
        rw [hsame]; exact Finset.card_pos.mpr ⟨(.gateS i, y), Finset.mem_filter.mpr ⟨hy, rfl⟩⟩
      obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
      rcases Finset.mem_filter.mp he with ⟨heF', he1⟩
      exact ⟨e.2, by rwa [← he1]⟩

/-- Augment a 0/1 flow `F` along any residual walk from an unused source gate `i₀` to an unused
    target gate `q₀`, increasing `val` by 1 and `arcs.card` by at most `p.cost`. -/
lemma augment (F : Flow01 G Ord S T)
    {i₀ q₀ : Fin portCount} (hi₀ : ¬ F.usedS i₀) (hq₀ : ¬ F.usedT q₀)
    (p : F.ResWalk (.gateS i₀) (.gateT q₀)) :
    ∃ F' : Flow01 G Ord S T,
      F'.val = F.val + 1 ∧
      F'.arcs.card ≤ F.arcs.card + p.cost := by
  obtain ⟨q, hq_nd, hq_cost, _⟩ := p.exists_simple
  have haug := augment_step_degrees F hi₀ hq₀ q hq_nd
  let arcs' : Finset (FNode V portCount × FNode V portCount) := (F.arcs \ q.bwdArcs) ∪ q.fwdArcs
  let F' : Flow01 G Ord S T := {
    arcs := arcs'
    sub_base := by
      intro e he
      rcases Finset.mem_union.mp he with h1 | h2
      · exact F.sub_base e (Finset.mem_sdiff.mp h1).1
      · exact (q.fwdArcs_spec e h2).1
    inDeg_le := haug.1
    outDeg_le := haug.2.1
    conserve_in := haug.2.2.1
    conserve_out := haug.2.2.2.1
  }
  refine ⟨F', ?_, ?_⟩
  · have hset : Finset.univ.filter (fun i : Fin portCount => F'.usedS i) =
        insert i₀ (Finset.univ.filter (fun i : Fin portCount => F.usedS i)) := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert]
      by_cases hi : i = i₀
      · subst hi
        simp only [true_or, iff_true]
        exact haug.2.2.2.2.1
      · simp only [hi, false_or]
        exact haug.2.2.2.2.2 i hi
    have hnot : i₀ ∉ Finset.univ.filter (fun i : Fin portCount => F.usedS i) := by
      simp [hi₀]
    unfold val
    rw [hset, Finset.card_insert_of_notMem hnot]
  · calc F'.arcs.card ≤ (F.arcs \ q.bwdArcs).card + q.fwdArcs.card := Finset.card_union_le _ _
      _ ≤ F.arcs.card + q.fwdArcs.card := Nat.add_le_add_right (Finset.card_le_card Finset.sdiff_subset) _
      _ ≤ F.arcs.card + q.cost := Nat.add_le_add_left q.fwdArcs_card_le_cost _
      _ ≤ F.arcs.card + p.cost := Nat.add_le_add_left hq_cost _

/-! ### Deterministic Path Decomposition, Cycle Stripping, and Reversal Reachability -/

/-- Follow `nextNode` for up to `fuel` steps from `x`, stopping when `nextNode = none`. -/
noncomputable def traceNodes (F : Flow01 G Ord S T) : ℕ → FNode V portCount → List (FNode V portCount)
  | 0, x => [x]
  | k + 1, x =>
      match F.nextNode x with
      | none => [x]
      | some y => x :: F.traceNodes k y

/-- Arcs traversed along a list of consecutive nodes. -/
def listArcs : List (FNode V portCount) → Finset (FNode V portCount × FNode V portCount)
  | [] => ∅
  | [_] => ∅
  | x :: y :: rest => insert (x, y) (listArcs (y :: rest))

lemma traceNodes_head (F : Flow01 G Ord S T) (k : ℕ) (x : FNode V portCount) :
    (F.traceNodes k x).head? = some x := by
  cases k with
  | zero => rfl
  | succ m =>
      simp only [traceNodes]
      cases F.nextNode x <;> rfl

lemma traceNodes_arcs_sub (F : Flow01 G Ord S T) :
    ∀ k x, listArcs (F.traceNodes k x) ⊆ F.arcs
  | 0, _ => by simp [traceNodes, listArcs]
  | k + 1, x => by
      simp only [traceNodes]
      cases hn : F.nextNode x with
      | none => simp [listArcs]
      | some y =>
          have hxy : (x, y) ∈ F.arcs := F.nextNode_mem hn
          have hih := traceNodes_arcs_sub F k y
          cases ht : F.traceNodes k y with
          | nil =>
              have := traceNodes_head F k y; rw [ht] at this; cases this
          | cons z rest =>
              have hzy : z = y := by
                have := traceNodes_head F k y; rw [ht] at this; exact Option.some.inj this
              subst hzy
              dsimp only
              rw [ht]
              simp only [listArcs]
              exact Finset.insert_subset hxy (ht ▸ hih)

/-- Direct proof that starting from `x` with `inDeg = 0` (no incoming arc in `F`),
    `traceNodes k x` is always `Nodup`! -/
lemma traceNodes_nodup_of_gateS (F : Flow01 G Ord S T) (i : Fin portCount) :
    ∀ k, (F.traceNodes k (.gateS i)).Nodup := by
  -- Prove a stronger statement: for ANY `x` and `k`, if `x` cannot be reached from `x` in `1..k` steps
  -- Wait: simpler! Prove that in `traceNodes k x`, if `x` has `inDeg = 0` then no vertex repeats:
  -- In fact, for ANY `k`, `x`, if `y ∈ (traceNodes k x).tail` then `∃ w, (w, y) ∈ F.arcs` (so `y ≠ gateS i`),
  -- AND by strong induction on `k` using `in_arc_unique`:
  -- Wait: prove simultaneously for all `k` and ALL `x` such that no `w` in `traceNodes`...
  -- Even cleaner! Define `iterNext : ℕ → FNode V portCount → Option (FNode V portCount)` and show `iterNext r (gateS i) = iterNext s (gateS i)` (`r < s`) is impossible by induction on `r`!
  let step : ℕ → FNode V portCount → Option (FNode V portCount) := fun r x =>
    Nat.iterate (fun o => o.bind F.nextNode) r (some x)
  have hstep_succ : ∀ r x, step (r + 1) x = (step r x).bind F.nextNode := fun r x =>
    Function.iterate_succ_apply' _ r (some x)
  have hstep_inj : ∀ r s, r < s → ∀ y, step r (.gateS i) = some y → step s (.gateS i) ≠ some y := by
    intro r
    induction r with
    | zero =>
        intro s hs y hy hsy
        have hy_eq : y = .gateS i := Option.some.inj hy.symm
        subst hy_eq
        obtain ⟨s', rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : s ≠ 0)
        rw [hstep_succ] at hsy
        cases hprev : step s' (.gateS i) with
        | none => rw [hprev] at hsy; cases hsy
        | some w =>
            rw [hprev] at hsy
            exact F.no_in_gateS i w (F.nextNode_mem hsy)
    | succ r ih =>
        intro s hs y hy hsy
        obtain ⟨s', rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : s ≠ 0)
        rw [hstep_succ] at hy hsy
        cases h1 : step r (.gateS i) with
        | none => rw [h1] at hy; cases hy
        | some w₁ =>
            rw [h1] at hy
            cases h2 : step s' (.gateS i) with
            | none => rw [h2] at hsy; cases hsy
            | some w₂ =>
                rw [h2] at hsy
                have hw : w₁ = w₂ := F.in_arc_unique (F.nextNode_mem hy) (F.nextNode_mem hsy)
                exact ih s' (by omega) w₁ h1 (hw ▸ h2)
  -- Relate `traceNodes k x` to `step`: the `j`-th element of `traceNodes k x` is `step j x`!
  have hget : ∀ k x j y, (F.traceNodes k x)[j]? = some y → step j x = some y := by
    intro k
    induction k with
    | zero =>
        intro x j y hj
        cases j with
        | zero => simp [traceNodes] at hj; simp [step, hj]
        | succ _ => simp [traceNodes] at hj
    | succ m ih =>
        intro x j y hj
        cases j with
        | zero =>
            simp only [traceNodes] at hj
            cases hn : F.nextNode x <;> simp [hn] at hj <;> simp [step, hj]
        | succ j' =>
            simp only [traceNodes] at hj
            cases hn : F.nextNode x with
            | none => rw [hn] at hj; simp at hj
            | some z =>
                rw [hn] at hj
                have hrec := ih z j' y (by simpa using hj)
                have hshift : step (j' + 1) x = step j' z := by
                  simp only [step, Function.iterate_succ_apply, Option.bind_some, hn]
                rw [hshift]; exact hrec
  intro k
  rw [List.nodup_iff_injective_getElem]
  intro a b hab
  dsimp only at hab
  by_contra hne
  have ha : step a.1 (.gateS i) = some (F.traceNodes k (.gateS i))[a.1] :=
    hget k (.gateS i) a.1 _ (List.getElem?_eq_getElem a.2)
  have hb : step b.1 (.gateS i) = some (F.traceNodes k (.gateS i))[b.1] :=
    hget k (.gateS i) b.1 _ (List.getElem?_eq_getElem b.2)
  rw [← hab] at hb
  rcases lt_or_gt_of_ne (fun h => hne (Fin.ext h)) with hlt | hgt
  · exact hstep_inj a.1 b.1 hlt _ ha hb
  · exact hstep_inj b.1 a.1 hgt _ hb ha

/-- When `fuel > F.arcs.card`, `traceNodes fuel (gateS i)` terminates at some `gateT q`. -/
lemma traceNodes_ends_at_gateT (F : Flow01 G Ord S T) {i : Fin portCount} (hi : F.usedS i) :
    let l := F.traceNodes (F.arcs.card + 1) (.gateS i)
    l.Nodup ∧ ∃ q : Fin portCount, l.getLast? = some (.gateT q) := by
  set k := F.arcs.card + 1
  set l := F.traceNodes k (.gateS i)
  have hnd : l.Nodup := traceNodes_nodup_of_gateS F i k
  refine ⟨hnd, ?_⟩
  have harcs_len : ∀ (xs : List (FNode V portCount)), xs.Nodup → xs ≠ [] → (listArcs xs).card + 1 = xs.length := by
    intro xs
    induction xs with
    | nil => intro _ h; exact absurd rfl h
    | cons a rest ih =>
        intro hnd' _
        cases rest with
        | nil => simp [listArcs]
        | cons b rest' =>
            simp only [listArcs]
            have hnot : (a, b) ∉ listArcs (b :: rest') := by
              intro hm
              have hfst : ∀ ys : List (FNode V portCount), ∀ e ∈ listArcs ys, e.1 ∈ ys := by
                intro ys
                induction ys with
                | nil => simp [listArcs]
                | cons u tl ihtl =>
                    cases tl with
                    | nil => simp [listArcs]
                    | cons v tl' =>
                        intro e he
                        simp only [listArcs, Finset.mem_insert] at he
                        rcases he with rfl | he'
                        · exact List.mem_cons_self
                        · exact List.mem_cons_of_mem _ (ihtl e he')
              exact (List.nodup_cons.mp hnd').1 (hfst (b :: rest') (a, b) hm)
            rw [Finset.card_insert_of_notMem hnot]
            have := ih (List.nodup_cons.mp hnd').2 (by simp)
            simp only [List.length_cons] at this ⊢
            omega
  have hlen_or_none : ∀ m x, (F.traceNodes m x).length = m + 1 ∨
      ∃ last, (F.traceNodes m x).getLast? = some last ∧ F.nextNode last = none := by
    intro m
    induction m with
    | zero => intro x; left; rfl
    | succ m ih =>
        intro x
        simp only [traceNodes]
        cases hn : F.nextNode x with
        | none => right; exact ⟨x, rfl, hn⟩
        | some y =>
            rcases ih y with h1 | ⟨last, hgl, hln⟩
            · left; simp [h1]
            · right
              refine ⟨last, ?_, hln⟩
              cases hty : F.traceNodes m y with
              | nil => rw [hty] at hgl; cases hgl
              | cons u tl => dsimp only; rw [hty] at hgl ⊢; simpa using hgl
  have hne : l ≠ [] := by
    intro h; have := traceNodes_head F k (.gateS i); change l.head? = _ at this; rw [h] at this; cases this
  have hlast_ex : ∃ last, l.getLast? = some last ∧ F.nextNode last = none := by
    rcases hlen_or_none k (.gateS i) with hlen | hnone
    · exfalso
      have hcard_eq := harcs_len l hnd hne
      have hsub : listArcs l ⊆ F.arcs := traceNodes_arcs_sub F k (.gateS i)
      have hle := Finset.card_le_card hsub
      have hlen' : l.length = k + 1 := hlen
      omega
    · exact hnone
  rcases hlast_ex with ⟨last, hgl_eq, hlast_none⟩
  rcases hi with ⟨y₀, hy₀⟩
  have hnext0 : F.nextNode (.gateS i) = some y₀ := F.nextNode_eq_some hy₀
  have hlen_ge2 : 2 ≤ l.length := by
    dsimp only [l, k]; simp only [traceNodes, hnext0]
    cases hsub : F.traceNodes F.arcs.card y₀ with
    | nil => have := traceNodes_head F F.arcs.card y₀; rw [hsub] at this; cases this
    | cons _ _ => simp
  have hlast_in : ∃ w, (w, last) ∈ F.arcs := by
    have haux : ∀ xs : List (FNode V portCount), 2 ≤ xs.length →
        listArcs xs ⊆ F.arcs → xs.getLast? = some last → ∃ w, (w, last) ∈ F.arcs := by
      intro xs
      induction xs with
      | nil => intro h2; simp at h2
      | cons a rest ih =>
          intro h2 hsub hgl
          cases rest with
          | nil => simp at h2
          | cons b rest' =>
              cases rest' with
              | nil =>
                  have hbl : b = last := Option.some.inj (by simpa using hgl)
                  subst hbl; exact ⟨a, hsub (by simp [listArcs])⟩
              | cons c rest'' =>
                  have hsub' : listArcs (b :: c :: rest'') ⊆ F.arcs :=
                    Finset.Subset.trans (Finset.subset_insert (a, b) _) hsub
                  exact ih (by simp) hsub' (by simpa using hgl)
    exact haux l hlen_ge2 (traceNodes_arcs_sub F k (.gateS i)) hgl_eq
  rcases hlast_in with ⟨w, hw⟩
  cases last with
  | gateS j => exact absurd hw (F.no_in_gateS j w)
  | gateT q => exact ⟨q, hgl_eq⟩
  | vin v =>
      have hused : F.usedOrd v := (F.in_vin_iff_usedOrd).mp ⟨w, hw⟩
      have hnext := F.nextNode_eq_some hused
      rw [hlast_none] at hnext; cases hnext
  | vout v =>
      have hused : F.usedOrd v := by
        have h := F.in_vout_eq_vin hw
        subst h; exact hw
      rcases (F.out_vout_iff_usedOrd).mpr hused with ⟨z, hz⟩
      have hnext := F.nextNode_eq_some hz
      rw [hlast_none] at hnext; cases hnext

/-- Strip all directed cycles from `F`: retain only the arcs lying on the `F.val` vertex-disjoint
    paths starting from active source gates `gateS i`. -/
noncomputable def stripCycles (F : Flow01 G Ord S T) : Flow01 G Ord S T := by
  let activeS : Finset (Fin portCount) := Finset.univ.filter (fun i => F.usedS i)
  let pathOf : Fin portCount → List (FNode V portCount) := fun i => F.traceNodes (F.arcs.card + 1) (.gateS i)
  let kept : Finset (FNode V portCount × FNode V portCount) := activeS.biUnion (fun i => listArcs (pathOf i))
  have hkept_sub : kept ⊆ F.arcs := by
    intro e he
    rcases Finset.mem_biUnion.mp he with ⟨i, _, hei⟩
    exact traceNodes_arcs_sub F (F.arcs.card + 1) (.gateS i) hei
  have hpath_io : ∀ i ∈ activeS, ∀ z : FNode V portCount, z.isOrd →
      ((∃ x, (x, z) ∈ listArcs (pathOf i)) ↔ (∃ y, (z, y) ∈ listArcs (pathOf i))) := by
    intro i hi z hz
    have hi_used : F.usedS i := (Finset.mem_filter.mp hi).2
    rcases traceNodes_ends_at_gateT F hi_used with ⟨_, q, hlast⟩
    have hhead : (pathOf i).head? = some (.gateS i) := traceNodes_head F _ _
    have hne_head : z ≠ .gateS i := by rintro rfl; exact hz
    have hne_last : z ≠ .gateT q := by rintro rfl; exact hz
    have haux : ∀ xs : List (FNode V portCount),
        xs.head? ≠ some z → xs.getLast? ≠ some z →
        ((∃ x, (x, z) ∈ listArcs xs) ↔ z ∈ xs) ∧ ((∃ y, (z, y) ∈ listArcs xs) ↔ z ∈ xs) := by
      intro xs
      induction xs with
      | nil => intro _ _; simp [listArcs]
      | cons a rest ih =>
          intro hhd hlt
          have haz : a ≠ z := fun h => hhd (by simp [h])
          cases rest with
          | nil =>
              simp [listArcs, haz.symm]
          | cons b rest' =>
              have hlt' : (b :: rest').getLast? ≠ some z := by simpa using hlt
              by_cases hbz : b = z
              · subst hbz
                have hne_rest' : rest' ≠ [] := by
                  intro h; subst h; exact hlt' rfl
                cases rest' with
                | nil => exact absurd rfl hne_rest'
                | cons c rest'' =>
                    constructor
                    · constructor
                      · intro _; exact List.mem_cons_of_mem _ List.mem_cons_self
                      · intro _; exact ⟨a, by simp [listArcs]⟩
                    · constructor
                      · intro _; exact List.mem_cons_of_mem _ List.mem_cons_self
                      · intro _; exact ⟨c, by simp [listArcs]⟩
              · have hih := ih (by simp [hbz]) hlt'
                constructor
                · constructor
                  · rintro ⟨x, hx⟩
                    simp only [listArcs, Finset.mem_insert, Prod.mk.injEq] at hx
                    rcases hx with ⟨_, rfl⟩ | hx'
                    · exact absurd rfl hbz
                    · exact List.mem_cons_of_mem _ (hih.1.mp ⟨x, hx'⟩)
                  · intro hm
                    rcases List.mem_cons.mp hm with rfl | hm'
                    · exact absurd rfl haz.symm
                    · rcases hih.1.mpr hm' with ⟨x, hx⟩
                      exact ⟨x, Finset.mem_insert_of_mem hx⟩
                · constructor
                  · rintro ⟨y, hy⟩
                    simp only [listArcs, Finset.mem_insert, Prod.mk.injEq] at hy
                    rcases hy with ⟨rfl, _⟩ | hy'
                    · exact absurd rfl haz
                    · exact List.mem_cons_of_mem _ (hih.2.mp ⟨y, hy'⟩)
                  · intro hm
                    rcases List.mem_cons.mp hm with rfl | hm'
                    · exact absurd rfl haz.symm
                    · rcases hih.2.mpr hm' with ⟨y, hy⟩
                      exact ⟨y, Finset.mem_insert_of_mem hy⟩
    have haux' := haux (pathOf i)
      (by rw [hhead]; intro h; exact hne_head (Option.some.inj h).symm)
      (by rw [hlast]; intro h; exact hne_last (Option.some.inj h).symm)
    exact haux'.1.trans haux'.2.symm
  have hcons_ord : ∀ z : FNode V portCount, z.isOrd →
      (kept.filter (fun e => e.2 = z)).card = (kept.filter (fun e => e.1 = z)).card := by
    intro z hz
    have hin1 : (kept.filter (fun e => e.2 = z)).card ≤ 1 :=
      le_trans (Finset.card_le_card (Finset.filter_subset_filter _ hkept_sub)) (F.inDeg_le z)
    have hout1 : (kept.filter (fun e => e.1 = z)).card ≤ 1 :=
      le_trans (Finset.card_le_card (Finset.filter_subset_filter _ hkept_sub)) (F.outDeg_le z)
    have hiff : 0 < (kept.filter (fun e => e.2 = z)).card ↔ 0 < (kept.filter (fun e => e.1 = z)).card := by
      simp only [Finset.card_pos, Finset.Nonempty, Finset.mem_filter]
      constructor
      · rintro ⟨⟨x, y⟩, hxy, rfl⟩
        rcases Finset.mem_biUnion.mp hxy with ⟨i, hi, hxi⟩
        rcases (hpath_io i hi y hz).mp ⟨x, hxi⟩ with ⟨w, hw⟩
        exact ⟨(y, w), Finset.mem_biUnion.mpr ⟨i, hi, hw⟩, rfl⟩
      · rintro ⟨⟨x, y⟩, hxy, rfl⟩
        rcases Finset.mem_biUnion.mp hxy with ⟨i, hi, hxi⟩
        rcases (hpath_io i hi x hz).mpr ⟨y, hxi⟩ with ⟨w, hw⟩
        exact ⟨(w, x), Finset.mem_biUnion.mpr ⟨i, hi, hw⟩, rfl⟩
    omega
  exact {
    arcs := kept
    sub_base := fun e he => F.sub_base e (hkept_sub he)
    inDeg_le := fun x => le_trans (Finset.card_le_card (Finset.filter_subset_filter _ hkept_sub)) (F.inDeg_le x)
    outDeg_le := fun x => le_trans (Finset.card_le_card (Finset.filter_subset_filter _ hkept_sub)) (F.outDeg_le x)
    conserve_in := fun v _ => hcons_ord (.vin v) trivial
    conserve_out := fun v _ => hcons_ord (.vout v) trivial
  }

lemma stripCycles_arcs_sub (F : Flow01 G Ord S T) : F.stripCycles.arcs ⊆ F.arcs := by
  intro e he
  rcases Finset.mem_biUnion.mp he with ⟨i, _, hei⟩
  exact traceNodes_arcs_sub F (F.arcs.card + 1) (.gateS i) hei

lemma stripCycles_usedS_iff (F : Flow01 G Ord S T) (i : Fin portCount) :
    F.stripCycles.usedS i ↔ F.usedS i := by
  constructor
  · rintro ⟨y, hy⟩; exact ⟨y, F.stripCycles_arcs_sub hy⟩
  · intro hi
    rcases hi with ⟨y, hy⟩
    refine ⟨y, Finset.mem_biUnion.mpr ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ i, ⟨y, hy⟩⟩, ?_⟩⟩
    have hn : F.nextNode (.gateS i) = some y := F.nextNode_eq_some hy
    have htr : F.traceNodes (F.arcs.card + 1) (.gateS i) =
        .gateS i :: F.traceNodes F.arcs.card y := by
      simp [traceNodes, hn]
    dsimp only
    rw [htr]
    cases hs : F.traceNodes F.arcs.card y with
    | nil => have := traceNodes_head F F.arcs.card y; rw [hs] at this; cases this
    | cons z rest =>
        have hz : z = y := by
          have := traceNodes_head F F.arcs.card y; rw [hs] at this; exact Option.some.inj this
        subst hz
        simp [listArcs]

lemma stripCycles_val (F : Flow01 G Ord S T) : F.stripCycles.val = F.val := by
  unfold val
  congr 1
  ext i
  simp [stripCycles_usedS_iff]

lemma stripCycles_card_le (F : Flow01 G Ord S T) : F.stripCycles.arcs.card ≤ F.arcs.card :=
  Finset.card_le_card F.stripCycles_arcs_sub

/-- A cycle-free flow: every arc lies on the deterministic path from some active source gate. -/
def IsCycleFree (F : Flow01 G Ord S T) : Prop :=
  ∀ e ∈ F.arcs, ∃ i : Fin portCount, F.usedS i ∧ e ∈ listArcs (F.traceNodes (F.arcs.card + 1) (.gateS i))

lemma stripCycles_isCycleFree (F : Flow01 G Ord S T) : F.stripCycles.IsCycleFree := by
  intro e he
  rcases Finset.mem_biUnion.mp he with ⟨i, hi, hei⟩
  have hi_used : F.usedS i := (Finset.mem_filter.mp hi).2
  have hi_used' : F.stripCycles.usedS i := (F.stripCycles_usedS_iff i).mpr hi_used
  -- Show `F.stripCycles.traceNodes (card' + 1) (gateS i)` has the exact same list as `F.traceNodes (card + 1) (gateS i)`!
  -- In fact, for every `x ∈ F.traceNodes (F.arcs.card + 1) (gateS i)` with `F.nextNode x = some y`,
  -- `(x, y) ∈ listArcs (F.traceNodes (F.arcs.card + 1) (gateS i)) ⊆ F.stripCycles.arcs`, so `F.stripCycles.nextNode x = some y`!
  -- And at the last node (`gateT q`), both have `nextNode = none`!
  let l := F.traceNodes (F.arcs.card + 1) (.gateS i)
  have hsub_strip : listArcs l ⊆ F.stripCycles.arcs := by
    intro a ha; exact Finset.mem_biUnion.mpr ⟨i, hi, ha⟩
  have hmatch : ∀ m x, listArcs (F.traceNodes m x) ⊆ F.stripCycles.arcs →
      (∀ last, (F.traceNodes m x).getLast? = some last → F.nextNode last = none) →
      ∀ k, (F.traceNodes m x).length ≤ k + 1 →
      F.stripCycles.traceNodes k x = F.traceNodes m x := by
    intro m
    induction m with
    | zero =>
        intro x _ hlast k _
        have hnone' : F.stripCycles.nextNode x = none := by
          unfold nextNode
          have hno : ¬ ∃ y, (x, y) ∈ F.stripCycles.arcs := by
            rintro ⟨y, hy⟩
            have h1 := F.nextNode_eq_some (F.stripCycles_arcs_sub hy)
            have h0 := hlast x rfl
            rw [h0] at h1; cases h1
          simp only [hno, ↓reduceDIte]
        cases k with
        | zero => rfl
        | succ k' => simp [traceNodes, hnone']
    | succ m ih =>
        intro x hsub hlast k hk
        simp only [traceNodes] at hsub hlast hk ⊢
        cases hn : F.nextNode x with
        | none =>
            have hnone' : F.stripCycles.nextNode x = none := by
              unfold nextNode
              have hno : ¬ ∃ y, (x, y) ∈ F.stripCycles.arcs := by
                rintro ⟨y, hy⟩
                have h1 := F.nextNode_eq_some (F.stripCycles_arcs_sub hy)
                rw [hn] at h1; cases h1
              simp only [hno, ↓reduceDIte]
            cases k with
            | zero => simp [traceNodes]
            | succ k' => simp [traceNodes, hnone']
        | some y =>
            simp only [hn] at hsub hlast hk
            have hxy_sub : (x, y) ∈ F.stripCycles.arcs := by
              apply hsub
              cases ht : F.traceNodes m y with
              | nil => have := traceNodes_head F m y; rw [ht] at this; cases this
              | cons z tl =>
                  have hz : z = y := by
                    have := traceNodes_head F m y; rw [ht] at this; exact Option.some.inj this
                  subst hz; simp [listArcs]
            have hn' : F.stripCycles.nextNode x = some y := F.stripCycles.nextNode_eq_some hxy_sub
            have hsub_y : listArcs (F.traceNodes m y) ⊆ F.stripCycles.arcs := by
              intro a ha; apply hsub
              cases ht : F.traceNodes m y with
              | nil => rw [ht] at ha; simp [listArcs] at ha
              | cons z tl =>
                  rw [ht] at ha; simp only [listArcs]; exact Finset.mem_insert_of_mem ha
            cases k with
            | zero =>
                simp only [List.length_cons] at hk
                have : (F.traceNodes m y).length ≥ 1 := by
                  cases ht : F.traceNodes m y with
                  | nil => have := traceNodes_head F m y; rw [ht] at this; cases this
                  | cons _ _ => simp
                omega
            | succ k' =>
                simp only [traceNodes, hn']
                congr 1
                apply ih y hsub_y
                · intro last hgl
                  apply hlast last
                  cases ht : F.traceNodes m y with
                  | nil => rw [ht] at hgl; cases hgl
                  | cons u tl => rw [ht] at hgl; simpa using hgl
                · simp only [List.length_cons] at hk; omega
  rcases traceNodes_ends_at_gateT F hi_used with ⟨hnd, q, hlast_q⟩
  have hlast_none : ∀ last, l.getLast? = some last → F.nextNode last = none := by
    intro last hgl
    have hq : last = .gateT q := Option.some.inj (hgl.symm.trans hlast_q)
    subst hq
    unfold nextNode
    have hno : ¬ ∃ y, (FNode.gateT q, y) ∈ F.arcs := by
      rintro ⟨y, hy⟩; exact F.no_out_gateT q y hy
    simp only [hno, ↓reduceDIte]
  -- `l.length = (listArcs l).card + 1 ≤ F.stripCycles.arcs.card + 1`!
  have hlen_le : l.length ≤ F.stripCycles.arcs.card + 1 + 1 := by
    have harcs_len : ∀ xs : List (FNode V portCount), xs.Nodup → xs ≠ [] → (listArcs xs).card + 1 = xs.length := by
      intro xs; induction xs with
      | nil => intro _ h; exact absurd rfl h
      | cons a rest ih =>
          intro hnd' _
          cases rest with
          | nil => simp [listArcs]
          | cons b rest' =>
              simp only [listArcs]
              have hnot : (a, b) ∉ listArcs (b :: rest') := by
                intro hm
                have hfst : ∀ ys : List (FNode V portCount), ∀ e ∈ listArcs ys, e.1 ∈ ys := by
                  intro ys; induction ys with
                  | nil => simp [listArcs]
                  | cons u tl ihtl =>
                      cases tl with
                      | nil => simp [listArcs]
                      | cons v tl' =>
                          intro e he; simp only [listArcs, Finset.mem_insert] at he
                          rcases he with rfl | he'
                          · exact List.mem_cons_self
                          · exact List.mem_cons_of_mem _ (ihtl e he')
                exact (List.nodup_cons.mp hnd').1 (hfst (b :: rest') (a, b) hm)
              rw [Finset.card_insert_of_notMem hnot]
              have := ih (List.nodup_cons.mp hnd').2 (by simp)
              simp only [List.length_cons] at this ⊢; omega
    have hne : l ≠ [] := by simp [l, traceNodes]; split <;> simp
    have h1 := harcs_len l hnd hne
    have h2 := Finset.card_le_card hsub_strip
    omega
  have heq := hmatch (F.arcs.card + 1) (.gateS i) hsub_strip hlast_none (F.stripCycles.arcs.card + 1) hlen_le
  exact ⟨i, hi_used', heq ▸ hei⟩

/-- **Key Reversal Lemma**: along any flow path `l = F.traceNodes k (gateS i)`, if `l[a]? = some x`
    and `l[b]? = some y` with `a ≤ b`, there is a **cost-0** residual walk from `y` back to `x`!
    Moreover, if `0 < a` and `b + 1 < l.length` (so `x, y` are internal ordinary nodes), the walk
    uses ONLY internal nodes of `l` (no gates!). -/
lemma resWalk_reverse_along_list (F : Flow01 G Ord S T)
    {l : List (FNode V portCount)} (hsub : listArcs l ⊆ F.arcs) :
    ∀ {a b : ℕ} {x y : FNode V portCount}, a ≤ b → l[a]? = some x → l[b]? = some y →
      ∃ w : F.ResWalk y x, w.cost = 0 ∧ ∀ z ∈ w.verts, ∃ idx, a ≤ idx ∧ idx ≤ b ∧ l[idx]? = some z := by
  intro a b
  induction b generalizing a with
  | zero =>
      intro x y hab ha hb
      have ha0 : a = 0 := by omega
      subst ha0
      have hxy : x = y := Option.some.inj (ha.symm.trans hb)
      subst hxy
      refine ⟨.nil x, rfl, fun z hz => ?_⟩
      simp only [ResWalk.verts, List.mem_singleton] at hz; subst hz
      exact ⟨0, le_refl 0, le_refl 0, ha⟩
  | succ b ih =>
      intro x y hab ha hb
      by_cases heq : a = b + 1
      · subst heq
        have hxy : x = y := Option.some.inj (ha.symm.trans hb)
        subst hxy
        refine ⟨.nil x, rfl, fun z hz => ?_⟩
        simp only [ResWalk.verts, List.mem_singleton] at hz; subst hz
        exact ⟨b + 1, le_refl _, le_refl _, ha⟩
      · have hblt : b < l.length := by
          have := (List.getElem?_eq_some_iff.mp hb).1; omega
        set u := l[b]
        have hu : l[b]? = some u := List.getElem?_eq_getElem hblt
        -- `(u, y) ∈ listArcs l ⊆ F.arcs`!
        have huy : (u, y) ∈ F.arcs := by
          apply hsub
          have haux : ∀ (ys : List (FNode V portCount)) (idx : ℕ) (u' y' : FNode V portCount),
              ys[idx]? = some u' → ys[idx + 1]? = some y' → (u', y') ∈ listArcs ys := by
            intro ys
            induction ys with
            | nil => intro idx _ _ h; simp at h
            | cons p rest ihys =>
                intro idx u' y' h1 h2
                cases rest with
                | nil =>
                    cases idx <;> simp at h2
                | cons q rest' =>
                    cases idx with
                    | zero =>
                        simp at h1 h2; subst h1; subst h2; simp [listArcs]
                    | succ idx' =>
                        exact Finset.mem_insert_of_mem (ihys idx' u' y' (by simpa using h1) (by simpa using h2))
          exact haux l b u y hu hb
        rcases ih (by omega : a ≤ b) ha hu with ⟨w, hw_cost, hw_verts⟩
        have hres : F.ResArc y u := Or.inr huy
        refine ⟨.cons hres w, by simp [ResWalk.cost, F.resCost_bwd huy, hw_cost], ?_⟩
        intro z hz
        simp only [ResWalk.verts, List.mem_cons] at hz
        rcases hz with rfl | hzw
        · exact ⟨b + 1, by omega, le_refl _, hb⟩
        · rcases hw_verts z hzw with ⟨idx, hi1, hi2, hget⟩
          exact ⟨idx, hi1, by omega, hget⟩

/-- **Forward Last-Neighbour Reversal & Backward First-Neighbour Reversal** unified!
    Given a cycle-free flow `F` of value `j` and ANY set `U ⊆ Ord` of ordinary vertices:
    1. (Forward) All but at most `F.val` vertices `v ∈ U` satisfy EITHER `¬ F.usedOrd v` OR there
       exists `w ∈ U` with a cost-0 `ResWalk F (.vin w) (.vout v)` avoiding all gates!
    2. (Backward) All but at most `F.val` vertices `v ∈ U` satisfy EITHER `¬ F.usedOrd v` OR there
       exists `w ∈ U` with a cost-0 `ResWalk F (.vin v) (.vout w)` avoiding all gates! -/
lemma reversal_exceptions [NeZero portCount] (F : Flow01 G Ord S T) (hcf : F.IsCycleFree) (U : Finset V) :
    (U.filter (fun v => F.usedOrd v ∧
      ¬ ∃ w ∈ U, ∃ p : F.ResWalk (.vin w) (.vout v), p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd)).card ≤ F.val ∧
    (U.filter (fun v => F.usedOrd v ∧
      ¬ ∃ w ∈ U, ∃ p : F.ResWalk (.vin v) (.vout w), p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd)).card ≤ F.val := by
  let activeS : Finset (Fin portCount) := Finset.univ.filter (fun i => F.usedS i)
  let pathOf : Fin portCount → List (FNode V portCount) := fun i => F.traceNodes (F.arcs.card + 1) (.gateS i)
  -- Helper: every vertex `z` strictly between index `0` and `last` of `pathOf i` satisfies `z.isOrd`!
  have hmid_isOrd : ∀ i ∈ activeS, ∀ idx z, 0 < idx → idx + 1 < (pathOf i).length →
      (pathOf i)[idx]? = some z → z.isOrd := by
    intro i hi idx z hpos hlt hget
    have hi_used : F.usedS i := (Finset.mem_filter.mp hi).2
    have hnd := traceNodes_nodup_of_gateS F i (F.arcs.card + 1)
    rcases traceNodes_ends_at_gateT F hi_used with ⟨_, q, hlast⟩
    have hhead : (pathOf i)[0]? = some (.gateS i) := by
      have hh : (pathOf i).head? = some (.gateS i) := traceNodes_head F (F.arcs.card + 1) (.gateS i)
      cases hp : pathOf i with
      | nil => rw [hp] at hh; cases hh
      | cons a tl => rw [hp] at hh; simpa using hh
    have hneS : z ≠ .gateS i := by
      rintro rfl
      have hlen : idx < (pathOf i).length := by omega
      have h0 : (pathOf i)[0] = (pathOf i)[idx] := by
        have h1 := Option.some.inj ((List.getElem?_eq_getElem (by omega : 0 < (pathOf i).length)).symm.trans hhead)
        have h2 := Option.some.inj ((List.getElem?_eq_getElem hlen).symm.trans hget)
        exact h1.trans h2.symm
      have hinj := List.nodup_iff_injective_getElem.mp hnd
      have heqfin : (⟨0, by omega⟩ : Fin (pathOf i).length) = ⟨idx, hlen⟩ := hinj h0
      have : (0 : ℕ) = idx := congrArg Fin.val heqfin
      omega
    -- Also `z` has an outgoing arc in `F.arcs` (to index `idx + 1`), so `z` cannot be `gateT q'`!
    have hnext_arc : ∃ y, (z, y) ∈ F.arcs := by
      have h1 : idx + 1 < (pathOf i).length := hlt
      have hy : (pathOf i)[idx + 1]? = some (pathOf i)[idx + 1] := List.getElem?_eq_getElem h1
      have haux : ∀ (ys : List (FNode V portCount)) (k : ℕ) (a b : FNode V portCount),
          ys[k]? = some a → ys[k + 1]? = some b → (a, b) ∈ listArcs ys := by
        intro ys; induction ys with
        | nil => intro k _ _ h; simp at h
        | cons p rest ih =>
            intro k a b h1 h2
            cases rest with
            | nil => cases k <;> simp at h2
            | cons q' rest' =>
                cases k with
                | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                | succ k' => exact Finset.mem_insert_of_mem (ih k' a b (by simpa using h1) (by simpa using h2))
      exact ⟨(pathOf i)[idx + 1], traceNodes_arcs_sub F _ _ (haux (pathOf i) idx z _ hget hy)⟩
    have hprev_arc : ∃ x, (x, z) ∈ F.arcs := by
      obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : idx ≠ 0)
      have hx : (pathOf i)[k]? = some (pathOf i)[k] := List.getElem?_eq_getElem (by omega)
      have haux : ∀ (ys : List (FNode V portCount)) (k' : ℕ) (a b : FNode V portCount),
          ys[k']? = some a → ys[k' + 1]? = some b → (a, b) ∈ listArcs ys := by
        intro ys; induction ys with
        | nil => intro k' _ _ h; simp at h
        | cons p rest ih =>
            intro k' a b h1 h2
            cases rest with
            | nil => cases k' <;> simp at h2
            | cons q' rest' =>
                cases k' with
                | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                | succ k'' => exact Finset.mem_insert_of_mem (ih k'' a b (by simpa using h1) (by simpa using h2))
      exact ⟨(pathOf i)[k], traceNodes_arcs_sub F _ _ (haux (pathOf i) k _ z hx hget)⟩
    cases z with
    | gateS j => rcases hprev_arc with ⟨x, hx⟩; exact absurd hx (F.no_in_gateS j x)
    | gateT q' => rcases hnext_arc with ⟨y, hy⟩; exact absurd hy (F.no_out_gateT q' y)
    | vin _ => trivial
    | vout _ => trivial
  -- For every `v` with `F.usedOrd v`, there is a unique `i ∈ activeS` and index `idx` with
  -- `(pathOf i)[idx]? = some (.vin v)` and `(pathOf i)[idx + 1]? = some (.vout v)` (with `0 < idx` and `idx + 2 < length`).
  have hpos_of_used : ∀ v, F.usedOrd v →
      ∃ i ∈ activeS, ∃ idx, 0 < idx ∧ idx + 2 < (pathOf i).length ∧
        (pathOf i)[idx]? = some (.vin v) ∧ (pathOf i)[idx + 1]? = some (.vout v) := by
    intro v hv
    rcases hcf (.vin v, .vout v) hv with ⟨i, hi_used, hei⟩
    have hi_act : i ∈ activeS := Finset.mem_filter.mpr ⟨Finset.mem_univ i, hi_used⟩
    -- Find `idx` where `(vin v, vout v)` appears consecutively in `pathOf i`:
    have hfind : ∀ ys : List (FNode V portCount), (.vin v, .vout v) ∈ listArcs ys →
        ∃ idx, ys[idx]? = some (.vin v) ∧ ys[idx + 1]? = some (.vout v) := by
      intro ys; induction ys with
      | nil => intro h; simp [listArcs] at h
      | cons a rest ih =>
          intro h
          cases rest with
          | nil => simp [listArcs] at h
          | cons b rest' =>
              simp only [listArcs, Finset.mem_insert, Prod.mk.injEq] at h
              rcases h with ⟨rfl, rfl⟩ | h'
              · exact ⟨0, rfl, rfl⟩
              · rcases ih h' with ⟨k, h1, h2⟩
                exact ⟨k + 1, by simpa using h1, by simpa using h2⟩
    rcases hfind (pathOf i) hei with ⟨idx, h1, h2⟩
    have hpos : 0 < idx := by
      by_contra h0
      have hz : idx = 0 := by omega
      rw [hz] at h1
      have hh : (pathOf i).head? = some (.gateS i) := traceNodes_head F (F.arcs.card + 1) (.gateS i)
      cases hp : pathOf i with
      | nil => rw [hp] at h1; cases h1
      | cons a tl => rw [hp] at h1 hh; simp at h1 hh; rw [h1] at hh; cases hh
    rcases traceNodes_ends_at_gateT F hi_used with ⟨_, q, hlast⟩
    have hlt2 : idx + 2 < (pathOf i).length := by
      have h1lt : idx + 1 < (pathOf i).length := (List.getElem?_eq_some_iff.mp h2).1
      by_contra hge
      have heq_last : idx + 1 = (pathOf i).length - 1 := by omega
      have hgl : (pathOf i)[idx + 1]? = some (.gateT q) := by
        have hne : pathOf i ≠ [] := by intro h; rw [h] at h1lt; simp at h1lt
        rw [List.getElem?_eq_getElem h1lt]
        have hgl2 : (pathOf i).getLast? = some ((pathOf i).getLast hne) := List.getLast?_eq_some_getLast hne
        have hgl3 : (pathOf i).getLast hne = .gateT q := Option.some.inj (hgl2.symm.trans hlast)
        rw [← hgl3, List.getLast_eq_getElem hne]
        congr 2
      rw [h2] at hgl; cases hgl
    exact ⟨i, hi_act, idx, hpos, hlt2, h1, h2⟩
  -- For any `v₁, v₂ ∈ U` mapped to the SAME `i ∈ activeS`, their indices `idx₁, idx₂` satisfy:
  -- if `idx₁ < idx₂`, then `idx₁ + 1 ≤ idx₂`, so `resWalk_reverse_along_list` gives a cost-0
  -- gate-free residual walk from `vin v₂` (at `idx₂`) to `vout v₁` (at `idx₁ + 1`)!!
  have hrev_pair : ∀ i ∈ activeS, ∀ {v₁ v₂ : V} {idx₁ idx₂ : ℕ},
      0 < idx₁ → idx₁ + 2 < (pathOf i).length →
      (pathOf i)[idx₁]? = some (.vin v₁) → (pathOf i)[idx₁ + 1]? = some (.vout v₁) →
      0 < idx₂ → idx₂ + 2 < (pathOf i).length →
      (pathOf i)[idx₂]? = some (.vin v₂) → (pathOf i)[idx₂ + 1]? = some (.vout v₂) →
      idx₁ < idx₂ →
      ∃ p : F.ResWalk (.vin v₂) (.vout v₁), p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd := by
    intro i hi v₁ v₂ idx₁ idx₂ hp1 hl1 h1a h1b hp2 hl2 h2a h2b hlt
    rcases resWalk_reverse_along_list F (traceNodes_arcs_sub F _ _) (by omega : idx₁ + 1 ≤ idx₂) h1b h2a with
      ⟨p, hp_cost, hp_verts⟩
    refine ⟨p, hp_cost, fun z hz => ?_⟩
    rcases hp_verts z hz with ⟨k, hk1, hk2, hgk⟩
    exact hmid_isOrd i hi k z (by omega) (by omega) hgk
  -- Now inject both bad sets into `activeS` (card = F.val)!
  let pickI : V → Fin portCount := fun v =>
    if h : F.usedOrd v then Classical.choose (hpos_of_used v h) else 0
  constructor
  · -- Forward bad set: at most 1 vertex per `i ∈ activeS` (any two on the same `i` have `idx₁ < idx₂` or `idx₂ < idx₁`, contradicting the earlier one being bad!)
    let BadF := U.filter (fun v => F.usedOrd v ∧
      ¬ ∃ w ∈ U, ∃ p : F.ResWalk (.vin w) (.vout v), p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd)
    have hmaps : Set.MapsTo pickI (↑BadF : Set V) (↑activeS : Set (Fin portCount)) := by
      intro v hv
      have hv' := (Finset.mem_filter.mp (Finset.mem_coe.mp hv)).2.1
      simp only [pickI, hv', ↓reduceDIte, Finset.mem_coe]
      exact (Classical.choose_spec (hpos_of_used v hv')).1
    have hinj : Set.InjOn pickI (↑BadF : Set V) := by
      intro v₁ hv₁ v₂ hv₂ heq
      rcases Finset.mem_filter.mp (Finset.mem_coe.mp hv₁) with ⟨hv₁U, hv₁u, hv₁bad⟩
      rcases Finset.mem_filter.mp (Finset.mem_coe.mp hv₂) with ⟨hv₂U, hv₂u, hv₂bad⟩
      simp only [pickI, hv₁u, hv₂u, ↓reduceDIte] at heq
      set i := Classical.choose (hpos_of_used v₁ hv₁u)
      have hi_act : i ∈ activeS := (Classical.choose_spec (hpos_of_used v₁ hv₁u)).1
      rcases (Classical.choose_spec (hpos_of_used v₁ hv₁u)).2 with ⟨idx₁, hp1, hl1, h1a, h1b⟩
      have hspec2 := (Classical.choose_spec (hpos_of_used v₂ hv₂u)).2
      rw [← heq] at hspec2
      rcases hspec2 with ⟨idx₂, hp2, hl2, h2a, h2b⟩
      by_contra hne
      have hidx_ne : idx₁ ≠ idx₂ := by
        intro h; subst h; rw [h1a] at h2a; exact hne (FNode.vin.inj (Option.some.inj h2a))
      rcases lt_or_gt_of_ne hidx_ne with hlt | hgt
      · rcases hrev_pair i hi_act hp1 hl1 h1a h1b hp2 hl2 h2a h2b hlt with ⟨p, hpc, hpo⟩
        exact hv₁bad ⟨v₂, hv₂U, p, hpc, hpo⟩
      · rcases hrev_pair i hi_act hp2 hl2 h2a h2b hp1 hl1 h1a h1b hgt with ⟨p, hpc, hpo⟩
        exact hv₂bad ⟨v₁, hv₁U, p, hpc, hpo⟩
    exact Finset.card_le_card_of_injOn pickI hmaps hinj
  · -- Backward bad set: symmetric!
    let BadB := U.filter (fun v => F.usedOrd v ∧
      ¬ ∃ w ∈ U, ∃ p : F.ResWalk (.vin v) (.vout w), p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd)
    have hmaps : Set.MapsTo pickI (↑BadB : Set V) (↑activeS : Set (Fin portCount)) := by
      intro v hv
      have hv' := (Finset.mem_filter.mp (Finset.mem_coe.mp hv)).2.1
      simp only [pickI, hv', ↓reduceDIte, Finset.mem_coe]
      exact (Classical.choose_spec (hpos_of_used v hv')).1
    have hinj : Set.InjOn pickI (↑BadB : Set V) := by
      intro v₁ hv₁ v₂ hv₂ heq
      rcases Finset.mem_filter.mp (Finset.mem_coe.mp hv₁) with ⟨hv₁U, hv₁u, hv₁bad⟩
      rcases Finset.mem_filter.mp (Finset.mem_coe.mp hv₂) with ⟨hv₂U, hv₂u, hv₂bad⟩
      simp only [pickI, hv₁u, hv₂u, ↓reduceDIte] at heq
      set i := Classical.choose (hpos_of_used v₁ hv₁u)
      have hi_act : i ∈ activeS := (Classical.choose_spec (hpos_of_used v₁ hv₁u)).1
      rcases (Classical.choose_spec (hpos_of_used v₁ hv₁u)).2 with ⟨idx₁, hp1, hl1, h1a, h1b⟩
      have hspec2 := (Classical.choose_spec (hpos_of_used v₂ hv₂u)).2
      rw [← heq] at hspec2
      rcases hspec2 with ⟨idx₂, hp2, hl2, h2a, h2b⟩
      by_contra hne
      have hidx_ne : idx₁ ≠ idx₂ := by
        intro h; subst h; rw [h1a] at h2a; exact hne (FNode.vin.inj (Option.some.inj h2a))
      rcases lt_or_gt_of_ne hidx_ne with hlt | hgt
      · rcases hrev_pair i hi_act hp1 hl1 h1a h1b hp2 hl2 h2a h2b hlt with ⟨p, hpc, hpo⟩
        exact hv₂bad ⟨v₁, hv₁U, p, hpc, hpo⟩
      · rcases hrev_pair i hi_act hp2 hl2 h2a h2b hp1 hl1 h1a h1b hgt with ⟨p, hpc, hpo⟩
        exact hv₁bad ⟨v₂, hv₂U, p, hpc, hpo⟩
    exact Finset.card_le_card_of_injOn pickI hmaps hinj

/-! ### Extracting 5 Vertex-Disjoint Simple Paths in `G` from a Value-5 Flow -/

/-- Extract a simple path in `subG G (S i ∪ Ord ∪ T q)` from `traceNodes` of an active source gate,
    with endpoints in `S i` and `T q` and all internal vertices in `Ord`. -/
lemma extract_graph_paths (F : Flow01 G Ord S T) (hval5 : F.val = portCount)
    (hS_disj_Ord : ∀ i, Disjoint (S i) Ord)
    (hT_disj_Ord : ∀ q, Disjoint (T q) Ord)
    (hS_disj_T : ∀ i q, Disjoint (S i) (T q))
    (hS_disj : ∀ i j, i ≠ j → Disjoint (S i) (S j))
    (hT_disj : ∀ p q, p ≠ q → Disjoint (T p) (T q)) :
    ∃ (perm : Equiv.Perm (Fin portCount))
      (sPt : Fin portCount → V) (tPt : Fin portCount → V)
      (paths : ∀ i : Fin portCount, G.Walk (sPt i) (tPt i)),
      (∀ i, sPt i ∈ S i) ∧
      (∀ i, tPt i ∈ T (perm i)) ∧
      (∀ i, (paths i).IsPath) ∧
      (∀ i, 2 ≤ (paths i).length) ∧
      (∀ i, ∀ w ∈ (paths i).support, w ≠ sPt i → w ≠ tPt i → w ∈ Ord) ∧
      (∀ i j, i ≠ j → ∀ w ∈ (paths i).support, w ∉ (paths j).support) ∧
      (∑ i : Fin portCount, (paths i).length) ≤ F.arcs.card := by
  have hallS : ∀ i : Fin portCount, F.usedS i := by
    have hcard : (Finset.univ.filter (fun i : Fin portCount => F.usedS i)).card = (Finset.univ : Finset (Fin portCount)).card := by
      simpa [val] using hval5
    have heq : Finset.univ.filter (fun i : Fin portCount => F.usedS i) = Finset.univ :=
      Finset.eq_of_subset_of_card_le (Finset.filter_subset _ Finset.univ) (le_of_eq hcard.symm)
    intro i
    have : i ∈ Finset.univ.filter (fun i : Fin portCount => F.usedS i) := by
      rw [heq]; exact Finset.mem_univ i
    exact (Finset.mem_filter.mp this).2
  let pathOf : Fin portCount → List (FNode V portCount) := fun i => F.traceNodes (F.arcs.card + 1) (.gateS i)
  have hends : ∀ i : Fin portCount, (pathOf i).Nodup ∧
      ∃ q : Fin portCount, (pathOf i).getLast? = some (.gateT q) :=
    fun i => traceNodes_ends_at_gateT F (hallS i)
  let targetOf : Fin portCount → Fin portCount := fun i => Classical.choose (hends i).2
  have htarget_spec : ∀ i : Fin portCount, (pathOf i).getLast? = some (.gateT (targetOf i)) :=
    fun i => Classical.choose_spec (hends i).2
  -- Paths `pathOf i` and `pathOf j` (`i ≠ j`) are completely vertex-disjoint!
  have hpaths_disj : ∀ i j : Fin portCount, i ≠ j → ∀ x ∈ pathOf i, x ∉ pathOf j := by
    -- Suppose `x ∈ pathOf i` and `x ∈ pathOf j`: step backward along `in_arc_unique`!
    intro i j hij x hxi hxj
    -- Find index `a` in `pathOf i` and `b` in `pathOf j` with `= some x` and minimize `a + b`!
    have hex : ∃ n : ℕ, ∃ a b : ℕ, a + b = n ∧
        (pathOf i)[a]? = some x ∧ (pathOf j)[b]? = some x := by
      rcases List.getElem_of_mem hxi with ⟨a, ha, hax⟩
      rcases List.getElem_of_mem hxj with ⟨b, hb, hbx⟩
      exact ⟨a + b, a, b, rfl, by rw [List.getElem?_eq_getElem ha, hax],
        by rw [List.getElem?_eq_getElem hb, hbx]⟩
    -- Actually induct on `a`!
    have haux : ∀ (a b : ℕ) (y : FNode V portCount), (pathOf i)[a]? = some y → (pathOf j)[b]? = some y → False := by
      intro a
      induction a with
      | zero =>
          intro b y ha hb
          have hy : y = .gateS i := by
            have hh : (pathOf i).head? = some (.gateS i) := traceNodes_head F (F.arcs.card + 1) (.gateS i)
            cases hp : pathOf i with
            | nil => rw [hp] at ha; cases ha
            | cons u tl => rw [hp] at ha hh; simp at ha hh; exact ha.symm.trans hh
          subst hy
          cases b with
          | zero =>
              have hj : (FNode.gateS i : FNode V portCount) = .gateS j := by
                have hh : (pathOf j).head? = some (.gateS j) := traceNodes_head F (F.arcs.card + 1) (.gateS j)
                cases hp : pathOf j with
                | nil => rw [hp] at hb; cases hb
                | cons u tl => rw [hp] at hb hh; simp at hb hh; exact hb.symm.trans hh
              exact hij (FNode.gateS.inj hj)
          | succ b' =>
              have hblt : b' < (pathOf j).length := by
                rcases List.getElem?_eq_some_iff.mp hb with ⟨h, _⟩; omega
              have hprev : ((pathOf j)[b'], .gateS i) ∈ F.arcs := by
                apply traceNodes_arcs_sub F _ _
                have hf : ∀ (ys : List (FNode V portCount)) (k : ℕ) (u v : FNode V portCount),
                    ys[k]? = some u → ys[k + 1]? = some v → (u, v) ∈ listArcs ys := by
                  intro ys; induction ys with
                  | nil => intro k _ _ h; simp at h
                  | cons p rest ih =>
                      intro k u v h1 h2
                      cases rest with
                      | nil => cases k <;> simp at h2
                      | cons q' rest' =>
                          cases k with
                          | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                          | succ k' => exact Finset.mem_insert_of_mem (ih k' u v (by simpa using h1) (by simpa using h2))
                exact hf (pathOf j) b' _ _ (List.getElem?_eq_getElem hblt) hb
              exact F.no_in_gateS i _ hprev
      | succ a' ih =>
          intro b y ha hb
          cases b with
          | zero =>
              have hy : y = .gateS j := by
                have hh : (pathOf j).head? = some (.gateS j) := traceNodes_head F (F.arcs.card + 1) (.gateS j)
                cases hp : pathOf j with
                | nil => rw [hp] at hb; cases hb
                | cons u tl => rw [hp] at hb hh; simp at hb hh; exact hb.symm.trans hh
              subst hy
              have halt : a' < (pathOf i).length := by
                rcases List.getElem?_eq_some_iff.mp ha with ⟨h, _⟩; omega
              have hprev : ((pathOf i)[a'], .gateS j) ∈ F.arcs := by
                apply traceNodes_arcs_sub F _ _
                have hf : ∀ (ys : List (FNode V portCount)) (k : ℕ) (u v : FNode V portCount),
                    ys[k]? = some u → ys[k + 1]? = some v → (u, v) ∈ listArcs ys := by
                  intro ys; induction ys with
                  | nil => intro k _ _ h; simp at h
                  | cons p rest ih' =>
                      intro k u v h1 h2
                      cases rest with
                      | nil => cases k <;> simp at h2
                      | cons q' rest' =>
                          cases k with
                          | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                          | succ k' => exact Finset.mem_insert_of_mem (ih' k' u v (by simpa using h1) (by simpa using h2))
                exact hf (pathOf i) a' _ _ (List.getElem?_eq_getElem halt) ha
              exact F.no_in_gateS j _ hprev
          | succ b' =>
              have halt : a' < (pathOf i).length := by
                rcases List.getElem?_eq_some_iff.mp ha with ⟨h, _⟩; omega
              have hblt : b' < (pathOf j).length := by
                rcases List.getElem?_eq_some_iff.mp hb with ⟨h, _⟩; omega
              have hf : ∀ (ys : List (FNode V portCount)) (k : ℕ) (u v : FNode V portCount),
                  ys[k]? = some u → ys[k + 1]? = some v → (u, v) ∈ listArcs ys := by
                intro ys; induction ys with
                | nil => intro k _ _ h; simp at h
                | cons p rest ih' =>
                    intro k u v h1 h2
                    cases rest with
                    | nil => cases k <;> simp at h2
                    | cons q' rest' =>
                        cases k with
                        | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                        | succ k' => exact Finset.mem_insert_of_mem (ih' k' u v (by simpa using h1) (by simpa using h2))
              have hpa : ((pathOf i)[a'], y) ∈ F.arcs :=
                traceNodes_arcs_sub F _ _ (hf (pathOf i) a' _ _ (List.getElem?_eq_getElem halt) ha)
              have hpb : ((pathOf j)[b'], y) ∈ F.arcs :=
                traceNodes_arcs_sub F _ _ (hf (pathOf j) b' _ _ (List.getElem?_eq_getElem hblt) hb)
              have heq := F.in_arc_unique hpa hpb
              exact ih b' (pathOf i)[a'] (List.getElem?_eq_getElem halt)
                (by rw [List.getElem?_eq_getElem hblt, ← heq])
    rcases List.getElem_of_mem hxi with ⟨a, ha, hax⟩
    rcases List.getElem_of_mem hxj with ⟨b, hb, hbx⟩
    exact haux a b x (by rw [List.getElem?_eq_getElem ha, hax])
      (by rw [List.getElem?_eq_getElem hb, hbx])
  have htarget_inj : Function.Injective targetOf := by
    intro i j hij
    by_contra hne
    have hmi : FNode.gateT (targetOf i) ∈ pathOf i := List.mem_of_getLast? (htarget_spec i)
    have hmj : FNode.gateT (targetOf i) ∈ pathOf j := List.mem_of_getLast? (hij ▸ htarget_spec j)
    exact hpaths_disj i j hne _ hmi hmj
  let perm : Equiv.Perm (Fin portCount) := Equiv.ofBijective targetOf
    ((Finite.injective_iff_bijective).mp htarget_inj)
  have hconv_tail_aux : ∀ n : ℕ, ∀ (xs : List (FNode V portCount)), xs.length ≤ n →
      ∀ (v : V) (q : Fin portCount),
      listArcs (.vin v :: xs) ⊆ F.arcs →
      (.vin v :: xs).Nodup →
      (.vin v :: xs).getLast? = some (.gateT q) →
      ∃ t ∈ T q, ∃ w : G.Walk v t,
        w.IsPath ∧
        1 ≤ w.length ∧
        w.length ≤ (listArcs (.vin v :: xs)).card ∧
        (∀ z ∈ w.support, z ≠ t → z ∈ Ord ∧ FNode.vin z ∈ (.vin v :: xs)) := by
    intro n
    induction n with
    | zero =>
        intro xs hlen v q _ _ hlast
        cases xs with
        | nil => simp at hlast
        | cons _ _ => simp at hlen
    | succ m ih =>
        intro xs hlen v q hsub hnd hlast
        cases xs with
        | nil => simp at hlast
        | cons b rest =>
            have hvb : (.vin v, b) ∈ F.arcs := hsub (by simp [listArcs])
            have hb_eq : b = .vout v := F.out_vin_eq_vout hvb
            subst hb_eq
            have hvOrd : v ∈ Ord := (F.sub_base _ hvb).2
            cases rest with
            | nil => simp at hlast
            | cons c rest' =>
                have hvc : (.vout v, c) ∈ F.arcs := hsub (by simp [listArcs])
                have hcb := F.sub_base _ hvc
                cases c with
                | gateS _ => simp [BaseArc] at hcb
                | vout _ => simp [BaseArc] at hcb
                | gateT q' =>
                    have hrest'_nil : rest' = [] := by
                      cases rest' with
                      | nil => rfl
                      | cons d rest'' =>
                          exfalso
                          have hqd : (.gateT q', d) ∈ F.arcs := hsub (by simp [listArcs])
                          exact F.no_out_gateT q' d hqd
                    subst hrest'_nil
                    have hqeq : q' = q := Option.some.inj (by simpa using hlast)
                    subst hqeq
                    rcases hcb.2 with ⟨t, htT, hvt⟩
                    have hvt_ne : v ≠ t := G.ne_of_adj hvt
                    refine ⟨t, htT, .cons hvt .nil, ?_, le_refl 1, ?_, ?_⟩
                    · apply SimpleGraph.Walk.IsPath.mk'
                      simp [hvt_ne]
                    · simp [listArcs]
                    · intro z hz hzt
                      simp only [SimpleGraph.Walk.support_cons, SimpleGraph.Walk.support_nil,
                        List.mem_cons, List.not_mem_nil, or_false] at hz
                      rcases hz with rfl | rfl
                      · exact ⟨hvOrd, List.mem_cons_self⟩
                      · exact absurd rfl hzt
                | vin u =>
                    have huv : G.Adj v u := hcb.2.2
                    have hsub' : listArcs (.vin u :: rest') ⊆ F.arcs :=
                      Finset.Subset.trans (Finset.subset_insert _ _)
                        (Finset.Subset.trans (Finset.subset_insert _ _) hsub)
                    have hnd' : (.vin u :: rest').Nodup :=
                      (List.nodup_cons.mp (List.nodup_cons.mp hnd).2).2
                    have hlast' : (.vin u :: rest').getLast? = some (.gateT q) := by
                      simpa using hlast
                    have hlen' : rest'.length ≤ m := by simp at hlen; omega
                    rcases ih rest' hlen' u q hsub' hnd' hlast' with
                      ⟨t, htT, w, hw_path, hw_ge1, hw_le, hw_sup⟩
                    have hv_not_w : v ∉ w.support := by
                      intro hvm
                      by_cases hvt : v = t
                      · exact Finset.disjoint_left.mp (hT_disj_Ord q) (hvt ▸ htT) hvOrd
                      · have hvin_in : FNode.vin v ∈ (.vin u :: rest') := (hw_sup v hvm hvt).2
                        have hnot := (List.nodup_cons.mp hnd).1
                        exact hnot (List.mem_cons_of_mem _ hvin_in)
                    -- Show `(listArcs (.vin u :: rest')).card + 1 ≤ (listArcs (.vin v :: .vout v :: .vin u :: rest')).card`:
                    have hcard_step : (listArcs (.vin u :: rest')).card + 1 ≤
                        (listArcs (.vin v :: .vout v :: .vin u :: rest')).card := by
                      have hnot_in : (FNode.vin v, FNode.vout v) ∉ listArcs (.vin u :: rest') := by
                        intro hm
                        have hfst : ∀ ys : List (FNode V portCount), ∀ e ∈ listArcs ys, e.1 ∈ ys := by
                          intro ys; induction ys with
                          | nil => simp [listArcs]
                          | cons p tl ihtl =>
                              cases tl with
                              | nil => simp [listArcs]
                              | cons p2 tl' =>
                                  intro e he; simp only [listArcs, Finset.mem_insert] at he
                                  rcases he with rfl | he'
                                  · exact List.mem_cons_self
                                  · exact List.mem_cons_of_mem _ (ihtl e he')
                        have hv_in := hfst _ _ hm
                        exact (List.nodup_cons.mp hnd).1 (List.mem_cons_of_mem _ hv_in)
                      have hsub_ins : insert (FNode.vin v, FNode.vout v) (listArcs (.vin u :: rest')) ⊆
                          listArcs (.vin v :: .vout v :: .vin u :: rest') := by
                        intro e he
                        simp only [Finset.mem_insert] at he
                        simp only [listArcs, Finset.mem_insert]
                        rcases he with rfl | he'
                        · exact Or.inl rfl
                        · exact Or.inr (Or.inr he')
                      have hc1 := Finset.card_le_card hsub_ins
                      rw [Finset.card_insert_of_notMem hnot_in] at hc1
                      exact hc1
                    refine ⟨t, htT, .cons huv w, SimpleGraph.Walk.IsPath.cons hw_path hv_not_w,
                      by simp, by simp only [SimpleGraph.Walk.length_cons]; omega, ?_⟩
                    intro z hz hzt
                    simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at hz
                    rcases hz with rfl | hzw
                    · exact ⟨hvOrd, List.mem_cons_self⟩
                    · rcases hw_sup z hzw hzt with ⟨hzO, hzM⟩
                      exact ⟨hzO, List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hzM)⟩
  have hbuild : ∀ i : Fin portCount,
      ∃ s ∈ S i, ∃ t ∈ T (targetOf i), ∃ p : G.Walk s t,
        p.IsPath ∧ 2 ≤ p.length ∧ p.length ≤ (listArcs (pathOf i)).card ∧
        (∀ z ∈ p.support, z ≠ s → z ≠ t → z ∈ Ord ∧ FNode.vin z ∈ pathOf i) := by
    intro i
    rcases hallS i with ⟨y₀, hy₀⟩
    have hn : F.nextNode (.gateS i) = some y₀ := F.nextNode_eq_some hy₀
    have htr : pathOf i = .gateS i :: F.traceNodes F.arcs.card y₀ := by
      simp [pathOf, traceNodes, hn]
    have hy₀_base := F.sub_base _ hy₀
    cases y₀ with
    | gateS _ => simp [BaseArc] at hy₀_base
    | gateT _ => simp [BaseArc] at hy₀_base
    | vout _ => simp [BaseArc] at hy₀_base
    | vin v₀ =>
        rcases hy₀_base with ⟨hv₀Ord, s, hsS, hsv₀⟩
        have htail_head : (F.traceNodes F.arcs.card (.vin v₀)).head? = some (.vin v₀) :=
          traceNodes_head F _ _
        cases htail : F.traceNodes F.arcs.card (.vin v₀) with
        | nil => rw [htail] at htail_head; cases htail_head
        | cons a xs =>
            have ha : a = .vin v₀ := by rw [htail] at htail_head; exact Option.some.inj htail_head
            subst ha
            have hpi : pathOf i = .gateS i :: .vin v₀ :: xs := by rw [htr, htail]
            have hsub_all : listArcs (pathOf i) ⊆ F.arcs := traceNodes_arcs_sub F _ _
            have hsub' : listArcs (.vin v₀ :: xs) ⊆ F.arcs := by
              rw [hpi] at hsub_all
              exact Finset.Subset.trans (Finset.subset_insert _ _) hsub_all
            have hnd' : (.vin v₀ :: xs).Nodup := by
              have hnd := (hends i).1
              rw [hpi] at hnd; exact (List.nodup_cons.mp hnd).2
            have hlast' : (.vin v₀ :: xs).getLast? = some (.gateT (targetOf i)) := by
              have hl := htarget_spec i
              simpa [hpi] using hl
            rcases hconv_tail_aux xs.length xs (le_refl _) v₀ (targetOf i) hsub' hnd' hlast' with
              ⟨t, htT, w, hw_path, hw_ge1, hw_le, hw_sup⟩
            have hs_not_w : s ∉ w.support := by
              intro hsm
              by_cases hst : s = t
              · exact Finset.disjoint_left.mp (hS_disj_T i (targetOf i)) hsS (hst ▸ htT)
              · exact Finset.disjoint_left.mp (hS_disj_Ord i) hsS (hw_sup s hsm hst).1
            have hcard_first : (listArcs (.vin v₀ :: xs)).card + 1 ≤ (listArcs (pathOf i)).card := by
              rw [hpi, listArcs]
              have hnot : (FNode.gateS i, FNode.vin v₀) ∉ listArcs (.vin v₀ :: xs) := by
                intro hm
                have hfst : ∀ ys : List (FNode V portCount), ∀ e ∈ listArcs ys, e.1 ∈ ys := by
                  intro ys; induction ys with
                  | nil => simp [listArcs]
                  | cons p tl ihtl =>
                      cases tl with
                      | nil => simp [listArcs]
                      | cons p2 tl' =>
                          intro e he; simp only [listArcs, Finset.mem_insert] at he
                          rcases he with rfl | he'
                          · exact List.mem_cons_self
                          · exact List.mem_cons_of_mem _ (ihtl e he')
                have hmem := hfst _ _ hm
                have hnd := (hends i).1
                rw [hpi] at hnd
                exact (List.nodup_cons.mp hnd).1 hmem
              rw [Finset.card_insert_of_notMem hnot]
            refine ⟨s, hsS, t, htT, .cons hsv₀ w, SimpleGraph.Walk.IsPath.cons hw_path hs_not_w,
              by simp; omega, by simp only [SimpleGraph.Walk.length_cons]; omega, ?_⟩
            intro z hz hzs hzt
            simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at hz
            rcases hz with rfl | hzw
            · exact absurd rfl hzs
            · rcases hw_sup z hzw hzt with ⟨hzO, hzM⟩
              exact ⟨hzO, by rw [hpi]; exact List.mem_cons_of_mem _ hzM⟩
  let sPt : Fin portCount → V := fun i => Classical.choose (hbuild i)
  let tPt : Fin portCount → V := fun i => Classical.choose (Classical.choose_spec (hbuild i)).2
  let paths : ∀ i : Fin portCount, G.Walk (sPt i) (tPt i) :=
    fun i => Classical.choose (Classical.choose_spec (Classical.choose_spec (hbuild i)).2).2
  have hsp : ∀ i : Fin portCount, sPt i ∈ S i ∧ tPt i ∈ T (targetOf i) ∧ (paths i).IsPath ∧
      2 ≤ (paths i).length ∧ (paths i).length ≤ (listArcs (pathOf i)).card ∧
      (∀ z ∈ (paths i).support, z ≠ sPt i → z ≠ tPt i → z ∈ Ord ∧ FNode.vin z ∈ pathOf i) := by
    intro i
    have h1 := Classical.choose_spec (hbuild i)
    have h2 := Classical.choose_spec h1.2
    have h3 := Classical.choose_spec h2.2
    exact ⟨h1.1, h2.1, h3⟩
  -- Arc sets `listArcs (pathOf i)` are pairwise disjoint and `⊆ F.arcs`!
  have harcs_disj : Set.PairwiseDisjoint (↑(Finset.univ : Finset (Fin portCount)) : Set (Fin portCount))
      (fun i => listArcs (pathOf i)) := by
    intro i _ j _ hij
    dsimp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro e hei hej
    have hfst : ∀ ys : List (FNode V portCount), ∀ e' ∈ listArcs ys, e'.1 ∈ ys := by
      intro ys; induction ys with
      | nil => simp [listArcs]
      | cons p tl ihtl =>
          cases tl with
          | nil => simp [listArcs]
          | cons p2 tl' =>
              intro e' he'; simp only [listArcs, Finset.mem_insert] at he'
              rcases he' with rfl | he''
              · exact List.mem_cons_self
              · exact List.mem_cons_of_mem _ (ihtl e' he'')
    exact hpaths_disj i j hij e.1 (hfst _ _ hei) (hfst _ _ hej)
  refine ⟨perm, sPt, tPt, paths,
    fun i => (hsp i).1,
    fun i => (hsp i).2.1,
    fun i => (hsp i).2.2.1,
    fun i => (hsp i).2.2.2.1,
    fun i w hw hs ht => ((hsp i).2.2.2.2.2 w hw hs ht).1,
    ?_, ?_⟩
  · intro i j hij w hwi hwj
    by_cases hws : w = sPt i
    · subst hws
      by_cases hwsj : sPt i = sPt j
      · exact Finset.disjoint_left.mp (hS_disj i j hij) (hsp i).1 (hwsj ▸ (hsp j).1)
      · by_cases hwtj : sPt i = tPt j
        · exact Finset.disjoint_left.mp (hS_disj_T i (targetOf j)) (hsp i).1 (hwtj ▸ (hsp j).2.1)
        · exact Finset.disjoint_left.mp (hS_disj_Ord i) (hsp i).1 ((hsp j).2.2.2.2.2 (sPt i) hwj hwsj hwtj).1
    · by_cases hwt : w = tPt i
      · subst hwt
        by_cases hwsj : tPt i = sPt j
        · exact Finset.disjoint_left.mp (hS_disj_T j (targetOf i)) (hwsj ▸ (hsp j).1) (hsp i).2.1
        · by_cases hwtj : tPt i = tPt j
          · exact Finset.disjoint_left.mp (hT_disj (targetOf i) (targetOf j)
              (fun h => hij (htarget_inj h))) (hsp i).2.1 (hwtj ▸ (hsp j).2.1)
          · exact Finset.disjoint_left.mp (hT_disj_Ord (targetOf i)) (hsp i).2.1
              ((hsp j).2.2.2.2.2 (tPt i) hwj hwsj hwtj).1
      · by_cases hwsj : w = sPt j
        · exact Finset.disjoint_left.mp (hS_disj_Ord j) (hwsj ▸ (hsp j).1) ((hsp i).2.2.2.2.2 w hwi hws hwt).1
        · by_cases hwtj : w = tPt j
          · exact Finset.disjoint_left.mp (hT_disj_Ord (targetOf j)) (hwtj ▸ (hsp j).2.1)
              ((hsp i).2.2.2.2.2 w hwi hws hwt).1
          · exact hpaths_disj i j hij (.vin w)
              ((hsp i).2.2.2.2.2 w hwi hws hwt).2 ((hsp j).2.2.2.2.2 w hwj hwsj hwtj).2
  · calc ∑ i : Fin portCount, (paths i).length
        ≤ ∑ i : Fin portCount, (listArcs (pathOf i)).card := Finset.sum_le_sum (fun i _ => (hsp i).2.2.2.2.1)
      _ = (Finset.univ.biUnion (fun i : Fin portCount => listArcs (pathOf i))).card :=
          (Finset.card_biUnion harcs_disj).symm
      _ ≤ F.arcs.card := Finset.card_le_card (by
          intro e he
          rcases Finset.mem_biUnion.mp he with ⟨i, _, hei⟩
          exact traceNodes_arcs_sub F _ _ hei)

end Flow01

end ResidualFlow

end VivianPortFlow
#print axioms VivianPortFlow.Flow01.extract_graph_paths
#print axioms VivianPortFlow.Flow01.reversal_exceptions
#print axioms VivianPortFlow.Flow01.stripCycles
