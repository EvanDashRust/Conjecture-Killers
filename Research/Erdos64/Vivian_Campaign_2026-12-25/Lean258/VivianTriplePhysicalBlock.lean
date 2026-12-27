import VivianTripleSelection
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- A selected module comparison as a complete physical serial segment. -/
structure ModuleTraversal {G : SimpleGraph V} {W : Finset V}
    (RS : ReservoirSystem G W) where
  M : LinkedModule G W RS
  A : PortComparison M
  base : Nat
  switch : SignedSwitch G (M.tp A.i) (M.tp A.j) A.serial_region.carrier base A.delta
  base_le : base≤D W.card+1

def ModuleTraversal.leftLabel {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q : ModuleTraversal RS) := Q.M.resIdx Q.A.i
def ModuleTraversal.rightLabel {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q : ModuleTraversal RS) := Q.M.resIdx Q.A.j
def ModuleTraversal.leftPt {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q : ModuleTraversal RS) := Q.M.tp Q.A.i
def ModuleTraversal.rightPt {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q : ModuleTraversal RS) := Q.M.tp Q.A.j

theorem ModuleTraversal.labels_ne {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q : ModuleTraversal RS) :
    Q.leftLabel≠Q.rightLabel := fun h=>Q.A.ij (Q.M.res_inj h)

def ModuleTraversal.region {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q : ModuleTraversal RS) := Q.A.serial_region

theorem ModuleTraversal.exists_of_comparison {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS} (A : PortComparison M) :
    ∃Q : ModuleTraversal RS, Q.M=M ∧ Q.A.delta=A.delta ∧
      Q.leftLabel=M.resIdx A.i ∧ Q.rightLabel=M.resIdx A.j ∧
      Q.leftPt=M.tp A.i ∧ Q.rightPt=M.tp A.j ∧ Q.region.carrier=A.serial_region.carrier := by
  obtain ⟨base,h,hb⟩ := A.serial_switch
  exact ⟨⟨M,A,base,h,hb⟩,rfl,rfl,rfl,rfl,rfl,rfl,rfl⟩

/-- Fixed five-segment chain, with real module switches at slots 0,2,4
and fixed connectors at 1,3. All overlap is proved from the six labels. -/
theorem physical_triple_block {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (Q₀ Q₁ Q₂ : ModuleTraversal RS)
    (labels : Fin 6→Fin (tRes W.card))
    (hlabels : Function.Injective labels)
    (h0l : Q₀.leftLabel=labels 0) (h0r : Q₀.rightLabel=labels 1)
    (h1l : Q₁.leftLabel=labels 2) (h1r : Q₁.rightLabel=labels 3)
    (h2l : Q₂.leftLabel=labels 4) (h2r : Q₂.rightLabel=labels 5)
    (J₀ : PhysicalJoin RS Q₀.rightLabel Q₁.leftLabel Q₀.rightPt Q₁.leftPt)
    (J₁ : PhysicalJoin RS Q₁.rightLabel Q₂.leftLabel Q₁.rightPt Q₂.leftPt)
    (hthin : ∀i j : Fin 5,i≠j→Disjoint
      (![Q₀.M.thin,J₀.Y,Q₁.M.thin,J₁.Y,Q₂.M.thin] i)
      (![Q₀.M.thin,J₀.Y,Q₁.M.thin,J₁.Y,Q₂.M.thin] j))
    (hSum : Q₀.A.delta+Q₁.A.delta+Q₂.A.delta=2) :
    ∃ S : Set V,AdjustableFamily G Q₀.leftPt Q₂.rightPt S
      (Q₀.base+J₀.q.length+Q₁.base+J₁.q.length+Q₂.base) 1 ∧
      (∀w∈S,w∈Q₀.region.carrier∨w∈J₀.Y∨w∈(RS.res Q₀.rightLabel).verts∨
        w∈(RS.res Q₁.leftLabel).verts∨w∈Q₁.region.carrier∨w∈J₁.Y∨
        w∈(RS.res Q₁.rightLabel).verts∨w∈(RS.res Q₂.leftLabel).verts∨w∈Q₂.region.carrier) := by
  classical
  have h01 : Q₀.rightLabel≠Q₁.leftLabel := by rw [h0r,h1l];exact fun h=> (by decide : (1:Fin 6)≠2) (hlabels h)
  have h12 : Q₁.rightLabel≠Q₂.leftLabel := by rw [h1r,h2l];exact fun h=> (by decide : (3:Fin 6)≠4) (hlabels h)
  let A : Fin 5→SerialRegion RS := ![Q₀.region,J₀.serial_region h01,Q₁.region,J₁.serial_region h12,Q₂.region]
  let v : Fin 6→V := ![Q₀.leftPt,Q₀.rightPt,Q₁.leftPt,Q₁.rightPt,Q₂.leftPt,Q₂.rightPt]
  let a : Fin 5→Nat := ![Q₀.base,J₀.q.length,Q₁.base,J₁.q.length,Q₂.base]
  let d : Fin 5→Int := ![Q₀.A.delta,0,Q₁.A.delta,0,Q₂.A.delta]
  have hi : ∀k,(A k).i=labels k.castSucc := by
    intro k
    fin_cases k <;> first | exact h0l | exact h0r | exact h1l | exact h1r | exact h2l
  have hj : ∀k,(A k).j=labels k.succ := by
    intro k
    fin_cases k <;> first | exact h0r | exact h1l | exact h1r | exact h2l | exact h2r
  have ht : ∀i j,i≠j→Disjoint (A i).thin (A j).thin := by
    have hEq : ∀k,(A k).thin= ![Q₀.M.thin,J₀.Y,Q₁.M.thin,J₁.Y,Q₂.M.thin] k := by
      intro k
      fin_cases k <;> rfl
    intro i j hij
    rw [hEq,hEq]
    exact hthin i j hij
  have hpoint : ∀i j : Fin 5,i.val+1=j.val→
      (A i).right⊆{v j.castSucc}∨(A j).left⊆{v j.castSucc} := by
    intro i j h
    fin_cases i <;> fin_cases j <;> try contradiction
    · exact Or.inl Set.Subset.rfl
    · exact Or.inr Set.Subset.rfl
    · exact Or.inl Set.Subset.rfl
    · exact Or.inr Set.Subset.rfl
  have hSw : ∀i,SignedSwitch G (v i.castSucc) (v i.succ) (A i).carrier (a i) (d i) := by
    intro i
    fin_cases i
    · exact Q₀.switch
    · exact J₀.serial_switch h01
    · exact Q₁.switch
    · exact J₁.serial_switch h12
    · exact Q₂.switch
  have hd : ∑i,d i=2 := by simpa [Fin.sum_univ_succ,d,add_assoc] using hSum
  have h := serial_region_signed_two A v labels hlabels hi hj ht hpoint a d hSw (by decide) hd
  have ha : ∑i,a i=Q₀.base+J₀.q.length+Q₁.base+J₁.q.length+Q₂.base := by
    simp [Fin.sum_univ_succ,a];omega
  rw [ha] at h
  refine ⟨⋃i,(A i).carrier,h,?_⟩
  intro w hw
  obtain ⟨i,hi⟩ := Set.mem_iUnion.mp hw
  fin_cases i
  · exact Or.inl hi
  · rcases hi with (h|h)|h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr (Or.inl h))
    · exact Or.inr (Or.inr (Or.inr (Or.inl h)))
  · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl hi))))
  · rcases hi with (h|h)|h
    · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h)))))
    · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h))))))
    · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h)))))))
  · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr hi)))))))

#print axioms physical_triple_block
end VivianPortFlow
