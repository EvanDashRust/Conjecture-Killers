import VivianFanAccess
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

lemma TwoArms.swap {G : SimpleGraph V} {U Q : Set V} {w a b : V}
    {p : G.Walk w a} {q : G.Walk w b}
    (h : TwoArms G U Q w a b p q) : TwoArms G U Q w b a q p := by
  obtain ⟨hp,hq,ha,hb,hab,hpU,hqU,hDis⟩ := h
  exact ⟨hq,hp,hb,ha,hab.symm,hqU,hpU,fun v hvq hvp=>hDis v hvp hvq⟩

/-- Select one arm ending before b and one after b. If both initial
contacts are on the same side, an off-target access path to a contact
on the opposite side reroutes exactly one of them. -/
theorem balance_two_arms (G : SimpleGraph V) (U Q : Set V) (rank : V→Nat)
    (hUQ : Disjoint U Q) (hRank : Set.InjOn rank Q)
    {w b a c a₀ c₀ : V}
    (hb : b∈Q) (ha₀ : a₀∈Q) (hc₀ : c₀∈Q)
    (hlo : rank a₀<rank b) (hhi : rank b<rank c₀)
    (p : G.Walk w a) (q : G.Walk w c)
    (h : TwoArms G U Q w a c p q) (hab : a≠b) (hcb : c≠b)
    (r₀ : G.Walk a₀ w) (r₁ : G.Walk c₀ w) (hr₀ : r₀.IsPath) (hr₁ : r₁.IsPath)
    (hr₀U : ∀v∈r₀.support,v=a₀∨v∈U) (hr₁U : ∀v∈r₁.support,v=c₀∨v∈U) :
    ∃ a' c',∃p' : G.Walk w a',∃q' : G.Walk w c',
      TwoArms G U Q w a' c' p' q' ∧ rank a'<rank b ∧ rank b<rank c' := by
  have haQ := h.2.2.1
  have hcQ := h.2.2.2.1
  have habR : rank a≠rank b := fun h=>hab (hRank haQ hb h)
  have hcbR : rank c≠rank b := fun h=>hcb (hRank hcQ hb h)
  by_cases hal : rank a<rank b
  · by_cases hcl : rank c<rank b
    · have hca : c₀≠a := fun h=>by rw [h] at hhi;omega
      have hcc : c₀≠c := fun h=>by rw [h] at hhi;omega
      rcases reroute_two_arms G U Q w a c c₀ hUQ hc₀ hca hcc p q h r₁ hr₁ hr₁U with ⟨s,hs⟩|⟨s,hs⟩
      · exact ⟨c,c₀,q,s,hs.swap,hcl,hhi⟩
      · exact ⟨a,c₀,p,s,hs,hal,hhi⟩
    · exact ⟨a,c,p,q,h,hal,by omega⟩
  · by_cases hcl : rank c<rank b
    · exact ⟨c,a,q,p,h.swap,hcl,by omega⟩
    · have haa : a₀≠a := fun h=>by rw [h] at hlo;omega
      have hac : a₀≠c := fun h=>by rw [h] at hlo;omega
      rcases reroute_two_arms G U Q w a c a₀ hUQ ha₀ haa hac p q h r₀ hr₀ hr₀U with ⟨s,hs⟩|⟨s,hs⟩
      · exact ⟨a₀,c,s,q,hs,hlo,by omega⟩
      · exact ⟨a₀,a,s,p,hs.swap,hlo,by omega⟩

/-- Median index of three distinct ranks, with a lower and upper
index. The selected indices are explicitly distinct. -/
theorem three_rank_median (d : Fin 3→Nat) (hd : Function.Injective d) :
    ∃ i j k : Fin 3,d j<d i∧d i<d k∧j≠i∧k≠i := by
  have h01 : d 0≠d 1 := fun e=>(by decide : (0:Fin 3)≠1) (hd e)
  have h02 : d 0≠d 2 := fun e=>(by decide : (0:Fin 3)≠2) (hd e)
  have h12 : d 1≠d 2 := fun e=>(by decide : (1:Fin 3)≠2) (hd e)
  by_cases a : d 0<d 1
  · by_cases b : d 1<d 2
    · exact ⟨1,0,2,a,b,by decide,by decide⟩
    · by_cases c : d 0<d 2
      · exact ⟨2,0,1,c,by omega,by decide,by decide⟩
      · exact ⟨0,2,1,by omega,a,by decide,by decide⟩
  · by_cases b : d 0<d 2
    · exact ⟨0,1,2,by omega,b,by decide,by decide⟩
    · by_cases c : d 1<d 2
      · exact ⟨2,1,0,c,by omega,by decide,by decide⟩
      · exact ⟨1,2,0,by omega,by omega,by decide,by decide⟩

