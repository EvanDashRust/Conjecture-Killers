import VivianCycleGcd
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- An actual chord of a physical cycle, expressed by ordered contacts
at cyclic distance strictly between one and length minus one,
forces the menu gcd of any eligible 3/4-port module to divide two. -/
theorem LinkedModule.chord_gcd_two {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤P.ports)
    (z t : V) (hz : z∉P.C) (ht : t∉P.C) (hzt : z≠t)
    {v x y : V} (c : G.Walk v v) (hc : c.IsCycle)
    (hC : ∀w∈c.support,w∈P.C)
    (hx : x∈c.support) (hy : y∈c.support) (hadj : G.Adj x y)
    (hgap : c.support.idxOf x+2≤c.support.idxOf y)
    (hcomp : c.support.idxOf y+2≤c.length+c.support.idxOf x) :
    P.menu.gcd id∣2 := by
  obtain ⟨p,q,hp,hq,hpLen,hsum,hpSup,hqSup⟩ :=
    ordered_cycle_arcs G c hc hx hy (by omega)
  let edge : G.Walk y x := .cons (G.symm.1 _ _ hadj) .nil
  have heP : edge.IsPath := SimpleGraph.Walk.IsPath.cons SimpleGraph.Walk.IsPath.nil
    (by simpa using G.ne_of_adj (G.symm.1 _ _ hadj))
  have hp2 : 2≤p.length := by omega
  have hq2 : 2≤q.length := by omega
  have hcyc : ∀r : G.Walk x y,r.IsPath→2≤r.length→(r.append edge).IsCycle := by
    intro r hr hrl
    apply Erdos64VivianAssembly.isCycle_append_of_disj hr heP (by simp [edge];omega)
    intro w hw he
    simp [edge] at he
    exact he.symm
  have hpC : ∀w∈(p.append edge).support,w∈P.C := by
    intro w hw
    rcases walk_support_append_mem _ _ hw with h|h
    · exact hC w (hpSup w h)
    · simp [edge] at h
      rcases h with rfl|rfl
      · exact hC _ hy
      · exact hC _ hx
  have hqC : ∀w∈(q.append edge).support,w∈P.C := by
    intro w hw
    rcases walk_support_append_mem _ _ hw with h|h
    · exact hC w (hqSup w h)
    · simp [edge] at h
      rcases h with rfl|rfl
      · exact hC _ hy
      · exact hC _ hx
  exact P.chord_split_gcd_two hcubic hk z t hz ht hzt c (p.append edge) (q.append edge)
    hc (hcyc p hp hp2) (hcyc q hq hq2) hC hpC hqC
    (by simp [SimpleGraph.Walk.length_append,edge];omega)

/-- The local price gcd is nonzero in any eligible 3/4-port module.
The induced cyclic witness is mapped vertex-for-vertex to the host. -/
theorem LinkedModule.menu_gcd_pos {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤P.ports)
    (z t : V) (hz : z∉P.C) (ht : t∉P.C) (hzt : z≠t) :
    0<P.menu.gcd id := by
  obtain ⟨v,p,hp⟩ := P.eligible.1.2.2.2.2
  let f : G.induce (↑P.C:Set V)→g G := ⟨Subtype.val,fun h=>h⟩
  have hf : Function.Injective f := Subtype.val_injective
  let q := p.map f
  have hq := hp.map hf
  have hqC : ∀w∈q.support,w∈P.C := by
    intro w hw
    rw [SimpleGraph.Walk.support_map] at hw
    obtain ⟨x,_,rfl⟩ := List.mem_map.mp hw
    exact x.property
  have hdiv := P.menu_gcd_dvd_cycle_length hcubic hk z t hz ht hzt q hq hqC
  have hlen := hq.three_le_length
  by_contra hn
  have he : P.menu.gcd id=0 := by omega
  rw [he,zero_dvd_iff] at hdiv
  change q.length=0 at hdiv
  change 3≤q.length at hlen
  omega

/-- Adjacent ports on a physical cycle force gcd dividing two,
because the edge and the complementary cycle path have price
difference length minus two. -/
theorem LinkedModule.adjacent_ports_on_cycle_gcd_two {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤P.ports)
    (z t : V) (hz : z∉P.C) (ht : t∉P.C) (hzt : z≠t)
    (i j : Fin P.ports) (hij : i≠j) (hcAdj : G.Adj (P.center i) (P.center j))
    (c : G.Walk (P.center i) (P.center i)) (hc : c.IsCycle)
    (hC : ∀w∈c.support,w∈P.C)
    (hjC : P.center j∈c.support)
    (hgap : c.support.idxOf (P.center j)=1) :
    P.menu.gcd id∣2 := by
  have hi0 : c.support.idxOf (P.center i)=0 := by
    have h := c.length_takeUntil c.start_mem_support
    rw [SimpleGraph.Walk.takeUntil_first] at h
    simp at h
    exact h.symm
  obtain ⟨p,q,hp,hq,hpLen,hsum,hpSup,hqSup⟩ :=
    ordered_cycle_arcs G c hc c.start_mem_support hjC (by omega)
  have hdiv := P.menu_gcd_dvd_path_difference i j hij p q hp hq
    (fun w hw=>hC w (hpSup w hw)) (fun w hw=>hC w (hqSup w hw))
  have hcyc := Int.ofNat_dvd.mpr (P.menu_gcd_dvd_cycle_length hcubic hk z t hz ht hzt c hc hC)
  have hdiff : (q.length:Int)-(p.length:Int)=(c.length:Int)-2 := by omega
  rw [hdiff] at hdiv
  have h2 := dvd_sub hcyc hdiv
  have he : (c.length:Int)-((c.length:Int)-2)=2 := by ring
  rw [he] at h2
  exact Int.ofNat_dvd.mp h2

#print axioms LinkedModule.chord_gcd_two
#print axioms LinkedModule.menu_gcd_pos
#print axioms LinkedModule.adjacent_ports_on_cycle_gcd_two
end VivianPortFlow
