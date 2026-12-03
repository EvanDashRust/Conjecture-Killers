import GeneralDescent

namespace CutAudit
open SimpleGraph ParityDescent
universe u v

noncomputable def incidence {Y V : Type*} [Fintype Y] [DecidableEq V]
    (P : Y → Finset V) (x : V) := (Finset.univ.filter (fun y => x ∈ P y)).card

/-- With one unconstrained branch, discarding at most one selected middle
leaves a nonempty family and at most one degree-two exceptional branch. -/
theorem prune_pairs {Y V : Type*} [Fintype Y] [DecidableEq V]
    (P : Y → Finset V) (r : V) (occupied : ∃ y, (P y).Nonempty)
    (sizes : ∀ y, (P y).card = 0 ∨ (P y).card = 2)
    (good : ∀ x, x ≠ r → incidence P x = 0 ∨ 3 ≤ incidence P x) :
    ∃ (T : Y → Finset V) (t : V),
      (∀ y, T y = P y ∨ T y = ∅) ∧ (∃ y, (T y).Nonempty) ∧
      ∀ x, (incidence T x = 0 ∨ 2 ≤ incidence T x) ∧
        (x ≠ t → incidence T x = 0 ∨ 3 ≤ incidence T x) := by
  classical
  by_cases leaf : incidence P r = 1
  · obtain ⟨j,hj⟩ := Finset.card_eq_one.mp leaf
    have jmem : j ∈ Finset.univ.filter (fun y => r ∈ P y) := by rw [hj]; simp
    have rj : r ∈ P j := (Finset.mem_filter.mp jmem).2
    have c2 : (P j).card = 2 := (sizes j).resolve_left (by
      have := Finset.card_pos.mpr (show (P j).Nonempty from ⟨r,rj⟩)
      omega)
    obtain ⟨a,b,hab,he⟩ := Finset.card_eq_two.mp c2
    have exists_other : ∃ t, t ≠ r ∧ P j = {r,t} := by
      rw [he] at rj
      simp only [Finset.mem_insert,Finset.mem_singleton] at rj
      rcases rj with h|h
      · exact ⟨b,h ▸ hab.symm,by simpa [h] using he⟩
      · exact ⟨a,h ▸ hab,by simpa [h,Finset.pair_comm] using he⟩
    obtain ⟨t,tr,ht⟩ := exists_other
    let T (y : Y) := if y = j then (∅ : Finset V) else P y
    have eq (x : V) :
        incidence T x + (if x ∈ P j then 1 else 0) = incidence P x := by
      let old := Finset.univ.filter (fun y => x ∈ P y)
      have erase : Finset.univ.filter (fun y => x ∈ T y) = old.erase j := by
        ext y
        by_cases e : y=j <;> simp [old,T,e]
      change (Finset.univ.filter (fun y => x ∈ T y)).card + _ = old.card
      rw [erase]
      by_cases member : x ∈ P j
      · have jm : j ∈ old := by simpa [old] using member
        rw [if_pos member,Finset.card_erase_of_mem jm]
        have := Finset.card_pos.mpr (show old.Nonempty from ⟨j,jm⟩)
        omega
      · have jm : j ∉ old := by simpa [old] using member
        simp [Finset.erase_eq_of_notMem jm,member]
    have tmem : t ∈ P j := by simp [ht]
    have tp : 0 < incidence P t := Finset.card_pos.mpr ⟨j,Finset.mem_filter.mpr ⟨by simp,tmem⟩⟩
    have remain : 2 ≤ incidence T t := by
      have h := eq t
      rw [if_pos tmem] at h
      rcases good t tr with h'|h' <;> omega
    refine ⟨T,t,fun y => ?_, ?_, ?_⟩
    · by_cases h : y=j <;> simp [T,h]
    · obtain ⟨y,hy⟩ := Finset.card_pos.mp (show 0 < incidence T t by omega)
      exact ⟨y,t,(Finset.mem_filter.mp hy).2⟩
    · intro x
      by_cases xr : x=r
      · subst x
        have z : incidence T r = 0 := by
          have e := eq r
          rw [if_pos rj,leaf] at e
          omega
        exact ⟨Or.inl z,fun _ => Or.inl z⟩
      by_cases xt : x=t
      · exact ⟨Or.inr (xt ▸ remain),fun h => (h xt).elim⟩
      have xm : x ∉ P j := by simp [ht,xr,xt]
      have e : incidence T x = incidence P x := by simpa [xm] using eq x
      rw [e]
      rcases good x xr with z|z
      · exact ⟨Or.inl z,fun _ => Or.inl z⟩
      · exact ⟨Or.inr (by omega),fun _ => Or.inr z⟩
  · refine ⟨P,r,fun _ => Or.inl rfl,occupied,?_⟩
    intro x
    by_cases xr : x=r
    · subst x
      exact ⟨by omega,fun h => (h rfl).elim⟩
    rcases good x xr with z|z
    · exact ⟨Or.inl z,fun _ => Or.inl z⟩
    · exact ⟨Or.inr (by omega), fun _ => Or.inr z⟩

