import VivianTriplePhysicalBlock
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Adjustable route with explicit occupied thin vertices and reservoir
labels. The two endpoint reservoirs may be met only at their assigned
points, so future joins can safely enter those reservoirs. -/
structure ProtectedFamily {G : SimpleGraph V} {W : Finset V}
    (RS : ReservoirSystem G W) where
  left : Fin (tRes W.card)
  right : Fin (tRes W.card)
  leftPt : V
  rightPt : V
  left_mem : leftPt∈(RS.res left).verts
  right_mem : rightPt∈(RS.res right).verts
  ne : left≠right
  used : Finset (Fin (tRes W.card))
  left_used : left∈used
  right_used : right∈used
  thin : Finset V
  thin_no_res : Disjoint thin RS.allVerts
  carrier : Set V
  carrier_sub : ∀w∈carrier,w∈thin∨∃i∈used,w∈(RS.res i).verts
  left_only : ∀w∈carrier,w∈(RS.res left).verts→w=leftPt
  right_only : ∀w∈carrier,w∈(RS.res right).verts→w=rightPt
  base : Nat
  span : Nat
  family : AdjustableFamily G leftPt rightPt carrier base span

theorem ProtectedFamily.disjoint_carrier {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P Q : ProtectedFamily RS)
    (hthin : Disjoint P.thin Q.thin) (hres : Disjoint P.used Q.used) :
    Disjoint P.carrier Q.carrier := by
  rw [Set.disjoint_left]
  intro w hp hq
  rcases P.carrier_sub w hp with h|⟨i,hi,hw⟩
  · rcases Q.carrier_sub w hq with h'|⟨j,hj,hw'⟩
    · exact Finset.disjoint_left.mp hthin h h'
    · exact Finset.disjoint_left.mp P.thin_no_res h (reservoir_vertex_in_all RS j hw')
  · rcases Q.carrier_sub w hq with h'|⟨j,hj,hw'⟩
    · exact Finset.disjoint_left.mp Q.thin_no_res h' (reservoir_vertex_in_all RS i hw)
    · by_cases e : i=j
      · exact Finset.disjoint_left.mp hres hi (e.symm ▸ hj)
      · exact Finset.disjoint_left.mp (RS.disjoint i j e) hw hw'

/-- Join two independently adjustable protected routes using a
prescribed physical connector. All support and label information
is conserved, enabling repeated application. -/
theorem ProtectedFamily.append {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P Q : ProtectedFamily RS)
    (J : PhysicalJoin RS P.right Q.left P.rightPt Q.leftPt)
    (ht : Disjoint P.thin Q.thin) (hr : Disjoint P.used Q.used)
    (hPt : Disjoint J.Y P.thin) (hQt : Disjoint J.Y Q.thin) :
    ∃ R : ProtectedFamily RS,
      R.left=P.left∧R.right=Q.right∧R.leftPt=P.leftPt∧R.rightPt=Q.rightPt∧
      R.used=P.used∪Q.used∧R.thin=P.thin∪Q.thin∪J.Y∧
      R.base=P.base+J.q.length+Q.base∧R.span=P.span+Q.span := by
  classical
  have hne : P.right≠Q.left := fun h=>Finset.disjoint_left.mp hr P.right_used (h.symm ▸ Q.left_used)
  let C := (J.serial_region hne).carrier
  have hC : ∀w∈C,w∈J.Y∨w∈(RS.res P.right).verts∨w∈(RS.res Q.left).verts := by
    intro w hw
    rcases hw with (h|h)|h
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr h)
  have hPj : ∀w∈P.carrier,w∈C→w=P.rightPt := by
    intro w hp hc
    rcases hC w hc with hY|hR|hL
    · rcases P.carrier_sub w hp with h|⟨i,hi,hw⟩
      · exact (Finset.disjoint_left.mp hPt hY h).elim
      · exact (Finset.disjoint_left.mp J.no_res hY (reservoir_vertex_in_all RS i hw)).elim
    · exact P.right_only w hp hR
    · rcases P.carrier_sub w hp with h|⟨i,hi,hw⟩
      · exact (Finset.disjoint_left.mp P.thin_no_res h (reservoir_vertex_in_all RS Q.left hL)).elim
      · have hne : i≠Q.left := fun h=>Finset.disjoint_left.mp hr hi (h.symm ▸ Q.left_used)
        exact (Finset.disjoint_left.mp (RS.disjoint i Q.left hne) hw hL).elim
  have hjQ : ∀w∈C,w∈Q.carrier→w=Q.leftPt := by
    intro w hc hq
    rcases hC w hc with hY|hR|hL
    · rcases Q.carrier_sub w hq with h|⟨i,hi,hw⟩
      · exact (Finset.disjoint_left.mp hQt hY h).elim
      · exact (Finset.disjoint_left.mp J.no_res hY (reservoir_vertex_in_all RS i hw)).elim
    · rcases Q.carrier_sub w hq with h|⟨i,hi,hw⟩
      · exact (Finset.disjoint_left.mp Q.thin_no_res h (reservoir_vertex_in_all RS P.right hR)).elim
      · have hne : i≠P.right := fun h=>Finset.disjoint_left.mp hr (h.symm ▸ P.right_used) hi
        exact (Finset.disjoint_left.mp (RS.disjoint i P.right hne) hw hR).elim
    · exact Q.left_only w hq hL
  have hPQ := P.disjoint_carrier Q ht hr
  have hfix : AdjustableFamily G P.rightPt Q.leftPt C J.q.length 0 := by
    intro k hk
    have : k=0 := by omega
    subst k
    exact ⟨J.q,J.path,by simp,fun w hw=>by
      rcases J.support_sub w hw with h|h|h
      · exact Or.inl (Or.inl h)
      · exact Or.inl (Or.inr h)
      · exact Or.inr h⟩
  have hp := append_adjustable_families G P.leftPt P.rightPt Q.leftPt P.carrier C
    P.base J.q.length P.span 0 P.family hfix hPj
  have hPQj : ∀w∈P.carrier∪C,w∈Q.carrier→w=Q.leftPt := by
    intro w hw hq
    rcases hw with h|h
    · exact (Set.disjoint_left.mp hPQ h hq).elim
    · exact hjQ w h hq
  have hf := append_adjustable_families G P.leftPt Q.leftPt Q.rightPt (P.carrier∪C) Q.carrier
    (P.base+J.q.length) Q.base (P.span+0) Q.span hp Q.family hPQj
  let R : ProtectedFamily RS := {
    left := P.left
    right := Q.right
    leftPt := P.leftPt
    rightPt := Q.rightPt
    left_mem := P.left_mem
    right_mem := Q.right_mem
    ne := fun h=>Finset.disjoint_left.mp hr P.left_used (h.symm ▸ Q.right_used)
    used := P.used∪Q.used
    left_used := Finset.mem_union_left _ P.left_used
    right_used := Finset.mem_union_right _ Q.right_used
    thin := P.thin∪Q.thin∪J.Y
    thin_no_res := Finset.disjoint_union_left.mpr ⟨Finset.disjoint_union_left.mpr ⟨P.thin_no_res,Q.thin_no_res⟩,J.no_res⟩
    carrier := P.carrier∪C∪Q.carrier
    carrier_sub := by
      intro w hw
      rcases hw with (h|h)|h
      · rcases P.carrier_sub w h with h|⟨i,hi,hw⟩
        · exact Or.inl (Finset.mem_union_left _ (Finset.mem_union_left _ h))
        · exact Or.inr ⟨i,Finset.mem_union_left _ hi,hw⟩
      · rcases hC w h with h|h|h
        · exact Or.inl (Finset.mem_union_right _ h)
        · exact Or.inr ⟨P.right,Finset.mem_union_left _ P.right_used,h⟩
        · exact Or.inr ⟨Q.left,Finset.mem_union_right _ Q.left_used,h⟩
      · rcases Q.carrier_sub w h with h|⟨i,hi,hw⟩
        · exact Or.inl (Finset.mem_union_left _ (Finset.mem_union_right _ h))
        · exact Or.inr ⟨i,Finset.mem_union_right _ hi,hw⟩
    left_only := by
      intro w hw hres
      rcases hw with (h|h)|h
      · exact P.left_only w h hres
      · rcases hC w h with h|h|h
        · exact (Finset.disjoint_left.mp J.no_res h (reservoir_vertex_in_all RS P.left hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint P.left P.right P.ne) hres h).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint P.left Q.left
            (fun h=>Finset.disjoint_left.mp hr P.left_used (h.symm ▸ Q.left_used))) hres h).elim
      · rcases Q.carrier_sub w h with h|⟨i,hi,h⟩
        · exact (Finset.disjoint_left.mp Q.thin_no_res h (reservoir_vertex_in_all RS P.left hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint P.left i
            (fun h=>Finset.disjoint_left.mp hr P.left_used (h.symm ▸ hi))) hres h).elim
    right_only := by
      intro w hw hres
      rcases hw with (h|h)|h
      · rcases P.carrier_sub w h with h|⟨i,hi,h⟩
        · exact (Finset.disjoint_left.mp P.thin_no_res h (reservoir_vertex_in_all RS Q.right hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint i Q.right
            (fun h=>Finset.disjoint_left.mp hr hi (h.symm ▸ Q.right_used))) h hres).elim
      · rcases hC w h with h|h|h
        · exact (Finset.disjoint_left.mp J.no_res h (reservoir_vertex_in_all RS Q.right hres)).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint P.right Q.right
            (fun h=>Finset.disjoint_left.mp hr P.right_used (h.symm ▸ Q.right_used))) h hres).elim
        · exact (Finset.disjoint_left.mp (RS.disjoint Q.left Q.right Q.ne) h hres).elim
      · exact Q.right_only w h hres
    base := P.base+J.q.length+Q.base
    span := P.span+Q.span
    family := by simpa using hf }
  exact ⟨R,rfl,rfl,rfl,rfl,rfl,rfl,rfl,rfl⟩

#print axioms ProtectedFamily.append
end VivianPortFlow
