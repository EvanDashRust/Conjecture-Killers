import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
namespace TheoremC
open SimpleGraph
def HasSimpleCycleOfLen {V : Type*} (G : SimpleGraph V) (L : Nat) : Prop :=
  ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length=L
end TheoremC
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {A V : Type*} (K : SimpleGraph A) (G : SimpleGraph V)

/-- A physical exact two-edge subdivision: the internal vertex of an edge
is unique to that edge and is never a branch vertex. -/
structure TwoSubdivision where
  branch : A ↪ V
  mid : Sym2 A → V
  adjLeft : ∀ {a b}, K.Adj a b → G.Adj (branch a) (mid s(a,b))
  adjRight : ∀ {a b}, K.Adj a b → G.Adj (mid s(a,b)) (branch b)
  separate : ∀ {a : A} {e : Sym2 A}, e ∈ K.edgeSet → mid e ≠ branch a
  uniqueMid : ∀ {e e'}, e ∈ K.edgeSet → e' ∈ K.edgeSet → mid e = mid e' → e = e'

namespace TwoSubdivision
variable {K G} (S : TwoSubdivision K G)

def lift {a b : A} : K.Walk a b → G.Walk (S.branch a) (S.branch b)
  | .nil => .nil
  | .cons h p => .cons (S.adjLeft h) (.cons (S.adjRight h) (lift p))

theorem lift_length {a b : A} (p : K.Walk a b) : (S.lift p).length = 2*p.length := by
  induction p with
  | nil => rfl
  | cons h p ih => simp [lift, ih]; omega

theorem lift_tail_mem {a b : A} (p : K.Walk a b) (v : V) :
    v ∈ (S.lift p).support.tail ↔
      (∃ x∈p.support.tail, S.branch x=v) ∨ (∃ e∈p.edges, S.mid e=v) := by
  induction p with
  | nil => simp [lift]
  | @cons a c b h p ih =>
    simp only [lift, Walk.support_cons, List.tail_cons, Walk.edges_cons, List.mem_cons]
    rw [← p.cons_tail_support, ← (S.lift p).cons_tail_support]
    simp only [List.mem_cons, ih]
    constructor
    · rintro (hm|hb|hb'|he)
      · exact Or.inr ⟨_,Or.inl rfl,hm.symm⟩
      · exact Or.inl ⟨_,Or.inl rfl,hb.symm⟩
      · obtain ⟨x,hx,hv⟩ := hb'
        exact Or.inl ⟨x,Or.inr hx,hv⟩
      · obtain ⟨e,he,hv⟩ := he
        exact Or.inr ⟨e,Or.inr he,hv⟩
    · rintro (⟨x,hx,hv⟩|⟨e,he,hv⟩)
      · rcases hx with rfl|hx
        · exact Or.inr (Or.inl hv.symm)
        · exact Or.inr (Or.inr (Or.inl ⟨x,hx,hv⟩))
      · rcases he with rfl|he
        · exact Or.inl hv.symm
        · exact Or.inr (Or.inr (Or.inr ⟨e,he,hv⟩))

theorem lift_tail_nodup {a b : A} (p : K.Walk a b)
    (ht : p.support.tail.Nodup) (he : p.edges.Nodup) :
    (S.lift p).support.tail.Nodup := by
  induction p with
  | nil => simp [lift]
  | @cons a c b h p ih =>
    have hEdge : s(a,c) ∈ K.edgeSet := h
    have ht' : (c::p.support.tail).Nodup := by rw [p.cons_tail_support]; simpa only [Walk.support_cons,List.tail_cons] using ht
    have he' : (s(a,c)::p.edges).Nodup := by simpa only [Walk.edges_cons] using he
    have hT := List.nodup_cons.mp ht'
    have hE := List.nodup_cons.mp he'
    have hLift := ih hT.2 hE.2
    simp only [lift,Walk.support_cons,List.tail_cons]
    rw [← (S.lift p).cons_tail_support]
    apply List.nodup_cons.mpr
    refine ⟨?_,List.nodup_cons.mpr ⟨?_,hLift⟩⟩
    · intro hm
      rcases List.mem_cons.mp hm with hm|hm
      · exact S.separate hEdge hm
      · rcases (S.lift_tail_mem p _).mp hm with ⟨x,_,hx⟩|⟨e,he,hx⟩
        · exact S.separate hEdge hx.symm
        · have heG : e∈K.edgeSet := p.edges_subset_edgeSet he
          exact hE.1 ((S.uniqueMid heG hEdge hx) ▸ he)
    · intro hm
      rcases (S.lift_tail_mem p _).mp hm with ⟨x,ht,hx⟩|⟨e,he,hx⟩
      · exact hT.1 ((S.branch.injective hx) ▸ ht)
      · exact S.separate (p.edges_subset_edgeSet he) hx

theorem lift_cycle {a : A} (p : K.Walk a a) (hc : p.IsCycle) :
    (S.lift p).IsCycle := by
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_,?_⟩
  · rw [Walk.isPath_def]
    have hn := S.lift_tail_nodup p hc.support_nodup hc.isTrail.edges_nodup
    rw [Walk.support_tail_of_not_nil _]
    · exact hn
    · intro hn
      have hlen := S.lift_length p
      have hz := (Walk.length_eq_zero_iff.mpr hn)
      rw [hz] at hlen
      have := hc.three_le_length
      omega
  · rw [S.lift_length]
    have := hc.three_le_length
    omega

theorem lift_dyadic (S : TwoSubdivision K G) {k : Nat} (h : HasSimpleCycleOfLen K (2^k)) :
    HasSimpleCycleOfLen G (2^(k+1)) := by
  obtain ⟨a,p,hc,hl⟩ := h
  exact ⟨S.branch a,S.lift p,S.lift_cycle p hc,by rw [S.lift_length,hl,pow_succ]; omega⟩

#print axioms lift_dyadic
end TwoSubdivision
end VivianPortFlow

namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical
variable {A V : Type*} [Fintype A] [Fintype V] [DecidableEq A] [DecidableEq V]

/-- A proper exact two-subdivision of any minimum-degree-three graph
is forbidden inside an order-minimum counterexample. -/
theorem minimum_forbids_exact_subdivision (K : SimpleGraph A) (G : SimpleGraph V)
    (S : TwoSubdivision K G)
    (hpos : 0<Fintype.card A) (hsmall : Fintype.card A<Fintype.card V)
    (hd : ∀a,3≤K.degree a)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) : False := by
  let e := Fintype.equivFin A
  let J := K.comap e.symm
  have hIso : J≃g K := Iso.comap e.symm K
  obtain ⟨k,hk,a,p,hp,hl⟩ := hMin _ hpos hsmall J (fun a=>by rw [←hIso.degree_eq]; exact hd _)
  exact hNo ⟨k+1,by omega,S.lift_dyadic ⟨hIso a,p.map hIso.toHom,hp.map hIso.injective,by simpa using hl⟩⟩

#print axioms minimum_forbids_exact_subdivision
end VivianPortFlow

