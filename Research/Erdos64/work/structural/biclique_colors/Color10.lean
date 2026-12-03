import Std.Tactic.BVDecide
namespace Color10
set_option maxRecDepth 1000000
set_option maxHeartbeats 0
set_option linter.all false
def cs : Array Nat := #[51,1619,51795,27795,51555,23715,37027,27075,23235,771,12291,24629,3221,50085,15525,2501,15045,25349,39941,20485,2617,3161,49241,50025,25545,20681,2313,14857,39990,3238,49318,14790,2758,21254,44038,24582,15450,49258,21450,24778,14602,2570,23100,1436,204,22796,27148,816,12336,1360,51536,13904,23696,51808,37792,27808,41120,22976,27328,13056,52224]
def certs : List (List (Nat × Int)) := [[(2, 1),(22, -1),(41, -1)],
[(3, 1),(12, -1),(35, -1)],
[(4, 1),(26, -1),(37, -1)],
[(3, 1),(4, 1),(50, -1),(55, -1)],
[(5, 1),(19, -1),(29, -1)],
[(2, 1),(5, 1),(52, -1),(53, -1)],
[(30, 1),(31, 1),(56, -1),(57, -1)],
[(8, 1),(25, -1),(41, -1)],
[(0, 1),(9, 1),(47, -1)],
[(6, 1),(9, 1),(54, -1)],
[(0, 1),(10, 1),(48, -1)],
[(1, 1),(10, 1),(51, -1)],
[(9, 1),(10, 1),(59, -1)],
[(0, -1),(11, 1),(35, -1)],
[(30, -1),(37, 1),(43, 1),(49, -1)],
[(9, -1),(13, 1),(30, -1)],
[(10, 1),(13, 1),(35, -1),(54, -1)],
[(10, 1),(13, 1),(30, -1),(59, -1)],
[(10, -1),(14, 1),(29, -1)],
[(15, 1),(26, -1),(44, -1)],
[(2, 1),(15, 1),(32, -1),(50, -1)],
[(10, 1),(15, 1),(31, -1)],
[(31, 1),(40, -1),(44, -1)],
[(10, -1),(16, 1),(32, -1)],
[(16, 1),(27, -1),(44, -1)],
[(11, 1),(16, 1),(48, -1),(58, -1)],
[(13, 1),(16, 1),(54, -1),(58, -1)],
[(9, -1),(17, 1),(35, -1)],
[(23, 1),(27, 1),(53, -1),(59, -1)],
[(14, 1),(17, 1),(55, -1),(59, -1)],
[(16, 1),(17, 1),(58, -1),(59, -1)],
[(24, 1),(27, 1),(58, -1),(59, -1)],
[(0, 1),(18, 1),(28, -1)],
[(28, 1),(35, 1),(48, -1),(60, -1)],
[(7, 1),(19, 1),(35, -1),(57, -1)],
[(9, 1),(19, 1),(33, -1)],
[(12, 1),(19, 1),(52, -1)],
[(15, 1),(19, 1),(57, -1)],
[(25, 1),(26, 1),(57, -1)],
[(44, 1),(45, 1),(57, -1)],
[(0, -1),(20, 1),(41, -1)],
[(9, 1),(20, 1),(41, -1),(47, -1)],
[(9, 1),(21, 1),(41, -1),(49, -1)],
[(1, 1),(26, 1),(41, -1),(49, -1)],
[(10, 1),(21, 1),(36, -1)],
[(17, 1),(21, 1),(46, -1),(49, -1)],
[(5, 1),(22, 1),(37, -1),(52, -1)],
[(9, -1),(23, 1),(37, -1)],
[(5, 1),(24, 1),(38, -1),(55, -1)],
[(9, -1),(24, 1),(39, -1)],
[(17, -1),(24, 1),(44, -1)],
[(6, 1),(24, 1),(38, -1),(56, -1)],
[(8, 1),(24, 1),(38, -1),(58, -1)],
[(19, -1),(25, 1),(44, -1)],
[(3, 1),(25, 1),(39, -1),(52, -1)],
[(9, 1),(25, 1),(38, -1)],
[(8, 1),(26, 1),(41, -1),(57, -1)],
[(10, 1),(26, 1),(40, -1)],
[(19, 1),(26, 1),(45, -1)],
[(22, 1),(26, 1),(50, -1)],
[(10, -1),(27, 1),(41, -1)],
[(4, 1),(27, 1),(40, -1),(53, -1)],
[(11, 1),(27, 1),(46, -1),(48, -1)],
[(17, 1),(27, 1),(46, -1),(59, -1)],
[(6, -1),(16, 1),(30, 1),(58, -1)],
[(0, 1),(15, -1),(31, 1),(48, -1)],
[(5, 1),(14, -1),(31, 1),(57, -1)],
[(7, -1),(13, 1),(31, 1),(54, -1)],
[(7, -1),(24, 1),(40, 1),(59, -1)],
[(10, -1),(19, 1),(31, 1),(57, -1)],
[(32, 1),(41, -1),(44, -1)],
[(9, -1),(17, 1),(32, 1),(58, -1)],
[(9, -1),(24, 1),(41, 1),(58, -1)],
[(7, 1),(17, -1),(33, 1),(57, -1)],
[(5, -1),(14, 1),(33, 1),(59, -1)],
[(9, -1),(26, 1),(38, 1),(57, -1)],
[(8, -1),(27, 1),(38, 1),(59, -1)],
[(38, 1),(40, 1),(57, -1),(59, -1)],
[(10, -1),(18, 1),(35, 1),(60, -1)],
[(10, -1),(27, 1),(37, 1),(53, -1)],
[(10, -1),(16, 1),(35, 1),(58, -1)],
[(10, -1),(27, 1),(39, 1),(58, -1)],
[(29, 1),(35, 1),(55, -1)],
[(32, 1),(35, 1),(58, -1)],
[(39, 1),(41, 1),(58, -1)],
[(44, 1),(46, 1),(58, -1)],
[(9, 1),(27, -1),(36, 1),(49, -1)],
[(9, 1),(26, -1),(36, 1),(51, -1)],
[(42, 1),(43, 1),(47, -1),(52, -1)],
[(0, 1),(25, -1),(38, 1),(47, -1)],
[(8, -1),(20, 1),(38, 1),(47, -1)],
[(35, -1),(39, 1),(44, -1)],
[(6, 1),(25, -1),(39, 1),(56, -1)],
[(8, 1),(27, -1),(40, 1),(57, -1)],
[(30, 1),(40, 1),(45, -1),(56, -1)],
[(33, 1),(40, 1),(45, -1),(59, -1)],
[(7, 1),(26, -1),(41, 1),(58, -1)],
[(35, 1),(41, 1),(46, -1)],
[(37, 1),(41, 1),(53, -1)],
[(34, 1),(40, -1),(45, 1),(60, -1)],
[(14, 1),(27, -1),(46, 1),(55, -1)],
[(17, -1),(23, 1),(46, 1),(53, -1)],
[(20, 1),(42, -1),(33, 1),(25, 1),(38, -1)],
[(54, 3),(30, -1),(38, -4),(58, 2),(49, 2),(48, -1),(34, -2),(19, 2),(35, 1),(47, -1)]]
def signature : Nat := 2752
def neighbors (c v : Nat) : List Nat :=
  (List.range 4).filterMap fun t =>
    if v < 4 then
      if c.testBit (4*v+t) then some (4+t) else none
    else if c.testBit (4*t+(v-4)) then some t else none
