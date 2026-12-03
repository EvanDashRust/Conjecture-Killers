import H7LocalRings
namespace H7MixedLocalRings
open H7LocalRings (Path Stem Theta)
set_option maxRecDepth 100000
set_option maxHeartbeats 0
abbrev Edge := Nat × Nat
structure TurnRow where
  n : Nat
  ab : Edge
  potential : Nat
  lo : Nat
  hi : Nat
  fullHi : Nat
  balanced : List Path
  full : List Path
  deriving Inhabited
structure AttachRow where
  n : Nat
  root : Nat
  toll : Int
  lens : List Nat
  routes : List Path
  costs : List Nat
  stems : List Stem
  deriving Inhabited
structure Gauge where
  edge : Edge
  sign : Int
  potentials : List Int
  deriving Inhabited
structure Winding where
  ab : Edge
  edge : Edge
  routes : List Path
  deriving Inhabited
structure CleanSig where
  h : Nat
  d : Nat
  other : List Nat
  middle : Nat
  deriving Inhabited
def turnTable : Array TurnRow := #[
  ⟨7,(0,1),0,3,7,7,[[0,5,1],[0,5,3,1],[0,6,4,3,1],[0,6,2,4,3,1],[0,6,2,4,3,5,1]],[[0,5,1],[0,5,3,1],[0,6,4,3,1],[0,6,2,4,3,1],[0,6,2,4,3,5,1]]⟩,
  ⟨7,(0,2),0,3,7,7,[[0,6,2],[0,6,4,2],[0,5,3,4,2],[0,5,1,3,4,2],[0,5,1,3,4,6,2]],[[0,6,2],[0,6,4,2],[0,5,3,4,2],[0,5,1,3,4,2],[0,5,1,3,4,6,2]]⟩,
  ⟨7,(1,2),0,4,7,7,[[1,3,4,2],[1,3,4,6,2],[1,3,5,0,6,2],[1,3,5,0,6,4,2]],[[1,3,4,2],[1,3,4,6,2],[1,3,5,0,6,2],[1,3,5,0,6,4,2]]⟩,
  ⟨15,(0,1),21842,6,14,15,[[0,13,5,6,14,1],[0,13,5,6,8,14,1],[0,9,3,7,5,6,14,1],[0,9,3,7,5,6,8,14,1],[0,9,3,7,5,6,8,4,10,1],[0,9,3,7,5,6,8,4,12,10,1],[0,9,3,7,5,6,14,8,4,12,10,1],[0,9,3,7,13,5,6,14,8,4,12,10,1],[0,9,11,3,7,13,5,6,14,8,4,12,10,1]],[[0,13,5,6,14,1],[0,9,11,2,12,10,1],[0,9,3,7,5,6,14,1],[0,9,3,7,5,6,8,14,1],[0,9,3,7,5,6,8,4,10,1],[0,9,3,7,5,6,8,4,12,10,1],[0,9,3,7,5,6,14,8,4,12,10,1],[0,9,3,7,13,5,6,14,8,4,12,10,1],[0,9,11,3,7,13,5,6,14,8,4,12,10,1],[0,13,5,7,3,9,11,2,12,10,4,8,6,14,1]]⟩,
  ⟨15,(0,2),0,4,8,15,[[0,9,11,2],[0,9,3,11,2],[0,13,7,3,11,2],[0,13,5,7,3,11,2],[0,13,5,7,3,9,11,2]],[[0,9,11,2],[0,9,3,11,2],[0,13,7,3,11,2],[0,13,5,7,3,11,2],[0,13,5,6,8,4,12,2],[0,13,5,6,8,4,10,12,2],[0,9,3,7,5,6,8,4,12,2],[0,9,3,7,5,6,8,4,10,12,2],[0,9,3,7,5,6,8,14,1,10,12,2],[0,9,3,7,5,6,8,14,1,10,4,12,2],[0,9,3,7,13,5,6,8,14,1,10,4,12,2],[0,9,11,3,7,13,5,6,8,14,1,10,4,12,2]]⟩,
  ⟨15,(1,2),0,4,8,15,[[1,10,12,2],[1,10,4,12,2],[1,14,8,4,12,2],[1,14,6,8,4,12,2],[1,14,6,8,4,10,12,2]],[[1,10,12,2],[1,10,4,12,2],[1,14,8,4,12,2],[1,14,6,8,4,12,2],[1,14,6,5,7,3,11,2],[1,14,6,5,7,3,9,11,2],[1,10,4,8,6,5,7,3,11,2],[1,10,4,8,6,5,7,3,9,11,2],[1,10,4,8,6,5,7,13,0,9,11,2],[1,10,4,8,6,5,7,13,0,9,3,11,2],[1,10,4,8,14,6,5,7,13,0,9,3,11,2],[1,10,12,4,8,14,6,5,7,13,0,9,3,11,2]]⟩]

