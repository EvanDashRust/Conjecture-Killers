import Std

namespace AffineMatch

/-- Coefficients P,Q,R of a possible cross-layer obstruction
P+Q·k⁻¹+R·k for the 16-step rectangle. -/
def offsets : List (Int × Int × Int) :=
  ([-2,-1,0] : List Int).flatMap fun p =>
    ([0,1] : List Int).flatMap fun q => ([0,2] : List Int).map fun r => (p,q,r)

structure Position where
  x : Int
  y : Int
  layer : Int
  odd : Bool
  deriving DecidableEq

def walk (p : Position) : List Nat → List Position
  | [] => [p]
  | l :: ls =>
    let s : Int := if p.odd then -1 else 1
    let next : Position := ⟨p.x + (if l==1 && p.layer==0 then s else 0),
                            p.y + (if l==1 && p.layer==1 then s else 0),
                            p.layer + (if l==2 then s else 0),!p.odd⟩
    p :: walk next ls

def rectangle := [0,1,0,1,2,0,1,2,1,0,1,0,2,1,0,2]
def minusTwo := [0,1,0,1,2,1,0,2]

def cross (word : List Nat) (allowed : List (Int × Int × Int)) : Bool :=
  let vs := (walk ⟨0,0,0,false⟩ word).dropLast
  vs.all fun v => vs.all fun w => v.layer != 0 || w.layer != 1 || v.odd != w.odd ||
    allowed.contains (v.x-w.y,v.y,-w.x)

theorem cross_rectangle : cross rectangle offsets = true := by decide +kernel
theorem cross_minus_two : cross minusTwo [(-1,0,2),(0,0,2),(1,0,2)] = true := by decide +kernel

def countSum (s : Int) : Nat := (offsets.filter fun p => p.1+p.2.1+p.2.2==s).length

theorem sum_range : offsets.all (fun p => -2 ≤ p.1+p.2.1+p.2.2 && p.1+p.2.1+p.2.2 ≤ 3) = true := by decide +kernel
theorem sum_counts : ([-2,-1,0,1,2,3] : List Int).map countSum = [1,2,3,3,2,1] := by decide +kernel

def neighbors (n k c x : Nat) : List Nat := [x,(x+1)%n,(k*x+c)%n]

def hasSquare (n k c : Nat) : Bool := (List.range n).any fun x =>
  (List.range n).any fun y => x < y &&
    ((neighbors n k c x).filter (fun u => (neighbors n k c y).contains u)).length ≥ 2

def smallCheck (n : Nat) : Bool := (List.range n).all fun k =>
  if n < 3 || k.gcd n != 1 then true else
    let d := (k-1).gcd n
    let r := n/d
    if !(2 ≤ d && ((r==2 && d≤6) || (3≤r && r≤4 && d≤4))) then true else
      (List.range d).all fun c => c < 2 || hasSquare n k c

theorem small_parameters : (List.range 17).all smallCheck = true := by decide +kernel

#print axioms cross_rectangle
#print axioms cross_minus_two
#print axioms sum_range
#print axioms sum_counts
#print axioms small_parameters

end AffineMatch
