import Eastern.Menu
import Mathlib.Combinatorics.SimpleGraph.Acyclic

/-!
Incidence forests for passage menus. A cycle has a different terminal and
a different region at every step. Prove that each length in the sumset
can be realized by a simple physical cycle and count the incidences.
-/

namespace Eastern.Menu
open Finset SimpleGraph RouteUniform
open scoped Classical
noncomputable section

variable {V A I : Type} {G : SimpleGraph V} {P : Set ℕ → Prop}

structure Regions (G : SimpleGraph V) (A I : Type) (P : Set ℕ → Prop) where
  embed : A ↪ V
  region : I → Set V
  outside : ∀ i a, embed a ∉ region i
  privateRegion : ∀ i j, i ≠ j → Disjoint (region i) (region j)
  ports : I → Finset A
  choices : ∀ i a b, a∈ports i → b∈ports i → a≠b →
    ∃ M, P M ∧ ∀ d ∈ M, Link G d (region i) (embed a) (embed b)

namespace Regions

variable (R : Regions G A I P)

def adj : A ⊕ I → A ⊕ I → Prop
  | .inl a, .inr i | .inr i, .inl a => a∈R.ports i
  | _, _ => False

def graph : SimpleGraph (A ⊕ I) where
  Adj := R.adj
  symm := ⟨by rintro (_|_) (_|_) h <;> exact h⟩
  loopless := ⟨by rintro (_|_) <;> exact id⟩

def lives (s : List (A ⊕ I)) (v : V) : Prop :=
  (∃ a, Sum.inl a∈s ∧ v=R.embed a) ∨ (∃ i, Sum.inr i∈s ∧ v∈R.region i)

theorem lift {a b : A} (p : R.graph.Walk (.inl a) (.inl b))
    (hs : p.support.tail.Nodup) (he : p.edges.Nodup) :
    ∃ L : List (Set ℕ), (∀ M∈L, P M) ∧ 2*L.length=p.length ∧
    ∀ n∈sums L, ∃ q : G.Walk (R.embed a) (R.embed b),
      q.length=n ∧ q.support.tail.Nodup ∧
      ∀ v∈q.support.tail, R.lives p.support.tail v := by
  generalize hl : p.length = l
  induction l using Nat.strong_induction_on generalizing a b with
  | ind l ih =>
    cases p with
    | nil =>
      refine ⟨[], by simp, by simp at hl; simp [← hl], ?_⟩
      intro n hn
      exact ⟨.nil, by simp [sums] at hn; simp [hn], by simp, by simp⟩
    | @cons _ z _ h p =>
      cases z with
      | inl t => exact False.elim h
      | inr i =>
        cases p with
        | @cons _ z _ h' p =>
          cases z with
          | inr t => exact False.elim h'
          | inl c =>
            rw [Walk.support_cons, Walk.support_cons, List.tail_cons,
              ← p.cons_tail_support] at hs ⊢
            rw [Walk.edges_cons,Walk.edges_cons] at he
            obtain ⟨hi,ht⟩ := List.nodup_cons.mp hs
            obtain ⟨hc,hp⟩ := List.nodup_cons.mp ht
            have hac : a≠c := by
              intro eq
              subst c
              apply (List.nodup_cons.mp he).1
              exact List.mem_cons.mpr (.inl (Sym2.eq_swap))
            obtain ⟨M,hm,hw⟩ := R.choices i a c h h' hac
            obtain ⟨L,hL,len,get⟩ :=
              ih p.length (by simp only [Walk.length_cons] at hl; omega) p hp
                (List.nodup_cons.mp (List.nodup_cons.mp he).2).2 rfl
            refine ⟨M::L,?_,?_,?_⟩
            · simpa [hm] using hL
            · simp only [List.length_cons, Walk.length_cons] at hl ⊢
              omega
            rintro n ⟨x,hx,y,hy,rfl⟩
            obtain ⟨l,lp,ll,lm⟩ := hw x hx
            obtain ⟨q,ql,qn,qm⟩ := get y hy
            have spec {v} (hv : v∈l.support.tail) : v=R.embed c ∨ v∈R.region i := by
              have hnd := lp.support_nodup
              rw [← l.cons_tail_support] at hnd
              exact (lm v (List.mem_of_mem_tail hv)).resolve_left
                (fun eq => (List.nodup_cons.mp hnd).1 (eq ▸ hv))
            refine ⟨l.append q, by rw [Walk.length_append,ll,ql],?_,?_⟩
            · rw [appendTail]
              apply lp.support_nodup.tail.append qn
              rw [List.disjoint_left]
              intro v hv hv'
              rcases spec hv with e|e <;> rcases qm v hv' with ⟨t,ht,et⟩|⟨j,hj,ej⟩
              · have ht' := R.embed.injective (et.symm.trans e)
                subst t
                exact hc ht
              · exact R.outside j c (e ▸ ej)
              · exact R.outside i t (et ▸ e)
              · have hij : i≠j := by
                  intro eq
                  subst j
                  exact hi (List.mem_cons_of_mem _ hj)
                exact Set.disjoint_left.mp (R.privateRegion i j hij) e ej
            · rw [appendTail]
              intro v hv
              rcases List.mem_append.mp hv with hv|hv
              · rcases spec hv with e|e
                · exact .inl ⟨c,by simp,e⟩
                · exact .inr ⟨i,by simp,e⟩
              · rcases qm v hv with ⟨t,ht,e⟩|⟨j,hj,e⟩
                · exact .inl ⟨t,List.mem_cons_of_mem _ (List.mem_cons_of_mem _ ht),e⟩
                · exact .inr ⟨j,List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hj),e⟩

