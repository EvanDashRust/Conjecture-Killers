import Std

/- Each selected middle vertex of a polygon consumes the three-vertex arc
   centred there. The two neighbours of a middle carry the external spokes. -/
namespace RingOverlap

def forward (m x : Nat) : Nat := ((x <<< 1) % 2^m) ||| (x >>> (m-1))
def backward (m x : Nat) : Nat := (x >>> 1) ||| ((x % 2) <<< (m-1))

def disjointArcs (m centers : Nat) : Bool :=
  centers &&& forward m centers == 0 &&
  centers &&& forward m (forward m centers) == 0

def endpointSets (m : Nat) : List Nat :=
  ((List.range (2^m)).filter (disjointArcs m)).map
    (fun centers => forward m centers ||| backward m centers)

def evenWeight (m x : Nat) : Bool :=
  !(List.range m).foldl (fun a i => xor a (x.testBit i)) false

def pentagonEquations (x : Nat) : Bool :=
  evenWeight 5 x && evenWeight 5 (x &&& forward 5 x)

def hexagonEquations (x : Nat) : Bool :=
  let e := fun j => x.testBit (2*j)
  let o := fun j => x.testBit ((2*j+3)%6)
  !(xor (e 0) (xor (e 1) (e 2))) &&
  !(xor (o 0) (xor (o 1) (o 2))) &&
  !(xor ((e 0) && (o 1)) ((e 1) && (o 0)))

theorem pentagon_routes : ∀ x : Fin 32,
    (endpointSets 5).contains x.val = pentagonEquations x.val := by decide +kernel

theorem hexagon_routes : ∀ x : Fin 64,
    (endpointSets 6).contains x.val = hexagonEquations x.val := by decide +kernel

theorem septagon_cardinality : (endpointSets 7).eraseDups.length = 15 := by decide +kernel

#print axioms pentagon_routes
#print axioms hexagon_routes
#print axioms septagon_cardinality
end RingOverlap
