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


/-- Three children at one parent would give three pairwise allowed joins.
The parent itself need not carry either mark. -/
private def okPair (s t : State) : Bool := (join s t).isSome

set_option maxHeartbeats 8000000 in
private theorem triples : table.all (fun s => table.all (fun t =>
    if okPair s t then table.all (fun u => !(okPair s u && okPair t u))
    else true)) = true := by
  decide +kernel

theorem noThree {s t u : State} (a : Real s) (b : Real t) (c : Real u)
    (h : (join s t).isSome = true) (j : (join s u).isSome = true)
    (k : (join t u).isSome = true) : False := by
  have p := List.all_eq_true.mp (List.all_eq_true.mp triples s (classified a)) t (classified b)
  change okPair s t = true at h
  simp only [h, ite_true] at p
  have q := List.all_eq_true.mp p u (classified c)
  simp [okPair,j,k] at q

def sizeCap (s : State) : Nat :=
  match s.height with
  | 0 => 1
  | 1 => 2
  | 2 => 3
  | 3 => if s.wChildren == 2 then 5 else 6
  | 4 => if s.w then 7 else 8
  | 5 => if s.w then 9 else 8
  | 6 => 9
  | 7 => 13
  | 8 => 15
  | _ => 16

inductive Sized : State → Nat → Prop where
  | endLeaf : Sized leaf 1
  | addD {s v n} : Sized s n → upD s = some v → Sized v (n+1)
  | addW {s v n} : Sized s n → upW s = some v → Sized v (n+1)
  | two {s t v m n} : Sized s m → Sized t n → join s t = some v → Sized v (m+n+1)

private def allowsSize (x : Option State) (n : Nat) : Bool :=
  match x with
  | none => true
  | some v => decide (n ≤ sizeCap v)

set_option maxHeartbeats 4000000 in
private theorem preserves : table.all (fun s =>
    allowsSize (upD s) (sizeCap s+1) && allowsSize (upW s) (sizeCap s+1) &&
    table.all (fun t => allowsSize (join s t) (sizeCap s + sizeCap t + 1))) = true := by
  decide +kernel

private theorem upper {s : State} {n : Nat} (h : Sized s n) :
    Real s ∧ n ≤ sizeCap s := by
  induction h with
  | endLeaf => exact ⟨.endLeaf, by decide⟩
  | addD _ e ih =>
    have z := List.all_eq_true.mp preserves _ (classified ih.1)
    rw [e] at z
    simp only [Bool.and_eq_true, allowsSize, decide_eq_true_eq] at z
    exact ⟨.addD ih.1 e, Nat.le_trans (Nat.add_le_add_right ih.2 _) z.1.1⟩
  | addW _ e ih =>
    have z := List.all_eq_true.mp preserves _ (classified ih.1)
    rw [e] at z
    simp only [Bool.and_eq_true, allowsSize, decide_eq_true_eq] at z
    exact ⟨.addW ih.1 e, Nat.le_trans (Nat.add_le_add_right ih.2 _) z.1.2⟩
  | two _ _ e ih jh =>
    have z := List.all_eq_true.mp preserves _ (classified ih.1)
    simp only [Bool.and_eq_true] at z
    have q := List.all_eq_true.mp z.2 _ (classified jh.1)
    rw [e] at q
    have cap := of_decide_eq_true q
    exact ⟨.two ih.1 jh.1 e,
      Nat.le_trans (Nat.add_le_add_right (Nat.add_le_add ih.2 jh.2) _) cap⟩

theorem sizeBound {s : State} {n : Nat} (h : Sized s n) : n ≤ 16 := by
  have ok : table.all (fun t => decide (sizeCap t ≤ 16)) = true := by decide +kernel
  have r := upper h
  exact Nat.le_trans r.2 (of_decide_eq_true (List.all_eq_true.mp ok s (classified r.1)))

/-- Two children together leave room for neither mark at the parent. -/
private def directOK (s : State) : Bool :=
  !(s.depths.any (fun i => forbidden (i+1)))

private def moduleOK (s : State) : Bool :=
  !(s.w || s.wChildren >= 2)

set_option maxHeartbeats 4000000 in
private theorem checkedPairs : table.all (fun s =>
    table.all (fun t =>
      if okPair s t then
        !(directOK s && directOK t) && !(moduleOK s && moduleOK t) &&
          decide (sizeCap s + sizeCap t ≤ 14)
      else true)) = true := by
  decide +kernel

theorem parentBound {s t : State} {i j : Nat} (a : Sized s i) (b : Sized t j)
    (h : (join s t).isSome = true) :
    (directOK s && directOK t) = false ∧
    (moduleOK s && moduleOK t) = false ∧ i+j ≤ 14 := by
  obtain ⟨rs,si⟩ := upper a
  obtain ⟨rt,tj⟩ := upper b
  have p := List.all_eq_true.mp (List.all_eq_true.mp checkedPairs _ (classified rs))
    _ (classified rt)
  change okPair s t = true at h
  simp only [h, ite_true, Bool.and_eq_true, Bool.not_eq_true', decide_eq_true_eq] at p
  exact ⟨p.1.1,p.1.2,Nat.le_trans (Nat.add_le_add si tj) p.2⟩

set_option maxHeartbeats 2000000 in
private theorem checkedOne : table.all (fun s => !(directOK s && moduleOK s)) = true := by
  decide +kernel

theorem oneMissing {s : State} (a : Real s) : (directOK s && moduleOK s) = false := by
  have h := List.all_eq_true.mp checkedOne _ (classified a)
  simp only [Bool.not_eq_true'] at h
  exact h

#print axioms parentBound
#print axioms oneMissing
#print axioms noThree
#print axioms sizeBound

end Erdos64.FailureTree
