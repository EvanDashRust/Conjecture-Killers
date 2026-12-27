import VivianSignedChain
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Every serial segment has thin vertices and two reservoir contacts.
The endpoint portions may be singletons (module switches) or full
reservoirs (connectors). -/
structure SerialRegion {G : SimpleGraph V} {W : Finset V}
    (RS : ReservoirSystem G W) where
  thin : Finset V
  no_res : Disjoint thin RS.allVerts
  i : Fin (tRes W.card)
  j : Fin (tRes W.card)
  ij : i≠j
  left : Set V
  right : Set V
  left_sub : left⊆↑(RS.res i).verts
  right_sub : right⊆↑(RS.res j).verts

def SerialRegion.carrier {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (A : SerialRegion RS) : Set V :=
  ↑A.thin ∪ A.left ∪ A.right

/-- Non-overlap reduces to the reservoir-index bookkeeping and the
protected thin sets. It applies both to module and connection regions. -/
theorem SerialRegion.overlap {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (A B : SerialRegion RS)
    (ht : Disjoint A.thin B.thin) {w : V}
    (ha : w∈A.carrier) (hb : w∈B.carrier) :
    (A.i=B.i∧w∈A.left∧w∈B.left)∨
    (A.i=B.j∧w∈A.left∧w∈B.right)∨
    (A.j=B.i∧w∈A.right∧w∈B.left)∨
    (A.j=B.j∧w∈A.right∧w∈B.right) := by
  have hr : ∀{i j : Fin (tRes W.card)},w∈(RS.res i).verts→w∈(RS.res j).verts→i=j := by
    intro i j hi hj
    by_contra hn
    exact Finset.disjoint_left.mp (RS.disjoint i j hn) hi hj
  rcases ha with (hat|hal)|har
  · rcases hb with (hbt|hbl)|hbr
    · exact (Finset.disjoint_left.mp ht hat hbt).elim
    · exact (Finset.disjoint_left.mp A.no_res hat (reservoir_vertex_in_all RS B.i (B.left_sub hbl))).elim
    · exact (Finset.disjoint_left.mp A.no_res hat (reservoir_vertex_in_all RS B.j (B.right_sub hbr))).elim
  · rcases hb with (hbt|hbl)|hbr
    · exact (Finset.disjoint_left.mp B.no_res hbt (reservoir_vertex_in_all RS A.i (A.left_sub hal))).elim
    · exact Or.inl ⟨hr (A.left_sub hal) (B.left_sub hbl),hal,hbl⟩
    · exact Or.inr (Or.inl ⟨hr (A.left_sub hal) (B.right_sub hbr),hal,hbr⟩)
  · rcases hb with (hbt|hbl)|hbr
    · exact (Finset.disjoint_left.mp B.no_res hbt (reservoir_vertex_in_all RS A.j (A.right_sub har))).elim
    · exact Or.inr (Or.inr (Or.inl ⟨hr (A.right_sub har) (B.left_sub hbl),har,hbl⟩))
    · exact Or.inr (Or.inr (Or.inr ⟨hr (A.right_sub har) (B.right_sub hbr),har,hbr⟩))

/-- A chain of regions with distinct thin sets and consecutive
reservoir labels. The only shared label is the authorized junction,
and requiring one side there to be a singleton suffices. -/
theorem SerialRegion.chain_overlap {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {n : Nat} (A : Fin n→SerialRegion RS)
    (v : Fin (n+1)→V) (labels : Fin (n+1)→Fin (tRes W.card))
    (hlabels : Function.Injective labels)
    (hi : ∀k,(A k).i=labels k.castSucc) (hj : ∀k,(A k).j=labels k.succ)
    (ht : ∀i j,i≠j→Disjoint (A i).thin (A j).thin)
    (hpoint : ∀i j : Fin n,i.val+1=j.val→
      (A i).right⊆{v j.castSucc}∨(A j).left⊆{v j.castSucc}) :
    ∀i j : Fin n,i.val<j.val→∀w∈(A i).carrier,w∈(A j).carrier→
      i.val+1=j.val∧w=v j.castSucc := by
  intro i j hij w hw hw'
  have hne : i≠j := fun h=>by subst j;omega
  rcases (A i).overlap (A j) (ht i j hne) hw hw' with ⟨h,_,_⟩|⟨h,_,_⟩|⟨h,hr,hl⟩|⟨h,_,_⟩
  · rw [hi,hi] at h
    have := congrArg Fin.val (hlabels h)
    simp at this
    omega
  · rw [hi,hj] at h
    have := congrArg Fin.val (hlabels h)
    simp at this
    omega
  · rw [hj,hi] at h
    have he := congrArg Fin.val (hlabels h)
    simp at he
    exact ⟨he,by rcases hpoint i j he with h|h;exact h hr;exact h hl⟩
  · rw [hj,hj] at h
    have := congrArg Fin.val (hlabels h)
    simp at this
    omega

/-- A physical module switch gives a segment supported by its thin
set and singleton terminal contacts. -/
def PortComparison.serial_region {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (A : PortComparison M) :
    SerialRegion RS where
  thin := M.thin
  no_res := M.thin_no_res
  i := M.resIdx A.i
  j := M.resIdx A.j
  ij := fun e=>A.ij (M.res_inj e)
  left := {M.tp A.i}
  right := {M.tp A.j}
  left_sub := by intro v h; exact (Set.mem_singleton_iff.mp h).symm ▸ M.tp_res A.i
  right_sub := by intro v h; exact (Set.mem_singleton_iff.mp h).symm ▸ M.tp_res A.j

theorem PortComparison.serial_switch {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (A : PortComparison M) :
    ∃a : Nat,SignedSwitch G (M.tp A.i) (M.tp A.j) A.serial_region.carrier a A.delta ∧ a≤D W.card+1 := by
  obtain ⟨a,p,q,hp,hq,hpl,hql,hps,hqs⟩ := A.physical_signed_switch
  have hP : ∀w∈p.support,w∈M.thin∪{M.tp A.i,M.tp A.j} := by
    intro w hw
    simpa using hps w hw
  have hlen := simple_path_length_lt_set_card G (M.thin∪{M.tp A.i,M.tp A.j}) p hp hP
  have hcard := Finset.card_union_le M.thin ({M.tp A.i,M.tp A.j}:Finset V)
  have hpair : ({M.tp A.i,M.tp A.j}:Finset V).card≤2 := Finset.card_insert_le _ _
  have hD := M.thin_size
  refine ⟨a,⟨p,q,hp,hq,hpl,hql,?_,?_⟩,by omega⟩
  · intro w hw
    rcases hps w hw with h|h
    · exact Or.inl (Or.inl h)
    · rcases h with h|h
      · exact Or.inl (Or.inr h)
      · exact Or.inr h
  · intro w hw
    rcases hqs w hw with h|h
    · exact Or.inl (Or.inl h)
    · rcases h with h|h
      · exact Or.inl (Or.inr h)
      · exact Or.inr h

def PhysicalJoin.serial_region {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {i j : Fin (tRes W.card)} {a b : V}
    (Q : PhysicalJoin RS i j a b) (hij : i≠j) : SerialRegion RS where
  thin := Q.Y
  no_res := Q.no_res
  i := i
  j := j
  ij := hij
  left := ↑(RS.res i).verts
  right := ↑(RS.res j).verts
  left_sub := Set.Subset.rfl
  right_sub := Set.Subset.rfl

theorem PhysicalJoin.serial_switch {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {i j : Fin (tRes W.card)} {a b : V}
    (Q : PhysicalJoin RS i j a b) (hij : i≠j) :
    SignedSwitch G a b (Q.serial_region hij).carrier Q.q.length 0 := by
  apply fixed_path_switch G _ Q.q Q.path
  intro w hw
  rcases Q.support_sub w hw with h|h|h
  · exact Or.inl (Or.inl h)
  · exact Or.inl (Or.inr h)
  · exact Or.inr h

/-- Once the segment deltas sum to two, the serial regions give a
single actual adjustable family, regardless of individual signs. -/
theorem serial_region_signed_two {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {n : Nat} (A : Fin n→SerialRegion RS)
    (v : Fin (n+1)→V) (labels : Fin (n+1)→Fin (tRes W.card))
    (hlabels : Function.Injective labels)
    (hi : ∀k,(A k).i=labels k.castSucc) (hj : ∀k,(A k).j=labels k.succ)
    (ht : ∀i j,i≠j→Disjoint (A i).thin (A j).thin)
    (hpoint : ∀i j : Fin n,i.val+1=j.val→
      (A i).right⊆{v j.castSucc}∨(A j).left⊆{v j.castSucc})
    (a : Fin n→Nat) (d : Fin n→Int)
    (hS : ∀i,SignedSwitch G (v i.castSucc) (v i.succ) (A i).carrier (a i) (d i))
    (hN : 0<n) (hsum : ∑i,d i=2) :
    AdjustableFamily G (v 0) (v (Fin.last n)) (⋃i,(A i).carrier) (∑i,a i) 1 := by
  have h := signed_chain G n v (fun i=>(A i).carrier) a d hS
    (SerialRegion.chain_overlap A v labels hlabels hi hj ht hpoint) hN
  rw [hsum] at h
  exact signed_two_is_adjustable G _ _ _ _ h

#print axioms PhysicalJoin.serial_switch
#print axioms serial_region_signed_two
#print axioms SerialRegion.chain_overlap
#print axioms PortComparison.serial_switch
end VivianPortFlow
