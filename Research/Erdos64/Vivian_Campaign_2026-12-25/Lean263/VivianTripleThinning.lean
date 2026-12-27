import VivianPairCompression
import Mathlib.Combinatorics.Hall.Finite
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {A B : Type*} [Fintype A] [Fintype B]
variable (R : A→B→Prop)

noncomputable def branchInc (a : A) : ℕ := (Finset.univ.filter (fun b=>R a b)).card
noncomputable def middleInc (b : B) : ℕ := (Finset.univ.filter (fun a=>R a b)).card
noncomputable def tripleInc (a : A) : ℕ := (Finset.univ.filter (fun b=>R a b ∧ middleInc R b=3)).card

theorem middleInc_eq_card (b : B) [DecidablePred (fun a=>R a b)] :
    middleInc R b=(Finset.univ.filter (fun a=>R a b)).card := by
  unfold middleInc
  congr 1
  ext a
  simp

theorem branchInc_eq_card (a : A) [DecidablePred (fun b=>R a b)] :
    branchInc R a=(Finset.univ.filter (fun b=>R a b)).card := by
  unfold branchInc
  congr 1
  ext b
  simp

noncomputable def tripleNeighborhood (s : Finset {b : B // middleInc R b=3}) : Finset A :=
  Finset.univ.filter (fun a=>∃b∈s,R a b.val)

theorem triple_incidence_count (s : Finset {b : B // middleInc R b=3}) :
    3*s.card ≤ ∑a∈tripleNeighborhood R s, tripleInc R a := by
  classical
  let T := tripleNeighborhood R s
  change 3*s.card ≤ ∑a∈T,tripleInc R a
  have hrow : ∀b∈s,(T.filter (fun a=>R a b.val)).card=3 := by
    intro b hb
    have he : T.filter (fun a=>R a b.val)=Finset.univ.filter (fun a=>R a b.val) := by
      ext a
      simp only [Finset.mem_filter,T,tripleNeighborhood,Finset.mem_univ,true_and]
      exact ⟨And.right,fun h=>⟨⟨b,hb,h⟩,h⟩⟩
    rw [he]
    exact b.property
  calc
    3*s.card = ∑b∈s,(T.filter (fun a=>R a b.val)).card := by
      rw [Finset.sum_congr rfl hrow];simp [Nat.mul_comm]
    _ = ∑a∈T,(s.filter (fun b=>R a b.val)).card := by
      calc
        _ = ∑b∈s,∑a∈T,if R a b.val then 1 else 0 := by
          apply Finset.sum_congr rfl
          intro b hb
          exact Finset.natCast_card_filter (R:=ℕ) _ _
        _ = ∑a∈T,∑b∈s,if R a b.val then 1 else 0 := Finset.sum_comm
        _ = _ := by
          apply Finset.sum_congr rfl
          intro a ha
          exact Finset.sum_boole (R:=ℕ) _ _
    _ ≤ ∑a∈T,tripleInc R a := by
      apply Finset.sum_le_sum
      intro a ha
      unfold tripleInc
      apply Finset.card_le_card_of_injOn Subtype.val
      · intro b hb
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp hb).2,b.property⟩
      · intro a ha b hb h
        exact Subtype.ext h

/-- Exact capacity criterion for deleting one incidence at each triple
middle while retaining at least three incidences at every branch. -/
theorem triple_thinning_of_hall (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hdeg : ∀a,3≤branchInc R a)
    (hcapacity : ∀s : Finset {b : B // middleInc R b=3},
      s.card≤∑a∈tripleNeighborhood R s, (branchInc R a-3)) :
    ∃R' : A→B→Prop,(∀a b,R' a b→R a b)∧
      (∀b,middleInc R' b=2)∧(∀a,3≤branchInc R' a) := by
  classical
  let C := {b : B // middleInc R b=3}
  let cap := fun a=>branchInc R a-3
  let Slot := Σ a : A, Fin (cap a)
  let choices : C→Finset Slot := fun b=>Finset.univ.filter (fun s=>R s.1 b.val)
  have hHall : ∀ s : Finset C,s.card≤(s.biUnion choices).card := by
    intro s
    let T := tripleNeighborhood R s
    have hEq : s.biUnion choices = T.sigma (fun _=>Finset.univ) := by
      ext t
      constructor
      · intro ht
        obtain ⟨b,hb,ht'⟩ := Finset.mem_biUnion.mp ht
        exact Finset.mem_sigma.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _,b,hb,(Finset.mem_filter.mp ht').2⟩,Finset.mem_univ _⟩
      · intro ht
        obtain ⟨b,hb,hR'⟩ := (Finset.mem_filter.mp (Finset.mem_sigma.mp ht).1).2
        exact Finset.mem_biUnion.mpr ⟨b,hb,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hR'⟩⟩
    rw [hEq,Finset.card_sigma]
    simp only [Finset.card_univ,Fintype.card_fin]
    exact hcapacity s
  obtain ⟨assign,hInj,hMem⟩ := (Finset.all_card_le_biUnion_card_iff_existsInjective' choices).mp hHall
  let drop : A→B→Prop := fun a b=>∃hb:middleInc R b=3,(assign ⟨b,hb⟩).1=a
  let R' := fun a b=>R a b∧¬drop a b
  have hchoose : ∀b:C,R (assign b).1 b.val := fun b=>(Finset.mem_filter.mp (hMem b)).2
  refine ⟨R',fun a b h=>h.1,?_,?_⟩
  · intro b
    by_cases hb : middleInc R b=3
    · let a := (assign ⟨b,hb⟩).1
      have ha : R a b := hchoose ⟨b,hb⟩
      have he : (Finset.univ.filter (fun x=>R' x b))=(Finset.univ.filter (fun x=>R x b)).erase a := by
        ext x
        simp only [Finset.mem_filter,Finset.mem_univ,true_and,Finset.mem_erase,R',drop]
        have hiff : (∃hb':middleInc R b=3,(assign ⟨b,hb'⟩).1=x)↔a=x := by
          exact ⟨fun ⟨_,h⟩=>h,fun h=>⟨hb,h⟩⟩
        rw [hiff]
        tauto
      calc middleInc R' b = ((Finset.univ.filter (fun x=>R x b)).erase a).card := (middleInc_eq_card R' b).trans (congrArg Finset.card he)
        _ = middleInc R b-1 := by
          have hm : a∈(Finset.univ.filter (fun x=>R x b)) := Finset.mem_filter.mpr ⟨Finset.mem_univ _,ha⟩
          rw [Finset.card_erase_of_mem hm, middleInc_eq_card R b]
        _ = 2 := by omega
    · have h2 : middleInc R b=2 := by have := hmid b;omega
      have he : (Finset.univ.filter (fun a=>R' a b))=(Finset.univ.filter (fun a=>R a b)) := by
        ext a
        simp [R',drop,hb]
      exact (middleInc_eq_card R' b).trans ((congrArg Finset.card he).trans ((middleInc_eq_card R b).symm.trans h2))
  · intro a
    let D := Finset.univ.filter (fun b=>R a b ∧ drop a b)
    have hD : D.card≤cap a := by
      have hEx : ∀b:D,∃hb:middleInc R b.val=3,(assign ⟨b.val,hb⟩).1=a :=
        fun b=>(Finset.mem_filter.mp b.property).2.2
      let φ : D→Fin (cap a) := fun b=>
        ⟨(assign ⟨b.val,Classical.choose (hEx b)⟩).2.val,by
          have hz := (assign ⟨b.val,Classical.choose (hEx b)⟩).2.isLt
          exact lt_of_lt_of_eq hz (congrArg cap (Classical.choose_spec (hEx b)))⟩
      have hφ : Function.Injective φ := by
        intro b b' h
        have hσ : assign ⟨b.val,Classical.choose (hEx b)⟩ =
            assign ⟨b'.val,Classical.choose (hEx b')⟩ := by
          apply Sigma.ext
          · rw [Classical.choose_spec (hEx b),Classical.choose_spec (hEx b')]
          · have hval := congrArg Fin.val h
            change (assign ⟨b.val,Classical.choose (hEx b)⟩).2.val =
              (assign ⟨b'.val,Classical.choose (hEx b')⟩).2.val at hval
            have hcard : cap (assign ⟨b.val,Classical.choose (hEx b)⟩).1 =
                cap (assign ⟨b'.val,Classical.choose (hEx b')⟩).1 := by
              rw [Classical.choose_spec (hEx b),Classical.choose_spec (hEx b')]
            exact (Fin.heq_ext_iff hcard).mpr hval
        exact Subtype.ext (congrArg (fun c:C=>c.val) (hInj hσ))
      have hh := Fintype.card_le_of_injective φ hφ
      simpa using hh
    have hsum : (branchInc R' a)+D.card=branchInc R a := by
      rw [branchInc_eq_card R' a,branchInc_eq_card R a]
      let E := Finset.univ.filter (fun b=>R a b)
      have h1 : E.filter (fun b=>drop a b)=D := by ext b;simp [E,D,and_assoc]
      have h2 : E.filter (fun b=>¬drop a b)=Finset.univ.filter (fun b=>R' a b) := by ext b;simp [E,R',and_assoc]
      have h := Finset.card_filter_add_card_filter_not (s:=E) (p:=fun b=>drop a b)
      rw [h1,h2] at h
      exact (add_comm _ _).trans h
    have hc := hdeg a
    change D.card≤branchInc R a-3 at hD
    omega

/-- Easily checked local sufficient condition for the exact Hall budget. -/
theorem triple_thinning (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hcap : ∀a,3≤branchInc R a ∧ tripleInc R a≤3*(branchInc R a-3)) :
    ∃R' : A→B→Prop,(∀a b,R' a b→R a b)∧
      (∀b,middleInc R' b=2)∧(∀a,3≤branchInc R' a) := by
  apply triple_thinning_of_hall R hmid (fun a=>(hcap a).1)
  intro s
  have hc := triple_incidence_count R s
  have hb : (∑a∈tripleNeighborhood R s,tripleInc R a)≤
      3*(∑a∈tripleNeighborhood R s,(branchInc R a-3)) := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun a _=>(hcap a).2)
  omega

theorem triple_thinning_five (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hdeg : ∀a,5≤branchInc R a) :
    ∃R' : A→B→Prop,(∀a b,R' a b→R a b)∧
      (∀b,middleInc R' b=2)∧(∀a,3≤branchInc R' a) :=
  triple_thinning R hmid (fun a=>by
    have h := hdeg a
    have ht : tripleInc R a≤branchInc R a := Finset.card_le_card (fun _ hb=>Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp hb).2.1⟩)
    omega)

#print axioms triple_thinning_five
end VivianPortFlow

