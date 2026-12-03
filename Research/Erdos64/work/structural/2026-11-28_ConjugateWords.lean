import Std

namespace ConjugateWords

structure Position where
  x : Int
  y : Int
  height : Int
  odd : Bool
  deriving Repr, DecidableEq

def zero : Position := ⟨0,0,0,false⟩

def step (action : Nat) (p : Position) (label : Nat) : Position :=
  let s : Int := if p.odd then -1 else 1
  let k : Int := match action with
    | 0 => if p.height == 0 then 1 else 0
    | 1 => if p.height == 0 then 1 else 2
    | 2 => if p.height == 0 then 1 else -2
    | _ => if p.height%2 == 0 then 1 else -1
  ⟨p.x + (if label==1 then s*k else 0),
   p.y + (if label==1 && action==0 && p.height==1 then s else 0),
   p.height+(if label==2 then s else 0),!p.odd⟩

def trace (action : Nat) (p : Position) : List Nat → List Position
  | [] => [p]
  | l :: ls => p :: trace action (step action p l) ls

def rectangle := [0,1,0,1,2,0,1,2,1,0,1,0,2,1,0,2]
def plusTwo := [0,1,0,1,2,0,1,2]
def minusTwo := [0,1,0,1,2,1,0,2]
def inverted := [0,1,0,1,2,0,2,0,2,1,0,2,1,2,0,2]

def obstructions : List (Int × Int) := [(1,0),(0,1),(2,0),(1,1),(1,-1),(2,1),(2,-1)]

def rectangleApart (p q : Position) : Bool :=
  p.odd != q.odd || p.height != q.height ||
    obstructions.contains (p.x-q.x,p.y-q.y) || obstructions.contains (q.x-p.x,q.y-p.y)

def narrowApart (heightBound : Nat) (p q : Position) : Bool :=
  p.odd != q.odd || (p.height != q.height && (p.height-q.height).natAbs<=heightBound) ||
    (p.height == q.height && p.x != q.x && (p.x-q.x).natAbs<=2)

def checks (n action : Nat) (words : List Nat) (apart : Position → Position → Bool) : Prop :=
  let path := trace action zero words
  words.length = n ∧ words.all (· < 3) = true ∧ path.getLast? = some zero ∧
  (action < 3 → path.all (fun p => p.height == 0 || p.height == 1) = true) ∧
  path.dropLast.Pairwise (fun p q => apart p q = true)

instance (n a : Nat) (w : List Nat) (f : Position → Position → Bool) :
    Decidable (checks n a w f) := by unfold checks; infer_instance

theorem rectangle_checks : checks 16 0 rectangle rectangleApart := by decide +kernel
theorem plus_two_checks : checks 8 1 plusTwo (narrowApart 1) := by decide +kernel
theorem minus_two_checks : checks 8 2 minusTwo (narrowApart 1) := by decide +kernel
theorem inversion_checks : checks 16 3 inverted (narrowApart 3) := by decide +kernel

#print axioms rectangle_checks
#print axioms plus_two_checks
#print axioms minus_two_checks
#print axioms inversion_checks

end ConjugateWords
