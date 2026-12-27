import VivianChordGcd
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Any three distinct positions on a cycle with at most four vertices
include an ordinary consecutive pair (no wrap-around needed). -/
theorem three_positions_close (d : Fin 3→Nat) (h : Function.Injective d)
    (hbound : ∀i,d i<4) : ∃i j,d j=d i+1 := by
  by_contra hn
  push Not at hn
  have h01 := hn 0 1
  have h10 := hn 1 0
  have h02 := hn 0 2
  have h20 := hn 2 0
  have h12 := hn 1 2
  have h21 := hn 2 1
  have h01' : d 0≠d 1 := fun e=>(by decide : (0:Fin 3)≠1) (h e)
  have h02' : d 0≠d 2 := fun e=>(by decide : (0:Fin 3)≠2) (h e)
  have h12' : d 1≠d 2 := fun e=>(by decide : (1:Fin 3)≠2) (h e)
  have h0 := hbound 0
  have h1 := hbound 1
  have h2 := hbound 2
  omega

/-- A triangle or square in a 3/4-port linked module supplies
menu gcd dividing two, via its actual three-fan. In fact the triangle
forces gcd one. -/
theorem LinkedModule.short_cycle_menu_gcd_two {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤P.ports)
    (z t : V) (hz : z∉P.C) (ht : t∉P.C) (hzt : z≠t)
    {v : V} (p : G.Walk v v) (hp : p.IsCycle) (hC : ∀w∈p.support,w∈P.C)
    (hshort : p.length≤4) : P.menu.gcd id∣2 := by
  classical
  let Q := p.support.toFinset
  have hQ : Q⊆P.C := fun _ h=>hC _ (List.mem_toFinset.mp h)
  have hQcard : 3≤Q.card := by
    have hsub : p.support.tail.toFinset⊆Q := by
      intro w hw
      exact List.mem_toFinset.mpr ((List.tail_sublist _).subset (List.mem_toFinset.mp hw))
    have hle := Finset.card_le_card hsub
    rw [List.toFinset_card_of_nodup hp.support_nodup,List.length_tail,SimpleGraph.Walk.length_support] at hle
    have h3 := hp.three_le_length
    omega
  obtain ⟨src,ct,s,hsP,hct,hs,hsC,hsQ,hDis,hsInj,hctInj⟩ :=
    eligible_three_fan G P.eligible hcubic z t hz ht hzt hQ hQcard (by rw [P.cut_eq];exact hk)
  have hcenter : ∀i : Fin 3,∃ j : Fin P.ports,src i=P.center j := by
    intro i
    obtain ⟨hu,w,hwC,ha⟩ := (mem_portSet G P.C (src i)).mp (hsP i)
    obtain ⟨j,hj⟩ := P.covers (src i,w) (mem_orientedCut.mpr ⟨hu,hwC,ha⟩)
    exact ⟨j,(congrArg Prod.fst hj).symm⟩
  choose ix hix using hcenter
  have hixInj : Function.Injective ix := fun i j h=>hsInj ((hix i).trans (h.trans rfl ▸ (hix j).symm))
  let d : Fin 3→Nat := fun i=>p.support.idxOf (ct i)
  have hctMem : ∀i,ct i∈p.support := fun i=>List.mem_toFinset.mp (hct i)
  have hd : Function.Injective d := by
    intro i j heq
    apply hctInj
    rw [←p.getVert_support_idxOf (hctMem i),←p.getVert_support_idxOf (hctMem j)]
    exact congrArg p.getVert heq
  have hbound : ∀i,d i<4 := by
    intro i
    by_cases he : ct i=v
    · have h0 := p.length_takeUntil p.start_mem_support
      rw [SimpleGraph.Walk.takeUntil_first] at h0
      simp at h0
      dsimp [d];rw [he,←h0];decide
    · have hh := p.length_takeUntil_lt_length (hctMem i) he
      rw [SimpleGraph.Walk.length_takeUntil] at hh
      exact hh.trans_le hshort
  obtain ⟨i,j,hij⟩ := three_positions_close d hd hbound
  have hne : i≠j := fun h=>by subst j;omega
  have hdiv := fan_pair_price_difference P p hp hC (hctMem i) (hctMem j) (by change d i<d j;omega)
      (s i) (s j) (hs i) (hs j) (hsC i) (hsC j)
      (fun w hw hpw=>hsQ i w hw (List.mem_toFinset.mpr hpw))
      (fun w hw hpw=>hsQ j w hw (List.mem_toFinset.mpr hpw))
      (hDis i j hne) (ix i) (ix j) (fun h=>hne (hixInj h)) (hix i) (hix j)
  change (↑(P.menu.gcd (id : Nat→Nat)):Int)∣(p.length:Int)-2*((d j:Int)-(d i:Int)) at hdiv
  have he : (d j:Int)-(d i:Int)=1 := by omega
  rw [he,mul_one] at hdiv
  have hc := Int.ofNat_dvd.mpr (P.menu_gcd_dvd_cycle_length hcubic hk z t hz ht hzt p hp hC)
  have hfin := dvd_sub hc hdiv
  have he' : (p.length:Int)-((p.length:Int)-2)=2 := by ring
  rw [he'] at hfin
  exact Int.ofNat_dvd.mp hfin

#print axioms LinkedModule.short_cycle_menu_gcd_two
end VivianPortFlow