/-- A shortest actual path inside a connected module between two
distinct ports, and a real neighbor of the first port outside that
path. This uses the shortest-path property, not an induced-cycle
assumption. -/
theorem shortest_port_path_outside_neighbor {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (i j : Fin M.ports) (hij : i≠j) :
    ∃ P : G.Walk (M.center i) (M.center j), P.IsPath ∧
      (∀v∈P.support,v∈M.C)∧
      ∃ w∈M.C,w∉P.support∧G.Adj (M.center i) w := by
  classical
  have hiC : M.center i∈M.C := (mem_orientedCut.mp (M.edge i)).1
  have hjC : M.center j∈M.C := (mem_orientedCut.mp (M.edge j)).1
  let H := G.induce (↑M.C : Set V)
  letI : DecidableEq ↥(↑M.C : Set V) := Classical.decEq _
  letI : BEq ↥(↑M.C : Set V) := instBEqOfDecidableEq
  let a : ↥(↑M.C : Set V) := ⟨M.center i,hiC⟩
  let b : ↥(↑M.C : Set V) := ⟨M.center j,hjC⟩
  have hab : a≠b := fun h=>hij (M.center_inj (congrArg Subtype.val h))
  obtain ⟨root,hroot⟩ := M.eligible.1.2.2.2.1
  have hconn := rootedConnected_induce_connected G hroot
  obtain ⟨p,hpLen⟩ := (hconn a b).exists_walk_length_eq_dist
  have hp : p.IsPath := p.isPath_of_length_eq_dist hpLen
  let f : H→g G := ⟨Subtype.val,fun h=>h⟩
  have hf : Function.Injective f := Subtype.val_injective
  let P := p.map f
  have hP : P.IsPath := hp.map hf
  have hPC : ∀v∈P.support,v∈M.C := by
    intro v hv
    rw [SimpleGraph.Walk.support_map] at hv
    obtain ⟨u,_,rfl⟩ := List.mem_map.mp hv
    exact u.property
  have hn : ¬p.Nil := SimpleGraph.Walk.not_nil_of_ne hab
  have hsAdj := p.adj_snd hn
  have hdeg : 2≤degIn G M.C (M.center i) := eligible_min_internal_degree_two G M.eligible hcubic _ hiC
  have hfilter : 1<(M.C.filter (fun u=>G.Adj (M.center i) u)).card := by
    change 2≤(M.C.filter (fun u=>G.Adj (M.center i) u)).card at hdeg
    omega
  obtain ⟨w,hw,hwne⟩ := Finset.exists_mem_ne hfilter p.snd.val
  obtain ⟨hwC,hwAdj⟩ := Finset.mem_filter.mp hw
  refine ⟨P,hP,hPC,w,hwC,?_,hwAdj⟩
  intro hwP
  rw [SimpleGraph.Walk.support_map] at hwP
  obtain ⟨w',hw'p,he⟩ := List.mem_map.mp hwP
  change w'.val=w at he
  have hw'a : H.Adj a w' := by change G.Adj (M.center i) w'.val;rw [he];exact hwAdj
  have hne' : w'≠p.snd := fun h=>hwne (he.symm.trans (congrArg Subtype.val h))
  let r := p.dropUntil w' hw'p
  let p' : H.Walk a b := .cons hw'a r
  have hshort := H.dist_le p'
  rw [←hpLen] at hshort
  have hidx1 : 1<List.idxOf w' p.support := by
    by_contra h
    have hcases : List.idxOf w' p.support=0∨List.idxOf w' p.support=1 := by omega
    have hg : p.getVert (List.idxOf w' p.support) = w' := p.getVert_support_idxOf hw'p
    rcases hcases with h0|h1
    · rw [h0,SimpleGraph.Walk.getVert_zero] at hg
      exact H.ne_of_adj hw'a hg
    · rw [h1] at hg
      exact hne' hg.symm
  simp only [p',SimpleGraph.Walk.length_cons] at hshort
  have hlen : r.length=p.length-List.idxOf w' p.support := p.length_dropUntil hw'p
  have hbnd := p.length_takeUntil_le_length hw'p
  rw [SimpleGraph.Walk.length_takeUntil] at hbnd
  omega

#print axioms balance_two_arms
#print axioms shortest_port_path_outside_neighbor
end VivianPortFlow
