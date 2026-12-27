import VivianExactSubdivision
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]

/-- A four-cycle forbids two distinct physical middles for the same pair. -/
theorem no_four_unique_pair (G : SimpleGraph V)
    (f : A ↪ V) (g : B ↪ V) (hsep : ∀a b,f a ≠ g b)
    (hNo : ¬HasSimpleCycleOfLen G 4)
    {a a' : A} {b b' : B} (ha : a≠a')
    (h1 : G.Adj (f a) (g b)) (h2 : G.Adj (f a') (g b))
    (h3 : G.Adj (f a) (g b')) (h4 : G.Adj (f a') (g b')) : b=b' := by
  by_contra hb
  let p : G.Walk (f a) (f a) := .cons h1 (.cons h2.symm (.cons h4 (.cons h3.symm .nil)))
  have hfa : f a'≠f a := fun h=>ha (f.injective h.symm)
  have hgb : g b≠g b' := fun h=>hb (g.injective h)
  have hcyc : p.IsCycle := by
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    constructor
    · rw [Walk.isPath_def]
      simp [p,Walk.tail_cons,hfa,hgb,hsep,Ne.symm (hsep a b),Ne.symm (hsep a' b),Ne.symm (hsep a b')]
    · simp [p]
  exact hNo ⟨_,p,hcyc,by simp [p]⟩

section
variable (R : A→B→Prop)

noncomputable def pairGraph : SimpleGraph A where
  Adj a a' := a≠a' ∧ ∃b,R a b ∧ R a' b
  symm := ⟨fun _ _ ⟨h,b,h1,h2⟩=>⟨h.symm,b,h2,h1⟩⟩
  loopless := ⟨fun _ h=>h.1 rfl⟩

theorem pair_middle_unique (G : SimpleGraph V) (f : A↪V) (g : B↪V)
    (hsep : ∀a b,f a≠g b) (hNo : ¬HasSimpleCycleOfLen G 4)
    (hR : ∀a b,R a b→G.Adj (f a) (g b)) :
    ∀a a' b b',a≠a'→R a b→R a' b→R a b'→R a' b'→b=b' :=
  fun a a' b b' ha h1 h2 h3 h4 =>
    no_four_unique_pair G f g hsep hNo ha (hR _ _ h1) (hR _ _ h2) (hR _ _ h3) (hR _ _ h4)

/-- If each middle represents exactly two branches, the pair graph is
a physical two-subdivision, not merely a graph of abstract distances. -/
noncomputable def pairSubdivision (G : SimpleGraph V) (f : A↪V) (g : B↪V)
    [Nonempty V] (hsep : ∀a b,f a≠g b)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (hpair : ∀b, (Finset.univ.filter (fun a=>R a b)).card=2) :
    TwoSubdivision (pairGraph R) G := by
  classical
  let P : Sym2 A→B→Prop := fun e b=>∀a∈e,R a b
  have hP : ∀a a' b, P s(a,a') b ↔ R a b∧R a' b := by
    intro a a' b
    simp [P,Sym2.mem_iff]
  let m : Sym2 A→V := fun e=>if h:∃b,P e b then g (Classical.choose h) else Classical.choice ‹Nonempty V›
  have hmid (a a' : A) (h : (pairGraph R).Adj a a') :
      ∃b,P s(a,a') b ∧ m s(a,a')=g b := by
    obtain ⟨_,b,hb,hb'⟩ := h
    have hex : ∃b,P s(a,a') b := ⟨b,(hP _ _ _).mpr ⟨hb,hb'⟩⟩
    exact ⟨Classical.choose hex,Classical.choose_spec hex,by simp [m,hex]⟩
  refine ⟨f,m,?_,?_,?_,?_⟩
  · intro a a' h
    obtain ⟨b,hb,he⟩ := hmid a a' h
    rw [he]
    exact hR _ _ ((hP _ _ _).mp hb).1
  · intro a a' h
    obtain ⟨b,hb,he⟩ := hmid a a' h
    rw [he]
    exact (hR _ _ ((hP _ _ _).mp hb).2).symm
  · intro a e he
    induction e using Sym2.ind with
    | mk x y =>
      have hh : (pairGraph R).Adj x y := he
      obtain ⟨b,_,hm⟩ := hmid x y hh
      rw [hm]
      exact (hsep a b).symm
  · intro e e' he he' hm
    induction e using Sym2.ind with
    | mk x y =>
      induction e' using Sym2.ind with
      | mk x' y' =>
        have hxy : (pairGraph R).Adj x y := he
        have hxy' : (pairGraph R).Adj x' y' := he'
        obtain ⟨b,hb,hmb⟩ := hmid x y hxy
        obtain ⟨b',hb',hmb'⟩ := hmid x' y' hxy'
        rw [hmb,hmb'] at hm
        have hbb := g.injective hm
        subst b'
        have hcard := hpair b
        let T := Finset.univ.filter (fun a=>R a b)
        have hx : x∈T := by simp [T,(hP _ _ _).mp hb|>.1]
        have hy : y∈T := by simp [T,(hP _ _ _).mp hb|>.2]
        have hx' : x'∈T := by simp [T,(hP _ _ _).mp hb'|>.1]
        have hy' : y'∈T := by simp [T,(hP _ _ _).mp hb'|>.2]
        have hEq : ({x,y}:Finset A)=T := by
          apply Finset.eq_of_subset_of_card_le
          · intro z hz; simp at hz; rcases hz with rfl|rfl <;> assumption
          · rw [show T.card=2 from hcard]
            simp [hxy.1]
        have hEq' : ({x',y'}:Finset A)=T := by
          apply Finset.eq_of_subset_of_card_le
          · intro z hz; simp at hz; rcases hz with rfl|rfl <;> assumption
          · rw [show T.card=2 from hcard]
            simp [hxy'.1]
        have h1 : x' = x ∨ x' = y := by rw [←hEq] at hx';simpa using hx'
        have h2 : y' = x ∨ y' = y := by rw [←hEq] at hy';simpa using hy'
        rcases h1 with rfl|rfl <;> rcases h2 with rfl|rfl
        · exact False.elim (hxy'.1 rfl)
        · rfl
        · exact Sym2.eq_iff.mpr (Or.inr ⟨rfl,rfl⟩)
        · exact False.elim (hxy'.1 rfl)

theorem pairGraph_degree_ge (G : SimpleGraph V) (f : A↪V) (g : B↪V)
    (hsep : ∀a b,f a≠g b) (hNo : ¬HasSimpleCycleOfLen G 4)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (hpair : ∀b,(Finset.univ.filter (fun a=>R a b)).card=2) (a : A) :
    (Finset.univ.filter (fun b=>R a b)).card≤(pairGraph R).degree a := by
  classical
  let T := Finset.univ.filter (fun b=>R a b)
  have hAlt : ∀b:T, ∃x:A,a≠x∧R x b.val := by
    intro ⟨b,hb⟩
    have hab := (Finset.mem_filter.mp hb).2
    obtain ⟨x,y,hxy,hEq⟩ := Finset.card_eq_two.mp (hpair b)
    have ha : a∈({x,y}:Finset A) := by rw [←hEq];simp [hab]
    have hx : R x b := by
      have hh : x∈({x,y}:Finset A) := by simp
      rw [←hEq] at hh
      exact (Finset.mem_filter.mp hh).2
    have hy : R y b := by
      have hh : y∈({x,y}:Finset A) := by simp
      rw [←hEq] at hh
      exact (Finset.mem_filter.mp hh).2
    rcases (by simpa using ha : a=x∨a=y) with rfl|rfl
    · exact ⟨y,hxy,hy⟩
    · exact ⟨x,hxy.symm,hx⟩
  let F : T→(pairGraph R).neighborFinset a := fun b=>⟨Classical.choose (hAlt b),by
    obtain ⟨hn,hr⟩ := Classical.choose_spec (hAlt b)
    exact ((pairGraph R).mem_neighborFinset a _).mpr ⟨hn,b.val,(Finset.mem_filter.mp b.property).2,hr⟩⟩
  have hInj : Function.Injective F := by
    intro b b' he
    have hEq : Classical.choose (hAlt b)=Classical.choose (hAlt b') := congrArg Subtype.val he
    have h1 := Classical.choose_spec (hAlt b)
    have h2 := Classical.choose_spec (hAlt b')
    apply Subtype.ext
    exact pair_middle_unique R G f g hsep hNo hR a _ b b' h1.1
      (Finset.mem_filter.mp b.property).2 h1.2 (Finset.mem_filter.mp b'.property).2 (by rw [hEq];exact h2.2)
  exact Finset.card_le_card_of_injective hInj

end
end VivianPortFlow

namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]

theorem minimum_forbids_pair_system (G : SimpleGraph V) (f : A↪V) (g : B↪V)
    (hsep : ∀a b,f a≠g b) (R : A→B→Prop)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (hpair : ∀b,(Finset.univ.filter (fun a=>R a b)).card=2)
    (hdeg : ∀a,3≤(Finset.univ.filter (fun b=>R a b)).card)
    (hpos : 0<Fintype.card A) (hsmall : Fintype.card A<Fintype.card V)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) : False := by
  classical
  haveI : Nonempty V := Fintype.card_pos_iff.mp (by omega)
  have h4 : ¬HasSimpleCycleOfLen G 4 := fun h=>hNo ⟨2,by decide,h⟩
  exact minimum_forbids_exact_subdivision (pairGraph R) G (pairSubdivision R G f g hsep hR hpair)
    hpos hsmall (fun a=>(hdeg a).trans (pairGraph_degree_ge R G f g hsep h4 hR hpair a)) hNo hMin

#print axioms minimum_forbids_pair_system
end VivianPortFlow
