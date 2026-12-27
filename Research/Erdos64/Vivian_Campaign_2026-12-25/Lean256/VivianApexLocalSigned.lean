import VivianApexPhysicalTransfer
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Actual ordered pair of simple paths on one module, with same
distinct port endpoints, entirely supported in the module. -/
structure PortComparison {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS) where
  i : Fin M.ports
  j : Fin M.ports
  ij : i≠j
  p : G.Walk (M.center i) (M.center j)
  q : G.Walk (M.center i) (M.center j)
  hp : p.IsPath
  hq : q.IsPath
  hpC : ∀v∈p.support,v∈M.C
  hqC : ∀v∈q.support,v∈M.C

def PortComparison.delta {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS}
    (A : PortComparison M) : Int := (A.q.length:Int)-(A.p.length:Int)

theorem PortComparison.delta_dvd {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} {M : LinkedModule G W RS}
    (A : PortComparison M) : (↑(M.menu.gcd (id : Nat→Nat)):Int)∣A.delta :=
  M.menu_gcd_dvd_path_difference A.i A.j A.ij A.p A.q A.hp A.hq A.hpC A.hqC

def SignedThree {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS) : Prop :=
  ∃ A B C : PortComparison M,A.delta+B.delta+C.delta=2

theorem signedThree_gcd_two {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (h : SignedThree M) : M.menu.gcd id∣2 := by
  obtain ⟨A,B,C,h⟩ := h
  apply Int.ofNat_dvd.mp
  change (↑(M.menu.gcd (id : Nat→Nat)):Int) ∣ 2
  rw [←h]
  exact dvd_add (dvd_add A.delta_dvd B.delta_dvd) C.delta_dvd

theorem portSet_exists_index {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS) {q : V}
    (hq : q∈portSet G M.C) : ∃i,M.center i=q := by
  obtain ⟨hq,v,hv,ha⟩ := (mem_portSet G M.C q).mp hq
  obtain ⟨i,hi⟩ := M.covers (q,v) (mem_orientedCut.mpr ⟨hq,hv,ha⟩)
  exact ⟨i,congrArg Prod.fst hi⟩

/-- Convert a physically realized ordered three-arm switch into a
three-comparison certificate, without any gcd or menu assumption. -/
theorem signed_three_from_real_arms {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (i j : Fin M.ports) (hij : i≠j)
    (P : G.Walk (M.center i) (M.center j)) (hP : P.IsPath) (hPC : ∀v∈P.support,v∈M.C)
    {a b c w : V} (ha : a∈P.support) (hb : b∈P.support) (hc : c∈P.support)
    (hab : P.support.idxOf a<P.support.idxOf b) (hbc : P.support.idxOf b<P.support.idxOf c)
    (hwb : G.Adj w b) (hwn : w∉P.support)
    (l : G.Walk w a) (r : G.Walk w c) (hl : l.IsPath) (hr : r.IsPath)
    (hlC : ∀v∈l.support,v∈M.C) (hrC : ∀v∈r.support,v∈M.C)
    (hlQ : ∀v∈l.support,v∈P.support→v=a) (hrQ : ∀v∈r.support,v∈P.support→v=c)
    (hd : ∀v∈l.support,v∈r.support→v=w) : SignedThree M := by
  obtain ⟨p₁,p₂,p₃,hp₁,hp₂,hp₃,hSum,hs₁,hs₂,hs₃⟩ :=
    three_arm_comparisons G P hP ha hb hc hab hbc hwb hwn l r hl hr hlQ hrQ hd
  have hsC : ∀p : G.Walk (M.center i) (M.center j),
      (∀v∈p.support,v∈P.support∨v∈l.support∨v∈r.support)→∀v∈p.support,v∈M.C := by
    intro p hp v hv
    rcases hp v hv with h|h|h
    · exact hPC v h
    · exact hlC v h
    · exact hrC v h
  exact ⟨⟨i,j,hij,P,p₁,hP,hp₁,hPC,hsC p₁ hs₁⟩,⟨i,j,hij,P,p₂,hP,hp₂,hPC,hsC p₂ hs₂⟩,
    ⟨i,j,hij,p₃,P,hp₃,hP,hsC p₃ hs₃,hPC⟩,hSum⟩

/-- The interpreted apex arm supplies two comparisons; the third is
the zero change (a path compared with itself). -/
theorem signed_three_from_apex_arm {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (M : LinkedModule G W RS)
    (i j k : Fin M.ports) (hij : i≠j) (hkj : k≠j)
    (P : G.Walk (M.center i) (M.center j)) (hP : P.IsPath) (hPC : ∀v∈P.support,v∈M.C)
    {b c w : V} (hb : b∈P.support) (hc : c∈P.support)
    (hbc : P.support.idxOf b<P.support.idxOf c)
    (hwb : G.Adj w b) (hwn : w∉P.support)
    (r : G.Walk w c) (hr : r.IsPath) (hrC : ∀v∈r.support,v∈M.C)
    (t : G.Walk (M.center k) w) (ht : t.IsPath) (htC : ∀v∈t.support,v∈M.C)
    (hrQ : ∀v∈r.support,v∈P.support→v=c) (htQ : ∀v∈t.support,v∉P.support)
    (hd : ∀v∈t.support,v∈r.support→v=w) : SignedThree M := by
  obtain ⟨p₁,p₂,p₃,hp₁,hp₂,hp₃,hSum,hs₁,hs₂,hs₃⟩ :=
    apex_arm_comparisons G P hP hb hc hbc hwb hwn r hr t ht hrQ htQ hd
  have hsC : ∀v,v∈P.support∨v∈r.support∨v∈t.support→v∈M.C := by
    intro v hv
    rcases hv with h|h|h
    · exact hPC v h
    · exact hrC v h
    · exact htC v h
  refine ⟨⟨i,j,hij,P,p₁,hP,hp₁,hPC,fun v hv=>hsC v (hs₁ v hv)⟩,
    ⟨k,j,hkj,p₂,p₃,hp₂,hp₃,fun v hv=>hsC v (hs₂ v hv),fun v hv=>hsC v (hs₃ v hv)⟩,
    ⟨i,j,hij,P,P,hP,hP,hPC,hPC⟩,?_⟩
  change (p₁.length:Int)-(P.length:Int)+((p₃.length:Int)-(p₂.length:Int))+((P.length:Int)-(P.length:Int))=2
  omega

#print axioms signedThree_gcd_two
#print axioms signed_three_from_real_arms
#print axioms signed_three_from_apex_arm
end VivianPortFlow
