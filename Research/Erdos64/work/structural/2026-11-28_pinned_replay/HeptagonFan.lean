import Std

/-!
A local certificate for the Erdős–Gyárfás conjecture.
Replace each vertex of a K₂,₄ by a vertex-disjoint 7-cycle and attach its
incident edges to distinct ports. The resulting graph contains a C₈ or C₁₆.
The theorem below formalizes the choices of the quotient 4-cycle and its
four arcs. Interpreting these as a simple cycle in a graph uses disjointness
of the four heptagons.
-/
namespace HeptagonFan

/-- A two-edge route between the hubs. The two ports are numbered cyclically
from 0 to 6. At the intermediate heptagon the port distance is middle.val+1. -/
structure Route where
  left : Fin 7
  right : Fin 7
  middle : Fin 3
  deriving DecidableEq

def distance (a b : Fin 7) : Fin 4 :=
  let forward := (a.val+7-b.val) % 7
  ⟨min forward (7-forward), by
    have h : forward < 7 := Nat.mod_lt _ (by decide)
    omega⟩

def arc (d : Nat) (long : Bool) : Nat := if long then 7-d else d

/-- The four inter-heptagon edges plus a choice of four internal arcs. -/
def DesiredLength (d₁ d₂ d₃ d₄ : Nat) : Prop :=
  ∃ l₁ l₂ l₃ l₄ : Bool,
    let n := 4 + arc d₁ l₁ + arc d₂ l₂ + arc d₃ l₃ + arc d₄ l₄
    n = 8 ∨ n = 16

instance (a b c d : Nat) : Decidable (DesiredLength a b c d) := by
  unfold DesiredLength
  infer_instance

def Lifts (u v : Route) : Prop :=
  DesiredLength (distance u.left v.left).val (distance u.right v.right).val
    (u.middle.val+1) (v.middle.val+1)

/- Among four distances in {1,2,3}, the multisets failing to reach 8 or 16
are {2,2,2,2}, {1,1,3,3} and {1,1,1,2}, uniquely identified by products. -/
private def badProduct (a b c d : Nat) : Bool :=
  let product := a*b*c*d
  product == 16 || product == 9 || product == 2

private theorem classifyTurns : ∀ a b : Fin 4, ∀ c d : Fin 3,
    0 < a.val → 0 < b.val →
    (badProduct a.val b.val (c.val+1) (d.val+1) = false ↔
      DesiredLength a.val b.val (c.val+1) (d.val+1)) := by decide +kernel

private def bad (u v : Route) : Bool :=
  badProduct (distance u.left v.left).val (distance u.right v.right).val
    (u.middle.val+1) (v.middle.val+1)

private def routes : List Route :=
  (List.finRange 7).flatMap fun l =>
    (List.finRange 7).flatMap fun r =>
      (List.finRange 3).map fun m => ⟨l,r,m⟩

private theorem mem_routes (u : Route) : u ∈ routes := by
  apply List.mem_flatMap.mpr
  refine ⟨u.left, List.mem_finRange _, List.mem_flatMap.mpr ?_⟩
  exact ⟨u.right, List.mem_finRange _, List.mem_map.mpr ⟨u.middle, List.mem_finRange _, rfl⟩⟩

private def anchor (m : Fin 3) : Route := ⟨0,0,m⟩
private def neighbors (m : Fin 3) : List Route := routes.filter (bad (anchor m))

/- Verify that the bad neighbors of any normalized first route have no bad
triangle. This rules out a four-route configuration where all pairs fail. -/
set_option maxRecDepth 12000 in
set_option maxHeartbeats 3000000 in
private theorem checkNeighbors : ∀ m : Fin 3,
    (neighbors m).all (fun x => (neighbors m).all (fun y =>
      !bad x y || (neighbors m).all (fun z => !(bad x z && bad y z)))) = true := by
  decide +kernel