def attachTable : Array AttachRow := #[
  ⟨7,0,0,[4,5,6,7],[[1,3,4,2],[1,3,4,6,2],[1,3,5,0,6,2],[1,3,5,0,6,4,2]],[5,6,7,8,9],[([1,5,0,6,2],[0]),([1,3,5,0,6,2],[0]),([1,3,4,6,2],[0,6]),([1,3,4,2],[0,5,1]),([1,3,4,6,2],[0,5,1])]⟩,
  ⟨7,1,0,[3,4,5,6,7],[[0,6,2],[0,6,4,2],[0,5,3,4,2],[0,5,1,3,4,2],[0,5,1,3,4,6,2]],[6,7,8,9,10,11],[([0,5,1,3,4,2],[1]),([0,5,1,3,4,6,2],[1]),([0,5,3,4,6,2],[1,5]),([0,6,2],[1,3,5,0]),([0,6,4,2],[1,3,5,0]),([0,6,2],[1,5,3,4,6])]⟩,
  ⟨7,2,0,[3,4,5,6,7],[[0,5,1],[0,5,3,1],[0,6,4,3,1],[0,6,2,4,3,1],[0,6,2,4,3,5,1]],[6,7,8,9,10,11],[([0,6,2,4,3,1],[2]),([0,5,1],[2,6,0]),([0,5,3,1],[2,6,0]),([0,5,1],[2,4,6,0]),([0,5,3,1],[2,4,6,0]),([0,5,1],[2,6,4,3,5])]⟩,
  ⟨15,0,-1,[8,9,10,11,12,13,14,15],[[1,14,6,5,7,3,11,2],[1,14,6,5,7,3,9,11,2],[1,10,4,8,6,5,7,3,11,2],[1,10,4,8,6,5,7,3,9,11,2],[1,10,4,8,6,5,7,13,0,9,11,2],[1,10,4,8,6,5,7,13,0,9,3,11,2],[1,10,4,8,14,6,5,7,13,0,9,3,11,2],[1,10,12,4,8,14,6,5,7,13,0,9,3,11,2]],[9,10,11,12,13,14,15,16,17],[([1,14,6,5,13,0,9,11,2],[0]),([1,14,6,5,7,13,0,9,11,2],[0]),([1,10,4,8,6,5,13,0,9,11,2],[0]),([1,10,4,8,6,5,7,13,0,9,11,2],[0]),([1,10,4,8,6,5,7,3,9,11,2],[0,9]),([1,10,4,8,6,5,7,3,11,2],[0,13,5]),([1,10,4,8,6,5,7,3,9,11,2],[0,13,5]),([1,10,4,8,14,6,5,7,3,9,11,2],[0,13,5]),([1,10,12,4,8,14,6,5,7,3,9,11,2],[0,13,5])]⟩,
  ⟨15,0,0,[4,5,6,7,8],[[1,10,12,2],[1,10,4,12,2],[1,14,8,4,12,2],[1,14,6,8,4,12,2],[1,14,6,8,4,10,12,2]],[10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26],[([1,10,12,2],[0,9,11,2]),([1,10,4,12,2],[0,9,11,2]),([1,10,12,2],[0,9,3,11,2]),([1,10,4,12,2],[0,9,3,11,2]),([1,10,12,2],[0,13,5,6,14,1]),([1,10,4,12,2],[0,13,5,6,14,1]),([1,10,12,2],[0,13,5,6,8,14,1]),([1,10,4,12,2],[0,13,5,6,8,14,1]),([1,10,12,2],[0,9,3,7,5,6,14,1]),([1,10,4,12,2],[0,9,3,7,5,6,14,1]),([1,10,12,2],[0,9,3,7,5,6,8,14,1]),([1,10,4,12,2],[0,9,3,7,5,6,8,14,1]),([1,10,12,2],[0,9,3,7,13,5,6,8,14,1]),([1,10,4,12,2],[0,9,3,7,13,5,6,8,14,1]),([1,10,12,2],[0,9,11,3,7,13,5,6,8,14,1]),([1,10,4,12,2],[0,9,11,3,7,13,5,6,8,14,1]),([1,10,12,2],[0,9,11,3,7,13,5,6,14,8,4,10])]⟩,
  ⟨15,1,0,[4,5,6,7,8],[[0,9,11,2],[0,9,3,11,2],[0,13,7,3,11,2],[0,13,5,7,3,11,2],[0,13,5,7,3,9,11,2]],[10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26],[([0,9,11,2],[1,10,12,2]),([0,9,3,11,2],[1,10,12,2]),([0,9,11,2],[1,10,4,12,2]),([0,9,3,11,2],[1,10,4,12,2]),([0,9,11,2],[1,14,6,5,13,0]),([0,9,3,11,2],[1,14,6,5,13,0]),([0,9,11,2],[1,14,6,5,7,13,0]),([0,9,3,11,2],[1,14,6,5,7,13,0]),([0,9,11,2],[1,10,4,8,6,5,13,0]),([0,9,3,11,2],[1,10,4,8,6,5,13,0]),([0,9,11,2],[1,10,4,8,6,5,7,13,0]),([0,9,3,11,2],[1,10,4,8,6,5,7,13,0]),([0,9,11,2],[1,10,4,8,14,6,5,7,13,0]),([0,9,3,11,2],[1,10,4,8,14,6,5,7,13,0]),([0,9,11,2],[1,10,12,4,8,14,6,5,7,13,0]),([0,9,3,11,2],[1,10,12,4,8,14,6,5,7,13,0]),([0,9,11,2],[1,10,12,4,8,14,6,5,13,7,3,9])]⟩,
  ⟨15,1,1,[8,9,10,11,12,13,14,15],[[0,13,5,6,8,4,12,2],[0,13,5,6,8,4,10,12,2],[0,9,3,7,5,6,8,4,12,2],[0,9,3,7,5,6,8,4,10,12,2],[0,9,3,7,5,6,8,14,1,10,12,2],[0,9,3,7,5,6,8,14,1,10,4,12,2],[0,9,3,7,13,5,6,8,14,1,10,4,12,2],[0,9,11,3,7,13,5,6,8,14,1,10,4,12,2]],[9,10,11,12,13,14,15,16,17],[([0,13,5,6,14,1,10,12,2],[1]),([0,13,5,6,8,14,1,10,12,2],[1]),([0,9,3,7,5,6,14,1,10,12,2],[1]),([0,9,3,7,5,6,8,14,1,10,12,2],[1]),([0,9,3,7,5,6,8,4,10,12,2],[1,10]),([0,9,3,7,5,6,8,4,12,2],[1,14,6]),([0,9,3,7,5,6,8,4,10,12,2],[1,14,6]),([0,9,3,7,13,5,6,8,4,10,12,2],[1,14,6]),([0,9,11,3,7,13,5,6,8,4,10,12,2],[1,14,6])]⟩,
  ⟨15,2,0,[7,8,9,10,11,12,13,14,15],[[0,9,11,2,12,10,1],[0,9,3,11,2,12,10,1],[0,9,3,11,2,12,4,10,1],[0,9,3,11,2,12,4,8,14,1],[0,9,3,11,2,12,4,8,6,14,1],[0,9,3,11,2,12,10,4,8,6,14,1],[0,13,5,7,3,9,11,2,12,4,8,14,1],[0,13,5,7,3,9,11,2,12,4,8,6,14,1],[0,13,5,7,3,9,11,2,12,10,4,8,6,14,1]],[7,8,9,10,11,12,13,14,15],[([0,9,11,2,12,10,1],[2]),([0,9,3,11,2,12,10,1],[2]),([0,9,3,11,2,12,4,10,1],[2]),([0,9,3,11,2,12,4,8,14,1],[2]),([0,9,3,11,2,12,4,8,6,14,1],[2]),([0,9,3,11,2,12,10,4,8,6,14,1],[2]),([0,13,5,7,3,9,11,2,12,4,8,14,1],[2]),([0,13,5,7,3,9,11,2,12,4,8,6,14,1],[2]),([0,13,5,7,3,9,11,2,12,10,4,8,6,14,1],[2])]⟩,
  ⟨15,2,1,[6,7,8,9,10,11,12,13,14],[[0,13,5,6,14,1],[0,13,5,6,8,14,1],[0,9,3,7,5,6,14,1],[0,9,3,7,5,6,8,14,1],[0,9,3,7,5,6,8,4,10,1],[0,9,3,7,5,6,8,4,12,10,1],[0,9,3,7,5,6,14,8,4,12,10,1],[0,9,3,7,13,5,6,14,8,4,12,10,1],[0,9,11,3,7,13,5,6,14,8,4,12,10,1]],[11,12,13,14,15,16,17,18,19,20],[([0,9,11,3,7,5,6,14,1],[2,11]),([0,9,3,7,5,6,14,1],[2,11,9]),([0,9,3,7,5,6,8,4,12,10,1],[2,12]),([0,9,3,7,5,6,8,4,10,1],[2,11,9]),([0,9,3,7,5,6,8,4,12,10,1],[2,11,9]),([0,9,3,7,5,6,14,1],[2,12,4,8,6]),([0,9,3,7,5,6,8,14,1],[2,12,10,4,8]),([0,9,3,7,5,6,14,1],[2,12,10,4,8,6]),([0,9,3,7,13,5,6,14,1],[2,12,10,4,8,6]),([0,9,11,3,7,13,5,6,14,1],[2,12,10,4,8,6])]⟩]

def attachIndices : Array (List Nat) := #[
  [0],
  [1],
  [2],
  [3,4],
  [5,6],
  [7,8]]

def activeCosts : Array (List Nat) := #[
  [5,6,7],
  [6,7,8],
  [6,7,8],
  [5,6,7],
  [6,7,8],
  [6,7,8],
  [5,6,7,9,11],
  [3,6,7],
  [7,8,9,11],
  [5,6,7,9,11],
  [3,6,7],
  [7,8,9,11],
  [5,6,7,9,11],
  [7,8,9,11],
  [3,6,7],
  [5,6,7,9,11],
  [7,8,9,11],
  [3,6,7],
  [5,6,7],
  [6,7,8],
  [6,7,8],
  [5,6,9,11],
  [3,7,8],
  [6,7,9,11],
  [5,6,9,11],
  [6,7,9,11],
  [3,7,8]]

def singleSignatures : Array (Nat × Nat) := #[
  (3,0),
  (3,2),
  (4,1),
  (4,2),
  (4,3),
  (5,0),
  (5,1),
  (5,2),
  (5,3),
  (5,4),
  (6,0),
  (6,1),
  (6,2),
  (6,3),
  (6,4),
  (6,5),
  (7,0),
  (7,2),
  (7,3),
  (7,4),
  (7,5),
  (7,6)]

