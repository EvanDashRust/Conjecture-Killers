import VivianMarkerFan
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Four actual physical paths between the two ports of the innermost
shore, with signed changes summing to exactly two. -/
def PhysicalSignedThree (G : SimpleGraph V) (L : Finset V) (x y : V) : Prop :=
  ∃ P p₁ p₂ p₃ : G.Walk x y,
    P.IsPath∧p₁.IsPath∧p₂.IsPath∧p₃.IsPath∧
    ((p₁.length:Int)-(P.length:Int))+((p₂.length:Int)-(P.length:Int))+
        ((P.length:Int)-(p₃.length:Int))=2 ∧
    (∀v∈P.support,v∈L)∧(∀v∈p₁.support,v∈L)∧
    (∀v∈p₂.support,v∈L)∧(∀v∈p₃.support,v∈L)

theorem innermost_signed_three (G : SimpleGraph V) {W L : Finset V}
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (hL : InnermostTwoShore G W L)
    (x y t : V) (hxy : x≠y) (hx : x∈L) (hy : y∈L)
    (hP : portSet G L={x,y}) (ht : t∉L) :
    PhysicalSignedThree G L x y := by
  classical
  have hnAdj := innermost_ports_nonadjacent G hG hW hcubic hL hxy hP ht
  have he := two_shore_is_eligible G hG hW hL.1 hL.2.1
  obtain ⟨P,hPath,hPC,w₀,hw₀C,hw₀Not,hw₀Adj⟩ :=
    shore_shortest_path_outside_neighbor G he hcubic x y hx hy hxy
  let H := markerGraph G L x y hxy hx hy
  let Q := P.support.toFinset
  let Off := (↑(L\Q):Set V)
  have hQ : Q⊆L := fun v hv=>hPC v (List.mem_toFinset.mp hv)
  have hxQ : x∈Q := List.mem_toFinset.mpr P.start_mem_support
  have hyQ : y∈Q := List.mem_toFinset.mpr P.end_mem_support
  have hQcard : 3≤Q.card := by
    have hlen : 2≤P.length := by
      by_contra hn
      have hz : P.length≠0 := fun h=>hxy (SimpleGraph.Walk.eq_of_length_eq_zero h)
      have h1 : P.length=1 := by omega
      exact hnAdj (P.adj_of_length_eq_one h1)
    unfold Q
    rw [List.toFinset_card_of_nodup hPath.support_nodup,SimpleGraph.Walk.length_support]
    omega
  have hw₀Q : w₀∉Q := fun h=>hw₀Not (List.mem_toFinset.mp h)
  have hOffQ : Disjoint Off (↑Q:Set V) := Set.disjoint_left.mpr (fun v hv hh=>(Finset.mem_sdiff.mp hv).2 hh)
  let rank : V→Nat := fun v=>P.support.idxOf v
  have hRankInj : Set.InjOn rank (↑Q:Set V) := by
    intro a ha b hb hEq
    change a∈Q at ha
    change b∈Q at hb
    rw [←P.getVert_support_idxOf (List.mem_toFinset.mp ha),←P.getVert_support_idxOf (List.mem_toFinset.mp hb)]
    exact congrArg P.getVert hEq
  have hSupp : SupportedOn H L := marker_support G L x y hxy hx hy
  have hSep := innermost_marker_no_separator G hG hW hcubic hL x y hxy hx hy hP hnAdj
  obtain ⟨ct,s,hct,hs,hsU,hDis,hInj⟩ :=
    three_fan_from_anywhere H L Q t w₀ ht hw₀C hw₀Q hQ hQcard hSupp hSep
  have hD : Function.Injective (rank∘ct) := fun a b e=>hInj (hRankInj (hct a) (hct b) e)
  obtain ⟨mid,lo,hi,hlo,hhi,hloNe,hhiNe⟩ := three_rank_median (rank∘ct) hD
  let b := ct mid
  let a₀ := ct lo
  let c₀ := ct hi
  have hbQ : b∈Q := hct mid
  have ha₀Q : a₀∈Q := hct lo
  have hc₀Q : c₀∈Q := hct hi
  have hlo' : rank a₀<rank b := hlo
  have hhi' : rank b<rank c₀ := hhi
  obtain ⟨w,hwOff,hwb,hAccess⟩ := fan_penultimate_access H Off (↑Q:Set V) hOffQ
    (Finset.mem_sdiff.mpr ⟨hw₀C,hw₀Q⟩) ct s hct hs hsU hDis mid
  have hwC : w∈L := (Finset.mem_sdiff.mp hwOff).1
  have hwQ : w∉Q := (Finset.mem_sdiff.mp hwOff).2
  have hwNot : w∉P.support := fun h=>hwQ (List.mem_toFinset.mpr h)
  obtain ⟨r₀,hr₀,hr₀U⟩ := hAccess lo hloNe
  obtain ⟨r₁,hr₁,hr₁U⟩ := hAccess hi hhiNe
  obtain ⟨ct',s',hct',hs',hsU',hDis',hInj'⟩ :=
    three_fan_from_anywhere H L Q t w ht hwC hwQ hQ hQcard hSupp hSep
  obtain ⟨a,c,hab,hcb,l,r,hTwo,_,_⟩ := force_unit_arm H Off (↑Q:Set V) hOffQ hwOff hbQ hwb
    ct' s' hct' hInj' hs' hsU' hDis'
  obtain ⟨a,c,l,r,hTwo,hla,hbc⟩ := balance_two_arms H Off (↑Q:Set V) rank hOffQ hRankInj
    hbQ ha₀Q hc₀Q hlo' hhi' l r hTwo hab hcb r₀ r₁ hr₀ hr₁ hr₀U hr₁U
  obtain ⟨hl,hr,haQ,hcQ,hac,hlU,hrU,hDis⟩ := hTwo
  have haP : a∈P.support := List.mem_toFinset.mp haQ
  have hbP : b∈P.support := List.mem_toFinset.mp hbQ
  have hcP : c∈P.support := List.mem_toFinset.mp hcQ
  have hwbG : G.Adj w b := by
    rcases hwb with ⟨_,_,h⟩|⟨he,_⟩|⟨he,_⟩
    · exact h
    · exact (hwQ (he.symm ▸ hxQ)).elim
    · exact (hwQ (he.symm ▸ hyQ)).elim
  obtain ⟨lG,hlSup,_,hlG⟩ := marker_arm_to_physical G L Q x y hxy hx hy hxQ hyQ l hl
    (fun v hv hvQ=>(hlU v hv).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 hvQ))
  obtain ⟨rG,hrSup,_,hrG⟩ := marker_arm_to_physical G L Q x y hxy hx hy hxQ hyQ r hr
    (fun v hv hvQ=>(hrU v hv).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 hvQ))
  have hlGQ : ∀v∈lG.support,v∈P.support→v=a := fun v hv hvP=>
    (hlU v (hlSup ▸ hv)).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 (List.mem_toFinset.mpr hvP))
  have hrGQ : ∀v∈rG.support,v∈P.support→v=c := fun v hv hvP=>
    (hrU v (hrSup ▸ hv)).resolve_right (fun h=>(Finset.mem_sdiff.mp h).2 (List.mem_toFinset.mpr hvP))
  obtain ⟨p₁,p₂,p₃,hp₁,hp₂,hp₃,hSum,hs₁,hs₂,hs₃⟩ :=
    three_arm_comparisons G P hPath haP hbP hcP hla hbc hwbG hwNot lG rG hlG hrG hlGQ hrGQ
      (fun v hv hv'=>hDis v (hlSup ▸ hv) (hrSup ▸ hv'))
  have hsC : ∀v,v∈P.support∨v∈lG.support∨v∈rG.support→v∈L := by
    intro v hv
    rcases hv with h|h|h
    · exact hPC v h
    · rcases hlU v (hlSup ▸ h) with e|e
      · exact e.symm ▸ hPC a haP
      · exact (Finset.mem_sdiff.mp e).1
    · rcases hrU v (hrSup ▸ h) with e|e
      · exact e.symm ▸ hPC c hcP
      · exact (Finset.mem_sdiff.mp e).1
  exact ⟨P,p₁,p₂,p₃,hPath,hp₁,hp₂,hp₃,hSum,hPC,
    fun v hv=>hsC v (hs₁ v hv),fun v hv=>hsC v (hs₂ v hv),fun v hv=>hsC v (hs₃ v hv)⟩

#print axioms innermost_signed_three
end VivianPortFlow
