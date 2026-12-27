import VivianNoLowShoreCeiling
import Mathlib.Combinatorics.SimpleGraph.Sum
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem degree_induced_finset (G : SimpleGraph V) (C : Finset V) (u : ↥(↑C:Set V)) :
    (G.induce (↑C:Set V)).degree u=degIn G C u.val := by
  classical
  let H := G.induce (↑C:Set V)
  have heq : (H.neighborFinset u).image Subtype.val=C.filter (fun v=>G.Adj u.val v) := by
    ext v
    constructor
    · intro h
      obtain ⟨w,hw,rfl⟩ := Finset.mem_image.mp h
      exact Finset.mem_filter.mpr ⟨w.property,(SimpleGraph.mem_neighborFinset H u w).mp hw⟩
    · intro h
      obtain ⟨hv,ha⟩ := Finset.mem_filter.mp h
      exact Finset.mem_image.mpr ⟨⟨v,hv⟩,(SimpleGraph.mem_neighborFinset H u ⟨v,hv⟩).mpr ha,rfl⟩
  change H.degree u=degIn G C u.val
  rw [←SimpleGraph.card_neighborFinset_eq_degree,←Finset.card_image_of_injective _ Subtype.val_injective,heq]
  rfl

/-- Degree sum split into internal neighbors and actual external
cut edges at a given center. -/
theorem degree_split_at (G : SimpleGraph V) (C : Finset V) (u : V) (hu : u∈C) :
    G.degree u = degIn G C u + ((orientedCut G C).filter (fun e=>e.1=u)).card := by
  classical
  have heq : ((orientedCut G C).filter (fun e=>e.1=u)).image Prod.snd=G.neighborFinset u\C := by
    ext v
    constructor
    · intro h
      obtain ⟨⟨a,b⟩,he,rfl⟩ := Finset.mem_image.mp h
      obtain ⟨he,ha⟩ := Finset.mem_filter.mp he
      obtain ⟨_,hb,hab⟩ := mem_orientedCut.mp he
      change a=u at ha
      exact Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G u b).mpr (ha ▸ hab),hb⟩
    · intro h
      obtain ⟨hv,hvC⟩ := Finset.mem_sdiff.mp h
      exact Finset.mem_image.mpr ⟨(u,v),Finset.mem_filter.mpr
        ⟨mem_orientedCut.mpr ⟨hu,hvC,(SimpleGraph.mem_neighborFinset G u v).mp hv⟩,rfl⟩,rfl⟩
  have hi : Set.InjOn Prod.snd (↑((orientedCut G C).filter (fun e=>e.1=u)):Set (V×V)) := by
    intro a ha b hb he
    exact Prod.ext ((Finset.mem_filter.mp ha).2.trans (Finset.mem_filter.mp hb).2.symm) he
  have hsplit := Finset.card_sdiff_add_card_inter (G.neighborFinset u) C
  rw [SimpleGraph.card_neighborFinset_eq_degree,←heq,Finset.card_image_of_injOn hi] at hsplit
  have hinner : (G.neighborFinset u∩C).card=degIn G C u := by
    unfold degIn
    congr 1
    ext v
    simp [and_comm]
  rw [hinner] at hsplit
  omega

/-- The single-edge join of two identical one-defect cubic shores. -/
noncomputable def doubledShore {A : Type*} (K : SimpleGraph A) (u : A) : SimpleGraph (A⊕A) :=
  K.sum K ⊔ SimpleGraph.edge (Sum.inl u) (Sum.inr u)

theorem doubled_delete_bridge {A : Type*} (K : SimpleGraph A) (u : A) :
    (doubledShore K u).deleteEdges {s(Sum.inl u,Sum.inr u)}=K.sum K := by
  ext v w
  rw [SimpleGraph.deleteEdges_adj]
  change ((K.sum K).Adj v w∨(SimpleGraph.edge (Sum.inl u) (Sum.inr u)).Adj v w)∧
    s(v,w)∉({s(Sum.inl u,Sum.inr u)}:Set (Sym2 (A⊕A))) ↔ (K.sum K).Adj v w
  cases v <;> cases w <;> simp [SimpleGraph.edge_adj,Sym2.eq_iff] <;> aesop

theorem doubled_bridge {A : Type*} (K : SimpleGraph A) (u : A) :
    (doubledShore K u).IsBridge s(Sum.inl u,Sum.inr u) := by
  rw [SimpleGraph.isBridge_iff,doubled_delete_bridge]
  exact SimpleGraph.not_reachable_sum_inl_inr u u

