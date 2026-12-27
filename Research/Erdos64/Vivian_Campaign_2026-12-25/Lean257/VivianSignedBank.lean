import VivianTwoPortSignedThree
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Choose the exact signed comparisons, rather than only their gcd. -/
structure TripleComparison {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS) where
  A : PortComparison M
  B : PortComparison M
  C : PortComparison M
  sum_eq : A.delta+B.delta+C.delta=2

theorem TripleComparison.exists_of_signed {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (h : SignedThree M) :
    Nonempty (TripleComparison M) := by
  obtain ⟨a,b,c,h⟩ := h
  exact ⟨⟨a,b,c,h⟩⟩

theorem PortComparison.delta_bounds {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (A : PortComparison M) :
    -5354≤A.delta∧A.delta≤5354 := by
  have hmax := M.eligible.1.2.1
  have hp := simple_path_length_lt_set_card G M.C A.p A.hp A.hpC
  have hq := simple_path_length_lt_set_card G M.C A.q A.hq A.hqC
  unfold PortComparison.delta
  omega

def TripleComparison.key {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (T : TripleComparison M) :
    Fin 10709 × Fin 10709 :=
  (⟨(T.A.delta+5354).toNat,by have := T.A.delta_bounds;omega⟩,
   ⟨(T.B.delta+5354).toNat,by have := T.B.delta_bounds;omega⟩)

theorem TripleComparison.key_eq_deltas {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M N : LinkedModule G W RS}
    (T : TripleComparison M) (S : TripleComparison N) (h : T.key=S.key) :
    T.A.delta=S.A.delta∧T.B.delta=S.B.delta∧T.C.delta=S.C.delta := by
  have h1 := congrArg (fun x : Fin 10709 × Fin 10709=>x.1.val) h
  have h2 := congrArg (fun x : Fin 10709 × Fin 10709=>x.2.val) h
  change (T.A.delta+5354).toNat=(S.A.delta+5354).toNat at h1
  change (T.B.delta+5354).toNat=(S.B.delta+5354).toNat at h2
  have hTa := T.A.delta_bounds
  have hTb := T.B.delta_bounds
  have hSa := S.A.delta_bounds
  have hSb := S.B.delta_bounds
  have hT := T.sum_eq
  have hS := S.sum_eq
  omega

/-- The bank has a fibre of m physically distinct modules sharing
one exact signed triple. Only the first two differences must be encoded. -/
theorem finite_key_repetition {α : Type*} [Fintype α] [DecidableEq α] [Nonempty α] {n m : Nat}
    (key : Fin n→α) (hm : 0<m) (hn : m*Fintype.card α≤n) :
    ∃ k : α,m≤(Finset.univ.filter (fun i=>key i=k)).card := by
  classical
  by_contra h
  push Not at h
  let U : Finset α := Finset.univ
  have hs := Finset.card_eq_sum_card_fiberwise (f:=key)
    (show ∀a∈(Finset.univ:Finset (Fin n)),key a∈U from fun a _=>Finset.mem_univ _)
  rw [Finset.card_univ,Fintype.card_fin] at hs
  have hsum : ∑k∈U,(Finset.univ.filter (fun i=>key i=k)).card≤∑k∈U,(m-1) :=
    Finset.sum_le_sum (fun k _=>Nat.le_pred_of_lt (h k))
  rw [Finset.sum_const,smul_eq_mul] at hsum
  have hcard : U.card=Fintype.card α := Finset.card_univ
  rw [hcard] at hsum
  have hpos : 0<Fintype.card α := Fintype.card_pos
  have hmul := Nat.mul_lt_mul_of_pos_left (show m-1<m by omega) hpos
  rw [Nat.mul_comm (Fintype.card α) m] at hmul
  omega

theorem signed_triple_repetition {n m : Nat} {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : Fin n→LinkedModule G W RS)
    (T : ∀i,TripleComparison (P i)) (hm : 0<m)
    (hn : m*10709^2≤n) :
    ∃ k : Fin 10709 × Fin 10709,
      m≤(Finset.univ.filter (fun i=>(T i).key=k)).card := by
  classical
  apply finite_key_repetition (fun i=>(T i).key) hm
  simpa [pow_two] using hn

/-- Signed physical switch, with fixed endpoints at the two distinct
assigned reservoirs. The zero case is a genuine path compared to itself. -/
theorem PortComparison.physical_signed_switch {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (A : PortComparison M) :
    ∃a : Nat,SignedSwitch G (M.tp A.i) (M.tp A.j)
      (↑M.thin ∪ {M.tp A.i,M.tp A.j}) a A.delta := by
  let i := A.i
  let j := A.j
  have hjoin : ∀s : G.Walk (M.center i) (M.center j),s.IsPath→(∀w∈s.support,w∈M.C)→
      ((M.stems i).reverse.append (s.append (M.stems j))).IsPath := by
    intro s hs hsC
    have hj : (s.append (M.stems j)).IsPath := by
      apply Erdos64VivianAssembly.isPath_append_of_disj hs (M.stems_path j)
      intro w hw hs'
      by_contra hn
      exact M.stems_avoid_centers j w hs' hn (hsC w hw)
    apply Erdos64VivianAssembly.isPath_append_of_disj (M.stems_path i).reverse hj
    intro w hw hrest
    rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hw
    rcases walk_support_append_mem _ _ hrest with hs'|hj'
    · by_contra hn;exact M.stems_avoid_centers i w hw hn (hsC w hs')
    · exact (M.stems_disjoint i j A.ij w hw hj').elim
  have hthin : ∀s : G.Walk (M.center i) (M.center j),(∀w∈s.support,w∈M.C)→
    ∀w∈((M.stems i).reverse.append (s.append (M.stems j))).support,
      w∈(↑M.thin ∪ {M.tp i,M.tp j}:Set V) := by
    intro s hs w hw
    by_cases hi : w=M.tp i
    · exact Or.inr (by simp [hi])
    by_cases hj : w=M.tp j
    · exact Or.inr (by simp [hj])
    apply Or.inl
    rcases walk_support_append_mem _ _ hw with h|h
    · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at h
      exact M.stems_inside i w h hi
    · rcases walk_support_append_mem _ _ h with h|h
      · exact M.C_thin (hs w h)
      · exact M.stems_inside j w h hj
  let p := (M.stems i).reverse.append (A.p.append (M.stems j))
  let q := (M.stems i).reverse.append (A.q.append (M.stems j))
  refine ⟨p.length,p,q,hjoin A.p A.hp A.hpC,hjoin A.q A.hq A.hqC,rfl,?_,
    hthin A.p A.hpC,hthin A.q A.hqC⟩
  simp only [p,q,PortComparison.delta,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_reverse,Nat.cast_add]
  ring

/-- Every module in a sufficiently large eligible bank has a signed
triple: external dummy vertices are obtained by cardinality, not assumed. -/
theorem LinkedModule.choose_triple {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hG : G.IsEdgeConnected 2) (hW : 5355<W.card) (hcubic : ∀v,G.degree v=3) :
    Nonempty (TripleComparison M) := by
  classical
  let D := W\M.C
  have hD : 1<D.card := by
    have h := Finset.card_sdiff_of_subset M.eligible.1.1
    have hc := M.eligible.1.2.1
    change 1<(W\M.C).card
    omega
  obtain ⟨z,hz,t,ht,hzt⟩ := Finset.one_lt_card.mp hD
  exact TripleComparison.exists_of_signed (M.full_signed_three hG (by omega) hcubic z t
    (Finset.mem_sdiff.mp hz).2 (Finset.mem_sdiff.mp ht).2 hzt)

#print axioms TripleComparison.key_eq_deltas
#print axioms signed_triple_repetition
#print axioms PortComparison.physical_signed_switch
#print axioms LinkedModule.choose_triple
end VivianPortFlow