def uniformPaths : Array Theta := #[
  ([0,5,1],[0,6,2,4,3,1],[0,1]),
  ([0,5,1,3,4,2],[0,6,2],[0,2]),
  ([1,3,4,2],[1,5,0,6,2],[1,2]),
  ([0,5,3],[0,6,2,4,3],[0,1,3]),
  ([0,5,3,4,2],[0,6,2],[0,2]),
  ([1,3],[1,5,3],[1,2,4,3]),
  ([0,5,1],[0,6,4,3,1],[0,1]),
  ([0,5,1,3,4],[0,6,4],[0,2,4]),
  ([1,3,4],[1,5,0,6,4],[1,2,4]),
  ([1,3],[1,5,3],[1,0,6,2,4,3]),
  ([2,4],[2,6,4],[2,0,5,1,3,4]),
  ([0,5,3,4],[0,6,4],[0,2,4]),
  ([0,5,3],[0,6,4,3],[0,1,3])]

def uniformIndex : Array Int := #[
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  3,
  7,
  2,
  3,
  7,
  2,
  9,
  7,
  2,
  9,
  7,
  2,
  3,
  10,
  2,
  3,
  10,
  2,
  3,
  7,
  2,
  3,
  11,
  5,
  12,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  3,
  7,
  2,
  3,
  7,
  2,
  9,
  7,
  2,
  9,
  7,
  2,
  3,
  10,
  2,
  3,
  10,
  2,
  3,
  7,
  2,
  3,
  11,
  5,
  12,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  -1,
  5,
  -1,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  -1,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  0,
  1,
  2,
  3,
  4,
  5,
  6,
  7,
  8]

def branchWalks : Array Path := #[
  [0,5,1],
  [0,6,2],
  [1,3,4,2],
  [0,5,3,1],
  [0,5,1,3,5,0,6,2],
  [0,5,1,3,4,2,6,0,5,1],
  [0,5,1,3,4,2,6,0,5,3,4,2,6,0,5,1],
  [0,5,1,3,4,2,6,4,2,6,4,2,6,0,5,1],
  [0,5,1,3,4,6,2,4,3,1],
  [0,6,4,2],
  [0,5,1,3,5,0,6,2,4,3,5,0,6,2],
  [0,5,1,3,5,0,6,4,3,5,1,3,5,0,6,2],
  [0,5,3,1,5,0,6,2],
  [1,3,4,2,6,0,5,3,1,5,0,6,2],
  [0,5,1,3,4,2,6,4,2,6,0,5,1],
  [1,3,4,2,6,4,3,1,5,0,6,2]]

def branchThetas : Array Theta := #[
  ([0,5,1],[0,6,2,4,3,1],[0,1]),
  ([0,5,1,3,4,2],[0,6,2],[0,2]),
  ([1,3,4,2],[1,5,0,6,2],[1,2]),
  ([0,5,3],[0,6,2,4,3],[0,1,3]),
  ([3,1,5],[3,5],[3,4,6,2,0,5]),
  ([1,3,5],[1,5],[1,2,4,6,0,5]),
  ([2,4,3,5],[2,6,0,5],[2,1,5]),
  ([4,2,6],[4,6],[4,3,5,1,0,6]),
  ([0,5,1,3,4],[0,6,4],[0,2,4]),
  ([1,3,4],[1,5,0,6,4],[1,2,4]),
  ([1,3,4,6],[1,5,0,6],[1,2,6])]

def branchGauges : Array Gauge := #[
  ⟨(0,5),-1,[0,0,0,0,0,0,0]⟩,
  ⟨(0,5),1,[0,0,0,0,0,0,0]⟩,
  ⟨(0,6),-1,[0,1,1,1,1,1,1]⟩,
  ⟨(3,4),-1,[0,1,0,1,0,1,0]⟩,
  ⟨(3,4),1,[0,1,0,1,0,1,0]⟩,
  ⟨(0,5),-1,[0,1,1,1,1,1,1]⟩,
  ⟨(0,6),-1,[0,0,0,0,0,0,0]⟩,
  ⟨(0,6),1,[0,0,0,0,0,0,0]⟩,
  ⟨(3,4),-1,[0,0,1,0,1,0,1]⟩,
  ⟨(1,3),-1,[0,0,0,0,0,0,0]⟩,
  ⟨(1,3),1,[0,0,0,0,0,0,0]⟩,
  ⟨(1,3),-1,[0,1,0,0,0,0,0]⟩,
  ⟨(1,3),-1,[0,2,0,0,0,0,0]⟩,
  ⟨(1,3),-1,[0,3,0,0,0,0,0]⟩,
  ⟨(1,3),-1,[0,-1,0,0,0,0,0]⟩,
  ⟨(2,4),-1,[0,0,0,0,0,0,0]⟩,
  ⟨(2,4),1,[0,0,0,0,0,0,0]⟩,
  ⟨(2,4),-1,[0,0,1,0,0,0,0]⟩,
  ⟨(2,4),-1,[0,0,2,0,0,0,0]⟩,
  ⟨(2,4),-1,[0,0,3,0,0,0,0]⟩,
  ⟨(2,4),-1,[0,0,-1,0,0,0,0]⟩,
  ⟨(0,5),-1,[0,1,0,1,0,1,0]⟩,
  ⟨(0,5),1,[0,2,0,2,0,2,0]⟩,
  ⟨(0,5),1,[0,3,0,3,0,3,0]⟩,
  ⟨(0,5),1,[0,-1,0,-1,0,-1,0]⟩,
  ⟨(0,6),-1,[0,0,1,0,1,0,1]⟩,
  ⟨(3,4),-1,[0,0,0,0,0,0,0]⟩,
  ⟨(3,4),1,[0,0,0,0,0,0,0]⟩]

