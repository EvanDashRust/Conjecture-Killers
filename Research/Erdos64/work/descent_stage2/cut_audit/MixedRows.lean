import CutAudit

namespace CutAudit
open BipartitePairing ParityDescent MvPolynomial
universe u v w
variable {V : Type u} {D : Type v} {T : Type w} [DecidableEq V]

/-- A two-neighbor middle uses one bit. A triple uses two independent bits. -/
abbrev Bits (D T : Type*) := D ⊕ (T × Bool)

noncomputable def form (p : D → Finset V) (t : T → Triple V)
    (y : D ⊕ T) (x : V) : MvPolynomial (Bits D T) F :=
  match y with
  | .inl d => if x ∈ p d then X (.inl d) else 0
  | .inr a => rename Sum.inr (portForm t a x)

noncomputable def chosen (p : D → Finset V) (t : T → Triple V)
    (z : Bits D T → F) : D ⊕ T → Finset V
  | .inl d => if z (.inl d) = 1 then p d else ∅
  | .inr a => chosenPair t (z ∘ Sum.inr) a

private theorem eval_form (p : D → Finset V) (t : T → Triple V) (z : Bits D T → F)
    (y : D ⊕ T) (x : V) : x ∈ chosen p t z y ↔ eval z (form p t y x) = 1 := by
  cases y with
  | inl d => by_cases h : x ∈ p d <;> by_cases a : z (.inl d)=1 <;> simp [form,chosen,h,a]
  | inr a => simpa [form,chosen,eval_rename] using chosenPair_eval t (z ∘ Sum.inr) a x

private theorem chosen_used (p : D → Finset V) (t : T → Triple V)
    (c2 : ∀ d, (p d).card = 2) (z : Bits D T → F) (nonzero : z ≠ 0) :
    ∃ y, (chosen p t z y).Nonempty := by
  classical
  by_cases h : z ∘ Sum.inr = 0
  · have dz : ∃ d : D, z (.inl d) = 1 := by
      by_contra! zero
      apply nonzero
      funext b
      cases b with
      | inr b => exact congrFun h b
      | inl d =>
        have a := zero d
        change z (.inl d) = 0
        generalize z (Sum.inl d) = v at *
        fin_cases v <;> first | rfl | contradiction
    obtain ⟨d,hd⟩ := dz
    exact ⟨.inl d, by simpa only [chosen,if_pos hd] using
      (Finset.card_pos.mp (show 0 < (p d).card by rw [c2]; decide))⟩
  · obtain ⟨a,ha⟩ := chosenPair_occupied t _ h
    exact ⟨.inr a,ha⟩

private theorem mixed_routing [Fintype V] [Fintype D] [Fintype T]
    (p : D → Finset V) (t : T → Triple V) (r : V)
    (budget : 2*(Fintype.card V-1) < Fintype.card (Bits D T)) :
    ∃ z : Bits D T → F, z ≠ 0 ∧ ∀ x, x ≠ r →
      incidence (chosen p t z) x = 0 ∨ 3 ≤ incidence (chosen p t z) x := by
  classical
  let rows (x : V) := Finset.univ.toList.map (fun y => form p t y x)
  have lin (x : V) (a) (ha : a ∈ rows x) : a.totalDegree ≤ 1 := by
    obtain ⟨y,_,rfl⟩ := List.mem_map.mp ha
    cases y with
    | inl d => by_cases h : x ∈ p d <;> simp [form,h]
    | inr b => exact (totalDegree_rename_le _ _).trans (port_degree ..)
  have zero (x : V) (a) (ha : a ∈ rows x) : eval (0 : Bits D T → F) a = 0 := by
    obtain ⟨y,_,rfl⟩ := List.mem_map.mp ha
    cases y with
    | inl d => by_cases h : x ∈ p d <;> simp [form,h]
    | inr b => simpa [form,eval_rename] using port_zero t b x
  obtain ⟨z,nz,sol⟩ := polynomial_routing r rows lin zero budget
  refine ⟨z,nz,?_⟩
  intro x hx
  have count : incidence (chosen p t z) x = weight ((rows x).map (eval z)) := by
    have eq := List.Nodup.card_eq_countP (P := fun y => x ∈ chosen p t z y)
      (Finset.nodup_toList (Finset.univ : Finset (D ⊕ T)))
    rw [Finset.toList_toFinset] at eq
    unfold incidence
    rw [eq]
    simp only [weight,rows,List.count_eq_countP,List.countP_map]
    apply List.countP_congr
    intro y _
    simpa [Function.comp_def] using eval_form p t z y x
  simpa only [count] using sol x hx

/-- The arbitrary-cut descent with both two-neighbor and triple middles.
The distinguished vertex is the explicit nonemptiness assumption on V.
Unused vertices and extra edges may be added by embedding the displayed cut. -/
theorem mixed_cut_descent [Fintype V] [Fintype D] [Fintype T]
    (G : SimpleGraph (V ⊕ (D ⊕ T))) (p : D → Finset V) (t : T → Triple V) (r : V)
    (c2 : ∀ d, (p d).card = 2)
    (joinP : ∀ d x, x ∈ p d → G.Adj (.inl x) (.inr (.inl d)))
    (joinT : ∀ a x, (x = (t a).a ∨ x = (t a).b ∨ x = (t a).c) →
      G.Adj (.inl x) (.inr (.inr a)))
    (budget : 2*(Fintype.card V-1) < Fintype.card D + 2*Fintype.card T) :
    (∃ (v : V ⊕ (D ⊕ T)) (q : G.Walk v v), q.IsCycle ∧ q.length = 4) ∨
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card (V ⊕ (D ⊕ T)) ∧
      (∀ w, 3 ≤ @degreeCount W inst H w) ∧
      ∀ (w : W) (q : H.Walk w w), q.IsCycle →
        ∃ (v : V ⊕ (D ⊕ T)) (a : G.Walk v v), a.IsCycle ∧ a.length = 2*q.length := by
  classical
  have dims : Fintype.card (Bits D T) = Fintype.card D + 2*Fintype.card T := by
    simp [Bits,Fintype.card_sum,Fintype.card_prod,Nat.mul_comm]
  obtain ⟨z,nz,h⟩ := mixed_routing p t r (dims ▸ budget)
  refine descent_from_pairs G (chosen p t z) r ?_ (chosen_used p t c2 z nz) ?_ h ?_
  · intro y x hx
    cases y with
    | inl d => by_cases e : z (.inl d) = 1
               · exact joinP _ _ (by simpa only [chosen,if_pos e] using hx)
               · simp [chosen,e] at hx
    | inr b => exact joinT _ _ (chosenPair_ports t _ hx)
  · intro y
    cases y with
    | inl d => by_cases e : z (.inl d) = 1 <;> simp [chosen,e,c2]
    | inr b => exact chosenPair_size .. 
  · have pos := Fintype.card_pos_iff.mpr (⟨r⟩ : Nonempty V)
    rw [Fintype.card_sum]
    omega

#print axioms mixed_cut_descent
end CutAudit