/-- Every cycle in a disjoint union of two copies projects to a
cycle in one copy, since its support stays on its starting side. -/
theorem same_sum_cycle {A : Type*} (K : SimpleGraph A) {v : A⊕A}
    (p : (K.sum K).Walk v v) (hp : p.IsCycle) :
    HasSimpleCycleOfLen K p.length := by
  let f : K.sum K→g K := ⟨Sum.elim id id,by
    intro a b h
    cases a <;> cases b <;> first | exact h | contradiction⟩
  let side : A⊕A→Bool := Sum.elim (fun _=>false) (fun _=>true)
  have hstep : ∀{a b},(K.sum K).Adj a b→side a=side b := by
    intro a b h
    cases a <;> cases b <;> first | rfl | contradiction
  have hside : ∀{u v} (q : (K.sum K).Walk u v),∀a∈q.support,side a=side u := by
    intro u v q
    induction q with
    | nil => intro a ha;simpa using congrArg side (List.mem_singleton.mp ha)
    | @cons u b v h q ih =>
      intro a ha
      rcases List.mem_cons.mp ha with rfl|ha
      · rfl
      · exact (ih a ha).trans (hstep h).symm
  have hmapinj : ∀a∈p.support,∀b∈p.support,f a=f b→a=b := by
    intro a ha b hb he
    have hs := (hside p a ha).trans (hside p b hb).symm
    cases a <;> cases b <;> simp_all [f,side]
  let q := p.map f
  have hlen : 3≤p.length := hp.three_le_length
  have hnd : q.support.tail.Nodup := by
    rw [SimpleGraph.Walk.support_map,←List.map_tail]
    apply List.Nodup.map_on _ hp.support_nodup
    intro a ha b hb he
    exact hmapinj a (List.mem_of_mem_tail ha) b (List.mem_of_mem_tail hb) he
  exact ⟨f v,q,isCycle_of_support_tail_nodup (by simpa [q] using hlen) hnd,by simp [q]⟩

theorem doubled_cycle {A : Type*} (K : SimpleGraph A) (u : A)
    {v : A⊕A} (p : (doubledShore K u).Walk v v) (hp : p.IsCycle) :
    HasSimpleCycleOfLen K p.length := by
  have hnot := (doubled_bridge K u).notMem_edges_of_isCycle hp
  have hsub : ∀e∈p.edges,e∈(K.sum K).edgeSet := by
    intro e he
    have h := p.edges_subset_edgeSet he
    have h' : e∈((doubledShore K u).deleteEdges {s(Sum.inl u,Sum.inr u)}).edgeSet := by
      rw [SimpleGraph.edgeSet_deleteEdges]
      exact ⟨h,fun heq=>hnot ((Set.mem_singleton_iff.mp heq) ▸ he)⟩
    rwa [doubled_delete_bridge] at h'
  have h := same_sum_cycle K (p.transfer _ hsub) (hp.transfer hsub)
  simpa using h

/-- Connecting the two deficient ports adds precisely one neighbor
to each port and leaves every other degree unchanged. -/
theorem doubled_cubic {A : Type*} [Fintype A] [DecidableEq A]
    (K : SimpleGraph A) (u : A) (hu : K.degree u=2)
    (hothers : ∀v,v≠u→K.degree v=3) :
    ∀v,(doubledShore K u).degree v=3 := by
  classical
  let H := doubledShore K u
  intro v
  cases v with
  | inl v =>
    by_cases e : v=u
    · subst v
      have hN : H.neighborFinset (.inl u)=insert (.inr u) ((K.neighborFinset u).image Sum.inl) := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset]
      change H.degree (.inl u)=3
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp),
        Finset.card_image_of_injective _ Sum.inl_injective,SimpleGraph.card_neighborFinset_eq_degree,hu]
    · have hN : H.neighborFinset (.inl v)=(K.neighborFinset v).image Sum.inl := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset,e]
      change H.degree (.inl v)=3
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_image_of_injective _ Sum.inl_injective,
        SimpleGraph.card_neighborFinset_eq_degree,hothers v e]
  | inr v =>
    by_cases e : v=u
    · subst v
      have hN : H.neighborFinset (.inr u)=insert (.inl u) ((K.neighborFinset u).image Sum.inr) := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset]
      change H.degree (.inr u)=3
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_insert_of_notMem (by simp),
        Finset.card_image_of_injective _ Sum.inr_injective,SimpleGraph.card_neighborFinset_eq_degree,hu]
    · have hN : H.neighborFinset (.inr v)=(K.neighborFinset v).image Sum.inr := by
        ext w
        rw [SimpleGraph.mem_neighborFinset]
        cases w <;> simp [H,doubledShore,SimpleGraph.edge_adj,SimpleGraph.mem_neighborFinset,e]
      change H.degree (.inr v)=3
      rw [←SimpleGraph.card_neighborFinset_eq_degree,hN,Finset.card_image_of_injective _ Sum.inr_injective,
        SimpleGraph.card_neighborFinset_eq_degree,hothers v e]

