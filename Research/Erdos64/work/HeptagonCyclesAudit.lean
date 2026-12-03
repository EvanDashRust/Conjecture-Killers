import Mathlib.Combinatorics.SimpleGraph.Paths

/-!
# Six heptagons force a cycle of length eight or sixteen

The graph theorem is `HeptagonFan.cycle_eight_or_sixteen` at the end.
Its hypothesis `Configuration G` asks for a copy of six disjoint heptagons
joined in the pattern of K₂,₄, with distinct attachment vertices on each
heptagon. Extra edges are allowed. The proof chooses two of the four routes,
finds suitable arcs, glues the arcs along the selected edges, and proves the
resulting Mathlib walk is a simple cycle. This settles a local case of Erdős 64.

`HeptagonFan.three_routes_can_fail` gives a sharp example for the number of
routes. Its bare three-route graph has degree-two vertices.

Checked with Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`, as pinned by the project.
-/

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

namespace HeptagonWalk

/-- Adjacent consecutive vertices with a prescribed condition on the final vertex. -/
def Consecutive {V : Type u} (R : V → V → Prop) (last : V → Prop) : List V → Prop
  | [] => True
  | [a] => last a
  | a :: b :: t => R a b ∧ Consecutive R last (b :: t)

instance decideConsecutive {V : Type u} (R : V → V → Prop) (last : V → Prop)
    [DecidableRel R] [DecidablePred last] : (xs : List V) → Decidable (Consecutive R last xs)
  | [] => isTrue trivial
  | [_] => inferInstanceAs (Decidable (last _))
  | a :: b :: t => by
      haveI := decideConsecutive R last (b :: t)
      exact inferInstanceAs (Decidable (R a b ∧ Consecutive R last (b :: t)))

private theorem mapConsecutive {V : Type u} {W : Type v}
    {R : V → V → Prop} {S : W → W → Prop} {f : V → W}
    {p : V → Prop} {q : W → Prop}
    (edge : ∀ a b, R a b → S (f a) (f b))
    (last : ∀ a, p a → q (f a)) :
    ∀ xs, Consecutive R p xs → Consecutive S q (xs.map f)
  | [], _ => trivial
  | [a], h => last a h
  | a :: b :: t, h =>
      ⟨edge a b h.1, mapConsecutive edge last (b :: t) h.2⟩

private theorem appendConsecutive {V : Type u} {R : V → V → Prop}
    {q : V → Prop} {b : V} {tail : List V} (hy : Consecutive R q (b :: tail)) :
    ∀ xs, Consecutive R (fun a => R a b) xs →
      Consecutive R q (xs ++ (b :: tail))
  | [], _ => hy
  | [_], h => ⟨h,hy⟩
  | _ :: c :: t, h => ⟨h.1, appendConsecutive hy (c :: t) h.2⟩

def RingEdge (a b : Fin 7) : Prop := a+1 = b ∨ b+1 = a

instance (a b : Fin 7) : Decidable (RingEdge a b) := by unfold RingEdge; infer_instance

private def arcTail (a b : Fin 7) (long : Bool) : List (Fin 7) :=
  let forward := (b.val + 7 - a.val) % 7
  let backward := (a.val + 7 - b.val) % 7
  let useForward := if long then backward < forward else forward ≤ backward
  if useForward then
    (List.range forward).map (fun i => a + Fin.ofNat 7 (i+1))
  else
    (List.range backward).map (fun i => a - Fin.ofNat 7 (i+1))

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1500000 in
private theorem arcs : ∀ (a b : Fin 7) (long : Bool), a ≠ b →
    let xs := a :: arcTail a b long
    xs.Nodup ∧ Consecutive RingEdge (· = b) xs ∧
      xs.length = 1 + HeptagonFan.arc (HeptagonFan.distance a b).val long := by decide +kernel

/-- Vertices in cyclic order, listing the initial vertex only once. -/
def SimpleCycle {V : Type u} (R : V → V → Prop) (xs : List V) : Prop :=
  xs.Nodup ∧ 3 ≤ xs.length ∧ ∃ a tail, xs = a :: tail ∧
    Consecutive R (fun b => R b a) xs

/-- Given four disjoint heptagons joined in cyclic order, a feasible choice of
four arcs yielding length eight or sixteen supplies an actual simple cycle. -/
theorem realizes {V : Type u} (R : V → V → Prop)
    (vertex : Fin 4 × Fin 7 → V) (hinj : Function.Injective vertex)
    (entry exit : Fin 4 → Fin 7) (different : ∀ i, entry i ≠ exit i)
    (ring : ∀ i a b, RingEdge a b → R (vertex (i,a)) (vertex (i,b)))
    (link : ∀ i, R (vertex (i,exit i)) (vertex (i+1,entry (i+1))))
    (feasible : HeptagonFan.DesiredLength
      (HeptagonFan.distance (entry 0) (exit 0)).val
      (HeptagonFan.distance (entry 1) (exit 1)).val
      (HeptagonFan.distance (entry 2) (exit 2)).val
      (HeptagonFan.distance (entry 3) (exit 3)).val) :
    ∃ xs : List V, SimpleCycle R xs ∧ (xs.length = 8 ∨ xs.length = 16) := by
  obtain ⟨b0,b1,b2,b3,hsize⟩ := feasible
  let choice : Fin 4 → Bool := fun i => [b0,b1,b2,b3][i.val]'(by simp)
  let coords (i : Fin 4) := entry i :: arcTail (entry i) (exit i) (choice i)
  let piece (i : Fin 4) := (coords i).map (fun k => vertex (i,k))
  have localSpec (i : Fin 4) := arcs (entry i) (exit i) (choice i) (different i)
  have step (i : Fin 4) :
      Consecutive R (fun v => R v (vertex (i+1,entry (i+1)))) (piece i) := by
    apply mapConsecutive (ring i)
    · intro a ha
      change a = exit i at ha
      exact ha ▸ link i
    · exact (localSpec i).2.1
  let vertices := ([0,1,2,3] : List (Fin 4)).flatMap piece
  have cycleEdges : Consecutive R (fun v => R v (vertex (0,entry 0))) vertices := by
    apply appendConsecutive (xs := piece 0)
    · apply appendConsecutive (xs := piece 1)
      · apply appendConsecutive (xs := piece 2)
        · simpa [piece, coords] using step 3
        · exact step 2
      · exact step 1
    · exact step 0
  have distinct : vertices.Nodup := by
    apply List.pairwise_flatMap.mpr
    constructor
    · intro i _
      exact List.Pairwise.map (fun k => vertex (i,k)) (fun a b hab heq =>
        hab (congrArg Prod.snd (hinj heq))) (localSpec i).1
    · apply List.Pairwise.imp (l := ([0,1,2,3] : List (Fin 4))) (R := (· ≠ ·)) _ (by decide)
      intro i j hij x hx y hy hxy
      obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
      obtain ⟨b, _, rfl⟩ := List.mem_map.mp hy
      exact hij (congrArg Prod.fst (hinj hxy))
  have size (i : Fin 4) : (piece i).length =
      1 + HeptagonFan.arc (HeptagonFan.distance (entry i) (exit i)).val (choice i) := by
    rw [List.length_map]
    exact (localSpec i).2.2
  have full : vertices.length = (piece 0).length + (piece 1).length +
      (piece 2).length + (piece 3).length := by
    simp [vertices, Nat.add_assoc]
  rw [size 0, size 1, size 2, size 3] at full
  change vertices.length = 1 + _ + (1 + _) + (1 + _) + (1 + _) at full
  change 4 + _ + _ + _ + _ = 8 ∨ 4 + _ + _ + _ + _ = 16 at hsize
  have lengthResult : vertices.length = 8 ∨ vertices.length = 16 := by
    rw [show choice 0 = b0 from rfl, show choice 1 = b1 from rfl,
      show choice 2 = b2 from rfl, show choice 3 = b3 from rfl] at full
    omega
  exact ⟨vertices, ⟨distinct, by omega, _, _, rfl, cycleEdges⟩, lengthResult⟩

end HeptagonWalk

namespace HeptagonSix

/-- The hubs have indices 0 and 1; the other four rings begin at index 2. -/
def middleRing (i : Fin 4) : Fin 6 := ⟨i.val+2, by have := i.isLt; omega⟩

private def four {α : Type u} (a b c d : α) (i : Fin 4) : α :=
  [a,b,c,d][i.val]'(by simp)

private theorem fourCases {P : Fin 4 → Prop} (a : P 0) (b : P 1) (c : P 2) (d : P 3) :
    ∀ i, P i := by
  intro i
  have cases : ∀ j : Fin 4, j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 := by decide
  rcases cases i with rfl|rfl|rfl|rfl <;> assumption

private theorem ringIndicesDistinct : ∀ i j : Fin 4, i < j →
    Function.Injective (four 0 (middleRing i) 1 (middleRing j)) := by
  unfold Function.Injective
  decide +kernel

private theorem distanceSymm : ∀ a b, HeptagonFan.distance a b = HeptagonFan.distance b a := by
  decide +kernel

private theorem distancePos : ∀ a b : Fin 7, a ≠ b → 0 < (HeptagonFan.distance a b).val := by
  decide +kernel

private def middleCode (a b : Fin 7) : Fin 3 :=
  ⟨(HeptagonFan.distance a b).val - 1, by have := (HeptagonFan.distance a b).isLt; omega⟩

private theorem decode (a b : Fin 7) (hne : a ≠ b) :
    (middleCode a b).val + 1 = (HeptagonFan.distance a b).val := by
  have := distancePos a b hne
  change (HeptagonFan.distance a b).val - 1 + 1 = (HeptagonFan.distance a b).val
  omega

/-- Six disjoint heptagons in an arbitrary graph, with the eight links of
K₂,₄ landing at distinct ports on each ring, contain a simple C₈ or C₁₆. -/
theorem cycle_of_fan {V : Type u} (R : V → V → Prop) (symm : ∀ x y, R x y → R y x)
    (vertex : Fin 6 × Fin 7 → V) (inj : Function.Injective vertex)
    (left right nearLeft nearRight : Fin 4 → Fin 7)
    (leftDistinct : Function.Injective left) (rightDistinct : Function.Injective right)
    (midDistinct : ∀ i, nearLeft i ≠ nearRight i)
    (ring : ∀ i a b, HeptagonWalk.RingEdge a b → R (vertex (i,a)) (vertex (i,b)))
    (leftLink : ∀ i, R (vertex (0,left i)) (vertex (middleRing i,nearLeft i)))
    (rightLink : ∀ i, R (vertex (1,right i)) (vertex (middleRing i,nearRight i))) :
    ∃ xs : List V, HeptagonWalk.SimpleCycle R xs ∧ (xs.length = 8 ∨ xs.length = 16) := by
  let route (i : Fin 4) : HeptagonFan.Route :=
    ⟨left i, right i, middleCode (nearLeft i) (nearRight i)⟩
  obtain ⟨i,j,hij,⟨l,r,m,n,hsize⟩⟩ :=
    HeptagonFan.two_routes_lift route leftDistinct rightDistinct
  have hne : i ≠ j := Fin.ne_of_lt hij
  let rings := four 0 (middleRing i) 1 (middleRing j)
  let entry := four (left j) (nearLeft i) (right i) (nearRight j)
  let exit := four (left i) (nearRight i) (right j) (nearLeft j)
  apply HeptagonWalk.realizes R (fun p => vertex (rings p.1,p.2)) _ entry exit
  · exact fourCases (fun h => hne (leftDistinct h.symm)) (midDistinct i)
        (fun h => hne (rightDistinct h)) (Ne.symm (midDistinct j))
  · exact fun k => ring (rings k)
  · exact fourCases (leftLink i) (symm _ _ (rightLink i)) (rightLink j) (symm _ _ (leftLink j))
  · let length (a b : Fin 7) (long : Bool) := HeptagonFan.arc (HeptagonFan.distance a b).val long
    change 4 + length (left i) (left j) l + length (right i) (right j) r +
        HeptagonFan.arc ((middleCode (nearLeft i) (nearRight i)).val+1) m +
        HeptagonFan.arc ((middleCode (nearLeft j) (nearRight j)).val+1) n = 8 ∨
      4 + length (left i) (left j) l + length (right i) (right j) r +
        HeptagonFan.arc ((middleCode (nearLeft i) (nearRight i)).val+1) m +
        HeptagonFan.arc ((middleCode (nearLeft j) (nearRight j)).val+1) n = 16 at hsize
    rw [decode _ _ (midDistinct i), decode _ _ (midDistinct j)] at hsize
    refine ⟨l,m,r,n,?_⟩
    change 4 + length (left j) (left i) l + length (nearLeft i) (nearRight i) m +
        length (right i) (right j) r + length (nearRight j) (nearLeft j) n = 8 ∨
      4 + length (left j) (left i) l + length (nearLeft i) (nearRight i) m +
        length (right i) (right j) r + length (nearRight j) (nearLeft j) n = 16
    dsimp only [length] at *
    rw [distanceSymm (left j) (left i), distanceSymm (nearRight j) (nearLeft j)]
    omega
  · intro a b heq
    have coords := inj heq
    have hf : rings a.fst = rings b.fst := congrArg (fun p : Fin 6 × Fin 7 => p.1) coords
    have hs : a.snd = b.snd := congrArg (fun p : Fin 6 × Fin 7 => p.2) coords
    exact Prod.ext (ringIndicesDistinct i j hij hf) hs

end HeptagonSix

namespace HeptagonFan

open SimpleGraph

theorem cycle_of_cyclic_list {V : Type*} {G : SimpleGraph V}
    (vertices : List V) (hn : vertices ≠ []) (hlen : 3 ≤ vertices.length)
    (distinct : vertices.Nodup) (chain : vertices.IsChain G.Adj)
    (closing : G.Adj (vertices.getLast hn) (vertices.head hn)) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = vertices.length := by
  let p := SimpleGraph.Walk.ofSupport vertices hn chain
  have hp : p.IsPath := by
    simpa [SimpleGraph.Walk.isPath_def, p, SimpleGraph.Walk.support_ofSupport] using distinct
  have plen : p.length = vertices.length - 1 := SimpleGraph.Walk.length_ofSupport hn chain
  use vertices.getLast hn, p.cons closing
  have length_eq : (p.cons closing).length = vertices.length := by
    rw [SimpleGraph.Walk.length_cons, plen]
    omega
  refine ⟨SimpleGraph.Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_, ?_⟩, length_eq⟩
  · rw [SimpleGraph.Walk.tail_cons]
    exact (SimpleGraph.Walk.isPath_copy p _ _).mpr hp
  · rwa [length_eq]

private theorem chain_and_last {V : Type*} {R : V → V → Prop} {last : V → Prop}
    (a : V) (tail : List V) (h : HeptagonWalk.Consecutive R last (a :: tail)) :
    (a :: tail).IsChain R ∧ last ((a :: tail).getLast (by simp)) := by
  induction tail generalizing a with
  | nil => exact ⟨.singleton _, h⟩
  | cons b rest ih =>
    obtain ⟨chain, endpoint⟩ := ih b h.2
    exact ⟨List.isChain_cons_cons.mpr ⟨h.1, chain⟩, endpoint⟩

theorem mathlib_cycle {V : Type*} {G : SimpleGraph V} {xs : List V}
    (h : HeptagonWalk.SimpleCycle G.Adj xs) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = xs.length := by
  obtain ⟨distinct, hlen, a, tail, rfl, edges⟩ := h
  obtain ⟨chain, closing⟩ := chain_and_last a tail edges
  exact cycle_of_cyclic_list _ (by simp) hlen distinct chain closing

/-- Six vertex-disjoint heptagons joined along the eight edges of K₂,₄.
The two hubs are rings 0 and 1. Ring i+2 links the two hubs via route i.
Additional edges of the host graph are unrestricted. -/
structure Configuration {V : Type*} (G : SimpleGraph V) where
  vertex : Fin 6 × Fin 7 → V
  distinct : Function.Injective vertex
  left : Fin 4 → Fin 7
  right : Fin 4 → Fin 7
  nearLeft : Fin 4 → Fin 7
  nearRight : Fin 4 → Fin 7
  leftDistinct : Function.Injective left
  rightDistinct : Function.Injective right
  middleDistinct : ∀ i, nearLeft i ≠ nearRight i
  ring : ∀ i a b, HeptagonWalk.RingEdge a b → G.Adj (vertex (i,a)) (vertex (i,b))
  leftLink : ∀ i, G.Adj (vertex (0,left i)) (vertex (HeptagonSix.middleRing i,nearLeft i))
  rightLink : ∀ i, G.Adj (vertex (1,right i)) (vertex (HeptagonSix.middleRing i,nearRight i))

/-- The cycle is a simple cycle in Mathlib's sense, as required by Erdős 64. -/
theorem cycle_eight_or_sixteen {V : Type*} {G : SimpleGraph V} (cfg : Configuration G) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length = 8 ∨ c.length = 16) := by
  obtain ⟨xs, simple, lengths⟩ := HeptagonSix.cycle_of_fan G.Adj (fun _ _ h => h.symm)
    cfg.vertex cfg.distinct cfg.left cfg.right cfg.nearLeft cfg.nearRight
    cfg.leftDistinct cfg.rightDistinct cfg.middleDistinct cfg.ring cfg.leftLink cfg.rightLink
  obtain ⟨v, c, cycle, hlen⟩ := mathlib_cycle simple
  exact ⟨v, c, cycle, hlen ▸ lengths⟩

end HeptagonFan

#print axioms HeptagonFan.cycle_eight_or_sixteen
#print axioms HeptagonFan.three_routes_can_fail
