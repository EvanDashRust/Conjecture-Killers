import VivianTerminalAttachment
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Two attached routes may meet only at a common endpoint, because
their thin sets are disjoint and the only shared reservoir labels
are the designated two terminals, met at singleton points. -/
theorem ProtectedFamily.shared_endpoint {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P Q : ProtectedFamily RS)
    (hl : P.left=Q.left) (hr : P.right=Q.right)
    (ht : Disjoint P.thin Q.thin)
    (hused : ∀i∈P.used,i∈Q.used→i=P.left∨i=P.right)
    {w : V} (hp : w∈P.carrier) (hq : w∈Q.carrier) :
    (w=P.leftPt∧w=Q.leftPt)∨(w=P.rightPt∧w=Q.rightPt) := by
  rcases P.carrier_sub w hp with h|⟨i,hi,hw⟩
  · rcases Q.carrier_sub w hq with h'|⟨j,hj,hw'⟩
    · exact (Finset.disjoint_left.mp ht h h').elim
    · exact (Finset.disjoint_left.mp P.thin_no_res h (reservoir_vertex_in_all RS j hw')).elim
  · rcases Q.carrier_sub w hq with h'|⟨j,hj,hw'⟩
    · exact (Finset.disjoint_left.mp Q.thin_no_res h' (reservoir_vertex_in_all RS i hw)).elim
    · by_cases e : i=j
      · subst j
        rcases hused i hi hj with e|e
        · subst i
          exact Or.inl ⟨P.left_only w hp hw,Q.left_only w hq (hl ▸ hw)⟩
        · subst i
          exact Or.inr ⟨P.right_only w hp hw,Q.right_only w hq (hr ▸ hw)⟩
      · exact (Finset.disjoint_left.mp (RS.disjoint i j e) hw hw').elim

/-- Join two actual route paths through the two common terminal
reservoirs. Even if one or both pairs of endpoints coincide,
the two halves form a simple cycle whenever the total length ≥3. -/
theorem two_terminal_cycle {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P Q : ProtectedFamily RS)
    (hl : P.left=Q.left) (hr : P.right=Q.right)
    (ht : Disjoint P.thin Q.thin)
    (hused : ∀i∈P.used,i∈Q.used→i=P.left∨i=P.right)
    (p : G.Walk P.leftPt P.rightPt) (q : G.Walk Q.leftPt Q.rightPt)
    (hp : p.IsPath) (hq : q.IsPath)
    (hpc : ∀w∈p.support,w∈P.carrier) (hqc : ∀w∈q.support,w∈Q.carrier)
    (tL : G.Walk P.leftPt Q.leftPt) (tR : G.Walk P.rightPt Q.rightPt)
    (hL : tL.IsPath) (hR : tR.IsPath)
    (hLc : ∀w∈tL.support,w∈(RS.res P.left).verts)
    (hRc : ∀w∈tR.support,w∈(RS.res P.right).verts)
    (hlen : 3≤p.length+tR.length+q.length+tL.length) :
    HasSimpleCycleOfLen G (p.length+tR.length+q.length+tL.length) := by
  let A := p.append tR
  let B := q.reverse.append tL.reverse
  have hA : A.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hp hR
    intro w hw hw'
    exact P.right_only w (hpc w hw) (hRc w hw')
  have hB : B.IsPath := by
    apply Erdos64VivianAssembly.isPath_append_of_disj hq.reverse hL.reverse
    intro w hw hw'
    have hwq : w∈q.support := by simpa using hw
    have hwt : w∈tL.support := by simpa using hw'
    exact Q.left_only w (hqc w hwq) (hl ▸ hLc w hwt)
  have hdis : ∀w∈A.support,w∈B.support→w=P.leftPt∨w=Q.rightPt := by
    intro w hw hw'
    rcases walk_support_append_mem p tR hw with h|h <;>
      rcases walk_support_append_mem q.reverse tL.reverse hw' with h'|h'
    · have h'q : w∈q.support := by simpa using h'
      rcases P.shared_endpoint Q hl hr ht hused (hpc w h) (hqc w h'q) with ⟨h1,h2⟩|⟨h1,h2⟩
      · exact Or.inl h1
      · exact Or.inr h2
    · exact Or.inl (P.left_only w (hpc w h) (hLc w (by simpa using h')))
    · exact Or.inr (Q.right_only w (hqc w (by simpa using h')) (hr ▸ hRc w h))
    · exact (Finset.disjoint_left.mp (RS.disjoint _ _ P.ne) (hLc w (by simpa using h')) (hRc w h)).elim
  have hsum : A.length+B.length=p.length+tR.length+q.length+tL.length := by
    simp [A,B];omega
  refine ⟨P.leftPt,A.append B,Erdos64VivianAssembly.isCycle_append_of_disj hA hB (by omega) hdis,?_⟩
  rw [SimpleGraph.Walk.length_append,hsum]

def ProtectedFamily.parityColor {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : ProtectedFamily RS) : Nat :=
  (P.base+(RS.res P.left).depth P.leftPt+(RS.res P.right).depth P.rightPt)%2

theorem three_binary_colors (c : Fin 3→Nat) (hc : ∀i,c i<2) :
    ∃i j : Fin 3,i≠j∧c i=c j := by
  by_cases h : c 0=c 1
  · exact ⟨0,1,by decide,h⟩
  by_cases h' : c 0=c 2
  · exact ⟨0,2,by decide,h'⟩
  refine ⟨1,2,by decide,?_⟩
  have h0 := hc 0
  have h1 := hc 1
  have h2 := hc 2
  omega

/-- With two same-color routes, the physical terminal tree paths
have exactly the parity needed to close an even cycle. -/
theorem same_color_exact_cycle {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P Q : ProtectedFamily RS)
    (hl : P.left=Q.left) (hr : P.right=Q.right)
    (ht : Disjoint P.thin Q.thin)
    (hused : ∀i∈P.used,i∈Q.used→i=P.left∨i=P.right)
    (hcolor : P.parityColor=Q.parityColor)
    (target : Nat) (heven : Even target) (h3 : 3≤target)
    (hlo : P.base+Q.base+4*H W.card≤target)
    (hhi : target≤P.base+Q.base+2*P.span) :
    HasSimpleCycleOfLen G target := by
  have hQl : Q.leftPt∈(RS.res P.left).verts := hl.symm ▸ Q.left_mem
  have hQr : Q.rightPt∈(RS.res P.right).verts := hr.symm ▸ Q.right_mem
  obtain ⟨tL,hL,hLlen,hLe⟩ := (RS.res P.left).treePath P.leftPt P.left_mem Q.leftPt hQl
  obtain ⟨tR,hR,hRlen,hRe⟩ := (RS.res P.right).treePath P.rightPt P.right_mem Q.rightPt hQr
  let lG := tL.mapLe (subG_le G (RS.res P.left).verts)
  let rG := tR.mapLe (subG_le G (RS.res P.right).verts)
  have hlG : lG.IsPath := hL.mapLe _
  have hrG : rG.IsPath := hR.mapLe _
  have hlS : ∀w∈lG.support,w∈(RS.res P.left).verts := by
    intro w hw
    exact walk_support_subset_of_subG tL P.left_mem w (by simpa only [lG,walk_support_mapLe] using hw)
  have hrS : ∀w∈rG.support,w∈(RS.res P.right).verts := by
    intro w hw
    exact walk_support_subset_of_subG tR P.right_mem w (by simpa only [rG,walk_support_mapLe] using hw)
  let base := P.base+tR.length+Q.base+tL.length
  have hbaseL : base≤target := by unfold base;omega
  have hbaseH : target≤base+2*P.span := by unfold base;omega
  have hpar : Even base := by
    unfold ProtectedFamily.parityColor at hcolor
    rw [←hl,←hr] at hcolor
    rcases hLe with ⟨a,ha⟩
    rcases hRe with ⟨b,hb⟩
    rw [Nat.even_iff]
    unfold base
    omega
  let k := (target-base)/2
  have hk : k≤P.span := by unfold k;omega
  have hlen : base+2*k=target := by
    rcases heven with ⟨a,ha⟩
    rcases hpar with ⟨b,hb⟩
    unfold k
    omega
  obtain ⟨p,hp,hplen,hpc⟩ := P.family k hk
  obtain ⟨q,hq,hqlen,hqc⟩ := Q.family 0 (Nat.zero_le _)
  have heq : p.length+rG.length+q.length+lG.length=target := by
    simp only [rG,lG,SimpleGraph.Walk.length_mapLe,hplen,hqlen]
    unfold base at hlen
    omega
  have hcycle := two_terminal_cycle P Q hl hr ht hused p q hp hq hpc hqc lG rG hlG hrG hlS hrS (by omega)
  exact heq ▸ hcycle

#print axioms ProtectedFamily.shared_endpoint
#print axioms two_terminal_cycle
#print axioms three_binary_colors
#print axioms same_color_exact_cycle
end VivianPortFlow
