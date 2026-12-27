import VivianEligibleSubcuts
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Represent the natural gcd of any finite menu exactly as an integral
linear combination of its members (Bézout, with coefficients explicit). -/
theorem finite_gcd_integer_combination (S : Finset Nat) :
    ∃ u : Nat→Int, (↑(S.gcd (id : Nat→Nat)) : Int)=∑d∈S,(d:Int)*u d := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨fun _=>0,by simp⟩
  | @insert a S ha ih =>
    obtain ⟨u,hu⟩ := ih
    let g := S.gcd id
    let w : Nat→Int := fun d=>if d=a then Nat.gcdA a g else u d*Nat.gcdB a g
    refine ⟨w,?_⟩
    rw [Finset.gcd_insert]
    change (Nat.gcd a g:Int)=∑d∈insert a S,(d:Int)*w d
    rw [Finset.sum_insert ha,Nat.gcd_eq_gcd_ab]
    have hs : ∑d∈S,(d:Int)*w d=(g:Int)*Nat.gcdB a g := by
      rw [hu,Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro d hd
      have hda : d≠a := fun h=>ha (h ▸ hd)
      simp [w,hda,mul_assoc]
    rw [hs]
    simp [w]

theorem finite_menu_signed_two (S : Finset Nat) (h : S.gcd id ∣ 2) :
    ∃ u : Nat→Int, (2:Int)=∑d∈S,(d:Int)*u d := by
  obtain ⟨u,hu⟩ := finite_gcd_integer_combination S
  obtain ⟨a,ha⟩ := h
  refine ⟨fun d=>u d*a,?_⟩
  calc (2:Int)=(↑(S.gcd (id : Nat→Nat)):Int)*(a:Int) := by exact_mod_cast ha
    _ = (∑d∈S,(d:Int)*u d)*(a:Int) := by rw [hu]
    _ = ∑d∈S,(d:Int)*(u d*a) := by rw [Finset.sum_mul];apply Finset.sum_congr rfl;intro d hd;ring

/-- A uniform finite coefficient budget exists for every admissible
menu from a fixed finite universe. No claim of a practical bound. -/
theorem uniform_signed_two_budget (U : Finset Nat) :
    ∃ K : Nat,∀ S⊆U,S.gcd id ∣ 2→
      ∃u : Nat→Int,(2:Int)=∑d∈S,(d:Int)*u d ∧ (∑d∈S,(u d).natAbs)≤K := by
  classical
  let A := U.powerset.filter (fun S=>S.gcd id ∣ 2)
  have hex : ∀ S∈A,∃u : Nat→Int,(2:Int)=∑d∈S,(d:Int)*u d :=
    fun S h=>finite_menu_signed_two S (Finset.mem_filter.mp h).2
  let cost : Finset Nat→Nat := fun S=>if h:S∈A then ∑d∈S,((Classical.choose (hex S h)) d).natAbs else 0
  refine ⟨A.sup cost,?_⟩
  intro S hS hg
  have hA : S∈A := Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hS,hg⟩
  refine ⟨Classical.choose (hex S hA),Classical.choose_spec (hex S hA),?_⟩
  have hc : cost S≤A.sup cost := Finset.le_sup hA
  simpa [cost,hA] using hc

/-- Exact finite-type repetition, independent of topology: a bank of
m*2^|U| modules has m sharing one menu as a subset of U. -/
theorem price_menu_repetition {n m : Nat} (U : Finset Nat)
    (menu : Fin n→Finset Nat) (hSub : ∀i,menu i⊆U)
    (hm : 0<m) (hN : m*2^U.card≤n) :
    ∃ S⊆U,m≤(Finset.univ.filter (fun i=>menu i=S)).card := by
  classical
  by_contra hn
  push Not at hn
  have hmap : ∀a∈(Finset.univ : Finset (Fin n)),menu a∈U.powerset :=
    fun a _=>Finset.mem_powerset.mpr (hSub a)
  have hs := Finset.card_eq_sum_card_fiberwise hmap
  rw [Finset.card_univ,Fintype.card_fin] at hs
  have hsum : ∑S∈U.powerset,(Finset.univ.filter (fun i=>menu i=S)).card ≤
      ∑_S∈U.powerset,(m-1) := by
    apply Finset.sum_le_sum
    intro S hS
    exact Nat.le_pred_of_lt (hn S (Finset.mem_powerset.mp hS))
  rw [Finset.sum_const,smul_eq_mul,Finset.card_powerset] at hsum
  have hp : 0<2^U.card := by positivity
  have hmul : 2^U.card*(m-1)<2^U.card*m := Nat.mul_lt_mul_of_pos_left (by omega) hp
  rw [Nat.mul_comm (2^U.card) m] at hmul
  omega

/-- Actual within-module same-terminal difference set. All prices are
positive, bounded by the fixed order cap; repeated topology is not
required for exact menu repetition. -/
noncomputable def LinkedModule.menu {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS) : Finset Nat :=
  (Finset.Icc 1 5354).filter (fun d=>∃ i j : Fin P.ports,i≠j ∧
    ∃ p q : G.Walk (P.center i) (P.center j),p.IsPath∧q.IsPath∧
      (∀v∈p.support,v∈P.C)∧(∀v∈q.support,v∈P.C)∧q.length=p.length+d)

theorem LinkedModule.menu_subset {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS) :
    P.menu⊆Finset.Icc 1 5354 := Finset.filter_subset _ _

/-- If the same module-pair gap is available in the interior, it is also
available between the actual reservoir terminal vertices; prepend and
append the same physical stems, retaining simple paths and supports. -/
theorem LinkedModule.physical_switch {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS) {d : Nat} (hd : d∈P.menu) :
    ∃i j : Fin P.ports,i≠j ∧ ∃p q : G.Walk (P.tp i) (P.tp j),
      p.IsPath∧q.IsPath∧q.length=p.length+d ∧
      (∀w∈p.support,w≠P.tp i→w≠P.tp j→w∈P.thin) ∧
      (∀w∈q.support,w≠P.tp i→w≠P.tp j→w∈P.thin) := by
  obtain ⟨_,i,j,hij,p,q,hp,hq,hpC,hqC,hl⟩ := Finset.mem_filter.mp hd
  have hjoin : ∀ (s : G.Walk (P.center i) (P.center j)),s.IsPath→(∀w∈s.support,w∈P.C)→
      ((P.stems i).reverse.append (s.append (P.stems j))).IsPath := by
    intro s hs hsC
    have hj : (s.append (P.stems j)).IsPath := by
      apply Erdos64VivianAssembly.isPath_append_of_disj hs (P.stems_path j)
      intro w hw hs'
      by_contra hn
      exact P.stems_avoid_centers j w hs' hn (hsC w hw)
    apply Erdos64VivianAssembly.isPath_append_of_disj (P.stems_path i).reverse hj
    intro w hw hrest
    rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hw
    rcases walk_support_append_mem _ _ hrest with hs'|hj'
    · by_contra hn;exact P.stems_avoid_centers i w hw hn (hsC w hs')
    · exact (P.stems_disjoint i j hij w hw hj').elim
  have hthin : ∀ (s : G.Walk (P.center i) (P.center j)),(∀w∈s.support,w∈P.C)→
      ∀w∈((P.stems i).reverse.append (s.append (P.stems j))).support,
        w≠P.tp i→w≠P.tp j→w∈P.thin := by
    intro s hs w hw hwi hwj
    rcases walk_support_append_mem _ _ hw with hi|hr
    · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hi
      exact P.stems_inside i w hi hwi
    · rcases walk_support_append_mem _ _ hr with hs'|hj
      · exact P.C_thin (hs w hs')
      · exact P.stems_inside j w hj hwj
  exact ⟨i,j,hij,(P.stems i).reverse.append (p.append (P.stems j)),
    (P.stems i).reverse.append (q.append (P.stems j)),hjoin p hp hpC,hjoin q hq hqC,
    by simp only [SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_reverse];omega,hthin p hpC,hthin q hqC⟩

#print axioms finite_menu_signed_two
#print axioms uniform_signed_two_budget
#print axioms price_menu_repetition
#print axioms LinkedModule.physical_switch
end VivianPortFlow
