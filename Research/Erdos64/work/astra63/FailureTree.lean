import Std

/-!
The reduced rooted tree in failure_tree.md. An endpoint D forbids any
other D at tree distance 2, 6 or 14. W sites have no adjacent W, and
no vertex can have three W neighbors. Actual graph comparisons giving
these hypotheses are outside this file.
-/

namespace Erdos64.FailureTree

structure State where
  depths : List Nat
  w : Bool
  wChildren : Nat
  height : Nat
  deriving DecidableEq, Repr

def leaf : State := ⟨[0],true,0,0⟩

def forbidden (k : Nat) : Bool := k == 2 || k == 6 || k == 14

def upD (s : State) : Option State :=
  if s.depths.any (fun i => forbidden (i+1)) then none
  else some ⟨0 :: s.depths.map (·+1),false,s.w.toNat,s.height+1⟩

def upW (s : State) : Option State :=
  if s.w || s.wChildren >= 2 then none
  else some ⟨s.depths.map (·+1),true,0,s.height+1⟩

def join (s t : State) : Option State :=
  if s.depths.any (fun i => t.depths.any (fun j => forbidden (i+j+2))) then none
  else some ⟨((List.range (max s.height t.height + 1)).filter
               (fun i => s.depths.contains i || t.depths.contains i)).map (·+1),
             false,s.w.toNat + t.w.toNat, max s.height t.height + 1⟩

inductive Real : State → Prop where
  | endLeaf : Real leaf
  | addD {s v} : Real s → upD s = some v → Real v
  | addW {s v} : Real s → upW s = some v → Real v
  | two {s t v} : Real s → Real t → join s t = some v → Real v

def table : List State := [
    leaf, ⟨[0,1],false,1,1⟩, ⟨[1,2],true,0,2⟩,
    ⟨[1,2,3],false,2,3⟩, ⟨[1,2,3],false,1,3⟩,
    ⟨[1,2,3,4],false,1,4⟩, ⟨[2,3,4],true,0,4⟩,
    ⟨[2,3,4,5],true,0,5⟩, ⟨[0,3,4,5],false,1,5⟩,
    ⟨[1,4,5,6],true,0,6⟩, ⟨[2,3,5,6,7],false,2,7⟩,
    ⟨[1,3,4,6,7,8],false,1,8⟩, ⟨[2,4,5,7,8,9],true,0,9⟩]

def acceptable : Option State → Bool
  | none => true
  | some v => decide (v ∈ table)

set_option maxHeartbeats 4000000 in
private theorem closed : table.all (fun s =>
    acceptable (upD s) && acceptable (upW s) &&
      table.all (fun t => acceptable (join s t))) = true := by
  decide +kernel

private theorem member {x v} (h : acceptable x = true) (e : x = some v) :
    v ∈ table := by
  rw [e] at h
  exact of_decide_eq_true h

theorem classified {s} (h : Real s) : s ∈ table := by
  induction h with
  | endLeaf => exact List.mem_cons_self
  | addD _ e ih =>
    have z := List.all_eq_true.mp closed _ ih
    simp only [Bool.and_eq_true] at z
    exact member z.1.1 e
  | addW _ e ih =>
    have z := List.all_eq_true.mp closed _ ih
    simp only [Bool.and_eq_true] at z
    exact member z.1.2 e
  | two _ _ e ih jh =>
    have z := List.all_eq_true.mp closed _ ih
    simp only [Bool.and_eq_true] at z
    exact member (List.all_eq_true.mp z.2 _ jh) e

/-- No depth cutoff is imposed on the generation rules. -/
theorem heightBound {s} (h : Real s) : s.height ≤ 9 := by
  have ok : table.all (fun t => decide (t.height ≤ 9)) = true := by decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp ok s (classified h))

#print axioms classified
#print axioms heightBound

end Erdos64.FailureTree