/-- The nonempty routed branches of a cut supply a literal square or a
strictly smaller minimum-degree-three graph, with *all* cycle lengths doubled. -/
theorem descent_from_pairs {V : Type u} {Y : Type v} [Fintype V] [Fintype Y] [DecidableEq V]
    (G : SimpleGraph (V ⊕ Y)) (P : Y → Finset V) (r : V)
    (joins : ∀ y x, x ∈ P y → G.Adj (.inl x) (.inr y))
    (occupied : ∃ y, (P y).Nonempty) (sizes : ∀ y, (P y).card = 0 ∨ (P y).card = 2)
    (good : ∀ x, x ≠ r → incidence P x = 0 ∨ 3 ≤ incidence P x)
    (side : Fintype.card V ≤ Fintype.card Y) :
    (∃ (v : V ⊕ Y) (p : G.Walk v v), p.IsCycle ∧ p.length = 4) ∨
    ∃ (W : Type u) (inst : Fintype W) (H : SimpleGraph W),
      0 < @Fintype.card W inst ∧ @Fintype.card W inst < Fintype.card (V ⊕ Y) ∧
      (∀ w, 3 ≤ @degreeCount W inst H w) ∧
      ∀ (w : W) (p : H.Walk w w), p.IsCycle →
        ∃ (v : V ⊕ Y) (q : G.Walk v v), q.IsCycle ∧ q.length = 2*p.length := by
  classical
  obtain ⟨T,t,sub,⟨y₀,occupied'⟩,reg⟩ := prune_pairs P r occupied sizes good
  have sizes' (y : Y) : (T y).card = 0 ∨ (T y).card = 2 := by
    rcases sub y with h|h
    · simpa only [h] using sizes y
    · simp [h]
  have edge (y : Y) (x : V) (hx : x ∈ T y) : G.Adj (.inl x) (.inr y) := by
    rcases sub y with h|h
    · exact joins _ _ (h ▸ hx)
    · simp [h] at hx
  by_cases distinct : ∀ a b, (T a).Nonempty → T a = T b → a=b
  · let s := Finset.univ.filter (fun x => 0 < incidence T x)
    have mem (y : Y) (x : V) (hx : x ∈ T y) : x ∈ s := by
      exact Finset.mem_filter.mpr ⟨by simp, Finset.card_pos.mpr ⟨y,Finset.mem_filter.mpr ⟨by simp,hx⟩⟩⟩
    obtain ⟨x,hx⟩ := occupied'
    have pos := Finset.card_pos.mpr (show s.Nonempty from ⟨x,mem _ _ hx⟩)
    have c2 : (T y₀).card = 2 := (sizes' y₀).resolve_left (by
      have := Finset.card_pos.mpr (show (T y₀).Nonempty from ⟨x,hx⟩)
      omega)
    have enough : 2 ≤ Fintype.card V := c2 ▸ Finset.card_le_univ (T y₀)
    have stats (a : V) (ha : a ∈ s) :
        2 ≤ incidence T a ∧ (a ≠ t → 3 ≤ incidence T a) := by
      have positive : 0 < incidence T a := (Finset.mem_filter.mp ha).2
      obtain ⟨h,j⟩ := reg a
      exact ⟨by omega,fun e => by have := j e; omega⟩
    have strict := routed_branch_card T t s (fun y => by rcases sizes' y with h|h <;> omega)
      (fun a ha => (stats a ha).1) (fun a ha => (stats a ha).2) enough side
    let Q := (pairGraph T).induce (s : Set V)
    have closed (a b : V) (h : (pairGraph T).Adj a b) : b ∈ s := by
      obtain ⟨_,y,hy⟩ := h
      exact mem y b (by simp [hy])
    have deg (a : s) : degreeCount Q a = incidence T a.val :=
      (degree_induce _ s closed a).trans (neighbor_count T sizes' distinct _)
    have transfer (a : s) (p : Q.Walk a a) (hc : p.IsCycle) :
        ∃ (v : V ⊕ Y) (q : G.Walk v v), q.IsCycle ∧ q.length = 2*p.length := by
      let emb := Embedding.induce (G := pairGraph T) (s : Set V)
      let F := pairRouting T y₀ G edge
      exact ⟨_,F.lift (p.map emb.toHom), F.cycle_lift (hc.map emb.injective),
        by rw [F.length_lift,Walk.length_map]⟩
    have card : Fintype.card s = s.card := Fintype.card_coe _
    have whole := Fintype.card_sum (α := V) (β := Y)
    apply Or.inr
    by_cases ht : t ∈ s
    · let root : s := ⟨t,ht⟩
      refine ⟨s ⊕ s,inferInstance,bridgeDouble Q root,?_,?_,?_,?_⟩
      · rw [Fintype.card_sum,card]; omega
      · rw [Fintype.card_sum,card]; omega
      · apply double_min_degree
        intro a
        rw [deg]
        by_cases ar : a=root
        · rw [if_pos ar]
          have := (stats a.val a.property).1
          omega
        · rw [if_neg ar,Nat.add_zero]
          exact (stats a.val a.property).2 (fun e => ar (Subtype.ext e))
      · intro v p hp
        obtain ⟨a,q,hq,len⟩ := cycle_of_double hp
        simpa only [← len] using transfer a q hq
    · refine ⟨s,inferInstance,Q,by omega,by omega,?_,transfer⟩
      intro a
      rw [deg]
      exact (stats a.val a.property).2 (fun e => ht (e ▸ a.property))
  · push Not at distinct
    obtain ⟨a,b,ha,eq,ne⟩ := distinct
    have ca := sizes' a
    have pos := Finset.card_pos.mpr ha
    obtain ⟨x,y,xy,pa⟩ := Finset.card_eq_two.mp (show (T a).card=2 by omega)
    exact Or.inl (square_of_repeated_pair xy ne
      (edge a x (by simp [pa])) (edge a y (by simp [pa]))
      (edge b x (by simp [←eq,pa])) (edge b y (by simp [←eq,pa])))

#print axioms prune_pairs
#print axioms descent_from_pairs
end CutAudit
