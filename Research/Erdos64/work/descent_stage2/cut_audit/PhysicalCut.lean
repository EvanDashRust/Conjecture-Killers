import MixedRows

namespace CutAudit
open BipartitePairing ParityDescent SimpleGraph
universe u v w q

def CycleAt {V : Type*} (G : SimpleGraph V) (n : Nat) : Prop :=
  ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = n

def Scales {V W : Type*} (a : Nat) (H : SimpleGraph W) (G : SimpleGraph V) : Prop :=
  ∀ n, CycleAt H n → CycleAt G (a*n)

/-- Circular lengths compose through intermediate completed kernels. A
vertex injection between the completed kernel and the host is unnecessary. -/
theorem compose_scales {V W X : Type*} {G : SimpleGraph V} {H : SimpleGraph W}
    {K : SimpleGraph X} {a b : Nat} (first : Scales a H G) (second : Scales b K H) :
    Scales (a*b) K G := by
  intro n h
  simpa only [Nat.mul_assoc] using first _ (second _ h)

theorem mapped_cycle {A B : Type*} {G : SimpleGraph A} {H : SimpleGraph B}
    (f : G ↪g H) {n : Nat} (h : CycleAt G n) : CycleAt H n := by
  obtain ⟨v,p,hp,hl⟩ := h
  exact ⟨_,p.map f.toHom,hp.map f.injective,(Walk.length_map ..).trans hl⟩

/-- A cut inside any finite physical host: such a host may have edges
inside either side and arbitrary additional vertices outside the cut. -/
theorem physical_cut {X : Type q} {V : Type u} {D : Type v} {T : Type w}
    [Fintype X] [Fintype V] [Fintype D] [Fintype T] [DecidableEq V]
    (G : SimpleGraph X) (f : V ⊕ (D ⊕ T) → X) (injective : Function.Injective f)
    (p : D → Finset V) (t : T → Triple V) (r : V)
    (c2 : ∀ d, (p d).card = 2)
    (joinP : ∀ d x, x ∈ p d → G.Adj (f (.inl x)) (f (.inr (.inl d))))
    (joinT : ∀ b x, (x = (t b).a ∨ x = (t b).b ∨ x = (t b).c) →
      G.Adj (f (.inl x)) (f (.inr (.inr b))))
    (budget : 2*(Fintype.card V-1) < Fintype.card D + 2*Fintype.card T) :
    CycleAt G 4 ∨ ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card X ∧
      (∀ w, 3 ≤ @degreeCount W inst H w) ∧ Scales 2 H G := by
  let cut := G.comap f
  let emb : cut ↪g G := ⟨⟨f,injective⟩,Iff.rfl⟩
  rcases mixed_cut_descent cut p t r c2 joinP joinT budget with hs|⟨W,i,H,pos,lt,reg,s⟩
  · exact Or.inl (mapped_cycle emb hs)
  · refine Or.inr ⟨W,i,H,pos,lt.trans_le (Fintype.card_le_of_injective f injective),reg,?_⟩
    intro n hn
    obtain ⟨v,p,hp,length⟩ := hn
    exact mapped_cycle emb (length ▸ s v p hp)

/-- The second step gives a physical C8 on its early square branch.
Otherwise every simple cycle of its own kernel lifts at fourfold length. -/
theorem second_step {V W X : Type*} {G : SimpleGraph V} {H : SimpleGraph W}
    {K : SimpleGraph X} (first : Scales 2 H G) (second : CycleAt H 4 ∨ Scales 2 K H) :
    CycleAt G 8 ∨ Scales 4 K G := by
  rcases second with early|more
  · exact Or.inl (first 4 early)
  · exact Or.inr (compose_scales first more)

#print axioms physical_cut
#print axioms second_step
end CutAudit
