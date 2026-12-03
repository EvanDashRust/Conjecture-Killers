import DoubleCycle
import RootedSynchronization

namespace Erdos64.RootedSynchronization
open SimpleGraph ParityDescent

variable {V R : Type*} {K : SimpleGraph V} {G : SimpleGraph (V ⊕ R)}

private theorem lift_append (F : Routing K G) {a b c : V} (p : K.Walk a b) (q : K.Walk b c) :
    F.lift (p.append q) = (F.lift p).append (F.lift q) := by
  induction p with
  | nil => rfl
  | cons h p ih => simp [Routing.lift, ih]

/-- Either direction of travel through the virtual quotient edge meets the
same chosen physical half-edge. -/
theorem mem_marked_half (F : Routing K G) {a b u v : V}
    (hab : K.Adj a b) (p : K.Walk u v) (h : s(a,b) ∈ p.edges) :
    s((.inl a : V ⊕ R),.inr (F.middle s(a,b))) ∈ (F.lift p).edges := by
  rcases (Walk.isSubwalk_toWalk_iff_mem_edges hab).mpr h with h₁ | h₂
  · obtain ⟨pre, post, rfl⟩ := h₁
    simp [lift_append, Adj.toWalk, Routing.lift]
  · obtain ⟨pre, post, rfl⟩ := h₂
    simp [lift_append, Adj.toWalk, Routing.lift, Sym2.eq_swap (a := b) (b := a)]

/-- Exact, simultaneous doubling of every charged root-path length after
deleting the virtual edge downstairs and its marked half-edge upstairs. -/
theorem midpoint_charged (F : Routing K G) {a b : V} (hab : K.Adj a b)
    {n : ℕ} (h : Charged (K.deleteEdges {s(a,b)}) a b n) :
    Charged (G.deleteEdges {s((.inl a : V ⊕ R), .inr (F.middle s(a,b)))})
      (.inl a) (.inr (F.middle s(a,b))) (2*n) := by
  apply charged_of_marked_cycle_lift hab 2 _ h
  intro z c hc mark
  exact ⟨.inl z, F.lift c, F.cycle_lift hc, mem_marked_half F hab c mark, F.length_lift c⟩

#print axioms mem_marked_half
#print axioms midpoint_charged

private theorem inl_support (F : Routing K G) {a b : V} (p : K.Walk a b) (i : V) :
    Sum.inl i ∈ (F.lift p).support ↔ i ∈ p.support := by
  induction p with
  | nil => simp [Routing.lift]
  | cons h p ih => simp [Routing.lift, ih]

private theorem inr_support (F : Routing K G) {a b : V} (p : K.Walk a b) (r : R) :
    Sum.inr r ∈ (F.lift p).support ↔ r ∈ p.edges.map F.middle := by
  induction p with
  | nil => simp [Routing.lift]
  | cons h p ih => simp [Routing.lift, ih, eq_comm]

theorem path_lift (F : Routing K G) {a b : V} (p : K.Walk a b) (hp : p.IsPath) :
    (F.lift p).IsPath := by
  induction p with
  | nil => exact Walk.IsPath.nil
  | @cons a b c h p ih =>
    obtain ⟨hq, ha⟩ := (Walk.cons_isPath_iff _ _).mp hp
    have he : s(a,b) ∉ p.edges := (List.nodup_cons.mp hp.edges_nodup).1
    apply (Walk.cons_isPath_iff _ _).mpr
    constructor
    · apply (Walk.cons_isPath_iff _ _).mpr
      refine ⟨ih hq, ?_⟩
      rw [inr_support]
      rintro hr
      obtain ⟨e, mem, eql⟩ := List.mem_map.mp hr
      exact he ((F.unique (p.edges_subset_edgeSet mem) h eql) ▸ mem)
    · simpa [inl_support] using ha

/-- Route only the quotient *after* deleting the virtual edge, and add its
single remaining physical half. This version allows an ordinary surviving
quotient edge between the same two branch vertices. -/
theorem midpoint_charged_fresh (F : Routing K G) {a b : V} {r : R}
    (fresh : ∀ e ∈ K.edgeSet, F.middle e ≠ r) (rest : G.Adj (.inr r) (.inl b))
    {n : ℕ} (hp : Charged K a b n) :
    Charged G (.inl a) (.inr r) (2*n) := by
  obtain ⟨p, ppath, len⟩ := hp
  let q := F.lift p.reverse
  have hq : q.IsPath := path_lift F _ ppath.reverse
  have avoid : Sum.inr r ∉ q.support := by
    rw [show q = F.lift p.reverse from rfl, inr_support]
    intro mem
    obtain ⟨e, he, hm⟩ := List.mem_map.mp mem
    exact fresh e (p.reverse.edges_subset_edgeSet he) hm
  refine ⟨(Walk.cons rest q).reverse, (hq.cons avoid).reverse, ?_⟩
  dsimp [q]
  simp only [Walk.length_reverse, Walk.length_cons, F.length_lift]
  omega

#print axioms path_lift
#print axioms midpoint_charged_fresh
end Erdos64.RootedSynchronization
