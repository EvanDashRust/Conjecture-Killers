import H7ARigidity
import H7AFactorMethods

set_option maxHeartbeats 0
set_option maxRecDepth 20000

namespace AbelianVoltage.H7A

variable {A : Type*} [AddCommGroup A]

/-- Check the signed coedge formula on every directed edge of the actual H7A
graph for every one of the seventeen possible named edges. -/
theorem all_edges : coedges.all (fun p => decide (∀ u v, onEdge p u v)) = true := by
  decide +kernel

theorem rigidity_gauge (φ : Row →+ A) : HasDyadic φ ∨
    ∃ p ∈ coedges, ∃ a : A, ∀ u v, base.Adj u v →
      φ (cotreeLabel chord u v) =
        (edgeSign p.edge u v + potential p.edge u - potential p.edge v) • a := by
  rcases rigidity_on_chords φ with yes|⟨p,hp,a,h⟩
  · exact Or.inl yes
  · refine Or.inr ⟨p,hp,a,?_⟩
    intro u v huv
    have checks : ∀ u v, onEdge p u v := of_decide_eq_true (List.all_eq_true.mp all_edges p hp)
    rw [factor_all_rows φ p a h, checks u v huv]

def intAction (a : A) : ℤ →+ A :=
  ⟨⟨fun k => k • a, zero_smul ℤ a⟩, fun x y => add_smul x y a⟩

theorem edgeSign_antisym (e : Nat × Nat) (u v : Fin 7) :
    edgeSign e v u = -edgeSign e u v :=
  (neg_sub _ _).symm

/-- Only the named undirected edge carries a possibly nonidentity voltage. -/
def singleEdge (e : Nat × Nat) (a : A) : SimpleGraph (Fin 7 × A) :=
  cover base (edgeSign e) (edgeSign_antisym e) (intAction a)

def gaugeIso (φ : Row →+ A) (p : Pattern) (a : A)
    (ground : ∀ u v, base.Adj u v → φ (cotreeLabel chord u v) =
              (edgeSign p.edge u v + potential p.edge u - potential p.edge v) • a) :
    graph φ ≃g singleEdge p.edge a where
  toEquiv := {
    toFun := fun x => (x.1, x.2 + potential p.edge x.1 • a)
    invFun := fun x => (x.1, x.2 - potential p.edge x.1 • a)
    left_inv := by intro x; simp
    right_inv := by intro x; simp }
  map_rel_iff' := by
    intro x y
    change (base.Adj x.1 y.1 ∧ y.2 + potential p.edge y.1 • a =
      (x.2 + potential p.edge x.1 • a) + edgeSign p.edge x.1 y.1 • a) ↔
      base.Adj x.1 y.1 ∧ y.2 = x.2 + φ (cotreeLabel chord x.1 y.1)
    apply and_congr_right
    intro edge
    have shift : (x.2 + φ (cotreeLabel chord x.1 y.1)) + potential p.edge y.1 • a =
       (x.2 + potential p.edge x.1 • a) + edgeSign p.edge x.1 y.1 • a := by
      rw [ground _ _ edge, sub_smul, add_smul, add_assoc, sub_add_cancel]
      rw [add_comm (edgeSign p.edge x.1 y.1 • a), add_assoc]
    rw [← shift]
    simp

/-- Every grounded abelian H7A cover has a Mathlib C8/C16/C32, or is
isomorphic, preserving projected vertices, to a single-edge voltage cover. -/
theorem rigidity_single_edge (φ : Row →+ A) :
    HasDyadic φ ∨ ∃ p ∈ coedges, ∃ a : A, Nonempty (graph φ ≃g singleEdge p.edge a) := by
  rcases rigidity_gauge φ with yes|⟨p,hp,a,h⟩
  · exact Or.inl yes
  · exact Or.inr ⟨p,hp,a,⟨gaugeIso φ p a h⟩⟩

#print axioms rigidity_single_edge
end AbelianVoltage.H7A
