import VivianProtectedFamily
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Turn the five-segment block into a protected route, recording its
six used reservoirs and keeping its outer two reservoirs singleton. -/
theorem physical_triple_protected {G : SimpleGraph V} {W : Finset V}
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
    ∃ R : ProtectedFamily RS,R.left=Q₀.leftLabel∧R.right=Q₂.rightLabel∧
      R.leftPt=Q₀.leftPt∧R.rightPt=Q₂.rightPt∧
      R.used=Finset.univ.image labels∧
      R.thin=Q₀.M.thin∪J₀.Y∪Q₁.M.thin∪J₁.Y∪Q₂.M.thin∧
      R.base=Q₀.base+J₀.q.length+Q₁.base+J₁.q.length+Q₂.base∧R.span=1 := by
  classical
  obtain ⟨S,hS,hSub⟩ := physical_triple_block Q₀ Q₁ Q₂ labels hlabels h0l h0r h1l h1r h2l h2r J₀ J₁ hthin hSum
  let Y := Q₀.M.thin∪J₀.Y∪Q₁.M.thin∪J₁.Y∪Q₂.M.thin
  let U := Finset.univ.image labels
  have hY : Disjoint Y RS.allVerts := by
    unfold Y
    simp only [Finset.disjoint_union_left]
    exact ⟨⟨⟨⟨Q₀.M.thin_no_res,J₀.no_res⟩,Q₁.M.thin_no_res⟩,J₁.no_res⟩,Q₂.M.thin_no_res⟩
  have hm : ∀i : Fin 6,labels i∈U := fun i=>Finset.mem_image.mpr ⟨i,Finset.mem_univ _,rfl⟩
  have h0lm : Q₀.leftLabel∈U := h0l.symm ▸ hm 0
  have h0rm : Q₀.rightLabel∈U := h0r.symm ▸ hm 1
  have h1lm : Q₁.leftLabel∈U := h1l.symm ▸ hm 2
  have h1rm : Q₁.rightLabel∈U := h1r.symm ▸ hm 3
  have h2lm : Q₂.leftLabel∈U := h2l.symm ▸ hm 4
  have h2rm : Q₂.rightLabel∈U := h2r.symm ▸ hm 5
  have hmodule : ∀ Q : ModuleTraversal RS,∀w∈Q.region.carrier,w∈Q.M.thin∨w=Q.leftPt∨w=Q.rightPt := by
    intro Q w hw
    rcases hw with (h|h)|h
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr h)
  have hlmem : ∀Q : ModuleTraversal RS,Q.leftPt∈(RS.res Q.leftLabel).verts := fun Q=>Q.M.tp_res Q.A.i
  have hrmem : ∀Q : ModuleTraversal RS,Q.rightPt∈(RS.res Q.rightLabel).verts := fun Q=>Q.M.tp_res Q.A.j
  have hclass : ∀w∈S,w∈Y∨w=Q₀.leftPt∨w∈(RS.res (labels 1)).verts∨
      w∈(RS.res (labels 2)).verts∨w∈(RS.res (labels 3)).verts∨w∈(RS.res (labels 4)).verts∨w=Q₂.rightPt := by
    intro w hw
    have h0 : ∀v∈Q₀.M.thin,v∈Y := by intro v hv;simp [Y,hv]
    have h1 : ∀v∈Q₁.M.thin,v∈Y := by intro v hv;simp [Y,hv]
    have h2 : ∀v∈Q₂.M.thin,v∈Y := by intro v hv;simp [Y,hv]
    rcases hSub w hw with h|h|h|h|h|h|h|h|h
    · rcases hmodule Q₀ w h with h|e|e
      · exact Or.inl (h0 w h)
      · exact Or.inr (Or.inl e)
      · exact Or.inr (Or.inr (Or.inl (h0r ▸ (e.symm ▸ hrmem Q₀))))
    · exact Or.inl (by simp [Y,h])
    · exact Or.inr (Or.inr (Or.inl (h0r ▸ h)))
    · exact Or.inr (Or.inr (Or.inr (Or.inl (h1l ▸ h))))
    · rcases hmodule Q₁ w h with h|e|e
      · exact Or.inl (h1 w h)
      · exact Or.inr (Or.inr (Or.inr (Or.inl (h1l ▸ (e.symm ▸ hlmem Q₁)))))
      · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (h1r ▸ (e.symm ▸ hrmem Q₁))))))
    · exact Or.inl (by simp [Y,h])
    · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (h1r ▸ h)))))
    · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (h2l ▸ h))))))
    · rcases hmodule Q₂ w h with h|e|e
      · exact Or.inl (h2 w h)
      · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (h2l ▸ (e.symm ▸ hlmem Q₂)))))))
      · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr e)))))
  have hdiff : ∀i j : Fin 6,i≠j→Disjoint (RS.res (labels i)).verts (RS.res (labels j)).verts :=
    fun i j hn=>RS.disjoint _ _ (fun h=>hn (hlabels h))
  let R : ProtectedFamily RS := {
    left := Q₀.leftLabel
    right := Q₂.rightLabel
    leftPt := Q₀.leftPt
    rightPt := Q₂.rightPt
    left_mem := hlmem Q₀
    right_mem := hrmem Q₂
    ne := by rw [h0l,h2r];exact fun h=>(by decide : (0:Fin 6)≠5) (hlabels h)
    used := U
    left_used := h0lm
    right_used := h2rm
    thin := Y
    thin_no_res := hY
    carrier := S
    carrier_sub := by
      intro w hw
      rcases hclass w hw with h|e|h|h|h|h|e
      · exact Or.inl h
      · exact Or.inr ⟨Q₀.leftLabel,h0lm,e.symm ▸ hlmem Q₀⟩
      · exact Or.inr ⟨_,hm 1,h⟩
      · exact Or.inr ⟨_,hm 2,h⟩
      · exact Or.inr ⟨_,hm 3,h⟩
      · exact Or.inr ⟨_,hm 4,h⟩
      · exact Or.inr ⟨Q₂.rightLabel,h2rm,e.symm ▸ hrmem Q₂⟩
    left_only := by
      intro w hw hres
      rw [h0l] at hres
      rcases hclass w hw with h|e|h|h|h|h|e
      · exact (Finset.disjoint_left.mp hY h (reservoir_vertex_in_all RS _ hres)).elim
      · exact e
      · exact (Finset.disjoint_left.mp (hdiff 0 1 (by decide)) hres h).elim
      · exact (Finset.disjoint_left.mp (hdiff 0 2 (by decide)) hres h).elim
      · exact (Finset.disjoint_left.mp (hdiff 0 3 (by decide)) hres h).elim
      · exact (Finset.disjoint_left.mp (hdiff 0 4 (by decide)) hres h).elim
      · exact (Finset.disjoint_left.mp (hdiff 0 5 (by decide)) hres (h2r ▸ (e.symm ▸ hrmem Q₂))).elim
    right_only := by
      intro w hw hres
      rw [h2r] at hres
      rcases hclass w hw with h|e|h|h|h|h|e
      · exact (Finset.disjoint_left.mp hY h (reservoir_vertex_in_all RS _ hres)).elim
      · exact (Finset.disjoint_left.mp (hdiff 0 5 (by decide)) (h0l ▸ (e.symm ▸ hlmem Q₀)) hres).elim
      · exact (Finset.disjoint_left.mp (hdiff 1 5 (by decide)) h hres).elim
      · exact (Finset.disjoint_left.mp (hdiff 2 5 (by decide)) h hres).elim
      · exact (Finset.disjoint_left.mp (hdiff 3 5 (by decide)) h hres).elim
      · exact (Finset.disjoint_left.mp (hdiff 4 5 (by decide)) h hres).elim
      · exact e
    base := Q₀.base+J₀.q.length+Q₁.base+J₁.q.length+Q₂.base
    span := 1
    family := hS }
  exact ⟨R,rfl,rfl,rfl,rfl,rfl,rfl,rfl,rfl⟩

#print axioms physical_triple_protected
end VivianPortFlow
