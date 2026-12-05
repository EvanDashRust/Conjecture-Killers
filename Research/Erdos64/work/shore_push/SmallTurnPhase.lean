import Lean

namespace Erdos64Shore

def certifiedTipTurns : List (List Int) :=
  [[0], [1], [2,3], [3,4], [2,4]]

def certifiedArmDeficits : List (List Int) :=
  [1,2].flatMap fun (a : Int) =>
    [3,4,5,6].map fun b => [-2,-1,0,a,b]

def meetOnSum (a b x y : List Int) : Bool :=
  a.any fun p => b.any fun q => x.any fun l => y.any fun r => p+q == l+r

/-- Finite arithmetic component only: each required sum comes from separate
physical arms and separate turns, as checked in the application. -/
theorem small_turn_table :
    certifiedTipTurns.all (fun x => certifiedTipTurns.all (fun y =>
      certifiedArmDeficits.all (fun a => certifiedArmDeficits.all (fun b =>
        meetOnSum a b x y)))) = true := by
  decide

end Erdos64Shore

#print axioms Erdos64Shore.small_turn_table
