import VivianPathComparisons
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The apex-contact case of the principal signed-three proof. The apex
edge itself is not a physical edge: q is its neighboring port and t
is the physical portion of the arm, directed q to w. -/
theorem apex_arm_comparisons (G : SimpleGraph V) {x y b c w q : V}
    (P : G.Walk x y) (hP : P.IsPath)
    (hb : b∈P.support) (hc : c∈P.support)
    (hbc : P.support.idxOf b<P.support.idxOf c)
    (hwb : G.Adj w b) (hwn : w∉P.support)
    (r : G.Walk w c) (hr : r.IsPath)
    (t : G.Walk q w) (ht : t.IsPath)
    (hrQ : ∀v∈r.support,v∈P.support→v=c)
    (htQ : ∀v∈t.support,v∉P.support)
    (hd : ∀v∈t.support,v∈r.support→v=w) :
    ∃ p₁ : G.Walk x y,∃ p₂ p₃ : G.Walk q y,
      p₁.IsPath∧p₂.IsPath∧p₃.IsPath∧
      ((p₁.length:Int)-(P.length:Int))+((p₃.length:Int)-(p₂.length:Int))=2 ∧
      (∀v∈p₁.support,v∈P.support∨v∈r.support∨v∈t.support) ∧
      (∀v∈p₂.support,v∈P.support∨v∈r.support∨v∈t.support) ∧
      (∀v∈p₃.support,v∈P.support∨v∈r.support∨v∈t.support) := by
  have hbcne : b≠c := fun h=>by subst c;omega
  have hbR : b∉r.support := fun h=>hbcne (hrQ b h hb)
  let R : G.Walk b c := .cons (G.symm.1 _ _ hwb) r
  have hR : R.IsPath := SimpleGraph.Walk.IsPath.cons hr hbR
  have hsR : ∀v∈R.support,v∈P.support→v=b∨v=c := by
    intro v hv hpv
    rcases List.mem_cons.mp hv with rfl|hv
    · exact Or.inl rfl
    · exact Or.inr (hrQ v hv hpv)
  obtain ⟨p₁,hp₁,hd₁,hp₁S⟩ := replace_ordered_segment G P hP hb hc hbc R hR hsR
  let postC := P.dropUntil c hc
  let postB := P.dropUntil b hb
  let p₂ := t.append (r.append postC)
  let p₃ := t.append (.cons hwb postB)
  have hCS : ∀v∈postC.support,v∈P.support := P.support_dropUntil_subset_support hc
  have hBS : ∀v∈postB.support,v∈P.support := P.support_dropUntil_subset_support hb
  have h2 : p₂.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj ht
      (Erdos64VivianAssembly.isPath_append_of_disj hr (hP.dropUntil hc) (fun v hvr hvc=>hrQ v hvr (hCS v hvc)))
    intro v hvt h'
    rcases walk_support_append_mem _ _ h' with hvr|hvc
    · exact hd v hvt hvr
    · exact (htQ v hvt (hCS v hvc)).elim
  have h3 : p₃.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj ht
      (SimpleGraph.Walk.IsPath.cons (hP.dropUntil hb) (fun hw=>hwn (hBS w hw)))
    intro v hvt h'
    rcases List.mem_cons.mp h' with rfl|hvb
    · rfl
    · exact (htQ v hvt (hBS v hvb)).elim
  have hidx : P.support.idxOf c≤P.length := by
    simpa [SimpleGraph.Walk.length_takeUntil] using P.length_takeUntil_le_length hc
  have hRLen : R.length=r.length+1 := by simp [R]
  have h2Len : p₂.length=t.length+r.length+(P.length-P.support.idxOf c) := by
    simp [p₂,postC,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_dropUntil,Nat.add_assoc]
  have h3Len : p₃.length=t.length+1+(P.length-P.support.idxOf b) := by
    simp [p₃,postB,SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_dropUntil,Nat.add_assoc,Nat.add_comm];omega
  refine ⟨p₁,p₂,p₃,hp₁,h2,h3,by omega,?_,?_,?_⟩
  · intro v hv
    rcases hp₁S v hv with h|h
    · exact Or.inl h
    · rcases List.mem_cons.mp h with rfl|h
      · exact Or.inl hb
      · exact Or.inr (Or.inl h)
  · intro v hv
    rcases walk_support_append_mem _ _ hv with h|h
    · exact Or.inr (Or.inr h)
    · rcases walk_support_append_mem _ _ h with h|h
      · exact Or.inr (Or.inl h)
      · exact Or.inl (hCS _ h)
  · intro v hv
    rcases walk_support_append_mem _ _ hv with h|h
    · exact Or.inr (Or.inr h)
    · rcases List.mem_cons.mp h with rfl|h
      · exact Or.inr (Or.inr t.end_mem_support)
      · exact Or.inl (hBS _ h)

#print axioms apex_arm_comparisons
end VivianPortFlow
