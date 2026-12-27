import VivianPhysicalReservoirJoin
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

structure PhysicalJoin {G : SimpleGraph V} {W : Finset V}
    (RS : ReservoirSystem G W) (i j : Fin (tRes W.card)) (a b : V) where
  q : G.Walk a b
  Y : Finset V
  path : q.IsPath
  len_low : 1≤q.length
  len_high : q.length≤6*H W.card+2
  size : Y.card≤2*(H W.card+1)+2
  no_res : Disjoint Y RS.allVerts
  support_sub : ∀w∈q.support,w∈Y∨w∈(RS.res i).verts∨w∈(RS.res j).verts

/-- A finite bank of prescribed joins with mutually disjoint new
thin interiors, avoiding an arbitrary preprotected thin set.
No assumptions on the order of connectors, or on path parities. -/
theorem physical_join_bank (G : SimpleGraph V) {W X : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card) (RS : ReservoirSystem G W)
    (n : Nat) (i j : Fin n→Fin (tRes W.card)) (a b : Fin n→V)
    (hij : ∀k,i k≠j k) (ha : ∀k,a k∈(RS.res (i k)).verts)
    (hb : ∀k,b k∈(RS.res (j k)).verts)
    (hbudget : X.card+n*(2*(H W.card+1)+2)≤(L W.card)^40) :
    ∃ J : ∀k,PhysicalJoin RS (i k) (j k) (a k) (b k),
      (∀k,Disjoint (J k).Y X)∧(∀k l,k≠l→Disjoint (J k).Y (J l).Y) := by
  classical
  induction n with
  | zero =>
    exact ⟨fun k=>Fin.elim0 k,fun k=>Fin.elim0 k,fun k=>Fin.elim0 k⟩
  | succ n ih =>
    let cost := 2*(H W.card+1)+2
    have hb₀ : X.card+n*cost≤(L W.card)^40 := by
      have h := Nat.mul_le_mul_right cost (Nat.le_succ n)
      exact (Nat.add_le_add_left h _).trans hbudget
    obtain ⟨J,hJX,hJJ⟩ := ih (i∘Fin.castSucc) (j∘Fin.castSucc) (a∘Fin.castSucc) (b∘Fin.castSucc)
      (fun k=>hij k.castSucc) (fun k=>ha k.castSucc) (fun k=>hb k.castSucc) hb₀
    let Z := X ∪ Finset.univ.biUnion (fun k : Fin n=>(J k).Y)
    have hZ : Z.card≤X.card+n*cost := by
      calc Z.card ≤ X.card+(Finset.univ.biUnion (fun k : Fin n=>(J k).Y)).card := Finset.card_union_le _ _
        _ ≤ X.card+∑k : Fin n,(J k).Y.card := Nat.add_le_add_left Finset.card_biUnion_le _
        _ ≤ X.card+∑_k : Fin n,cost := Nat.add_le_add_left (Finset.sum_le_sum (fun k _=>(J k).size)) _
        _ = X.card+n*cost := by simp
    have hZb : (Z.card:ℝ)≤(L W.card:ℝ)^40 := by exact_mod_cast hZ.trans hb₀
    let last := Fin.last n
    obtain ⟨q,Y,hq,hlo,hhi,hsize,hYZ,hYR,hsub⟩ :=
      physical_reservoir_join G hW hOk RS (hij last) hZb (a last) (b last) (ha last) (hb last)
    let Q : PhysicalJoin RS (i last) (j last) (a last) (b last) :=
      ⟨q,Y,hq,hlo,hhi,hsize,hYR,hsub⟩
    let J' : ∀k : Fin (n+1),PhysicalJoin RS (i k) (j k) (a k) (b k) :=
      Fin.lastCases Q J
    have hYX : Disjoint Y X := Disjoint.mono_right Finset.subset_union_left hYZ
    have hYJ : ∀k : Fin n,Disjoint Y (J k).Y := fun k=>
      Disjoint.mono_right ((Finset.subset_biUnion_of_mem (fun k : Fin n=>(J k).Y) (Finset.mem_univ k)).trans Finset.subset_union_right) hYZ
    refine ⟨J',?_,?_⟩
    · intro k
      induction k using Fin.lastCases with
      | last => simpa [J',Q] using hYX
      | cast k => simpa [J'] using hJX k
    · intro k l hkl
      induction k using Fin.lastCases with
      | last =>
        induction l using Fin.lastCases with
        | last => exact (hkl rfl).elim
        | cast l => simpa [J'] using hYJ l
      | cast k =>
        induction l using Fin.lastCases with
        | last => simpa [J'] using (hYJ k).symm
        | cast l => simpa [J'] using hJJ k l (fun h=>hkl (congrArg Fin.castSucc h))

#print axioms physical_join_bank
end VivianPortFlow