private theorem noBadTriangle (m : Fin 3) (x y z : Route)
    (hx : bad (anchor m) x = true) (hy : bad (anchor m) y = true)
    (hz : bad (anchor m) z = true) (hxy : bad x y = true)
    (hxz : bad x z = true) (hyz : bad y z = true) : False := by
  have mem (t : Route) (h : bad (anchor m) t = true) : t ∈ neighbors m :=
    List.mem_filter.mpr ⟨mem_routes _, h⟩
  have h := List.all_eq_true.mp (List.all_eq_true.mp (checkNeighbors m) x (mem x hx)) y (mem y hy)
  simp only [hxy, Bool.not_true, Bool.false_or] at h
  have h' := List.all_eq_true.mp h z (mem z hz)
  simp [hxz, hyz] at h'

private def rotatePort (o p : Fin 7) : Fin 7 :=
  ⟨(p.val+7-o.val) % 7, Nat.mod_lt _ (by decide)⟩

private theorem rotateSelf : ∀ o : Fin 7, rotatePort o o = 0 := by decide +kernel
private theorem rotateDistance : ∀ o a b : Fin 7,
    distance (rotatePort o a) (rotatePort o b) = distance a b := by decide +kernel
private theorem distancePositive : ∀ a b : Fin 7, a ≠ b → 0 < (distance a b).val := by
  decide +kernel

private def normalize (o u : Route) : Route :=
  ⟨rotatePort o.left u.left, rotatePort o.right u.right, u.middle⟩

private theorem normalizeBad (o u v : Route) : bad (normalize o u) (normalize o v) = bad u v := by
  simp [bad, normalize, rotateDistance]

/-- For four routes through distinct intermediate heptagons, each using a
different port at each hub, two routes close to a cycle of length 8 or 16.
The existential Booleans inside Lifts select all four arcs explicitly. -/
theorem two_routes_lift (r : Fin 4 → Route)
    (leftDistinct : Function.Injective (fun i => (r i).left))
    (rightDistinct : Function.Injective (fun i => (r i).right)) :
    ∃ i j : Fin 4, i < j ∧ Lifts (r i) (r j) := by
  apply Classical.byContradiction
  intro hn
  have badPair (i j : Fin 4) (hij : i < j) : bad (r i) (r j) = true := by
    have hne : i ≠ j := Fin.ne_of_lt hij
    cases hb : bad (r i) (r j) with
    | true => rfl
    | false =>
      have h := classifyTurns (distance (r i).left (r j).left) (distance (r i).right (r j).right)
        (r i).middle (r j).middle (distancePositive _ _ (fun h => hne (leftDistinct h)))
        (distancePositive _ _ (fun h => hne (rightDistinct h)))
      exact False.elim (hn ⟨i,j,hij,h.mp hb⟩)
  have origin : normalize (r 0) (r 0) = anchor (r 0).middle := by
    simp [normalize, anchor, rotateSelf]
  have pair (i j : Fin 4) (hij : i < j) :
      bad (normalize (r 0) (r i)) (normalize (r 0) (r j)) = true := by
    rw [normalizeBad]
    exact badPair i j hij
  have first (j : Fin 4) (hj : 0 < j) := pair 0 j hj
  simp only [origin] at first
  exact noBadTriangle _ _ _ _ (first 1 (by decide)) (first 2 (by decide)) (first 3 (by decide))
    (pair 1 2 (by decide)) (pair 1 3 (by decide)) (pair 2 3 (by decide))

/-- A three-route example with genuine distances 1,2,2 in the intermediate
heptagons. In the bare K₂,₃ expansion, every cycle using external edges
projects to a simple four-cycle: visiting a base vertex twice would require
four distinct external edges at that vertex. -/
def sharpRoutes (i : Fin 3) : Route :=
  match i.val with
  | 0 => ⟨0,0,0⟩
  | 1 => ⟨1,1,1⟩
  | _ => ⟨6,6,1⟩

theorem three_routes_can_fail :
    Function.Injective (fun i => (sharpRoutes i).left) ∧
    Function.Injective (fun i => (sharpRoutes i).right) ∧
    ∀ i j : Fin 3, i < j → ¬ Lifts (sharpRoutes i) (sharpRoutes j) := by
  unfold Function.Injective Lifts
  decide +kernel

end HeptagonFan

#print axioms HeptagonFan.two_routes_lift
#print axioms HeptagonFan.three_routes_can_fail