def reach (c : Nat) : Nat → List Nat → List Nat
  | 0, seen => seen
  | k+1, seen => reach c k ((seen ++ seen.flatMap (neighbors c)).eraseDups)
def isCircuit (c : Nat) : Bool :=
  let active := (List.range 8).filter fun v => !(neighbors c v).isEmpty
  let par := ((List.range 16).filter fun i =>
    c.testBit i && (i < 4 || signature.testBit (3*(i%4)+(i/4-1)))).length
  !active.isEmpty && c < 65536 && par%2 == 0 &&
    active.all (fun v => (neighbors c v).length == 2) &&
    active.all (fun v => (reach c 8 [active.head!]).contains v)
def col (h : List (Nat × Int)) (i : Nat) : Int :=
  h.foldl (fun a j => if (cs[j.1]!).testBit i then a+j.2 else a) 0
def valid (h : List (Nat × Int)) : Bool :=
  let k := ((List.range 4).foldl (fun a i => a+col h i) 0).natAbs
  h.all (fun j => j.1 < cs.size && j.2 != 0) &&
    (List.range 12).all (fun i => col h (i+4) == 0) &&
    k > 0 && (k &&& (k-1)) == 0
theorem all_cycles_and_relations :
    cs.all isCircuit && certs.all valid = true := by decide