def branchRefs : Array (Nat × Nat) := #[
  (1,0),
  (3,0),
  (0,0),
  (3,0),
  (0,0),
  (3,0),
  (1,0),
  (0,0),
  (1,0),
  (3,1),
  (0,0),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (3,1),
  (0,0),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (3,1),
  (0,0),
  (1,0),
  (1,1),
  (0,1),
  (3,2),
  (0,1),
  (3,2),
  (0,1),
  (1,1),
  (3,2),
  (1,1),
  (0,1),
  (3,2),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (3,2),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (3,2),
  (1,1),
  (1,2),
  (0,2),
  (3,3),
  (0,2),
  (3,3),
  (0,2),
  (1,2),
  (1,2),
  (3,4),
  (0,2),
  (1,2),
  (3,4),
  (1,2),
  (1,2),
  (3,4),
  (0,2),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (3,4),
  (0,2),
  (1,2),
  (1,2),
  (1,0),
  (0,0),
  (3,5),
  (0,0),
  (3,5),
  (0,0),
  (1,0),
  (3,5),
  (1,0),
  (0,0),
  (3,5),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (0,0),
  (3,5),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (0,0),
  (3,5),
  (1,0),
  (1,1),
  (3,6),
  (0,1),
  (3,6),
  (0,1),
  (3,6),
  (1,1),
  (0,1),
  (1,1),
  (3,7),
  (0,1),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (3,7),
  (0,1),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (3,7),
  (0,1),
  (1,1),
  (1,2),
  (0,2),
  (3,8),
  (0,2),
  (3,8),
  (0,2),
  (1,2),
  (3,8),
  (1,2),
  (0,2),
  (3,8),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (0,2),
  (3,8),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (0,2),
  (3,8),
  (1,2),
  (1,0),
  (0,0),
  (0,3),
  (0,0),
  (0,3),
  (0,0),
  (1,0),
  (1,0),
  (0,3),
  (0,0),
  (1,0),
  (0,3),
  (1,0),
  (1,0),
  (0,3),
  (0,0),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (0,3),
  (0,0),
  (1,0),
  (1,0),
  (1,1),
  (0,1),
  (2,4),
  (0,1),
  (2,4),
  (0,1),
  (1,1),
  (2,4),
  (1,1),
  (0,1),
  (2,4),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (2,4),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (2,4),
  (1,1),
  (1,2),
  (3,9),
  (0,2),
  (3,9),
  (0,2),
  (3,9),
  (1,2),
  (0,2),
  (1,2),
  (3,10),
  (0,2),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (3,10),
  (0,2),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (3,10),
  (0,2),
  (1,2),
  (1,0),
  (0,3),
  (0,0),
  (0,3),
  (0,0),
  (0,3),
  (1,0),
  (1,0),
  (0,0),
  (0,3),
  (1,0),
  (0,0),
  (1,0),
  (1,0),
  (0,0),
  (0,3),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (0,0),
  (0,3),
  (1,0),
  (1,0),
  (1,1),
  (0,1),
  (2,4),
  (0,1),
  (2,4),
  (0,1),
  (1,1),
  (1,1),
  (2,4),
  (0,1),
  (1,1),
  (2,4),
  (1,1),
  (1,1),
  (2,4),
  (0,1),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (2,4),
  (0,1),
  (1,1),
  (1,1),
  (1,2),
  (0,2),
  (3,11),
  (0,2),
  (3,11),
  (0,2),
  (1,2),
  (3,12),
  (1,2),
  (0,2),
  (3,12),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (0,2),
  (3,13),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (0,2),
  (3,14),
  (1,2),
  (1,0),
  (0,0),
  (2,5),
  (0,0),
  (2,5),
  (0,0),
  (1,0),
  (2,6),
  (1,0),
  (0,0),
  (2,6),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (0,0),
  (2,7),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (0,0),
  (2,8),
  (1,0),
  (1,1),
  (0,1),
  (0,9),
  (0,1),
  (0,9),
  (0,1),
  (1,1),
  (1,1),
  (0,9),
  (0,1),
  (1,1),
  (0,9),
  (1,1),
  (1,1),
  (0,9),
  (0,1),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,9),
  (0,1),
  (1,1),
  (1,1),
  (1,2),
  (3,15),
  (0,2),
  (3,15),
  (0,2),
  (3,15),
  (1,2),
  (1,2),
  (0,2),
  (3,16),
  (1,2),
  (0,2),
  (1,2),
  (1,2),
  (0,2),
  (3,16),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (0,2),
  (3,16),
  (1,2),
  (1,2),
  (1,0),
  (0,0),
  (2,5),
  (0,0),
  (2,5),
  (0,0),
  (1,0),
  (1,0),
  (2,6),
  (0,0),
  (1,0),
  (2,6),
  (1,0),
  (1,0),
  (2,7),
  (0,0),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (2,8),
  (0,0),
  (1,0),
  (1,0),
  (1,1),
  (0,9),
  (0,1),
  (0,9),
  (0,1),
  (0,9),
  (1,1),
  (1,1),
  (0,1),
  (0,9),
  (1,1),
  (0,1),
  (1,1),
  (1,1),
  (0,1),
  (0,9),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (0,9),
  (1,1),
  (1,1),
  (1,2),
  (0,2),
  (3,17),
  (0,2),
  (3,17),
  (0,2),
  (1,2),
  (1,2),
  (3,18),
  (0,2),
  (1,2),
  (3,18),
  (1,2),
  (1,2),
  (3,19),
  (0,2),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (3,20),
  (0,2),
  (1,2),
  (1,2),
  (1,0),
  (0,0),
  (3,21),
  (0,0),
  (3,21),
  (0,0),
  (1,0),
  (1,0),
  (3,22),
  (0,0),
  (1,0),
  (3,22),
  (1,0),
  (1,0),
  (3,23),
  (0,0),
  (1,0),
  (1,0),
  (1,0),
  (1,0),
  (3,24),
  (0,0),
  (1,0),
  (1,0),
  (1,1),
  (0,1),
  (3,25),
  (0,1),
  (3,25),
  (0,1),
  (1,1),
  (3,25),
  (1,1),
  (0,1),
  (3,25),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (3,25),
  (1,1),
  (1,1),
  (1,1),
  (1,1),
  (0,1),
  (3,25),
  (1,1),
  (1,2),
  (3,26),
  (0,2),
  (3,26),
  (0,2),
  (3,26),
  (1,2),
  (0,2),
  (1,2),
  (3,27),
  (0,2),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (3,27),
  (0,2),
  (1,2),
  (1,2),
  (1,2),
  (1,2),
  (3,27),
  (0,2),
  (1,2),
  (1,3),
  (0,0),
  (0,3),
  (0,0),
  (0,3),
  (0,0),
  (1,3),
  (1,3),
  (0,3),
  (0,0),
  (1,3),
  (0,3),
  (1,3),
  (1,3),
  (0,3),
  (0,0),
  (1,3),
  (1,3),
  (1,3),
  (1,3),
  (0,3),
  (0,0),
  (1,3),
  (1,3),
  (1,4),
  (0,1),
  (2,4),
  (0,1),
  (2,4),
  (0,1),
  (1,4),
  (1,4),
  (2,10),
  (0,1),
  (1,4),
  (2,10),
  (1,4),
  (1,4),
  (2,11),
  (0,1),
  (1,4),
  (1,4),
  (1,4),
  (1,4),
  (2,12),
  (0,1),
  (1,4),
  (1,4),
  (1,5),
  (0,2),
  (2,13),
  (0,2),
  (2,13),
  (0,2),
  (1,5),
  (1,6),
  (1,5),
  (0,2),
  (1,6),
  (1,5),
  (1,5),
  (1,5),
  (1,5),
  (0,2),
  (1,6),
  (1,5),
  (1,5),
  (1,5),
  (1,5),
  (0,2),
  (1,6),
  (1,5),
  (1,7),
  (0,0),
  (2,14),
  (0,0),
  (2,14),
  (0,0),
  (1,7),
  (1,7),
  (2,14),
  (0,0),
  (1,7),
  (2,14),
  (1,7),
  (1,7),
  (2,14),
  (0,0),
  (1,7),
  (1,7),
  (1,7),
  (1,7),
  (2,14),
  (0,0),
  (1,7),
  (1,7),
  (1,8),
  (0,1),
  (0,9),
  (0,1),
  (0,9),
  (0,1),
  (1,8),
  (1,8),
  (0,9),
  (0,1),
  (1,8),
  (0,9),
  (1,8),
  (1,8),
  (0,9),
  (0,1),
  (1,8),
  (1,8),
  (1,8),
  (1,8),
  (0,9),
  (0,1),
  (1,8),
  (1,8),
  (1,9),
  (0,2),
  (2,15),
  (0,2),
  (2,15),
  (0,2),
  (1,9),
  (1,9),
  (1,10),
  (0,2),
  (1,9),
  (1,10),
  (1,9),
  (1,9),
  (1,10),
  (0,2),
  (1,9),
  (1,9),
  (1,9),
  (1,9),
  (1,10),
  (0,2),
  (1,9),
  (1,9)]

def windingRows : Array Winding := #[
  ⟨(0,1),(0,5),[[0,6,2,4,3,5],[0,1,3,5]]⟩,
  ⟨(0,2),(0,6),[[0,5,1,3,4,6],[0,2,4,6]]⟩,
  ⟨(1,2),(3,4),[[3,1,5,0,6,4],[3,1,2,4]]⟩,
  ⟨(1,2),(1,3),[[1,5,0,6,4,3],[1,2,4,3]]⟩,
  ⟨(1,2),(2,4),[[2,6,0,5,3,4],[2,1,3,4]]⟩]

