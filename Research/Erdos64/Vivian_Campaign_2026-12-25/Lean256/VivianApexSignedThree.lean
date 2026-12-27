import VivianBalancedArms
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The principal campaign's signed-three theorem for an eligible
3/4-port module. Three genuine same-port-pair comparisons sum to
exactly +2. No chordless-graph or external path theorem is assumed. -/
theorem LinkedModule.apex_signed_three {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤M.ports)
    (z t : V) (hz : z∉M.C) (ht : t∉M.C) (hzt : z≠t) : SignedThree M := by
  classical
  have hports : 3≤(orientedCut G M.C).card := by rw [M.cut_eq];exact hk
  let i : Fin M.ports := ⟨0,by omega⟩
  let j : Fin M.ports := ⟨1,by omega⟩
  have hij : i≠j := by intro h; have := congrArg Fin.val h; simp [i,j] at this
  obtain ⟨P,hP,hPC,w₀,hw₀C,hw₀Not,hw₀Adj⟩ := shortest_port_path_outside_neighbor M hcubic i j hij
  let H := apexGraph G M.C z hz
  let U := insert z M.C
  let Q := insert z P.support.toFinset
  let Off := (↑(U\Q):Set V)
  have hQ : Q⊆U := by
    intro v hv
    rcases Finset.mem_insert.mp hv with rfl|hv
    · exact Finset.mem_insert_self _ _
    · exact Finset.mem_insert_of_mem (hPC v (List.mem_toFinset.mp hv))
  have hzP : z∉P.support := fun h=>hz (hPC z h)
  have hQcard : 3≤Q.card := by
    have hpos : 0<P.length := by
      by_contra hn
      have hn' : P.length=0 := by omega
      exact hij (M.center_inj (SimpleGraph.Walk.eq_of_length_eq_zero hn'))
    unfold Q
    rw [Finset.card_insert_of_notMem (fun h=>hzP (List.mem_toFinset.mp h)),
      List.toFinset_card_of_nodup hP.support_nodup,SimpleGraph.Walk.length_support]
    omega
  have hw₀U : w₀∈U := Finset.mem_insert_of_mem hw₀C
  have hw₀Q : w₀∉Q := fun h=>by
    rcases Finset.mem_insert.mp h with he|he
    · exact hz (he ▸ hw₀C)
    · exact hw₀Not (List.mem_toFinset.mp he)
  have hw₀Off : w₀∈Off := Finset.mem_sdiff.mpr ⟨hw₀U,hw₀Q⟩
  have hOffQ : Disjoint Off (↑Q:Set V) := Set.disjoint_left.mpr (fun v hv hh=>(Finset.mem_sdiff.mp hv).2 hh)
  have hOffC : ∀v∈Off,v∈M.C := by
    intro v hv
    obtain ⟨hvU,hvNot⟩ := Finset.mem_sdiff.mp hv
    exact (Finset.mem_insert.mp hvU).resolve_left (fun h=>hvNot (h.symm ▸ Finset.mem_insert_self _ _))
  let rank : V→Nat := fun v=>if v=z then P.support.length else P.support.idxOf v
  have hQreal : ∀v∈Q,v≠z→v∈P.support := fun v hv hn=>List.mem_toFinset.mp ((Finset.mem_insert.mp hv).resolve_left hn)
  have hRankReal : ∀v∈Q,v≠z→ rank v<P.support.length := by
    intro v hv hn
    simp only [rank,if_neg hn]
    exact List.idxOf_lt_length_of_mem (hQreal _ hv hn)
  have hRankZ : rank z=P.support.length := by simp [rank]
  have hRankInj : Set.InjOn rank (↑Q:Set V) := by
    intro a ha b hb hEq
    by_cases haz : a=z
    · subst a
      by_contra hne
      have h := hRankReal b hb (fun h=>hne h.symm)
      omega
    by_cases hbz : b=z
    · subst b
      have h := hRankReal a ha haz
      omega
    have he : P.support.idxOf a=P.support.idxOf b := by simpa [rank,haz,hbz] using hEq
    rw [←P.getVert_support_idxOf (hQreal a ha haz),←P.getVert_support_idxOf (hQreal b hb hbz),he]
  obtain ⟨ct,s,hct,hs,hsU,hDis,hInj⟩ :=
    apex_fan_from_anywhere G M.eligible hcubic z t hz ht hzt hports w₀ hw₀U hw₀Q hQ hQcard
  have hD : Function.Injective (rank∘ct) := fun a b he=>hInj (hRankInj (hct a) (hct b) he)
  obtain ⟨mid,lo,hi,hlo,hhi,hloNe,hhiNe⟩ := three_rank_median (rank∘ct) hD
  let b := ct mid
  let a₀ := ct lo
  let c₀ := ct hi
  have hbQ : b∈Q := hct mid
  have ha₀Q : a₀∈Q := hct lo
  have hc₀Q : c₀∈Q := hct hi
  have hlo' : rank a₀<rank b := hlo
  have hhi' : rank b<rank c₀ := hhi
  have hbz : b≠z := by
    intro h
    have hcne : c₀≠z := fun he=>by rw [he,h,hRankZ] at hhi';omega
    have hlt := hRankReal c₀ hc₀Q hcne
    rw [h,hRankZ] at hhi'
    omega
  have hbP := hQreal b hbQ hbz
  obtain ⟨w,hwOff,hwb,hAccess⟩ := fan_penultimate_access H Off (↑Q:Set V) hOffQ hw₀Off ct s hct hs hsU hDis mid
  have hwC := hOffC w hwOff
  have hwU : w∈U := (Finset.mem_sdiff.mp hwOff).1
  have hwQ : w∉Q := (Finset.mem_sdiff.mp hwOff).2
  have hwNot : w∉P.support := fun h=>hwQ (Finset.mem_insert_of_mem (List.mem_toFinset.mpr h))
  obtain ⟨r₀,hr₀,hr₀U⟩ := hAccess lo hloNe
  obtain ⟨r₁,hr₁,hr₁U⟩ := hAccess hi hhiNe
  obtain ⟨ct',s',hct',hs',hsU',hDis',hInj'⟩ :=
    apex_fan_from_anywhere G M.eligible hcubic z t hz ht hzt hports w hwU hwQ hQ hQcard
  obtain ⟨a,c,hab,hcb,l,r,hTwo,_,_⟩ := force_unit_arm H Off (↑Q:Set V) hOffQ hwOff hbQ hwb
    ct' s' hct' hInj' hs' hsU' hDis'
  obtain ⟨a,c,l,r,hTwo,hla,hbc⟩ := balance_two_arms H Off (↑Q:Set V) rank hOffQ hRankInj
    hbQ ha₀Q hc₀Q hlo' hhi' l r hTwo hab hcb r₀ r₁ hr₀ hr₁ hr₀U hr₁U
  obtain ⟨hl,hr,haQ,hcQ,hac,hlU,hrU,hDis⟩ := hTwo
  have haz : a≠z := fun h=>by
    rw [h,hRankZ] at hla
    have h := hRankReal b hbQ hbz
    omega
  have haP := hQreal a haQ haz
  have haC := hPC a haP
  have hbC := hPC b hbP
  have habRank : P.support.idxOf a<P.support.idxOf b := by simpa [rank,haz,hbz] using hla
  have hwbG := (apex_adj_center G M.C z hz hwC hbC).mp hwb
  have hlC : ∀v∈l.support,v∈M.C := by
    intro v hv
    rcases hlU v hv with rfl|h
    · exact haC
    · exact hOffC v h
  obtain ⟨lG,hlSup,_,hlG⟩ := apex_lift_real_walk G M.C z hz l hlC
  have hlGC : ∀v∈lG.support,v∈M.C := fun v hv=>hlC _ (hlSup ▸ hv)
  have hlGQ : ∀v∈lG.support,v∈P.support→v=a := by
    intro v hv hP'
    rcases hlU v (hlSup ▸ hv) with e|h
    · exact e
    · exact ((Finset.mem_sdiff.mp h).2 (Finset.mem_insert_of_mem (List.mem_toFinset.mpr hP'))).elim
  by_cases hcz : c=z
  · subst c
    have hrC : ∀v∈r.support,v≠z→v∈M.C := fun v hv hn=>hOffC v ((hrU v hv).resolve_left hn)
    obtain ⟨q,hqPort,tG,htG,htSup⟩ := apex_arm_to_physical_port G M.C z hz r hr hwC hrC
    have htGC : ∀v∈tG.support,v∈M.C := fun v hv=>(htSup v hv).1
    have htGQ : ∀v∈tG.support,v∉P.support := by
      intro v hv hp'
      rcases hrU v (htSup v hv).2 with e|h
      · exact hz (e ▸ hPC v hp')
      · exact (Finset.mem_sdiff.mp h).2 (Finset.mem_insert_of_mem (List.mem_toFinset.mpr hp'))
    have hDG : ∀v∈tG.support,v∈lG.support→v=w := fun v hv ht=>hDis v (hlSup ▸ ht) (htSup v hv).2
    obtain ⟨k,hkq⟩ := portSet_exists_index M hqPort
    have hki : k≠i := fun h=>htGQ q tG.start_mem_support (by rw [←hkq,h];exact P.start_mem_support)
    have hRevB : b∈P.reverse.support := by simpa using hbP
    have hRevA : a∈P.reverse.support := by simpa using haP
    have hrevRank : P.reverse.support.idxOf b<P.reverse.support.idxOf a := by
      rw [reverse_idxOf_path G P hP hbP,reverse_idxOf_path G P hP haP]
      have h := P.length_takeUntil_le_length hbP
      rw [SimpleGraph.Walk.length_takeUntil] at h
      omega
    have hPRC : ∀v∈P.reverse.support,v∈M.C := by intro v hv;exact hPC v (by simpa using hv)
    have hRevNot : w∉P.reverse.support := by simpa using hwNot
    let tG' := tG.copy hkq.symm rfl
    -- copy from q to M.center k using q = M.center k
    have htG'P : tG'.IsPath := by simpa [tG'] using htG
    have htG'C : ∀v∈tG'.support,v∈M.C := by simpa [tG'] using htGC
    have htG'Q : ∀v∈tG'.support,v∉P.reverse.support := by
      intro v hv hu;exact htGQ v (by simpa [tG'] using hv) (by simpa using hu)
    have htD : ∀v∈tG'.support,v∈lG.support→v=w := by simpa [tG'] using hDG
    exact signed_three_from_apex_arm M j i k hij.symm hki P.reverse hP.reverse hPRC
      hRevB hRevA hrevRank hwbG hRevNot lG (hlG hl) hlGC tG' htG'P htG'C
      (fun v hv hQ=>hlGQ v hv (by simpa using hQ)) htG'Q htD
  · have hcP := hQreal c hcQ hcz
    have hbcRank : P.support.idxOf b<P.support.idxOf c := by simpa [rank,hbz,hcz] using hbc
    have hrC : ∀v∈r.support,v∈M.C := by
      intro v hv
      rcases hrU v hv with rfl|h
      · exact hPC _ hcP
      · exact hOffC v h
    obtain ⟨rG,hrSup,_,hrG⟩ := apex_lift_real_walk G M.C z hz r hrC
    have hrGC : ∀v∈rG.support,v∈M.C := fun v hv=>hrC _ (hrSup ▸ hv)
    have hrGQ : ∀v∈rG.support,v∈P.support→v=c := by
      intro v hv hP'
      rcases hrU v (hrSup ▸ hv) with e|h
      · exact e
      · exact ((Finset.mem_sdiff.mp h).2 (Finset.mem_insert_of_mem (List.mem_toFinset.mpr hP'))).elim
    exact signed_three_from_real_arms M i j hij P hP hPC haP hbP hcP habRank hbcRank hwbG hwNot
      lG rG (hlG hl) (hrG hr) hlGC hrGC hlGQ hrGQ (fun v hv hv'=>hDis v (hlSup ▸ hv) (hrSup ▸ hv'))

#print axioms LinkedModule.apex_signed_three
end VivianPortFlow
