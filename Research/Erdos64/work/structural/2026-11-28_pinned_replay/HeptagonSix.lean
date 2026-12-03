import HeptagonWalk

namespace HeptagonSix

/-- The hubs have indices 0 and 1; the other four rings begin at index 2. -/
def middleRing (i : Fin 4) : Fin 6 := ⟨i.val+2, by have := i.isLt; omega⟩

private def four {α : Type u} (a b c d : α) (i : Fin 4) : α :=
  [a,b,c,d][i.val]'(by simp)

private theorem fourCases {P : Fin 4 → Prop} (a : P 0) (b : P 1) (c : P 2) (d : P 3) :
    ∀ i, P i := by
  intro i
  have cases : ∀ j : Fin 4, j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 := by decide
  rcases cases i with rfl|rfl|rfl|rfl <;> assumption

private theorem ringIndicesDistinct : ∀ i j : Fin 4, i < j →
    Function.Injective (four 0 (middleRing i) 1 (middleRing j)) := by
  unfold Function.Injective
  decide +kernel

private theorem distanceSymm : ∀ a b, HeptagonFan.distance a b = HeptagonFan.distance b a := by
  decide +kernel

private theorem distancePos : ∀ a b : Fin 7, a ≠ b → 0 < (HeptagonFan.distance a b).val := by
  decide +kernel

private def middleCode (a b : Fin 7) : Fin 3 :=
  ⟨(HeptagonFan.distance a b).val - 1, by have := (HeptagonFan.distance a b).isLt; omega⟩

private theorem decode (a b : Fin 7) (hne : a ≠ b) :
    (middleCode a b).val + 1 = (HeptagonFan.distance a b).val := by
  have := distancePos a b hne
  change (HeptagonFan.distance a b).val - 1 + 1 = (HeptagonFan.distance a b).val
  omega

/-- Six disjoint heptagons in an arbitrary graph, with the eight links of
K₂,₄ landing at distinct ports on each ring, contain a simple C₈ or C₁₆. -/
theorem cycle_of_fan {V : Type u} (R : V → V → Prop) (symm : ∀ x y, R x y → R y x)
    (vertex : Fin 6 × Fin 7 → V) (inj : Function.Injective vertex)
    (left right nearLeft nearRight : Fin 4 → Fin 7)
    (leftDistinct : Function.Injective left) (rightDistinct : Function.Injective right)
    (midDistinct : ∀ i, nearLeft i ≠ nearRight i)
    (ring : ∀ i a b, HeptagonWalk.RingEdge a b → R (vertex (i,a)) (vertex (i,b)))
    (leftLink : ∀ i, R (vertex (0,left i)) (vertex (middleRing i,nearLeft i)))
    (rightLink : ∀ i, R (vertex (1,right i)) (vertex (middleRing i,nearRight i))) :
    ∃ xs : List V, HeptagonWalk.SimpleCycle R xs ∧ (xs.length = 8 ∨ xs.length = 16) := by
  let route (i : Fin 4) : HeptagonFan.Route :=
    ⟨left i, right i, middleCode (nearLeft i) (nearRight i)⟩
  obtain ⟨i,j,hij,⟨l,r,m,n,hsize⟩⟩ :=
    HeptagonFan.two_routes_lift route leftDistinct rightDistinct
  have hne : i ≠ j := Fin.ne_of_lt hij
  let rings := four 0 (middleRing i) 1 (middleRing j)
  let entry := four (left j) (nearLeft i) (right i) (nearRight j)
  let exit := four (left i) (nearRight i) (right j) (nearLeft j)
  apply HeptagonWalk.realizes R (fun p => vertex (rings p.1,p.2)) _ entry exit
  · exact fourCases (fun h => hne (leftDistinct h.symm)) (midDistinct i)
        (fun h => hne (rightDistinct h)) (Ne.symm (midDistinct j))
  · exact fun k => ring (rings k)
  · exact fourCases (leftLink i) (symm _ _ (rightLink i)) (rightLink j) (symm _ _ (leftLink j))
  · let length (a b : Fin 7) (long : Bool) := HeptagonFan.arc (HeptagonFan.distance a b).val long
    change 4 + length (left i) (left j) l + length (right i) (right j) r +
        HeptagonFan.arc ((middleCode (nearLeft i) (nearRight i)).val+1) m +
        HeptagonFan.arc ((middleCode (nearLeft j) (nearRight j)).val+1) n = 8 ∨
      4 + length (left i) (left j) l + length (right i) (right j) r +
        HeptagonFan.arc ((middleCode (nearLeft i) (nearRight i)).val+1) m +
        HeptagonFan.arc ((middleCode (nearLeft j) (nearRight j)).val+1) n = 16 at hsize
    rw [decode _ _ (midDistinct i), decode _ _ (midDistinct j)] at hsize
    refine ⟨l,m,r,n,?_⟩
    change 4 + length (left j) (left i) l + length (nearLeft i) (nearRight i) m +
        length (right i) (right j) r + length (nearRight j) (nearLeft j) n = 8 ∨
      4 + length (left j) (left i) l + length (nearLeft i) (nearRight i) m +
        length (right i) (right j) r + length (nearRight j) (nearLeft j) n = 16
    dsimp only [length] at *
    rw [distanceSymm (left j) (left i), distanceSymm (nearRight j) (nearLeft j)]
    omega
  · intro a b heq
    have coords := inj heq
    have hf : rings a.fst = rings b.fst := congrArg (fun p : Fin 6 × Fin 7 => p.1) coords
    have hs : a.snd = b.snd := congrArg (fun p : Fin 6 × Fin 7 => p.2) coords
    exact Prod.ext (ringIndicesDistinct i j hij hf) hs

end HeptagonSix

#print axioms HeptagonSix.cycle_of_fan