def cleanSigs : Array CleanSig := #[
  ⟨3,1,[0,0],4⟩,
  ⟨3,1,[0,1],4⟩,
  ⟨3,1,[0,2],4⟩,
  ⟨3,1,[0,3],4⟩,
  ⟨3,1,[1,1],4⟩,
  ⟨3,1,[1,2],4⟩,
  ⟨3,1,[1,3],4⟩,
  ⟨3,1,[2,2],4⟩,
  ⟨3,1,[2,3],4⟩,
  ⟨3,1,[3,3],4⟩,
  ⟨3,2,[0,0],0⟩,
  ⟨3,2,[0,0],1⟩,
  ⟨3,2,[0,0],2⟩,
  ⟨3,2,[0,0],3⟩,
  ⟨3,2,[0,1],0⟩,
  ⟨3,2,[0,1],1⟩,
  ⟨3,2,[0,1],2⟩,
  ⟨3,2,[0,1],3⟩,
  ⟨3,2,[0,2],0⟩,
  ⟨3,2,[0,2],1⟩,
  ⟨3,2,[0,2],2⟩,
  ⟨3,2,[0,2],3⟩,
  ⟨3,2,[0,3],0⟩,
  ⟨3,2,[0,3],1⟩,
  ⟨3,2,[0,3],2⟩,
  ⟨3,2,[0,3],3⟩,
  ⟨3,2,[1,1],0⟩,
  ⟨3,2,[1,1],1⟩,
  ⟨3,2,[1,1],2⟩,
  ⟨3,2,[1,1],3⟩,
  ⟨3,2,[1,2],0⟩,
  ⟨3,2,[1,2],1⟩,
  ⟨3,2,[1,2],2⟩,
  ⟨3,2,[1,2],3⟩,
  ⟨3,2,[1,3],0⟩,
  ⟨3,2,[1,3],1⟩,
  ⟨3,2,[1,3],2⟩,
  ⟨3,2,[1,3],3⟩,
  ⟨3,2,[2,2],0⟩,
  ⟨3,2,[2,2],1⟩,
  ⟨3,2,[2,2],2⟩,
  ⟨3,2,[2,2],3⟩,
  ⟨3,2,[2,3],0⟩,
  ⟨3,2,[2,3],1⟩,
  ⟨3,2,[2,3],2⟩,
  ⟨3,2,[2,3],3⟩,
  ⟨3,2,[3,3],0⟩,
  ⟨3,2,[3,3],1⟩,
  ⟨3,2,[3,3],2⟩,
  ⟨3,2,[3,3],3⟩,
  ⟨4,1,[0,0,0],4⟩,
  ⟨4,1,[0,0,1],4⟩,
  ⟨4,1,[0,0,2],4⟩,
  ⟨4,1,[0,0,3],4⟩,
  ⟨4,1,[0,1,1],4⟩,
  ⟨4,1,[0,1,2],4⟩,
  ⟨4,1,[0,1,3],4⟩,
  ⟨4,1,[0,2,2],4⟩,
  ⟨4,1,[0,2,3],4⟩,
  ⟨4,1,[0,3,3],4⟩,
  ⟨4,1,[1,1,1],4⟩,
  ⟨4,1,[1,1,2],4⟩,
  ⟨4,1,[1,1,3],4⟩,
  ⟨4,1,[1,2,2],4⟩,
  ⟨4,1,[1,2,3],4⟩,
  ⟨4,1,[1,3,3],4⟩,
  ⟨4,1,[2,2,2],4⟩,
  ⟨4,1,[2,2,3],4⟩,
  ⟨4,1,[2,3,3],4⟩,
  ⟨4,1,[3,3,3],4⟩,
  ⟨5,1,[0,0,0,0],4⟩,
  ⟨5,1,[0,0,0,1],4⟩,
  ⟨5,1,[0,0,0,2],4⟩,
  ⟨5,1,[0,0,0,3],4⟩,
  ⟨5,1,[0,0,1,1],4⟩,
  ⟨5,1,[0,0,1,2],4⟩,
  ⟨5,1,[0,0,1,3],4⟩,
  ⟨5,1,[0,0,2,2],4⟩,
  ⟨5,1,[0,0,2,3],4⟩,
  ⟨5,1,[0,0,3,3],4⟩,
  ⟨5,1,[0,1,1,1],4⟩,
  ⟨5,1,[0,1,1,2],4⟩,
  ⟨5,1,[0,1,1,3],4⟩,
  ⟨5,1,[0,1,2,2],4⟩,
  ⟨5,1,[0,1,2,3],4⟩,
  ⟨5,1,[0,1,3,3],4⟩,
  ⟨5,1,[0,2,2,2],4⟩,
  ⟨5,1,[0,2,2,3],4⟩,
  ⟨5,1,[0,2,3,3],4⟩,
  ⟨5,1,[0,3,3,3],4⟩,
  ⟨5,1,[1,1,1,1],4⟩,
  ⟨5,1,[1,1,1,2],4⟩,
  ⟨5,1,[1,1,1,3],4⟩,
  ⟨5,1,[1,1,2,2],4⟩,
  ⟨5,1,[1,1,2,3],4⟩,
  ⟨5,1,[1,1,3,3],4⟩,
  ⟨5,1,[1,2,2,2],4⟩,
  ⟨5,1,[1,2,2,3],4⟩,
  ⟨5,1,[1,2,3,3],4⟩,
  ⟨5,1,[1,3,3,3],4⟩,
  ⟨5,1,[2,2,2,2],4⟩,
  ⟨5,1,[2,2,2,3],4⟩,
  ⟨5,1,[2,2,3,3],4⟩,
  ⟨5,1,[2,3,3,3],4⟩,
  ⟨5,1,[3,3,3,3],4⟩]

def E15 : Array Edge := #[(0,9),(0,13),(1,10),(1,14),(2,11),(2,12),(3,7),(3,9),(3,11),(4,8),(4,10),(4,12),(5,6),(5,7),(5,13),(6,8),(6,14),(7,13),(8,14),(9,11),(10,12)]
def edges (n : Nat) := if n==7 then H7LocalRings.edges else E15
def abAt (i : Nat) := H7LocalRings.pairs.getD i (99,99)
def edgeAt (i : Nat) := H7LocalRings.edges.getD i (99,99)
def adj (n : Nat) (a b : Nat) := (edges n).contains (a,b) || (edges n).contains (b,a)
def join (e : Edge) (a b : Nat) := (a,b)==e || (b,a)==e
def steps (p : Path) := p.zip p.tail
def stepCharge (e : Edge) (v w : Nat) : Int :=
  if (v,w)==e then 1 else if (w,v)==e then -1 else 0
def toll (p : Path) (e : Edge) : Int := ((steps p).map (fun (v,w) => stepCharge e v w)).sum
def good (lo hi : Nat) : Bool := [2,3,4,5,6,7,8].any (fun k => lo ≤ 2^k && 2^k ≤ hi)
def path (n : Nat) (p : Path) : Bool :=
  !p.isEmpty && decide p.Nodup && (steps p).all (fun (v,w) => adj n v w)
def ends (p : Path) (e : Edge) := p.headD 99 == e.1 && p.getLastD 99 == e.2
def holding (z : Nat) (v : Nat) : Int := if z.testBit v then 1 else 0

