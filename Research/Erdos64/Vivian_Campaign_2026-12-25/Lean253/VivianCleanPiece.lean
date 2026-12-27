import VivianLabelStems
import VivianReservoirLoss
namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

lemma cubic_center_induced_path_or_four_cycle (G : SimpleGraph V) (b : V)
    (hd : G.degree b=3) :
    HasSimpleCycleOfLen G 4 ∨ ∃ a c, a≠b ∧ b≠c ∧ a≠c ∧ G.Adj a b ∧ G.Adj b c ∧ ¬G.Adj a c := by
  classical
  obtain ⟨x,y,z,hxy,hxz,hyz,hN⟩ := Finset.card_eq_three.mp (show (G.neighborFinset b).card=3 by rw [SimpleGraph.card_neighborFinset_eq_degree,hd])
  have hx : G.Adj b x := (SimpleGraph.mem_neighborFinset G b x).mp (by rw [hN];simp)
  have hy : G.Adj b y := (SimpleGraph.mem_neighborFinset G b y).mp (by rw [hN];simp)
  have hz : G.Adj b z := (SimpleGraph.mem_neighborFinset G b z).mp (by rw [hN];simp)
  by_cases h1 : G.Adj x y
  · by_cases h2 : G.Adj y z
    · let p : G.Walk b b := .cons hx (.cons h1 (.cons h2 (.cons (G.symm.1 _ _ hz) .nil)))
      have hxb := G.ne_of_adj hx
      have hyb := G.ne_of_adj hy
      have hzb := G.ne_of_adj hz
      exact Or.inl ⟨b,p,isCycle_of_support_tail_nodup (by simp [p])
        (by simp [p,hxy,hxz,hyz,hxb.symm,hyb.symm,hzb.symm]),by simp [p]⟩
    · exact Or.inr ⟨y,z,(G.ne_of_adj hy).symm,G.ne_of_adj hz,hyz,G.symm.1 _ _ hy,hz,h2⟩
  · exact Or.inr ⟨x,y,(G.ne_of_adj hx).symm,G.ne_of_adj hy,hxy,G.symm.1 _ _ hx,hy,h1⟩

lemma lift_physical_walk (G : SimpleGraph V) (W : Finset V) {u v : V}
    (p : G.Walk u v) (h : ∀z∈p.support,z∈W) :
    ∃ q : (subG G W).Walk u v, q.support=p.support ∧ q.length=p.length ∧ (p.IsPath→q.IsPath) := by
  induction p with
  | nil => exact ⟨.nil,rfl,rfl,fun _=>SimpleGraph.Walk.IsPath.nil⟩
  | @cons a b c hab rest ih =>
    have haW : a∈W := h _ List.mem_cons_self
    have hbW : b∈W := h _ (List.mem_cons_of_mem _ rest.start_mem_support)
    obtain ⟨q,hs,hl,hp⟩ := ih (fun z hz=>h z (List.mem_cons_of_mem _ hz))
    have habW : (subG G W).Adj a b := ⟨haW,hbW,hab⟩
    refine ⟨.cons habW q,by simp [hs],by simp [hl],?_⟩
    intro hh
    apply SimpleGraph.Walk.IsPath.mk'
    rw [SimpleGraph.Walk.support_cons,hs]
    exact hh.support_nodup

