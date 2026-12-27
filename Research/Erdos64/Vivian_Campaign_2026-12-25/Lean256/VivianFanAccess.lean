import VivianApexLocalSigned
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- A fan provides access paths from its other contacts to the
penultimate vertex of a selected arm, staying off the target
except at the starting contact. -/
theorem fan_penultimate_access (H : SimpleGraph V) (U Q : Set V) {root : V}
    (hUQ : Disjoint U Q) (hrU : root∈U)
    (ct : Fin 3→V) (s : ∀i : Fin 3,H.Walk root (ct i))
    (hct : ∀i,ct i∈Q) (hp : ∀i,(s i).IsPath)
    (hS : ∀i v,v∈(s i).support→v=ct i∨v∈U)
    (hDis : ∀i j,i≠j→∀v,v∈(s i).support→v∈(s j).support→v=root)
    (i : Fin 3) :
    ∃ w∈U,H.Adj w (ct i) ∧
      ∀j : Fin 3,j≠i→∃r : H.Walk (ct j) w,r.IsPath∧
        ∀v∈r.support,v=ct j∨v∈U := by
  have hne : root≠ct i := fun h=>Set.disjoint_left.mp hUQ hrU (h.symm ▸ hct i)
  have hnil : ¬(s i).Nil := SimpleGraph.Walk.not_nil_of_ne hne
  let w := (s i).penultimate
  let p := (s i).dropLast
  have hpSub : ∀v∈p.support,v∈(s i).support := by
    intro v hv
    rw [←(s i).support_dropLast_concat hnil]
    exact List.mem_append_left _ hv
  have hpNot : ct i∉p.support := by
    intro hv
    have hnd := (hp i).support_nodup
    rw [←(s i).support_dropLast_concat hnil] at hnd
    exact (List.nodup_append.mp hnd).2.2 _ hv _ (List.mem_singleton_self _) rfl
  have hpPath : p.IsPath := by
    apply SimpleGraph.Walk.IsPath.mk'
    have hnd := (hp i).support_nodup
    rw [←(s i).support_dropLast_concat hnil] at hnd
    exact (List.nodup_append.mp hnd).1
  have hpU : ∀v∈p.support,v∈U := by
    intro v hv
    exact (hS i v (hpSub v hv)).resolve_left (fun he=>hpNot (he ▸ hv))
  refine ⟨w,hpU w p.end_mem_support,SimpleGraph.Walk.adj_penultimate hnil,?_⟩
  intro j hji
  let r := (s j).reverse.append p
  have hr : r.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj (hp j).reverse hpPath
    intro v hvj hvp
    rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hvj
    exact hDis j i hji v hvj (hpSub v hvp)
  refine ⟨r,hr,?_⟩
  intro v hv
  rcases walk_support_append_mem _ _ hv with h|h
  · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at h
    exact hS j v h
  · exact Or.inr (hpU v h)

/-- Generic fan inside an apex module from any chosen source outside
the target set. The apex no-small-separator theorem is used unchanged. -/
theorem apex_fan_from_anywhere (G : SimpleGraph V) {W C Q : Finset V}
    (he : EligibleShore G W C) (hcubic : ∀v,G.degree v=3)
    (z t : V) (hz : z∉C) (ht : t∉C) (hzt : z≠t)
    (hports : 3≤(orientedCut G C).card) (w : V)
    (hw : w∈insert z C) (hwQ : w∉Q)
    (hQ : Q⊆insert z C) (hQcard : 3≤Q.card) :
    ∃ (ct : Fin 3→V) (s : ∀i : Fin 3,(apexGraph G C z hz).Walk w (ct i)),
      (∀i,ct i∈Q) ∧ (∀i,(s i).IsPath) ∧
      (∀i v,v∈(s i).support→v=ct i∨v∈((insert z C)\Q)) ∧
      (∀i j,i≠j→∀v,v∈(s i).support→v∈(s j).support→v=w) ∧ Function.Injective ct := by
  classical
  let H := apexGraph G C z hz
  let U := insert z C
  let D := U.erase w
  have hEq : insert w D=U := by rw [Finset.insert_erase hw]
  have hD : w∉D := Finset.notMem_erase _ _
  have htU : t∉U := by simp [U,hzt.symm,ht]
  have htw : w≠t := fun h=>htU (h ▸ hw)
  have hQ' : Q⊆D := by
    intro v hv
    exact Finset.mem_erase.mpr ⟨fun h=>hwQ (h ▸ hv),hQ hv⟩
  have hSupport : SupportedOn H (insert w D) := by rw [hEq];exact fun h=>apex_support G C z hz h
  have hSep : ∀ A B X : Finset V,A⊆insert w D→B⊆insert w D→X⊆insert w D→insert w D⊆A∪B∪X→
      Disjoint A B→Disjoint A X→Disjoint B X→A.Nonempty→B.Nonempty→X.card<3→
      ∃a∈A,∃b∈B,H.Adj a b := by
    intro A B X hA hB hX hCov hAB hAX hBX hAn hBn hXc
    rw [hEq] at hA hB hX hCov
    exact apex_no_small_separator G he hcubic z hz hports A B X hA hB hX hCov hAB hAX hBX hAn hBn (by omega)
  obtain ⟨ct,s,hct,hs,hsub,hcontact,hDis,hInj⟩ :=
    generic_physical_fan H w t hD (fun h=>htU (Finset.mem_of_mem_erase h)) htw hQ' hQcard hSupport hSep
  exact ⟨ct,s,hct,hs,fun i v hv=>by
    by_cases h : v=ct i
    · exact Or.inl h
    · exact Or.inr (Finset.mem_sdiff.mpr ⟨(show v∈U from hEq ▸ hsub i v hv),fun hvQ=>h (hcontact i v hv hvQ)⟩),
    hDis,hInj⟩

#print axioms fan_penultimate_access
#print axioms apex_fan_from_anywhere
end VivianPortFlow