def verifiedTurn (i : Nat) : Bool :=
  let x := turnTable.getD i default
  let n := if i<3 then 7 else 15
  let ab := abAt (i%3)
  let l := if n==7 then (if ab==(1,2) then 4 else 3) else (if ab==(0,1) then 6 else 4)
  let u := if n==7 then 7 else (if ab==(0,1) then 14 else 8)
  let big := if n==7 then 7 else 15
  let run (j : Nat) (xs : List Path) (balanced : Bool) :=
    let p := xs.getD j []
    path n p && ends p ab && p.length==l+j && (!balanced || n==7 ||
        (steps p).all fun (v,w) => holding x.potential w - holding x.potential v == stepCharge (5,6) v w)
  x.n==n && x.ab==ab && x.lo==l && x.hi==u && x.fullHi==big &&
    (List.range (u-l+1)).all (fun j => run j x.balanced true) &&
    (List.range (big-l+1)).all (fun j => run j x.full false)

def verifiedAttachment (x : AttachRow) : Bool :=
  let ok (q : Path) :=
    path x.n q && q.headD 99 < 3 && q.getLastD 99 < 3 &&
    q.headD 99 < q.getLastD 99 && q.headD 99  !=  x.root && q.getLastD 99  !=  x.root &&
    (if x.n==7 then 0 else toll q (5,6)) == x.toll
  x.lens.length==x.routes.length && x.costs.length==x.stems.length &&
    (x.lens.zip x.routes).all (fun (k,q) => ok q && q.length==k) &&
    (x.costs.zip x.stems).all (fun (k,(q,s)) => ok q && path x.n s &&
      s.headD 99==x.root && q.contains (s.getLastD 99) &&
      H7LocalRings.disjoint s.dropLast q && H7LocalRings.cost (q,s)==k)

def checkedTables : Bool :=
  (List.range 6).all verifiedTurn &&
  (List.range 6).all (fun i =>
    (attachIndices.getD i []).all fun j =>
      let x := attachTable.getD j default
      x.n==(if i<3 then 7 else 15) && x.root==i%3 && verifiedAttachment x) &&
  (List.range 27).all (fun i => (activeCosts.getD i []).all (fun k =>
    (H7LocalRings.stems.getD i []).any (fun x => H7LocalRings.cost x==k)))

theorem local_data_checked : checkedTables=true := by decide +kernel

def thetaOK (z : Theta) (ab : Edge) : Bool :=
  let (x,y,w) := z
  path 7 x && path 7 y && decide w.Nodup && 2 ≤ x.length && 2 ≤ y.length && 2 ≤ w.length &&
  H7LocalRings.sameEnds x y && H7LocalRings.sameEnds x w && x != y &&
  H7LocalRings.disjoint (H7LocalRings.inner x) (H7LocalRings.inner y) &&
  H7LocalRings.disjoint (H7LocalRings.inner x) (H7LocalRings.inner w) &&
  H7LocalRings.disjoint (H7LocalRings.inner y) (H7LocalRings.inner w) &&
  ((steps w).filter (fun (v,t) => join ab v t)).length==1 &&
  (steps w).all (fun (v,t) => adj 7 v t || join ab v t)

def checkUniform (i : Nat) : Bool :=
  let (h,k) := singleSignatures.getD (i/27) (0,0)
  let e := edgeAt ((i/3)%9)
  let ab := abAt (i%3)
  let j := uniformIndex.getD i (-1)
  if j<0 then (2*k ≥ (h-1-k)+2) || (h,k)==(7,2) else
  let z := uniformPaths.getD j.toNat ([],[],[])
  let (x,y,w) := z
  let lo := 4*(h-1)+2*k+1+(w.length-2)
  let hi := 7*(h-1)+7*k+1+(w.length-2)
  thetaOK z ab && (toll x e - toll y e).natAbs==1 &&
    [x.length-1,y.length-1,(x.length-1)+(y.length-1)].all (fun n => good (lo+n) (hi+n))

def requiredSigs : List (Nat × Nat) :=
  [3,4,5,6,7].flatMap (fun h => ((List.range h).filter (fun k =>
    h==5 || h==6 || ((h==3 || h==7) && k != 1) || (h==4 && k>0))).map (fun k => (h,k)))

theorem uniform_families : requiredSigs=singleSignatures.toList ∧
    (List.range (singleSignatures.size*27)).all checkUniform=true := by decide +kernel

def isZero (m : Nat) (x : Int) := if m==0 then x==0 else x % (m:Int)==0
def voltageEqual (m : Nat) (k : Option Int) (x y : Int × Int) : Bool :=
  let a := x.1-y.1
  let b := x.2-y.2
  match k with
  | none => b==0 && isZero m a
  | some z => isZero m (a+b*z)

def codes : Array (Option Int) := #[none,some (-2),some (-1),some 0,some 1,some 2]
def moduli : Array Nat := #[2,3,4,0]

def windingValid (d : Winding) : Bool :=
  let E := H7LocalRings.edges.toList++[d.ab]
  let valid (p : Path) := decide p.Nodup && 2 ≤ p.length && ends p d.edge &&
    (steps p).all (fun (u,v) => !join d.edge u v && (E.contains (u,v) || E.contains (v,u)))
  E.contains d.edge && d.routes.all valid && (6::((List.range 29).map (32+·))).all (fun j =>
    d.routes.any (fun p => if d.ab==d.edge || (toll p d.ab) != 0
       then p.length-1+29 ≤ j && j ≤ p.length-1+57 else j==p.length))

def branch (i : Nat) : Bool :=
  let e := edgeAt (i/72)
  let ab := abAt ((i/24)%3)
  let m := moduli.getD ((i/6)%4) 99
  let k := codes.getD (i%6) none
  let (tag,j) := branchRefs.getD i (99,99)
  match tag with
  | 0 =>
    let p := branchWalks.getD j []
    path 7 p && ends p ab && voltageEqual m k (toll p e,0) (0,1) &&
      good (29+(p.length-1)) (57+(p.length-1))
  | 1 =>
    let z := branchThetas.getD j ([],[],[])
    let (x,y,w) := z
    let a := (toll x e, (0:Int))
    let b := (toll y e,(0:Int))
    let c := (toll w e,toll w ab)
    let n := (x.length-1)+(y.length-1)+(w.length-2)
    thetaOK z ab && !voltageEqual m k a b && !voltageEqual m k a c &&
      !voltageEqual m k b c && good (29+n) (57+n)
  | 2 =>
    let p := branchWalks.getD j []
    let v := ((steps p).map (fun (a,b) => stepCharge e a b)).scanl (·+·) (0:Int)
    let sheets := if m==0 then v else v.map (·%(m:Int))
    !p.isEmpty && ends p ab && (steps p).all (fun (a,b) => adj 7 a b) &&
      k.isSome && isZero m (toll p e - k.getD 99) && v.length==p.length &&
      (m != 0 || v.all (fun a => -2 ≤ a && a ≤ 2)) && decide (p.zip sheets).Nodup &&
      good (29+(p.length-1)) (57+(p.length-1))
  | 3 =>
    let f := branchGauges.getD j default
    k.isSome && f.sign.natAbs==1 && f.potentials.length==7 &&
      (H7LocalRings.edges.toList++[ab]).all (fun (a,b) => isZero m
        (stepCharge e a b + k.getD 99*stepCharge ab a b - f.sign*stepCharge f.edge a b -
          (f.potentials.getD b 99 - f.potentials.getD a 99))) &&
      windingRows.any (fun r => r.ab==ab && r.edge==f.edge)
  | _ => false

theorem winding_data : windingRows.all windingValid=true := by decide +kernel
theorem terminal_branches : branchRefs.size=648 ∧ (List.range 648).all branch=true := by decide +kernel

