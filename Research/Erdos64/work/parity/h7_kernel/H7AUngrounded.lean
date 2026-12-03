import H7AGauge

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7A

variable {A : Type*} [AddCommGroup A]

def basisElement {n : Nat} (i j : Fin n) : ℤ := if i=j then 1 else 0

def coordinates {n : Nat} (values : Fin n → A) : List (Fin n) → ((Fin n → ℤ) →+ A)
  | [] => 0
  | i::tail =>
    (intAction (values i)).comp (⟨⟨fun r => r i, rfl⟩, fun _ _ => rfl⟩) +
      coordinates values tail

theorem coordinates_basis {n : Nat} (values : Fin n → A) (i : Fin n) (xs : List (Fin n))
    (nd : xs.Nodup) : coordinates values xs (basisElement i) =
      if i ∈ xs then values i else 0 := by
  induction xs with
  | nil => simp [coordinates]
  | cons j js ih =>
    have hn := (List.nodup_cons.mp nd).1
    have ht := (List.nodup_cons.mp nd).2
    change (basisElement i j) • values j + coordinates values js (basisElement i) = _
    rw [ih ht]
    by_cases h : i=j
    · subst j
      simp [basisElement, hn]
    · simp [basisElement, h]

def finiteHom {n : Nat} (values : Fin n → A) : (Fin n → ℤ) →+ A :=
  coordinates values (List.finRange n)

theorem finiteHom_basis {n : Nat} (values : Fin n → A) (i : Fin n) :
    finiteHom values (basisElement i) = values i := by
  simpa [finiteHom, List.mem_finRange] using coordinates_basis values i
    (List.finRange n) (List.nodup_finRange n)

def allEdge (i : Fin 9) : Fin 7 × Fin 7 :=
  let p := edges[i.val]'(by simp [edges])
  (⟨p.1 % 7, by omega⟩, ⟨p.2 % 7, by omega⟩)

abbrev FullRow := Fin 9 → ℤ

def toPair (j : Fin 9) : Nat × Nat := ((allEdge j).1.val,(allEdge j).2.val)
def universalPotential (x : Fin 7) (j : Fin 9) : ℤ := potential (toPair j) x
def cycleCoordinate (i : Fin 3) (j : Fin 9) : ℤ :=
  let z := chord i
  edgeSign (toPair j) z.1 z.2 + universalPotential z.1 j - universalPotential z.2 j
def groundMap : Row →+ FullRow := finiteHom cycleCoordinate

theorem orientedSupports : ∀ (u v : Fin 7), base.Adj u v →
    ∃ i : Fin 9, ((allEdge i = (u,v)) ∧
      ∀ j, cotreeLabel allEdge u v j = basisElement i j) ∨
      ((allEdge i = (v,u)) ∧ ∀ j, cotreeLabel allEdge u v j = -(basisElement i j)) := by
  decide +kernel

theorem universalIdentity : ∀ (u v : Fin 7), base.Adj u v → ∀ j,
    groundMap (cotreeLabel chord u v) j =
      cotreeLabel allEdge u v j + universalPotential u j - universalPotential v j := by
  decide +kernel

def integrate (ω : Fin 7 → Fin 7 → A) : FullRow →+ A :=
  finiteHom (fun k => ω (allEdge k).1 (allEdge k).2)

theorem integrate_edge (ω : Fin 7 → Fin 7 → A) (anti : ∀ u v, ω v u = -ω u v)
    (u v : Fin 7) (e : base.Adj u v) : integrate ω (cotreeLabel allEdge u v) = ω u v := by
  obtain ⟨i,h|h⟩ := orientedSupports u v e
  · rw [funext h.2, integrate, finiteHom_basis, h.1]
  · have reverse : cotreeLabel allEdge u v = -basisElement i := funext h.2
    rw [reverse, map_neg, integrate, finiteHom_basis, h.1]
    exact (anti v u).symm

abbrev ungrounded (ω : Fin 7 → Fin 7 → A) (anti : ∀ u v, ω v u = -ω u v) :=
  cover base ω anti (AddMonoidHom.id A)

def normalize (ω : Fin 7 → Fin 7 → A) : Row →+ A := (integrate ω).comp groundMap

theorem normalizedEdge (ω : Fin 7 → Fin 7 → A) (anti : ∀ u v, ω v u = -ω u v)
    (u v : Fin 7) (e : base.Adj u v) : normalize ω (cotreeLabel chord u v) =
      ω u v + integrate ω (universalPotential u) - integrate ω (universalPotential v) := by
  change integrate ω (groundMap (cotreeLabel chord u v)) = _
  have eq : groundMap (cotreeLabel chord u v) =
      cotreeLabel allEdge u v + universalPotential u - universalPotential v :=
    funext (universalIdentity u v e)
  rw [eq, map_sub, map_add, integrate_edge ω anti _ _ e]

def normalizeIso (ω : Fin 7 → Fin 7 → A) (anti : ∀ u v, ω v u = -ω u v) :
    graph (normalize ω) ≃g ungrounded ω anti where
  toEquiv := {
    toFun := fun x => (x.1, x.2 + integrate ω (universalPotential x.1))
    invFun := fun x => (x.1, x.2 - integrate ω (universalPotential x.1))
    left_inv := by intro x; simp
    right_inv := by intro x; simp }
  map_rel_iff' := by
    intro x y
    change (base.Adj x.1 y.1 ∧ y.2 + integrate ω (universalPotential y.1) =
      (x.2 + integrate ω (universalPotential x.1)) + ω x.1 y.1) ↔
      base.Adj x.1 y.1 ∧ y.2 = x.2 + normalize ω (cotreeLabel chord x.1 y.1)
    apply and_congr_right
    intro edge
    have shift : (x.2 + normalize ω (cotreeLabel chord x.1 y.1)) +
       integrate ω (universalPotential y.1) =
       (x.2 + integrate ω (universalPotential x.1)) + ω x.1 y.1 := by
      rw [normalizedEdge _ anti _ _ edge, add_assoc, sub_add_cancel]
      rw [add_comm (ω x.1 y.1), add_assoc]
    rw [← shift]
    simp

/-- Every antisymmetric abelian voltage assignment on the actual edges of H7A
has a dyadic simple cycle in its cover, or is gauge-equivalent to a single edge. -/
theorem arbitrary_rigidity (ω : Fin 7 → Fin 7 → A) (anti : ∀ u v, ω v u = -ω u v) :
    (∃ (x : Fin 7 × A) (c : (ungrounded ω anti).Walk x x), c.IsCycle ∧
      (c.length=8 ∨ c.length=16 ∨ c.length=32)) ∨
    ∃ p ∈ coedges, ∃ a : A, Nonempty (ungrounded ω anti ≃g singleEdge p.edge a) := by
  let f := normalizeIso ω anti
  rcases rigidity_single_edge (normalize ω) with ⟨x,c,hc,hlen⟩|⟨p,hp,a,⟨g⟩⟩
  · left
    refine ⟨f x, c.map f.toHom, ?_, ?_⟩
    · exact (SimpleGraph.Walk.isCycle_map_iff_of_injective f.injective).mpr hc
    · simpa only [SimpleGraph.Walk.length_map] using hlen
  · exact Or.inr ⟨p,hp,a,⟨f.symm.trans g⟩⟩

#print axioms arbitrary_rigidity
end AbelianVoltage.H7A
