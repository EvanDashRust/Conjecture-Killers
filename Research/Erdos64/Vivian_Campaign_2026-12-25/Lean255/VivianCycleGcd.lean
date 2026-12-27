import VivianFanCyclePrices
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem ordered_three_prices_dvd (g l a b c : Int)
    (hab : g∣l-2*(b-a)) (hbc : g∣l-2*(c-b)) (hac : g∣l-2*(c-a)) :
    g∣l := by
  have h := dvd_sub (dvd_add hab hbc) hac
  have he : (l-2*(b-a))+(l-2*(c-b))-(l-2*(c-a))=l := by ring
  rwa [he] at h

theorem three_ordered_prices_dvd (g l : Int) (d : Fin 3→Nat)
    (hd : Function.Injective d)
    (h : ∀ i j, d i < d j → (g ∣ l - 2 * ((d j : Int) - (d i : Int)))) : g ∣ l := by
  have h01 : d 0≠d 1 := fun e=>(by decide : (0:Fin 3)≠1) (hd e)
  have h02 : d 0≠d 2 := fun e=>(by decide : (0:Fin 3)≠2) (hd e)
  have h12 : d 1≠d 2 := fun e=>(by decide : (1:Fin 3)≠2) (hd e)
  by_cases a : d 0<d 1
  · by_cases b : d 1<d 2
    · exact ordered_three_prices_dvd g l _ _ _ (h 0 1 a) (h 1 2 b) (h 0 2 (by omega))
    · by_cases c : d 0<d 2
      · exact ordered_three_prices_dvd g l _ _ _ (h 0 2 c) (h 2 1 (by omega)) (h 0 1 a)
      · exact ordered_three_prices_dvd g l _ _ _ (h 2 0 (by omega)) (h 0 1 a) (h 2 1 (by omega))
  · by_cases b : d 0<d 2
    · exact ordered_three_prices_dvd g l _ _ _ (h 1 0 (by omega)) (h 0 2 b) (h 1 2 (by omega))
    · by_cases c : d 1<d 2
      · exact ordered_three_prices_dvd g l _ _ _ (h 1 2 c) (h 2 0 (by omega)) (h 1 0 (by omega))
      · exact ordered_three_prices_dvd g l _ _ _ (h 2 1 (by omega)) (h 1 0 (by omega)) (h 2 0 (by omega))

/-- On the actual physical cycles of any eligible 3/4-port linked
module, the gcd of same-terminal-pair path differences divides every
cycle length. Both the three-fan construction and arc lengths are
kernel-checked, without assuming an abstract fan theorem. -/
theorem LinkedModule.menu_gcd_dvd_cycle_length {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤P.ports)
    (z t : V) (hz : z∉P.C) (ht : t∉P.C) (hzt : z≠t)
    {v : V} (p : G.Walk v v) (hp : p.IsCycle) (hC : ∀w∈p.support,w∈P.C) :
    P.menu.gcd id∣p.length := by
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
  have hprice : ∀i j,d i<d j→(↑(P.menu.gcd (id : Nat→Nat)):Int)∣
      (p.length:Int)-2*((d j:Int)-(d i:Int)) := by
    intro i j hlt
    have hij : i≠j := fun h=>by subst j;omega
    exact fan_pair_price_difference P p hp hC (hctMem i) (hctMem j) hlt (s i) (s j)
      (hs i) (hs j) (hsC i) (hsC j)
      (fun w hw hwp=>hsQ i w hw (List.mem_toFinset.mpr hwp))
      (fun w hw hwp=>hsQ j w hw (List.mem_toFinset.mpr hwp))
      (hDis i j hij) (ix i) (ix j) (fun h=>hij (hixInj h)) (hix i) (hix j)
  exact Int.ofNat_dvd.mp (three_ordered_prices_dvd _ _ d hd hprice)

/-- Whenever the module admits a chord-split triple of physical cycles,
the local price gcd divides two. No chordless classification is
asserted here. -/
theorem LinkedModule.chord_split_gcd_two {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (hcubic : ∀v,G.degree v=3) (hk : 3≤P.ports)
    (z t : V) (hz : z∉P.C) (ht : t∉P.C) (hzt : z≠t)
    {u v w : V} (p : G.Walk u u) (q : G.Walk v v) (r : G.Walk w w)
    (hp : p.IsCycle) (hq : q.IsCycle) (hr : r.IsCycle)
    (hpC : ∀v∈p.support,v∈P.C) (hqC : ∀v∈q.support,v∈P.C) (hrC : ∀v∈r.support,v∈P.C)
    (hLen : q.length+r.length=p.length+2) :
    P.menu.gcd id∣2 := by
  have h1 := P.menu_gcd_dvd_cycle_length hcubic hk z t hz ht hzt p hp hpC
  have h2 := P.menu_gcd_dvd_cycle_length hcubic hk z t hz ht hzt q hq hqC
  have h3 := P.menu_gcd_dvd_cycle_length hcubic hk z t hz ht hzt r hr hrC
  exact Int.ofNat_dvd.mp (chord_cycle_divisibility_two
    (↑(P.menu.gcd (id : Nat→Nat)):Int) (p.length:Int) (q.length:Int) (r.length:Int)
    (by omega) (Int.ofNat_dvd.mpr h1) (Int.ofNat_dvd.mpr h2) (Int.ofNat_dvd.mpr h3))

#print axioms LinkedModule.menu_gcd_dvd_cycle_length
#print axioms LinkedModule.chord_split_gcd_two
end VivianPortFlow
