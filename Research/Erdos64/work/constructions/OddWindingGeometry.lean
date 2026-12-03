import Std
namespace OddWindingGeometry
set_option maxHeartbeats 0
set_option maxRecDepth 10000

/-- The five locations are left root, right root, the two primitive circuit
interiors, and joining-path interior. All primitive interior vertices on a
fixed path have the same pairwise sheet differences as that path's marker. -/
structure Visit where
  location : Nat
  x : Int
  y : Int
  deriving DecidableEq, Inhabited

inductive Step | aPlus | aMinus | bPlus | bMinus | pAcross | pBack
  deriving DecidableEq
open Step

def short (k j : Nat) (forward : Bool) : List Step :=
  List.replicate k aPlus ++ [pAcross] ++ List.replicate j (if forward then bPlus else bMinus) ++ [pBack]

def long (k j : Nat) : List Step :=
  List.replicate k aPlus ++ [pAcross] ++ List.replicate j bPlus ++ [pBack] ++
  List.replicate k aMinus ++ [pAcross] ++ List.replicate j bMinus ++ [pBack]

structure Trace where
  right : Bool := false
  legal : Bool := true
  x : Int := 0
  y : Int := 0
  visits : List Visit := []
  deriving Inhabited

def takeStep (p : Trace) (s : Step) : Trace :=
  let origin : Visit := ⟨if p.right then 1 else 0,p.x,p.y⟩
  let add (ok r : Bool) (x y : Int) (interior : Visit) : Trace :=
    ⟨r,p.legal && ok,x,y,interior::origin::p.visits⟩
  match s with
  | aPlus => add (!p.right) false (p.x+1) p.y ⟨2,p.x,p.y⟩
  | aMinus => add (!p.right) false (p.x-1) p.y ⟨2,p.x-1,p.y⟩
  | bPlus => add p.right true p.x (p.y+1) ⟨3,p.x,p.y⟩
  | bMinus => add p.right true p.x (p.y-1) ⟨3,p.x,p.y-1⟩
  | pAcross => add (!p.right) true p.x p.y ⟨4,p.x,p.y⟩
  | pBack => add p.right false p.x p.y ⟨4,p.x,p.y⟩

def trace (p : List Step) := p.foldl takeStep {}

def check (k j : Nat) (word : List Step) (closeX closeY : Int) (large : Bool) : Bool :=
  let t := trace word
  let allowed (a b : Visit) :=
    let dx := a.x-b.x
    let dy := a.y-b.y
    a.location != b.location ||
      (dy==0 && 1 ≤ dx.natAbs && dx.natAbs ≤ k) ||
      (dx==0 && 1 ≤ dy.natAbs && dy.natAbs ≤ j) ||
      (large && ((dx.natAbs==k && dy.natAbs ≤ j) || (dy.natAbs==j && dx.natAbs ≤ k)))
  let times := if large then 2 else 1
  t.legal && !t.right && t.x==closeX && t.y==closeY &&
    (word.count aPlus+word.count aMinus)==times*k &&
    (word.count bPlus+word.count bMinus)==times*j &&
    (word.count pAcross+word.count pBack)==times*2 &&
    decide (t.visits.Pairwise (fun a b => allowed a b))

def checkPair (i : Nat) : Bool :=
  let k := i/5+1
  let j := i%5+1
  check k j (short k j true) k j false &&
  check k j (short k j false) k (-(j:Int)) false &&
  check k j (long k j) 0 0 true

/-- Exhaustively check every same-location pair, not merely the two ends of
the joining path. The rectangle conditions contain every possible collision
in these 75 words. The final coordinates and all lengths also match. -/
theorem every_checked_winding_word : (List.range 25).all checkPair=true := by decide +kernel
#print axioms every_checked_winding_word
end OddWindingGeometry