def spans : Array (Nat × Nat) := #[(3,7),(4,7),(4,8),(6,14)]
def cleanCase (sig : CleanSig) (col : Nat) : Bool :=
  let nr := col/27
  let rr := nr%3
  let n := if nr<3 then 7 else 15
  let e := edgeAt ((col/3)%9)
  let s := col%3
  let own := if n==7 then (if rr==0 then 1 else 0) else (if rr==2 then 3 else 2)
  let l := ((sig.other.map (fun i => (spans.getD i (0,0)).1))).sum
  let u := ((sig.other.map (fun i => (spans.getD i (0,0)).2))).sum
  let (a,b) := spans.getD own (0,0)
  if u+b ≥ 2*(l+a) then true else
  let mid := if sig.middle==4 then (0,0) else spans.getD sig.middle (0,0)
  let ch := if sig.middle==2 || sig.middle==3 then 15 else mid.2
  let T := activeCosts.getD (col%27) []
  let ordinary := (attachIndices.getD nr []).any (fun i =>
    let x := attachTable.getD i default
    x.lens.any (fun v => good (l+v) (u+v)) &&
    T.any (fun t => x.costs.any (fun v => (List.range (ch-mid.1+1)).any (fun j =>
      let offset := t+v+2+2*(mid.1+j)
      good (l+offset) (u+offset)))))
  ordinary || (sig.h==3 && sig.d==2 && sig.other==[1,1] && nr==0 && sig.middle==3 &&
    [(0,5),(0,6),(3,4)].contains e && (s==1 || s==2) && T.contains 6)

def multisets : Nat → Nat → List (List Nat)
  | 0,_ => [[]]
  | n+1,start => ((List.range 4).drop start).flatMap fun i => (multisets n i).map (i::·)

def genClean : List (Nat × Nat × List Nat × Nat) :=
  [(3,1),(3,2),(4,1),(5,1)].flatMap (fun (h,d) => (multisets (h-1) 0).flatMap (fun xs =>
    (if d==1 then [4] else [0,1,2,3]).map (fun i => (h,d,xs,i))))

theorem clean_signature_universe : genClean =
    (cleanSigs.toList.map (fun s => (s.h,s.d,s.other,s.middle))) := by decide +kernel

-- The six exceptional columns all use this same ring route and joining stem.
theorem doubled_lobe : H7LocalRings.stemOk 0 [1,3,4,2] [0,5,1] = true ∧
    6+2+2*14+2*2+2*12=64 := by decide +kernel

#print axioms local_data_checked
#print axioms uniform_families
#print axioms winding_data
#print axioms terminal_branches
#print axioms clean_signature_universe