def h0 (b : BitVec 61) : Bool := (b.getLsbD 2 || b.getLsbD 22 || b.getLsbD 41) && (!b.getLsbD 2 || !b.getLsbD 22 || !b.getLsbD 41)
def h1 (b : BitVec 61) : Bool := (b.getLsbD 3 || b.getLsbD 12 || b.getLsbD 35) && (!b.getLsbD 3 || !b.getLsbD 12 || !b.getLsbD 35)
def h2 (b : BitVec 61) : Bool := (b.getLsbD 4 || b.getLsbD 26 || b.getLsbD 37) && (!b.getLsbD 4 || !b.getLsbD 26 || !b.getLsbD 37)
def h3 (b : BitVec 61) : Bool := (b.getLsbD 3 || b.getLsbD 4 || b.getLsbD 50 || b.getLsbD 55) && (!b.getLsbD 3 || !b.getLsbD 4 || !b.getLsbD 50 || !b.getLsbD 55)
def h4 (b : BitVec 61) : Bool := (b.getLsbD 5 || b.getLsbD 19 || b.getLsbD 29) && (!b.getLsbD 5 || !b.getLsbD 19 || !b.getLsbD 29)
def h5 (b : BitVec 61) : Bool := (b.getLsbD 2 || b.getLsbD 5 || b.getLsbD 52 || b.getLsbD 53) && (!b.getLsbD 2 || !b.getLsbD 5 || !b.getLsbD 52 || !b.getLsbD 53)
def h6 (b : BitVec 61) : Bool := (b.getLsbD 30 || b.getLsbD 31 || b.getLsbD 56 || b.getLsbD 57) && (!b.getLsbD 30 || !b.getLsbD 31 || !b.getLsbD 56 || !b.getLsbD 57)
def h7 (b : BitVec 61) : Bool := (b.getLsbD 8 || b.getLsbD 25 || b.getLsbD 41) && (!b.getLsbD 8 || !b.getLsbD 25 || !b.getLsbD 41)
def h8 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 9 || b.getLsbD 47) && (!b.getLsbD 0 || !b.getLsbD 9 || !b.getLsbD 47)
def h9 (b : BitVec 61) : Bool := (b.getLsbD 6 || b.getLsbD 9 || b.getLsbD 54) && (!b.getLsbD 6 || !b.getLsbD 9 || !b.getLsbD 54)
def h10 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 10 || b.getLsbD 48) && (!b.getLsbD 0 || !b.getLsbD 10 || !b.getLsbD 48)
def h11 (b : BitVec 61) : Bool := (b.getLsbD 1 || b.getLsbD 10 || b.getLsbD 51) && (!b.getLsbD 1 || !b.getLsbD 10 || !b.getLsbD 51)
def h12 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 10 || b.getLsbD 59) && (!b.getLsbD 9 || !b.getLsbD 10 || !b.getLsbD 59)
def h13 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 11 || b.getLsbD 35) && (!b.getLsbD 0 || !b.getLsbD 11 || !b.getLsbD 35)
def h14 (b : BitVec 61) : Bool := (b.getLsbD 30 || b.getLsbD 37 || b.getLsbD 43 || b.getLsbD 49) && (!b.getLsbD 30 || !b.getLsbD 37 || !b.getLsbD 43 || !b.getLsbD 49)
def h15 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 13 || b.getLsbD 30) && (!b.getLsbD 9 || !b.getLsbD 13 || !b.getLsbD 30)
def h16 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 13 || b.getLsbD 35 || b.getLsbD 54) && (!b.getLsbD 10 || !b.getLsbD 13 || !b.getLsbD 35 || !b.getLsbD 54)
def h17 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 13 || b.getLsbD 30 || b.getLsbD 59) && (!b.getLsbD 10 || !b.getLsbD 13 || !b.getLsbD 30 || !b.getLsbD 59)
def h18 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 14 || b.getLsbD 29) && (!b.getLsbD 10 || !b.getLsbD 14 || !b.getLsbD 29)
def h19 (b : BitVec 61) : Bool := (b.getLsbD 15 || b.getLsbD 26 || b.getLsbD 44) && (!b.getLsbD 15 || !b.getLsbD 26 || !b.getLsbD 44)
def h20 (b : BitVec 61) : Bool := (b.getLsbD 2 || b.getLsbD 15 || b.getLsbD 32 || b.getLsbD 50) && (!b.getLsbD 2 || !b.getLsbD 15 || !b.getLsbD 32 || !b.getLsbD 50)
def h21 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 15 || b.getLsbD 31) && (!b.getLsbD 10 || !b.getLsbD 15 || !b.getLsbD 31)
def h22 (b : BitVec 61) : Bool := (b.getLsbD 31 || b.getLsbD 40 || b.getLsbD 44) && (!b.getLsbD 31 || !b.getLsbD 40 || !b.getLsbD 44)
def h23 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 16 || b.getLsbD 32) && (!b.getLsbD 10 || !b.getLsbD 16 || !b.getLsbD 32)
def h24 (b : BitVec 61) : Bool := (b.getLsbD 16 || b.getLsbD 27 || b.getLsbD 44) && (!b.getLsbD 16 || !b.getLsbD 27 || !b.getLsbD 44)
def h25 (b : BitVec 61) : Bool := (b.getLsbD 11 || b.getLsbD 16 || b.getLsbD 48 || b.getLsbD 58) && (!b.getLsbD 11 || !b.getLsbD 16 || !b.getLsbD 48 || !b.getLsbD 58)
def h26 (b : BitVec 61) : Bool := (b.getLsbD 13 || b.getLsbD 16 || b.getLsbD 54 || b.getLsbD 58) && (!b.getLsbD 13 || !b.getLsbD 16 || !b.getLsbD 54 || !b.getLsbD 58)
def h27 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 17 || b.getLsbD 35) && (!b.getLsbD 9 || !b.getLsbD 17 || !b.getLsbD 35)
def h28 (b : BitVec 61) : Bool := (b.getLsbD 23 || b.getLsbD 27 || b.getLsbD 53 || b.getLsbD 59) && (!b.getLsbD 23 || !b.getLsbD 27 || !b.getLsbD 53 || !b.getLsbD 59)
def h29 (b : BitVec 61) : Bool := (b.getLsbD 14 || b.getLsbD 17 || b.getLsbD 55 || b.getLsbD 59) && (!b.getLsbD 14 || !b.getLsbD 17 || !b.getLsbD 55 || !b.getLsbD 59)
def h30 (b : BitVec 61) : Bool := (b.getLsbD 16 || b.getLsbD 17 || b.getLsbD 58 || b.getLsbD 59) && (!b.getLsbD 16 || !b.getLsbD 17 || !b.getLsbD 58 || !b.getLsbD 59)
def h31 (b : BitVec 61) : Bool := (b.getLsbD 24 || b.getLsbD 27 || b.getLsbD 58 || b.getLsbD 59) && (!b.getLsbD 24 || !b.getLsbD 27 || !b.getLsbD 58 || !b.getLsbD 59)
def h32 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 18 || b.getLsbD 28) && (!b.getLsbD 0 || !b.getLsbD 18 || !b.getLsbD 28)
def h33 (b : BitVec 61) : Bool := (b.getLsbD 28 || b.getLsbD 35 || b.getLsbD 48 || b.getLsbD 60) && (!b.getLsbD 28 || !b.getLsbD 35 || !b.getLsbD 48 || !b.getLsbD 60)
def h34 (b : BitVec 61) : Bool := (b.getLsbD 7 || b.getLsbD 19 || b.getLsbD 35 || b.getLsbD 57) && (!b.getLsbD 7 || !b.getLsbD 19 || !b.getLsbD 35 || !b.getLsbD 57)
def h35 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 19 || b.getLsbD 33) && (!b.getLsbD 9 || !b.getLsbD 19 || !b.getLsbD 33)
def h36 (b : BitVec 61) : Bool := (b.getLsbD 12 || b.getLsbD 19 || b.getLsbD 52) && (!b.getLsbD 12 || !b.getLsbD 19 || !b.getLsbD 52)
def h37 (b : BitVec 61) : Bool := (b.getLsbD 15 || b.getLsbD 19 || b.getLsbD 57) && (!b.getLsbD 15 || !b.getLsbD 19 || !b.getLsbD 57)
def h38 (b : BitVec 61) : Bool := (b.getLsbD 25 || b.getLsbD 26 || b.getLsbD 57) && (!b.getLsbD 25 || !b.getLsbD 26 || !b.getLsbD 57)
def h39 (b : BitVec 61) : Bool := (b.getLsbD 44 || b.getLsbD 45 || b.getLsbD 57) && (!b.getLsbD 44 || !b.getLsbD 45 || !b.getLsbD 57)
def h40 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 20 || b.getLsbD 41) && (!b.getLsbD 0 || !b.getLsbD 20 || !b.getLsbD 41)
def h41 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 20 || b.getLsbD 41 || b.getLsbD 47) && (!b.getLsbD 9 || !b.getLsbD 20 || !b.getLsbD 41 || !b.getLsbD 47)
def h42 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 21 || b.getLsbD 41 || b.getLsbD 49) && (!b.getLsbD 9 || !b.getLsbD 21 || !b.getLsbD 41 || !b.getLsbD 49)
def h43 (b : BitVec 61) : Bool := (b.getLsbD 1 || b.getLsbD 26 || b.getLsbD 41 || b.getLsbD 49) && (!b.getLsbD 1 || !b.getLsbD 26 || !b.getLsbD 41 || !b.getLsbD 49)
def h44 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 21 || b.getLsbD 36) && (!b.getLsbD 10 || !b.getLsbD 21 || !b.getLsbD 36)
def h45 (b : BitVec 61) : Bool := (b.getLsbD 17 || b.getLsbD 21 || b.getLsbD 46 || b.getLsbD 49) && (!b.getLsbD 17 || !b.getLsbD 21 || !b.getLsbD 46 || !b.getLsbD 49)
def h46 (b : BitVec 61) : Bool := (b.getLsbD 5 || b.getLsbD 22 || b.getLsbD 37 || b.getLsbD 52) && (!b.getLsbD 5 || !b.getLsbD 22 || !b.getLsbD 37 || !b.getLsbD 52)
def h47 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 23 || b.getLsbD 37) && (!b.getLsbD 9 || !b.getLsbD 23 || !b.getLsbD 37)
def h48 (b : BitVec 61) : Bool := (b.getLsbD 5 || b.getLsbD 24 || b.getLsbD 38 || b.getLsbD 55) && (!b.getLsbD 5 || !b.getLsbD 24 || !b.getLsbD 38 || !b.getLsbD 55)
def h49 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 24 || b.getLsbD 39) && (!b.getLsbD 9 || !b.getLsbD 24 || !b.getLsbD 39)
def h50 (b : BitVec 61) : Bool := (b.getLsbD 17 || b.getLsbD 24 || b.getLsbD 44) && (!b.getLsbD 17 || !b.getLsbD 24 || !b.getLsbD 44)
def h51 (b : BitVec 61) : Bool := (b.getLsbD 6 || b.getLsbD 24 || b.getLsbD 38 || b.getLsbD 56) && (!b.getLsbD 6 || !b.getLsbD 24 || !b.getLsbD 38 || !b.getLsbD 56)
def h52 (b : BitVec 61) : Bool := (b.getLsbD 8 || b.getLsbD 24 || b.getLsbD 38 || b.getLsbD 58) && (!b.getLsbD 8 || !b.getLsbD 24 || !b.getLsbD 38 || !b.getLsbD 58)
def h53 (b : BitVec 61) : Bool := (b.getLsbD 19 || b.getLsbD 25 || b.getLsbD 44) && (!b.getLsbD 19 || !b.getLsbD 25 || !b.getLsbD 44)
def h54 (b : BitVec 61) : Bool := (b.getLsbD 3 || b.getLsbD 25 || b.getLsbD 39 || b.getLsbD 52) && (!b.getLsbD 3 || !b.getLsbD 25 || !b.getLsbD 39 || !b.getLsbD 52)
def h55 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 25 || b.getLsbD 38) && (!b.getLsbD 9 || !b.getLsbD 25 || !b.getLsbD 38)
def h56 (b : BitVec 61) : Bool := (b.getLsbD 8 || b.getLsbD 26 || b.getLsbD 41 || b.getLsbD 57) && (!b.getLsbD 8 || !b.getLsbD 26 || !b.getLsbD 41 || !b.getLsbD 57)
def h57 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 26 || b.getLsbD 40) && (!b.getLsbD 10 || !b.getLsbD 26 || !b.getLsbD 40)
def h58 (b : BitVec 61) : Bool := (b.getLsbD 19 || b.getLsbD 26 || b.getLsbD 45) && (!b.getLsbD 19 || !b.getLsbD 26 || !b.getLsbD 45)
def h59 (b : BitVec 61) : Bool := (b.getLsbD 22 || b.getLsbD 26 || b.getLsbD 50) && (!b.getLsbD 22 || !b.getLsbD 26 || !b.getLsbD 50)
def h60 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 27 || b.getLsbD 41) && (!b.getLsbD 10 || !b.getLsbD 27 || !b.getLsbD 41)
def h61 (b : BitVec 61) : Bool := (b.getLsbD 4 || b.getLsbD 27 || b.getLsbD 40 || b.getLsbD 53) && (!b.getLsbD 4 || !b.getLsbD 27 || !b.getLsbD 40 || !b.getLsbD 53)
def h62 (b : BitVec 61) : Bool := (b.getLsbD 11 || b.getLsbD 27 || b.getLsbD 46 || b.getLsbD 48) && (!b.getLsbD 11 || !b.getLsbD 27 || !b.getLsbD 46 || !b.getLsbD 48)
def h63 (b : BitVec 61) : Bool := (b.getLsbD 17 || b.getLsbD 27 || b.getLsbD 46 || b.getLsbD 59) && (!b.getLsbD 17 || !b.getLsbD 27 || !b.getLsbD 46 || !b.getLsbD 59)
def h64 (b : BitVec 61) : Bool := (b.getLsbD 6 || b.getLsbD 16 || b.getLsbD 30 || b.getLsbD 58) && (!b.getLsbD 6 || !b.getLsbD 16 || !b.getLsbD 30 || !b.getLsbD 58)
def h65 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 15 || b.getLsbD 31 || b.getLsbD 48) && (!b.getLsbD 0 || !b.getLsbD 15 || !b.getLsbD 31 || !b.getLsbD 48)
def h66 (b : BitVec 61) : Bool := (b.getLsbD 5 || b.getLsbD 14 || b.getLsbD 31 || b.getLsbD 57) && (!b.getLsbD 5 || !b.getLsbD 14 || !b.getLsbD 31 || !b.getLsbD 57)
def h67 (b : BitVec 61) : Bool := (b.getLsbD 7 || b.getLsbD 13 || b.getLsbD 31 || b.getLsbD 54) && (!b.getLsbD 7 || !b.getLsbD 13 || !b.getLsbD 31 || !b.getLsbD 54)
def h68 (b : BitVec 61) : Bool := (b.getLsbD 7 || b.getLsbD 24 || b.getLsbD 40 || b.getLsbD 59) && (!b.getLsbD 7 || !b.getLsbD 24 || !b.getLsbD 40 || !b.getLsbD 59)
def h69 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 19 || b.getLsbD 31 || b.getLsbD 57) && (!b.getLsbD 10 || !b.getLsbD 19 || !b.getLsbD 31 || !b.getLsbD 57)
def h70 (b : BitVec 61) : Bool := (b.getLsbD 32 || b.getLsbD 41 || b.getLsbD 44) && (!b.getLsbD 32 || !b.getLsbD 41 || !b.getLsbD 44)
def h71 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 17 || b.getLsbD 32 || b.getLsbD 58) && (!b.getLsbD 9 || !b.getLsbD 17 || !b.getLsbD 32 || !b.getLsbD 58)
def h72 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 24 || b.getLsbD 41 || b.getLsbD 58) && (!b.getLsbD 9 || !b.getLsbD 24 || !b.getLsbD 41 || !b.getLsbD 58)
def h73 (b : BitVec 61) : Bool := (b.getLsbD 7 || b.getLsbD 17 || b.getLsbD 33 || b.getLsbD 57) && (!b.getLsbD 7 || !b.getLsbD 17 || !b.getLsbD 33 || !b.getLsbD 57)
def h74 (b : BitVec 61) : Bool := (b.getLsbD 5 || b.getLsbD 14 || b.getLsbD 33 || b.getLsbD 59) && (!b.getLsbD 5 || !b.getLsbD 14 || !b.getLsbD 33 || !b.getLsbD 59)
def h75 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 26 || b.getLsbD 38 || b.getLsbD 57) && (!b.getLsbD 9 || !b.getLsbD 26 || !b.getLsbD 38 || !b.getLsbD 57)
def h76 (b : BitVec 61) : Bool := (b.getLsbD 8 || b.getLsbD 27 || b.getLsbD 38 || b.getLsbD 59) && (!b.getLsbD 8 || !b.getLsbD 27 || !b.getLsbD 38 || !b.getLsbD 59)
def h77 (b : BitVec 61) : Bool := (b.getLsbD 38 || b.getLsbD 40 || b.getLsbD 57 || b.getLsbD 59) && (!b.getLsbD 38 || !b.getLsbD 40 || !b.getLsbD 57 || !b.getLsbD 59)
def h78 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 18 || b.getLsbD 35 || b.getLsbD 60) && (!b.getLsbD 10 || !b.getLsbD 18 || !b.getLsbD 35 || !b.getLsbD 60)
def h79 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 27 || b.getLsbD 37 || b.getLsbD 53) && (!b.getLsbD 10 || !b.getLsbD 27 || !b.getLsbD 37 || !b.getLsbD 53)
def h80 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 16 || b.getLsbD 35 || b.getLsbD 58) && (!b.getLsbD 10 || !b.getLsbD 16 || !b.getLsbD 35 || !b.getLsbD 58)
def h81 (b : BitVec 61) : Bool := (b.getLsbD 10 || b.getLsbD 27 || b.getLsbD 39 || b.getLsbD 58) && (!b.getLsbD 10 || !b.getLsbD 27 || !b.getLsbD 39 || !b.getLsbD 58)
def h82 (b : BitVec 61) : Bool := (b.getLsbD 29 || b.getLsbD 35 || b.getLsbD 55) && (!b.getLsbD 29 || !b.getLsbD 35 || !b.getLsbD 55)
def h83 (b : BitVec 61) : Bool := (b.getLsbD 32 || b.getLsbD 35 || b.getLsbD 58) && (!b.getLsbD 32 || !b.getLsbD 35 || !b.getLsbD 58)
def h84 (b : BitVec 61) : Bool := (b.getLsbD 39 || b.getLsbD 41 || b.getLsbD 58) && (!b.getLsbD 39 || !b.getLsbD 41 || !b.getLsbD 58)
def h85 (b : BitVec 61) : Bool := (b.getLsbD 44 || b.getLsbD 46 || b.getLsbD 58) && (!b.getLsbD 44 || !b.getLsbD 46 || !b.getLsbD 58)
def h86 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 27 || b.getLsbD 36 || b.getLsbD 49) && (!b.getLsbD 9 || !b.getLsbD 27 || !b.getLsbD 36 || !b.getLsbD 49)
def h87 (b : BitVec 61) : Bool := (b.getLsbD 9 || b.getLsbD 26 || b.getLsbD 36 || b.getLsbD 51) && (!b.getLsbD 9 || !b.getLsbD 26 || !b.getLsbD 36 || !b.getLsbD 51)
def h88 (b : BitVec 61) : Bool := (b.getLsbD 42 || b.getLsbD 43 || b.getLsbD 47 || b.getLsbD 52) && (!b.getLsbD 42 || !b.getLsbD 43 || !b.getLsbD 47 || !b.getLsbD 52)
def h89 (b : BitVec 61) : Bool := (b.getLsbD 0 || b.getLsbD 25 || b.getLsbD 38 || b.getLsbD 47) && (!b.getLsbD 0 || !b.getLsbD 25 || !b.getLsbD 38 || !b.getLsbD 47)
def h90 (b : BitVec 61) : Bool := (b.getLsbD 8 || b.getLsbD 20 || b.getLsbD 38 || b.getLsbD 47) && (!b.getLsbD 8 || !b.getLsbD 20 || !b.getLsbD 38 || !b.getLsbD 47)
def h91 (b : BitVec 61) : Bool := (b.getLsbD 35 || b.getLsbD 39 || b.getLsbD 44) && (!b.getLsbD 35 || !b.getLsbD 39 || !b.getLsbD 44)
def h92 (b : BitVec 61) : Bool := (b.getLsbD 6 || b.getLsbD 25 || b.getLsbD 39 || b.getLsbD 56) && (!b.getLsbD 6 || !b.getLsbD 25 || !b.getLsbD 39 || !b.getLsbD 56)
def h93 (b : BitVec 61) : Bool := (b.getLsbD 8 || b.getLsbD 27 || b.getLsbD 40 || b.getLsbD 57) && (!b.getLsbD 8 || !b.getLsbD 27 || !b.getLsbD 40 || !b.getLsbD 57)
def h94 (b : BitVec 61) : Bool := (b.getLsbD 30 || b.getLsbD 40 || b.getLsbD 45 || b.getLsbD 56) && (!b.getLsbD 30 || !b.getLsbD 40 || !b.getLsbD 45 || !b.getLsbD 56)
def h95 (b : BitVec 61) : Bool := (b.getLsbD 33 || b.getLsbD 40 || b.getLsbD 45 || b.getLsbD 59) && (!b.getLsbD 33 || !b.getLsbD 40 || !b.getLsbD 45 || !b.getLsbD 59)
def h96 (b : BitVec 61) : Bool := (b.getLsbD 7 || b.getLsbD 26 || b.getLsbD 41 || b.getLsbD 58) && (!b.getLsbD 7 || !b.getLsbD 26 || !b.getLsbD 41 || !b.getLsbD 58)
def h97 (b : BitVec 61) : Bool := (b.getLsbD 35 || b.getLsbD 41 || b.getLsbD 46) && (!b.getLsbD 35 || !b.getLsbD 41 || !b.getLsbD 46)
def h98 (b : BitVec 61) : Bool := (b.getLsbD 37 || b.getLsbD 41 || b.getLsbD 53) && (!b.getLsbD 37 || !b.getLsbD 41 || !b.getLsbD 53)
def h99 (b : BitVec 61) : Bool := (b.getLsbD 34 || b.getLsbD 40 || b.getLsbD 45 || b.getLsbD 60) && (!b.getLsbD 34 || !b.getLsbD 40 || !b.getLsbD 45 || !b.getLsbD 60)
def h100 (b : BitVec 61) : Bool := (b.getLsbD 14 || b.getLsbD 27 || b.getLsbD 46 || b.getLsbD 55) && (!b.getLsbD 14 || !b.getLsbD 27 || !b.getLsbD 46 || !b.getLsbD 55)
def h101 (b : BitVec 61) : Bool := (b.getLsbD 17 || b.getLsbD 23 || b.getLsbD 46 || b.getLsbD 53) && (!b.getLsbD 17 || !b.getLsbD 23 || !b.getLsbD 46 || !b.getLsbD 53)
def h102 (b : BitVec 61) : Bool := (b.getLsbD 20 || b.getLsbD 42 || b.getLsbD 33 || b.getLsbD 25 || b.getLsbD 38) && (!b.getLsbD 20 || !b.getLsbD 42 || !b.getLsbD 33 || !b.getLsbD 25 || !b.getLsbD 38)
def h103 (b : BitVec 61) : Bool := (b.getLsbD 54 || b.getLsbD 30 || b.getLsbD 38 || b.getLsbD 58 || b.getLsbD 49 || b.getLsbD 48 || b.getLsbD 34 || b.getLsbD 19 || b.getLsbD 35 || b.getLsbD 47) && (!b.getLsbD 54 || !b.getLsbD 30 || !b.getLsbD 38 || !b.getLsbD 58 || !b.getLsbD 49 || !b.getLsbD 48 || !b.getLsbD 34 || !b.getLsbD 19 || !b.getLsbD 35 || !b.getLsbD 47)
def colored (b : BitVec 61) : Bool := h0 b && h1 b && h2 b && h3 b && h4 b && h5 b && h6 b && h7 b && h8 b && h9 b && h10 b && h11 b && h12 b && h13 b && h14 b && h15 b && h16 b && h17 b && h18 b && h19 b && h20 b && h21 b && h22 b && h23 b && h24 b && h25 b && h26 b && h27 b && h28 b && h29 b && h30 b && h31 b && h32 b && h33 b && h34 b && h35 b && h36 b && h37 b && h38 b && h39 b && h40 b && h41 b && h42 b && h43 b && h44 b && h45 b && h46 b && h47 b && h48 b && h49 b && h50 b && h51 b && h52 b && h53 b && h54 b && h55 b && h56 b && h57 b && h58 b && h59 b && h60 b && h61 b && h62 b && h63 b && h64 b && h65 b && h66 b && h67 b && h68 b && h69 b && h70 b && h71 b && h72 b && h73 b && h74 b && h75 b && h76 b && h77 b && h78 b && h79 b && h80 b && h81 b && h82 b && h83 b && h84 b && h85 b && h86 b && h87 b && h88 b && h89 b && h90 b && h91 b && h92 b && h93 b && h94 b && h95 b && h96 b && h97 b && h98 b && h99 b && h100 b && h101 b && h102 b && h103 b
theorem same_as_integer_certificates (b : BitVec 61) : (certs.all fun h => h.any (fun j => b.getLsbD j.1) && h.any (fun j => !b.getLsbD j.1)) = colored b := by
  rfl
theorem no_bicoloring (b : BitVec 61) : colored b = false := by
  unfold colored h0 h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 h11 h12 h13 h14 h15 h16 h17 h18 h19 h20 h21 h22 h23 h24 h25 h26 h27 h28 h29 h30 h31 h32 h33 h34 h35 h36 h37 h38 h39 h40 h41 h42 h43 h44 h45 h46 h47 h48 h49 h50 h51 h52 h53 h54 h55 h56 h57 h58 h59 h60 h61 h62 h63 h64 h65 h66 h67 h68 h69 h70 h71 h72 h73 h74 h75 h76 h77 h78 h79 h80 h81 h82 h83 h84 h85 h86 h87 h88 h89 h90 h91 h92 h93 h94 h95 h96 h97 h98 h99 h100 h101 h102 h103
  bv_decide
#print axioms all_cycles_and_relations
#print axioms no_bicoloring
end Color10