theorem terminal_cycle (u : Universal P) (h : ¬Dyadic G) {a : A}
    (p : R.graph.Walk (.inl a) (.inl a)) (hc : p.IsCycle) : False := by
  obtain ⟨L,g,k,b⟩ := R.lift p hc.support_nodup hc.isTrail.edges_nodup
  have ne : L≠[] := by
    intro e
    rw [e,List.length_nil] at k
    have := hc.three_le_length
    omega
  obtain ⟨j,hj,hp⟩ := u L ne g
  obtain ⟨q,ql,qn,_⟩ := b _ hp
  have size := Nat.pow_le_pow_right (by decide : 2>0) hj
  exact h ⟨j,hj,R.embed a,q,cycle_of_tail q qn (by omega),ql⟩

theorem forest (u : Universal P) (h : ¬Dyadic G) : R.graph.IsAcyclic := by
  by_contra bad
  obtain ⟨v,p,hc⟩ := not_isAcyclic_iff_exists_isCycle.mp bad
  cases v with
  | inl a => exact R.terminal_cycle u h p hc
  | inr i =>
    have here : ∃ a : A, Sum.inl a∈p.support := by
      cases p with
      | nil => exact False.elim (hc.not_nil (by simp))
      | @cons _ z _ ht p =>
        cases z with
        | inl a => exact ⟨a,by rw [Walk.support_cons]; exact List.mem_cons_of_mem _ p.start_mem_support⟩
        | inr _ => exact False.elim ht
    obtain ⟨a,ha⟩ := here
    exact R.terminal_cycle u h _ (Walk.IsCycle.rotate ha hc)

theorem budget [Fintype A] [Fintype I] [Nonempty I]
    (u : Universal P) (h : ¬Dyadic G) :
    ∑ i, (R.ports i).card + 1 ≤ Fintype.card A + Fintype.card I := by
  let S : Finset (Σ _ : I, A) := univ.sigma R.ports
  let f : (Σ _ : I, A) → Sym2 (A ⊕ I) := fun e => s(.inl e.2, .inr e.1)
  have hm : ∀ e∈(S : Set (Σ _ : I, A)), f e∈R.graph.edgeSet := by
    intro e he
    change e∈S at he
    exact (mem_sigma.mp he).2
  have hi : Set.InjOn f S := by
    rintro ⟨i,a⟩ _ ⟨j,b⟩ _ he
    simp [f] at he
    obtain ⟨rfl,rfl⟩ := he
    rfl
  have lower := Set.ncard_le_ncard_of_injOn f hm hi
  rw [Set.ncard_coe_finset] at lower
  have upper := (R.forest u h).ncard_edgeSet_add_one_le_card
  rw [Nat.card_sum,Nat.card_eq_fintype_card,Nat.card_eq_fintype_card] at upper
  rw [← card_sigma]
  exact (Nat.add_le_add_right lower 1).trans upper

end Regions
end
end Eastern.Menu