theorem clean_0 : (List.range 162).all (cleanCase (cleanSigs.getD 0 default))=true := by decide +kernel
theorem clean_1 : (List.range 162).all (cleanCase (cleanSigs.getD 1 default))=true := by decide +kernel
theorem clean_2 : (List.range 162).all (cleanCase (cleanSigs.getD 2 default))=true := by decide +kernel
theorem clean_3 : (List.range 162).all (cleanCase (cleanSigs.getD 3 default))=true := by decide +kernel
theorem clean_4 : (List.range 162).all (cleanCase (cleanSigs.getD 4 default))=true := by decide +kernel
theorem clean_5 : (List.range 162).all (cleanCase (cleanSigs.getD 5 default))=true := by decide +kernel
theorem clean_6 : (List.range 162).all (cleanCase (cleanSigs.getD 6 default))=true := by decide +kernel
theorem clean_7 : (List.range 162).all (cleanCase (cleanSigs.getD 7 default))=true := by decide +kernel
theorem clean_8 : (List.range 162).all (cleanCase (cleanSigs.getD 8 default))=true := by decide +kernel
theorem clean_9 : (List.range 162).all (cleanCase (cleanSigs.getD 9 default))=true := by decide +kernel
theorem clean_10 : (List.range 162).all (cleanCase (cleanSigs.getD 10 default))=true := by decide +kernel
theorem clean_11 : (List.range 162).all (cleanCase (cleanSigs.getD 11 default))=true := by decide +kernel
theorem clean_12 : (List.range 162).all (cleanCase (cleanSigs.getD 12 default))=true := by decide +kernel
theorem clean_13 : (List.range 162).all (cleanCase (cleanSigs.getD 13 default))=true := by decide +kernel
theorem clean_14 : (List.range 162).all (cleanCase (cleanSigs.getD 14 default))=true := by decide +kernel
theorem clean_15 : (List.range 162).all (cleanCase (cleanSigs.getD 15 default))=true := by decide +kernel
theorem clean_16 : (List.range 162).all (cleanCase (cleanSigs.getD 16 default))=true := by decide +kernel
theorem clean_17 : (List.range 162).all (cleanCase (cleanSigs.getD 17 default))=true := by decide +kernel
theorem clean_18 : (List.range 162).all (cleanCase (cleanSigs.getD 18 default))=true := by decide +kernel
theorem clean_19 : (List.range 162).all (cleanCase (cleanSigs.getD 19 default))=true := by decide +kernel
theorem clean_20 : (List.range 162).all (cleanCase (cleanSigs.getD 20 default))=true := by decide +kernel
theorem clean_21 : (List.range 162).all (cleanCase (cleanSigs.getD 21 default))=true := by decide +kernel
theorem clean_22 : (List.range 162).all (cleanCase (cleanSigs.getD 22 default))=true := by decide +kernel
theorem clean_23 : (List.range 162).all (cleanCase (cleanSigs.getD 23 default))=true := by decide +kernel
theorem clean_24 : (List.range 162).all (cleanCase (cleanSigs.getD 24 default))=true := by decide +kernel
theorem clean_25 : (List.range 162).all (cleanCase (cleanSigs.getD 25 default))=true := by decide +kernel
theorem clean_26 : (List.range 162).all (cleanCase (cleanSigs.getD 26 default))=true := by decide +kernel
theorem clean_27 : (List.range 162).all (cleanCase (cleanSigs.getD 27 default))=true := by decide +kernel
theorem clean_28 : (List.range 162).all (cleanCase (cleanSigs.getD 28 default))=true := by decide +kernel
theorem clean_29 : (List.range 162).all (cleanCase (cleanSigs.getD 29 default))=true := by decide +kernel
theorem clean_30 : (List.range 162).all (cleanCase (cleanSigs.getD 30 default))=true := by decide +kernel
theorem clean_31 : (List.range 162).all (cleanCase (cleanSigs.getD 31 default))=true := by decide +kernel
theorem clean_32 : (List.range 162).all (cleanCase (cleanSigs.getD 32 default))=true := by decide +kernel
theorem clean_33 : (List.range 162).all (cleanCase (cleanSigs.getD 33 default))=true := by decide +kernel
theorem clean_34 : (List.range 162).all (cleanCase (cleanSigs.getD 34 default))=true := by decide +kernel
theorem clean_35 : (List.range 162).all (cleanCase (cleanSigs.getD 35 default))=true := by decide +kernel
theorem clean_36 : (List.range 162).all (cleanCase (cleanSigs.getD 36 default))=true := by decide +kernel
theorem clean_37 : (List.range 162).all (cleanCase (cleanSigs.getD 37 default))=true := by decide +kernel
theorem clean_38 : (List.range 162).all (cleanCase (cleanSigs.getD 38 default))=true := by decide +kernel
theorem clean_39 : (List.range 162).all (cleanCase (cleanSigs.getD 39 default))=true := by decide +kernel
theorem clean_40 : (List.range 162).all (cleanCase (cleanSigs.getD 40 default))=true := by decide +kernel
theorem clean_41 : (List.range 162).all (cleanCase (cleanSigs.getD 41 default))=true := by decide +kernel
theorem clean_42 : (List.range 162).all (cleanCase (cleanSigs.getD 42 default))=true := by decide +kernel
theorem clean_43 : (List.range 162).all (cleanCase (cleanSigs.getD 43 default))=true := by decide +kernel
theorem clean_44 : (List.range 162).all (cleanCase (cleanSigs.getD 44 default))=true := by decide +kernel
theorem clean_45 : (List.range 162).all (cleanCase (cleanSigs.getD 45 default))=true := by decide +kernel
theorem clean_46 : (List.range 162).all (cleanCase (cleanSigs.getD 46 default))=true := by decide +kernel
theorem clean_47 : (List.range 162).all (cleanCase (cleanSigs.getD 47 default))=true := by decide +kernel
theorem clean_48 : (List.range 162).all (cleanCase (cleanSigs.getD 48 default))=true := by decide +kernel
theorem clean_49 : (List.range 162).all (cleanCase (cleanSigs.getD 49 default))=true := by decide +kernel
theorem clean_50 : (List.range 162).all (cleanCase (cleanSigs.getD 50 default))=true := by decide +kernel
theorem clean_51 : (List.range 162).all (cleanCase (cleanSigs.getD 51 default))=true := by decide +kernel
theorem clean_52 : (List.range 162).all (cleanCase (cleanSigs.getD 52 default))=true := by decide +kernel
theorem clean_53 : (List.range 162).all (cleanCase (cleanSigs.getD 53 default))=true := by decide +kernel
theorem clean_54 : (List.range 162).all (cleanCase (cleanSigs.getD 54 default))=true := by decide +kernel
theorem clean_55 : (List.range 162).all (cleanCase (cleanSigs.getD 55 default))=true := by decide +kernel
theorem clean_56 : (List.range 162).all (cleanCase (cleanSigs.getD 56 default))=true := by decide +kernel
theorem clean_57 : (List.range 162).all (cleanCase (cleanSigs.getD 57 default))=true := by decide +kernel
theorem clean_58 : (List.range 162).all (cleanCase (cleanSigs.getD 58 default))=true := by decide +kernel
theorem clean_59 : (List.range 162).all (cleanCase (cleanSigs.getD 59 default))=true := by decide +kernel
theorem clean_60 : (List.range 162).all (cleanCase (cleanSigs.getD 60 default))=true := by decide +kernel
theorem clean_61 : (List.range 162).all (cleanCase (cleanSigs.getD 61 default))=true := by decide +kernel
theorem clean_62 : (List.range 162).all (cleanCase (cleanSigs.getD 62 default))=true := by decide +kernel
theorem clean_63 : (List.range 162).all (cleanCase (cleanSigs.getD 63 default))=true := by decide +kernel
theorem clean_64 : (List.range 162).all (cleanCase (cleanSigs.getD 64 default))=true := by decide +kernel
theorem clean_65 : (List.range 162).all (cleanCase (cleanSigs.getD 65 default))=true := by decide +kernel
theorem clean_66 : (List.range 162).all (cleanCase (cleanSigs.getD 66 default))=true := by decide +kernel
theorem clean_67 : (List.range 162).all (cleanCase (cleanSigs.getD 67 default))=true := by decide +kernel
theorem clean_68 : (List.range 162).all (cleanCase (cleanSigs.getD 68 default))=true := by decide +kernel
theorem clean_69 : (List.range 162).all (cleanCase (cleanSigs.getD 69 default))=true := by decide +kernel
theorem clean_70 : (List.range 162).all (cleanCase (cleanSigs.getD 70 default))=true := by decide +kernel
theorem clean_71 : (List.range 162).all (cleanCase (cleanSigs.getD 71 default))=true := by decide +kernel
theorem clean_72 : (List.range 162).all (cleanCase (cleanSigs.getD 72 default))=true := by decide +kernel
theorem clean_73 : (List.range 162).all (cleanCase (cleanSigs.getD 73 default))=true := by decide +kernel
theorem clean_74 : (List.range 162).all (cleanCase (cleanSigs.getD 74 default))=true := by decide +kernel
theorem clean_75 : (List.range 162).all (cleanCase (cleanSigs.getD 75 default))=true := by decide +kernel
theorem clean_76 : (List.range 162).all (cleanCase (cleanSigs.getD 76 default))=true := by decide +kernel
theorem clean_77 : (List.range 162).all (cleanCase (cleanSigs.getD 77 default))=true := by decide +kernel
theorem clean_78 : (List.range 162).all (cleanCase (cleanSigs.getD 78 default))=true := by decide +kernel
theorem clean_79 : (List.range 162).all (cleanCase (cleanSigs.getD 79 default))=true := by decide +kernel
theorem clean_80 : (List.range 162).all (cleanCase (cleanSigs.getD 80 default))=true := by decide +kernel
theorem clean_81 : (List.range 162).all (cleanCase (cleanSigs.getD 81 default))=true := by decide +kernel
theorem clean_82 : (List.range 162).all (cleanCase (cleanSigs.getD 82 default))=true := by decide +kernel
theorem clean_83 : (List.range 162).all (cleanCase (cleanSigs.getD 83 default))=true := by decide +kernel
theorem clean_84 : (List.range 162).all (cleanCase (cleanSigs.getD 84 default))=true := by decide +kernel
theorem clean_85 : (List.range 162).all (cleanCase (cleanSigs.getD 85 default))=true := by decide +kernel
theorem clean_86 : (List.range 162).all (cleanCase (cleanSigs.getD 86 default))=true := by decide +kernel
theorem clean_87 : (List.range 162).all (cleanCase (cleanSigs.getD 87 default))=true := by decide +kernel
theorem clean_88 : (List.range 162).all (cleanCase (cleanSigs.getD 88 default))=true := by decide +kernel
theorem clean_89 : (List.range 162).all (cleanCase (cleanSigs.getD 89 default))=true := by decide +kernel
theorem clean_90 : (List.range 162).all (cleanCase (cleanSigs.getD 90 default))=true := by decide +kernel
theorem clean_91 : (List.range 162).all (cleanCase (cleanSigs.getD 91 default))=true := by decide +kernel
theorem clean_92 : (List.range 162).all (cleanCase (cleanSigs.getD 92 default))=true := by decide +kernel
theorem clean_93 : (List.range 162).all (cleanCase (cleanSigs.getD 93 default))=true := by decide +kernel
theorem clean_94 : (List.range 162).all (cleanCase (cleanSigs.getD 94 default))=true := by decide +kernel
theorem clean_95 : (List.range 162).all (cleanCase (cleanSigs.getD 95 default))=true := by decide +kernel
theorem clean_96 : (List.range 162).all (cleanCase (cleanSigs.getD 96 default))=true := by decide +kernel
theorem clean_97 : (List.range 162).all (cleanCase (cleanSigs.getD 97 default))=true := by decide +kernel
theorem clean_98 : (List.range 162).all (cleanCase (cleanSigs.getD 98 default))=true := by decide +kernel
theorem clean_99 : (List.range 162).all (cleanCase (cleanSigs.getD 99 default))=true := by decide +kernel
theorem clean_100 : (List.range 162).all (cleanCase (cleanSigs.getD 100 default))=true := by decide +kernel
theorem clean_101 : (List.range 162).all (cleanCase (cleanSigs.getD 101 default))=true := by decide +kernel
theorem clean_102 : (List.range 162).all (cleanCase (cleanSigs.getD 102 default))=true := by decide +kernel
theorem clean_103 : (List.range 162).all (cleanCase (cleanSigs.getD 103 default))=true := by decide +kernel
theorem clean_104 : (List.range 162).all (cleanCase (cleanSigs.getD 104 default))=true := by decide +kernel
end H7MixedLocalRings
