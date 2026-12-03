import HeptagonFan

namespace HeptagonWalk

/-- Adjacent consecutive vertices with a prescribed condition on the final vertex. -/
def Consecutive {V : Type u} (R : V → V → Prop) (last : V → Prop) : List V → Prop
  | [] => True
  | [a] => last a
  | a :: b :: t => R a b ∧ Consecutive R last (b :: t)

instance decideConsecutive {V : Type u} (R : V → V → Prop) (last : V → Prop)
    [DecidableRel R] [DecidablePred last] : (xs : List V) → Decidable (Consecutive R last xs)
  | [] => isTrue trivial
  | [_] => inferInstanceAs (Decidable (last _))
  | a :: b :: t => by
      haveI := decideConsecutive R last (b :: t)
      exact inferInstanceAs (Decidable (R a b ∧ Consecutive R last (b :: t)))

private theorem mapConsecutive {V : Type u} {W : Type v}
    {R : V → V → Prop} {S : W → W → Prop} {f : V → W}
    {p : V → Prop} {q : W → Prop}
    (edge : ∀ a b, R a b → S (f a) (f b))
    (last : ∀ a, p a → q (f a)) :
    ∀ xs, Consecutive R p xs → Consecutive S q (xs.map f)
  | [], _ => trivial
  | [a], h => last a h
  | a :: b :: t, h =>
      ⟨edge a b h.1, mapConsecutive edge last (b :: t) h.2⟩

private theorem appendConsecutive {V : Type u} {R : V → V → Prop}
    {q : V → Prop} {b : V} {tail : List V} (hy : Consecutive R q (b :: tail)) :
    ∀ xs, Consecutive R (fun a => R a b) xs →
      Consecutive R q (xs ++ (b :: tail))
  | [], _ => hy
  | [_], h => ⟨h,hy⟩
  | _ :: c :: t, h => ⟨h.1, appendConsecutive hy (c :: t) h.2⟩

def RingEdge (a b : Fin 7) : Prop := a+1 = b ∨ b+1 = a

instance (a b : Fin 7) : Decidable (RingEdge a b) := by unfold RingEdge; infer_instance

private def arcTail (a b : Fin 7) (long : Bool) : List (Fin 7) :=
  let forward := (b.val + 7 - a.val) % 7
  let backward := (a.val + 7 - b.val) % 7
  let useForward := if long then backward < forward else forward ≤ backward
  if useForward then
    (List.range forward).map (fun i => a + Fin.ofNat 7 (i+1))
  else
    (List.range backward).map (fun i => a - Fin.ofNat 7 (i+1))

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1500000 in
private theorem arcs : ∀ (a b : Fin 7) (long : Bool), a ≠ b →
    let xs := a :: arcTail a b long
    xs.Nodup ∧ Consecutive RingEdge (· = b) xs ∧
      xs.length = 1 + HeptagonFan.arc (HeptagonFan.distance a b).val long := by decide +kernel

/-- Vertices in cyclic order, listing the initial vertex only once. -/
def SimpleCycle {V : Type u} (R : V → V → Prop) (xs : List V) : Prop :=
  xs.Nodup ∧ 3 ≤ xs.length ∧ ∃ a tail, xs = a :: tail ∧
    Consecutive R (fun b => R b a) xs

/-- Given four disjoint heptagons joined in cyclic order, a feasible choice of
four arcs yielding length eight or sixteen supplies an actual simple cycle. -/
theorem realizes {V : Type u} (R : V → V → Prop)
    (vertex : Fin 4 × Fin 7 → V) (hinj : Function.Injective vertex)
    (entry exit : Fin 4 → Fin 7) (different : ∀ i, entry i ≠ exit i)
    (ring : ∀ i a b, RingEdge a b → R (vertex (i,a)) (vertex (i,b)))
    (link : ∀ i, R (vertex (i,exit i)) (vertex (i+1,entry (i+1))))
    (feasible : HeptagonFan.DesiredLength
      (HeptagonFan.distance (entry 0) (exit 0)).val
      (HeptagonFan.distance (entry 1) (exit 1)).val
      (HeptagonFan.distance (entry 2) (exit 2)).val
      (HeptagonFan.distance (entry 3) (exit 3)).val) :
    ∃ xs : List V, SimpleCycle R xs ∧ (xs.length = 8 ∨ xs.length = 16) := by
  obtain ⟨b0,b1,b2,b3,hsize⟩ := feasible
  let choice : Fin 4 → Bool := fun i => [b0,b1,b2,b3][i.val]'(by simp)
  let coords (i : Fin 4) := entry i :: arcTail (entry i) (exit i) (choice i)
  let piece (i : Fin 4) := (coords i).map (fun k => vertex (i,k))
  have localSpec (i : Fin 4) := arcs (entry i) (exit i) (choice i) (different i)
  have step (i : Fin 4) :
      Consecutive R (fun v => R v (vertex (i+1,entry (i+1)))) (piece i) := by
    apply mapConsecutive (ring i)
    · intro a ha
      change a = exit i at ha
      exact ha ▸ link i
    · exact (localSpec i).2.1
  let vertices := ([0,1,2,3] : List (Fin 4)).flatMap piece
  have cycleEdges : Consecutive R (fun v => R v (vertex (0,entry 0))) vertices := by
    apply appendConsecutive (xs := piece 0)
    · apply appendConsecutive (xs := piece 1)
      · apply appendConsecutive (xs := piece 2)
        · simpa [piece, coords] using step 3
        · exact step 2
      · exact step 1
    · exact step 0
  have distinct : vertices.Nodup := by
    apply List.pairwise_flatMap.mpr
    constructor
    · intro i _
      exact List.Pairwise.map (fun k => vertex (i,k)) (fun a b hab heq =>
        hab (congrArg Prod.snd (hinj heq))) (localSpec i).1
    · apply List.Pairwise.imp (l := ([0,1,2,3] : List (Fin 4))) (R := (· ≠ ·)) _ (by decide)
      intro i j hij x hx y hy hxy
      obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
      obtain ⟨b, _, rfl⟩ := List.mem_map.mp hy
      exact hij (congrArg Prod.fst (hinj hxy))
  have size (i : Fin 4) : (piece i).length =
      1 + HeptagonFan.arc (HeptagonFan.distance (entry i) (exit i)).val (choice i) := by
    rw [List.length_map]
    exact (localSpec i).2.2
  have full : vertices.length = (piece 0).length + (piece 1).length +
      (piece 2).length + (piece 3).length := by
    simp [vertices, Nat.add_assoc]
  rw [size 0, size 1, size 2, size 3] at full
  change vertices.length = 1 + _ + (1 + _) + (1 + _) + (1 + _) at full
  change 4 + _ + _ + _ + _ = 8 ∨ 4 + _ + _ + _ + _ = 16 at hsize
  have lengthResult : vertices.length = 8 ∨ vertices.length = 16 := by
    rw [show choice 0 = b0 from rfl, show choice 1 = b1 from rfl,
      show choice 2 = b2 from rfl, show choice 3 = b3 from rfl] at full
    omega
  exact ⟨vertices, ⟨distinct, by omega, _, _, rfl, cycleEdges⟩, lengthResult⟩

end HeptagonWalk

#print axioms HeptagonWalk.realizes
