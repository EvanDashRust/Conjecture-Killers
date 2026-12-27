import VivianTwoPortLink
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Attach a pair of disjoint stems to any actual inner path. The
added length is constant, and simplicity is preserved. -/
theorem attach_nested_stems (G : SimpleGraph V) {C L : Finset V}
    {a b u v : V} (p : G.Walk a u) (q : G.Walk b v) (s : G.Walk u v)
    (hp : p.IsPath) (hq : q.IsPath) (hs : s.IsPath)
    (hpC : ∀w∈p.support,w∈C) (hqC : ∀w∈q.support,w∈C) (hLC : L⊆C)
    (hsL : ∀w∈s.support,w∈L)
    (hpL : ∀w∈p.support,w∈L→w=u) (hqL : ∀w∈q.support,w∈L→w=v)
    (hdis : ∀w∈p.support,w∉q.support) :
    ∃r : G.Walk a b,r.IsPath∧(∀w∈r.support,w∈C)∧r.length=p.length+s.length+q.length := by
  let r₀ := p.append s
  have hr₀ : r₀.IsPath := Erdos64VivianAssembly.isPath_append_of_disj hp hs
    (fun w hw hw'=>hpL w hw (hsL w hw'))
  let r := r₀.append q.reverse
  have hr : r.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hr₀ hq.reverse
    intro w hw hw'
    rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hw'
    rcases walk_support_append_mem p s hw with he|he
    · exact (hdis w he hw').elim
    · exact hqL w hw' (hsL w he)
  refine ⟨r,hr,?_,by simp [r,r₀]⟩
  intro w hw
  rcases walk_support_append_mem r₀ q.reverse hw with h|h
  · rcases walk_support_append_mem p s h with h|h
    · exact hpC w h
    · exact hLC (hsL w h)
  · exact hqC w (by simpa using h)

/-- Full signed-three theorem for any eligible linked two-port
module in a two-edge-connected cubic host. -/
theorem LinkedModule.two_port_signed_three {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (h2 : M.ports=2) (z t : V) (hz : z∉M.C) (ht : t∉M.C) (hzt : z≠t) :
    SignedThree M := by
  classical
  obtain ⟨L,hLC,hL⟩ := innermost_two_shore_exists M h2
  have hLsize := (innermost_two_ports G hG hW hcubic hL).1
  obtain ⟨a,b,u,v,p,q,ha,hb,hab,hu,hv,huv,hp,hq,hpC,hqC,hpL,hqL,hdis⟩ :=
    nested_two_shore_stems G hG hW hcubic M.eligible (M.cut_eq.trans h2) hLC (by omega) z t hz ht hzt
  have he := two_shore_is_eligible G hG hW hL.1 hL.2.1
  have hpc : (portSet G L).card=2 := (eligible_port_card G he hcubic).trans hL.2.1
  have hPair : portSet G L={u,v} := by
    symm
    apply Finset.eq_of_subset_of_card_le
    · intro w hw; simp only [Finset.mem_insert,Finset.mem_singleton] at hw; rcases hw with rfl|rfl <;> assumption
    · rw [Finset.card_pair huv,hpc]
  have huL := port_set_subset G L hu
  have hvL := port_set_subset G L hv
  obtain ⟨P,p₁,p₂,p₃,hP,h₁,h₂,h₃,hSum,hPL,h₁L,h₂L,h₃L⟩ :=
    innermost_signed_three G hG hW hcubic hL u v z huv huL hvL hPair (fun h=>hz (hLC h))
  obtain ⟨i,hi⟩ := portSet_exists_index M ha
  obtain ⟨j,hj⟩ := portSet_exists_index M hb
  have hij : i≠j := fun e=>hab (hi.symm.trans (e ▸ hj))
  have hbuild : ∀s : G.Walk u v,s.IsPath→(∀w∈s.support,w∈L)→
    ∃r : G.Walk (M.center i) (M.center j),r.IsPath∧(∀w∈r.support,w∈M.C)∧
      r.length=p.length+s.length+q.length := by
    intro s hs hsL
    obtain ⟨r,hr,hrC,hrlen⟩ := attach_nested_stems G p q s hp hq hs hpC hqC hLC hsL hpL hqL hdis
    exact ⟨r.copy hi.symm hj.symm,by simpa using hr,by simpa using hrC,by simpa using hrlen⟩
  obtain ⟨R,hR,hRC,hRlen⟩ := hbuild P hP hPL
  obtain ⟨R₁,hR₁,hR₁C,hR₁len⟩ := hbuild p₁ h₁ h₁L
  obtain ⟨R₂,hR₂,hR₂C,hR₂len⟩ := hbuild p₂ h₂ h₂L
  obtain ⟨R₃,hR₃,hR₃C,hR₃len⟩ := hbuild p₃ h₃ h₃L
  refine ⟨⟨i,j,hij,R,R₁,hR,hR₁,hRC,hR₁C⟩,
    ⟨i,j,hij,R,R₂,hR,hR₂,hRC,hR₂C⟩,⟨i,j,hij,R₃,R,hR₃,hR,hR₃C,hRC⟩,?_⟩
  change ((R₁.length:Int)-(R.length:Int))+((R₂.length:Int)-(R.length:Int))+
      ((R.length:Int)-(R₃.length:Int))=2
  omega

/-- Every eligible linked module in the bank has the exact signed
three certificate, covering all two, three and four port cases. -/
theorem LinkedModule.full_signed_three {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) (hcubic : ∀v,G.degree v=3)
    (z t : V) (hz : z∉M.C) (ht : t∉M.C) (hzt : z≠t) :
    SignedThree M := by
  by_cases h : M.ports=2
  · exact M.two_port_signed_three hG hW hcubic h z t hz ht hzt
  · exact M.apex_signed_three hcubic (by have := M.ports_low;omega) z t hz ht hzt

#print axioms attach_nested_stems
#print axioms LinkedModule.two_port_signed_three
#print axioms LinkedModule.full_signed_three
end VivianPortFlow
