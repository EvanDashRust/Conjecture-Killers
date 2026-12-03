import Std

namespace ThreeRows

structure Vertex where
  x : Int
  layer : Nat
  odd : Bool
  deriving DecidableEq

def root : Vertex := ⟨0,0,false⟩

def applyEdge (p q narrow : Bool) (v : Vertex) (label : Nat) : Option Vertex := do
  let s : Int := if v.odd then -1 else 1
  let direction : Int := if v.layer == 0 then 1 else if v.layer == 1 then
    (if p then 1 else -1) else (if q then 1 else -1)
  let x := v.x + if label==1 then s*direction else 0
  let h := (Int.ofNat v.layer) + if label==2 then s else 0
  if label≥3 || h<0 || h>2 then none
  else some ⟨if narrow then x%3 else x,h.toNat,!v.odd⟩

def follow (p q narrow : Bool) (v : Vertex) : List Nat → Option (List Vertex)
  | [] => some [v]
  | w :: ws => do
    let v' ← applyEdge p q narrow v w
    let path ← follow p q narrow v' ws
    return v :: path

def word : Bool → Bool → Bool → List Nat
  | false,false,false => [0,1,0,1,0,1,2,1,0,1,2,1,0,2,0,2]
  | false,true,false => [0,1,0,1,0,1,2,1,0,1,2,0,1,2,0,2]
  | true,false,false => [0,1,0,1,0,1,2,0,1,0,2,1,0,2,1,2]
  | true,true,false => [0,1,0,1,0,1,2,0,1,0,2,0,1,2,1,2]
  | false,false,true => [0,1,0,1,2,0,2,0,1,0,1,2,0,1,0,2]
  | false,true,true => [0,1,0,1,2,0,2,1,0,1,0,2,0,1,0,2]
  | true,false,true => [0,1,0,1,2,0,1,0,2,0,1,0,1,2,0,2]
  | true,true,true => [0,1,0,1,2,0,1,0,2,1,0,1,0,2,0,2]

def separated (a b : Vertex) : Bool :=
  a.layer != b.layer || a.odd != b.odd || (a.x != b.x && (a.x-b.x).natAbs <= 3)

def works (p q narrow : Bool) : Bool :=
  match follow p q narrow root (word p q narrow) with
  | none => false
  | some path => path.length == 17 && path.getLast? == some root &&
      decide (path.dropLast.Pairwise (fun a b => separated a b = true))

theorem cases : ∀ p q narrow : Bool, works p q narrow = true := by decide +kernel

#print axioms cases

end ThreeRows
