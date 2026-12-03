import VoltageBarbell

namespace VoltageTheta
open SimpleGraph VoltageBarbell
variable {a b p : Nat} {A V : Type*} [AddCommGroup A]
variable {G : SimpleGraph V} {t u : A}

/-- The three internally disjoint arms run from L to R. The coordinate
at R is normalized so that the first arm has zero voltage. -/
structure Configuration (G : SimpleGraph V) (a b p : Nat) (t u : A) where
  point : Placement a b p A V
  injective : Function.Injective point
  firstArm : ∀ g, Travels (G:=G) (left point g) (inside point .onA g) (right point g)
  secondArm : ∀ g, Travels (G:=G) (left point g) (inside point .onB g) (right point (g+t))
  outerArm : ∀ g, Travels (G:=G) (left point g) (inside point .onP g) (right point (g+u))

private def six (t u : A) : List (Block A) := [
  ⟨.left,0,false⟩,   ⟨.onA,0,false⟩,
  ⟨.right,0,false⟩,  ⟨.onB,-t,true⟩,
  ⟨.left,-t,false⟩,  ⟨.onP,-t,false⟩,
  ⟨.right,u-t,false⟩,⟨.onA,u-t,true⟩,
  ⟨.left,u-t,false⟩, ⟨.onB,u-t,false⟩,
  ⟨.right,u,false⟩,  ⟨.onP,0,true⟩]

/-- With all three transports distinct, the six-arm word
X, reverse Y, Z, reverse X, Y, reverse Z is an actual simple cycle. -/
theorem three_distinct (cfg : Configuration G a b p t u) (ht : t ≠ 0)
    (hu : u ≠ 0) (hdiff : u ≠ t) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = 2*((a+1)+(b+1)+(p+1)) := by
  let xs := render cfg.point id (six t u)
  have h1 : -t ≠ 0 := neg_ne_zero.mpr ht
  have h2 : u-t ≠ 0 := sub_ne_zero.mpr hdiff
  have h3 : -t ≠ u-t := by simpa [sub_eq_add_neg] using hu
  have h4 : u-t ≠ u := by simpa using ht
  have ds : xs.Nodup := by
    apply unique_render cfg.point cfg.injective id Function.injective_id (six t u)
    simp [six, List.pairwise_cons, h1, h2, h3, h4, Ne.symm h1, Ne.symm h2,
      hu, Ne.symm hu]
  have hl : xs.length = 2*((a+1)+(b+1)+(p+1)) := by
    dsimp only [xs]
    rw [render_length]
    simp [six,width]; omega
  have hn : xs ≠ [] := by intro eq; rw [eq] at hl; simp at hl
  have head : xs.head hn = left cfg.point 0 := by simp [xs, render,six,chunk]
  have m0 := cfg.firstArm 0
  have m1 := (cfg.secondArm (-t)).flip
  have m2 := cfg.outerArm (-t)
  have m3 := (cfg.firstArm (u-t)).flip
  have m4 := cfg.secondArm (u-t)
  have m5 := (cfg.outerArm 0).flip
  rw [neg_add_cancel] at m1
  rw [add_comm (-t) u, ← sub_eq_add_neg] at m2
  rw [sub_add_cancel] at m4
  rw [zero_add] at m5
  have walk := m0.prepend (m1.prepend (m2.prepend (m3.prepend (m4.prepend (m5.prepend
    (List.IsChain.singleton (R:=G.Adj) (left cfg.point 0)))))))
  have chain : (xs++[xs.head hn]).IsChain G.Adj := by
    rw [head]
    simpa [xs,render,six,chunk,List.append_assoc] using walk
  obtain ⟨v,c,h,d⟩ := actual_cycle xs hn (by rw [hl]; omega) ds chain
  exact ⟨v,c,h,d.trans hl⟩

private def pair (z : Zone) (y : A) : List (Block A) := [
  ⟨.left,0,false⟩,⟨z,0,false⟩,⟨.right,y,false⟩,⟨.onP,0,true⟩]

private theorem closedPair (cfg : Configuration G a b p t u) (z : Zone)
    (hz : z = .onA ∨ z = .onB)
    (arm : Travels (G:=G) (left cfg.point 0) (inside cfg.point z 0) (right cfg.point u))
    (size : 3 ≤ width a b p z+p+2) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = width a b p z+p+2 := by
  let xs := render cfg.point id (pair z u)
  have hd : xs.Nodup := by
    apply unique_render cfg.point cfg.injective id Function.injective_id (pair z u)
    rcases hz with rfl|rfl <;> simp [pair, List.pairwise_cons]
  have hl : xs.length = width a b p z+p+2 := by
    dsimp only [xs]
    rw [render_length]
    simp [pair,width]; omega
  have hn : xs ≠ [] := by intro eq; rw [eq] at hl; simp at hl
  have head : xs.head hn = left cfg.point 0 := by simp [xs,render,pair,chunk]
  have outer := (cfg.outerArm 0).flip
  rw [zero_add] at outer
  have walk := arm.prepend (outer.prepend (List.IsChain.singleton (R:=G.Adj) (left cfg.point 0)))
  have chain : (xs++[xs.head hn]).IsChain G.Adj := by
    rw [head]
    simpa [xs,render,pair,chunk,List.append_assoc] using walk
  obtain ⟨v,c,h,d⟩ := actual_cycle xs hn (by omega) hd chain
  exact ⟨v,c,h,d.trans hl⟩

theorem equal_first (cfg : Configuration G a b p t u) (eq : u = 0)
    (size : 3 ≤ a+p+2) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = a+p+2 := by
  apply closedPair cfg .onA (Or.inl rfl) _ size
  simpa [eq] using cfg.firstArm 0

theorem equal_second (cfg : Configuration G a b p t u) (eq : u = t)
    (size : 3 ≤ b+p+2) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = b+p+2 := by
  apply closedPair cfg .onB (Or.inr rfl) _ size
  simpa [eq] using cfg.secondArm 0

#print axioms three_distinct
#print axioms equal_first
#print axioms equal_second
end VoltageTheta