/-- Build a genuine length-switch Piece from an actual clean cubic ball,
or exhibit a small cyclic physical shore through its center. -/
theorem clean_center_piece_or_shore (G : SimpleGraph V) {W X R : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX_room : (X.card:ℝ)+(3*(D W.card:ℝ)+100)≤(L W.card:ℝ)^40)
    (hBudget : 5*augmentationBudget W.card+4*H W.card+2*(H W.card+1)+20≤D W.card)
    (hP : ((RS.allVerts∪X).card:ℝ) ≤ (L W.card:ℝ)^150)
    (hR : R⊆pruneE G W (RS.allVerts∪X))
    (hExp : ∀A⊆R,s₀≤A.card→A.card≤M W.card→K<(extN G R A).card)
    (tgt : Fin 5→Fin (tRes W.card)) (htgt : Function.Injective tgt)
    (b : V) (hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+1)→v∈R∧G.degree v=3)
    (hNo4 : ¬ HasSimpleCycleOfLen G 4) :
    SmallCyclicShore G {b} ∨
      ∃ P : Erdos64VivianAssembly.Piece G W RS,Disjoint P.thinVerts X ∧
      (∀i : Fin 5,∃j : Fin 5,P.resIdx i=tgt j) := by
  classical
  have hb := hball b ⟨.nil,by simp⟩
  obtain ⟨a,c,hab,hbc,hac,heab,hebc,hnac⟩ :=
    (cubic_center_induced_path_or_four_cycle G b hb.2).resolve_left hNo4
  have ha := hball a ⟨.cons (G.symm.1 _ _ heab) .nil,by simp⟩
  have hc := hball c ⟨.cons hebc .nil,by simp⟩
  have hX : (X.card:ℝ)≤(L W.card:ℝ)^40 := by
    have h : 0≤3*(D W.card:ℝ)+100 := by positivity
    linarith
  have ht : 5<tRes W.card := by
    have h := hOk.res_count_ok
    have hL : 1≤L W.card := by have := hOk.L_ge;omega
    have hp : 1≤L W.card^20 := Nat.one_le_pow _ _ (by omega)
    omega
  have hcard : (Finset.univ.image tgt).card=5 := by rw [Finset.card_image_of_injective _ htgt,Finset.card_univ,Fintype.card_fin]
  obtain ⟨spare,_,hsp⟩ := Finset.exists_mem_notMem_of_card_lt_card (s:=Finset.univ.image tgt) (t:=Finset.univ)
    (by rw [hcard,Finset.card_univ,Fintype.card_fin];exact ht)
  have hspare : ∀i,spare≠tgt i := fun i he=>hsp (Finset.mem_image.mpr ⟨i,Finset.mem_univ _,he.symm⟩)
  rcases reservoir_clean_path_stems G hW hOk RS hX hP hR hExp tgt htgt spare hspare
    a b c hab hbc hac heab hebc hnac hball with hshore|⟨center,e,perm,tp,stems,heI,heB,_,hcent,htp,hp,hl,hi,hdisj,hsum⟩
  · obtain ⟨K,hK,hsize,hcut,hcyc⟩ := hshore
    exact Or.inl ⟨K,(by intro v hv;exact hK (by simp [Finset.mem_singleton.mp hv])),hsize,hcut,hcyc⟩
  · obtain ⟨ρ,h0,h1,h2,h3,h4⟩ := cubic_exit_center_permutation G a b c
      hab hbc hac heab hebc hnac ha.2 hb.2 hc.2 center e heI heB hcent
    have hRsub : R⊆W\(RS.allVerts∪X) := hR.trans (pruneE_spec G W _ hW hOk hP).1
    have hcentR : ∀i,center i∈R := by
      intro i
      have h := (hcent i).1
      simp only [Finset.mem_insert,Finset.mem_singleton] at h
      rcases h with h|h|h
      · exact h.symm ▸ ha.1
      · exact h.symm ▸ hb.1
      · exact h.symm ▸ hc.1
    have hsuppW : ∀i w,w∈(stems i).support→w∈W := by
      intro i w hw
      by_cases hcent' : w=center i
      · exact hcent'.symm ▸ (Finset.mem_sdiff.mp (hRsub (hcentR i))).1
      by_cases htp' : w=tp i
      · exact htp'.symm ▸ (RS.res (tgt (perm i))).verts_sub_W (htp i)
      · exact (Finset.mem_sdiff.mp (hi i w hw hcent' htp')).1
    have hLift : ∀i,∃ q : (subG G W).Walk (center i) (tp i),
        q.support=(stems i).support ∧ q.length=(stems i).length ∧ q.IsPath := by
      intro i
      obtain ⟨q,hs,hl,hq⟩ := lift_physical_walk G W (stems i) (hsuppW i)
      exact ⟨q,hs,hl,hq (hp i)⟩
    choose q hqS hqL hqP using hLift
    let LT : Erdos64VivianAssembly.StemCenters G R :=
      ⟨a,b,c,ha.1,hb.1,hc.1,hab,hbc,hac,heab,hebc,center∘ρ,h0,h1,h2,h3,h4⟩
    have hthin : ∀i w,w∈(q i).support→w≠tp i→w∉X∧w∉RS.allVerts := by
      intro i w hw hn
      by_cases he : w=center i
      · have h := (Finset.mem_sdiff.mp (hRsub (hcentR i))).2
        simpa [he,Finset.mem_union,not_or,and_comm] using h
      · rw [hqS] at hw
        have h := (Finset.mem_sdiff.mp (hi i w hw he hn)).2
        simp only [Finset.mem_union,not_or] at h
        exact h.1
    have hsumq : (∑i : Fin 5,(q (ρ i)).length)≤5*augmentationBudget W.card := by
      simp only [hqL]
      rw [Equiv.sum_comp ρ (fun i=>(stems i).length)]
      exact hsum
    apply Or.inr
    apply Erdos64VivianAssembly.piece_from_five_stems G hW hOk RS hX_room hBudget tgt htgt LT hRsub
      (ρ.trans perm) (tp∘ρ) (fun i=>q (ρ i)) (fun i=>htp (ρ i)) (fun i=>hqP (ρ i))
      (fun i=>hthin (ρ i)) ?_ hsumq
    intro i j hij w hwi hwj
    exact hdisj (ρ i) (ρ j) (fun h=>hij (ρ.injective h)) w (by simpa only [hqS] using hwi) (by simpa only [hqS] using hwj)

#print axioms clean_center_piece_or_shore
end Erdos64Vivian
