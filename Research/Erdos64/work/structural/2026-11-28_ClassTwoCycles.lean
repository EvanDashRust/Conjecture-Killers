import Std

namespace ClassTwoCycles

structure Vertex where
  x : Int
  y : Int
  z : Int
  right : Bool
  deriving DecidableEq, Repr

def origin : Vertex := ⟨0,0,0,false⟩

/-- Follow an edge with shift 1, a, or b. Modulus zero retains the integer
central coordinate, witnessing a cycle in the free class-two group. -/
def move (m : Int) (narrow : Bool) (p q : Int) (v : Vertex) (label : Nat) : Vertex :=
  let s : Int := if v.right then -1 else 1
  let x := v.x + if label = 1 then s else 0
  let y := v.y + if label = 2 then s else 0
  let z := v.z + if label = 2 then s*v.x else 0
  if narrow then ⟨x%2,y%2,(z-p*(x/2)-q*(y/2))%m,!v.right⟩
  else ⟨x,y,z%m,!v.right⟩

def walk (step : Vertex → Nat → Vertex) (v : Vertex) : List Nat → List Vertex
  | [] => [v]
  | l :: ls => v :: walk step (step v l) ls

def largeWord := [0,1,0,1,2,0,1,2,1,0,1,0,2,1,0,2]
def threeWord := [0,1,0,1,2,0,1,0,1,2,0,1,2,0,1,2]
def twoX := [0,1,0,1,0,1,2,0,1,2,1,0,2,0,1,2]
def twoY := [0,1,0,2,0,2,1,0,2,1,2,0,2,0,1,2]

def modelWord (p q : Bool) : List Nat :=
  if p = q then [0,1,0,2,0,1,0,2,0,1,0,2,0,1,0,2]
  else if p then [0,1,0,1,0,1,0,2,0,1,0,1,0,1,0,2]
  else [0,1,0,2,0,2,0,2,0,1,0,2,0,2,0,2]

def separated (bound : Nat) (v w : Vertex) : Bool :=
  if v.right != w.right then true
  else if v.x != w.x || v.y != w.y then
    (v.x-w.x).natAbs ≤ bound && (v.y-w.y).natAbs ≤ bound
  else v.z != w.z && (v.z-w.z).natAbs ≤ bound

/-- Under a² outside the central commutator subgroup, horizontal difference
±2 in the x coordinate only cannot be a collision. The y case is symmetric. -/
def separatedTwo (xAxis : Bool) (v w : Vertex) : Bool :=
  v.right != w.right || (v.x-w.x)%2 != 0 || (v.y-w.y)%2 != 0 ||
  (v.x == w.x && v.y == w.y && v.z != w.z) ||
  (if xAxis then ((v.x-w.x).natAbs == 2 && v.y == w.y)
   else ((v.y-w.y).natAbs == 2 && v.x == w.x))

def valid (step : Vertex → Nat → Vertex) (apart : Vertex → Vertex → Bool)
    (labels : List Nat) : Prop :=
  let vertices := walk step origin labels
  labels.length = 16 ∧ (labels.all (·<3)) = true ∧ vertices.getLast? = some origin ∧
    vertices.dropLast.Pairwise (fun v w => apart v w = true)

instance (step : Vertex → Nat → Vertex) (apart : Vertex → Vertex → Bool) (ls : List Nat) :
    Decidable (valid step apart ls) := by unfold valid; infer_instance

theorem large : valid (move 0 false 0 0) (separated 3) largeWord := by decide +kernel
theorem three : valid (move 3 false 0 0) (separated 2) threeWord := by decide +kernel
theorem two_x : valid (move 2 false 0 0) (separatedTwo true) twoX := by decide +kernel
theorem two_y : valid (move 2 false 0 0) (separatedTwo false) twoY := by decide +kernel
theorem eight_element_models : ∀ p q : Bool,
    valid (move 2 true (if p then 1 else 0) (if q then 1 else 0))
      (fun v w => v != w) (modelWord p q) := by decide +kernel

#print axioms large
#print axioms three
#print axioms two_x
#print axioms two_y
#print axioms eight_element_models

end ClassTwoCycles