/-- A dyadic-free full cubic shore of boundary zero or one gives
a bounded-order cubic counterexample. Boundary zero: take the induced
graph. Boundary one: double and join the unique ports by a bridge.
The bridge can participate in no simple cycle. -/
theorem low_shore_small_cubic_counterexample (G : SimpleGraph V) {W C : Finset V}
    (hc : ∀v,G.degree v=3) (hC : SmallShore G W C) (hcut : (orientedCut G C).card<2)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) :
    ∃ n : Nat,0<n∧n≤10708∧∃ K : SimpleGraph (Fin n),
      (∀v,K.degree v=3)∧(¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k)) := by
  classical
  let A := ↥(↑C:Set V)
  let K := G.induce (↑C:Set V)
  have hcard : Fintype.card A=C.card := Fintype.card_coe C
  have hCpos : 0<C.card := by have := smallShore_card_ge_three G hC;omega
  have hKNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k) := by
    rintro ⟨k,hk,v,p,hp,hl⟩
    let f : K→g G := ⟨Subtype.val,fun h=>h⟩
    exact hNo ⟨k,hk,v.val,p.map f,hp.map Subtype.val_injective,by simpa using hl⟩
  by_cases hz : (orientedCut G C).card=0
  · have hzero : orientedCut G C=∅ := Finset.card_eq_zero.mp hz
    have hdeg : ∀v : A,K.degree v=3 := by
      intro v
      rw [degree_induced_finset]
      have h := degree_split_at G C v.val v.property
      rw [hc,hzero] at h
      simp at h
      omega
    let e := Fintype.equivFin A
    let K' := K.comap e.symm
    have hEquiv : K'≃g K := Iso.comap e.symm K
    refine ⟨Fintype.card A,by omega,by have := hC.2.1;omega,K',?_,?_⟩
    · intro v
      rw [←hEquiv.degree_eq]
      exact hdeg _
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hEquiv v,p.map hEquiv.toHom,hp.map hEquiv.injective,by simpa using hl⟩
  · have h1 : (orientedCut G C).card=1 := by omega
    obtain ⟨⟨a,b⟩,hab⟩ := Finset.card_eq_one.mp h1
    have ha : a∈C := (mem_orientedCut.mp (hab.symm ▸ Finset.mem_singleton_self (a,b))).1
    let u : A := ⟨a,ha⟩
    have hu : K.degree u=2 := by
      rw [degree_induced_finset]
      have h := degree_split_at G C a ha
      rw [hc,hab] at h
      simp [Finset.filter_singleton] at h
      change degIn G C a=2
      omega
    have hv : ∀v : A,v≠u→K.degree v=3 := by
      intro v hv
      have hva : v.val≠a := fun h=>hv (Subtype.ext h)
      rw [degree_induced_finset]
      have h := degree_split_at G C v.val v.property
      rw [hc,hab] at h
      try simp [Finset.filter_singleton,hva.symm] at h
      omega
    let J := doubledShore K u
    have hJ := doubled_cubic K u hu hv
    have hJNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k) := by
      rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hl ▸ doubled_cycle K u p hp⟩
    let e := Fintype.equivFin (A⊕A)
    let J' := J.comap e.symm
    have hEquiv : J'≃g J := Iso.comap e.symm J
    have hcard' : Fintype.card (A⊕A)=2*C.card := by rw [Fintype.card_sum,hcard];omega
    refine ⟨Fintype.card (A⊕A),by omega,by have := hC.2.1;omega,J',?_,?_⟩
    · intro v
      rw [←hEquiv.degree_eq]
      exact hJ _
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hJNo ⟨k,hk,hEquiv v,p.map hEquiv.toHom,hp.map hEquiv.injective,by simpa using hl⟩

#print axioms low_shore_small_cubic_counterexample
#print axioms degree_induced_finset
#print axioms degree_split_at
#print axioms doubled_cycle
end VivianPortFlow
