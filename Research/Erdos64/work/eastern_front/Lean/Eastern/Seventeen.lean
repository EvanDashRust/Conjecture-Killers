import Eastern.MenuForest

/-!
Independent kernel certificate for the 17-site group. Each numeral in a
route below is one internal vertex. The only hypotheses needed are the
listed path, owner edges, terminal contacts and region separation.
-/
namespace Eastern.Seventeen
open Finset SimpleGraph Menu RouteUniform

abbrev Site := Fin 18
abbrev Place := Fin 7

def site (i : Place) : Site :=
  match i.val with
  | 0 => 2 | 1 => 3 | 2 => 4 | 3 => 7 | 4 => 8 | 5 => 15 | _ => 17

def edge (x y : Site) : Prop :=
  (0<x.val ∧ 0<y.val ∧ (x.val+1 = y.val ∨ y.val+1=x.val)) ∨
  ((x.val=0 ∨ y.val=0) ∧ x.val+y.val ∈ [1,5,6,9,10,13,14,17])

instance : DecidableRel edge := fun x y => by unfold edge; infer_instance

def valid (x y : Place) (p : List Site) : Prop :=
  p.head?=some (site x) ∧ p.getLast?=some (site y) ∧ p.Nodup ∧ p.IsChain edge

instance (x y : Place) (p : List Site) : Decidable (valid x y p) := by
  unfold valid
  infer_instance

/-- Explicit witnesses exported from the route checker. -/
def forward (x y : ℕ) : List (List Site) :=
  match x,y with
  | 0,1 => [[2,1,0,6,5,4,3],
            [2,1,0,10,9,8,7,6,5,4,3],
            [2,1,0,14,13,12,11,10,9,8,7,6,5,4,3]]
  | 0,2 => [[2,1,0,5,4],
            [2,1,0,9,8,7,6,5,4],
            [2,1,0,13,12,11,10,9,8,7,6,5,4],
            [2,1,0,17,16,15,14,13,12,11,10,9,8,7,6,5,4],
            [2,3,4]]
  | 0,3 => [[2,1,0,6,7],
            [2,3,4,5,0,10,9,8,7],
            [2,3,4,5,0,14,13,12,11,10,9,8,7],
            [2,3,4,5,6,0,17,16,15,14,13,12,11,10,9,8,7],
            [2,1,0,10,9,8,7]]
  | 0,4 => [[2,1,0,5,6,7,8],
            [2,3,4,5,0,13,12,11,10,9,8],
            [2,3,4,5,0,17,16,15,14,13,12,11,10,9,8]]
  | 0,5 => [[2,3,4,5,0,14,15],
            [2,3,4,5,0,10,11,12,13,14,15],
            [2,3,4,5,0,6,7,8,9,10,11,12,13,14,15]]
  | 0,6 => [[2,1,0,14,15,16,17],
            [2,1,0,10,11,12,13,14,15,16,17],
            [2,1,0,6,7,8,9,10,11,12,13,14,15,16,17]]
  | 1,2 => [[3,2,1,0,6,5,4],
            [3,2,1,0,10,9,8,7,6,5,4],
            [3,2,1,0,14,13,12,11,10,9,8,7,6,5,4]]
  | 1,3 => [[3,2,1,0,5,6,7],
            [3,2,1,0,13,12,11,10,9,8,7],
            [3,2,1,0,17,16,15,14,13,12,11,10,9,8,7]]
  | 1,4 => [[3,2,1,0,6,7,8],
            [3,2,1,0,14,13,12,11,10,9,8],
            [3,4,5,6,0,17,16,15,14,13,12,11,10,9,8]]
  | 1,5 => [[3,2,1,0,13,14,15],
            [3,2,1,0,9,10,11,12,13,14,15],
            [3,2,1,0,5,6,7,8,9,10,11,12,13,14,15]]
  | 1,6 => [[3,2,1,0,17],
            [3,2,1,0,13,14,15,16,17],
            [3,2,1,0,9,10,11,12,13,14,15,16,17],
            [3,2,1,0,5,6,7,8,9,10,11,12,13,14,15,16,17],
            [3,4,5,6,7,8,9,10,11,12,13,14,15,16,17]]
  | 2,3 => [[4,3,2,1,0,6,7],
            [4,5,0,14,13,12,11,10,9,8,7],
            [4,5,6,0,17,16,15,14,13,12,11,10,9,8,7]]
  | 2,4 => [[4,3,2,1,0,9,8],
            [4,3,2,1,0,13,12,11,10,9,8],
            [4,3,2,1,0,17,16,15,14,13,12,11,10,9,8]]
  | 2,5 => [[4,3,2,1,0,14,15],
            [4,3,2,1,0,10,11,12,13,14,15],
            [4,3,2,1,0,6,7,8,9,10,11,12,13,14,15]]
  | 2,6 => [[4,5,0,14,15,16,17],
            [4,5,0,10,11,12,13,14,15,16,17],
            [4,5,0,6,7,8,9,10,11,12,13,14,15,16,17]]
  | 3,4 => [[7,6,5,0,10,9,8],
            [7,6,5,0,14,13,12,11,10,9,8],
            [7,6,5,4,3,2,1,0,14,13,12,11,10,9,8]]
  | 3,5 => [[7,6,5,0,13,14,15],
            [7,6,5,0,9,10,11,12,13,14,15],
            [7,6,5,4,3,2,1,0,9,10,11,12,13,14,15]]
  | 3,6 => [[7,6,5,0,17],
            [7,6,5,0,13,14,15,16,17],
            [7,6,5,0,9,10,11,12,13,14,15,16,17],
            [7,6,5,4,3,2,1,0,9,10,11,12,13,14,15,16,17],
            [7,6,0,14,15,16,17]]
  | 4,5 => [[8,7,6,0,13,14,15],
            [8,7,6,0,9,10,11,12,13,14,15],
            [8,7,6,5,4,3,2,1,0,10,11,12,13,14,15]]
  | 4,6 => [[8,7,6,0,17],
            [8,7,6,0,13,14,15,16,17],
            [8,7,6,0,9,10,11,12,13,14,15,16,17],
            [8,7,6,5,4,3,2,1,0,10,11,12,13,14,15,16,17],
            [8,9,0,14,15,16,17]]
  | 5,6 => [[15,14,13,0,17],
            [15,14,13,12,11,10,9,0,17],
            [15,14,13,12,11,10,9,8,7,6,5,0,17],
            [15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0,17],
            [15,16,17]]
  | _,_ => []

def table (x y : Place) : List (List Site) :=
  if x.val<y.val then forward x.val y.val else (forward y.val x.val).map List.reverse

def lens (x y : Place) : List ℕ := (table x y).map fun p => p.length+1

def sufficient (L : List ℕ) : Prop :=
  (8∈L ∧ 12∈L ∧ 16∈L) ∨
  (6∈L ∧ 10∈L ∧ 14∈L ∧ 18∈L ∧ (4∈L ∨ 8∈L ∨ 16∈L))

instance (L : List ℕ) : Decidable (sufficient L) := by
  unfold sufficient
  infer_instance

def Basic (x y : Place) : Prop :=
  (∀ p ∈ table x y, valid x y p) ∧ sufficient (lens x y) ∧
  (x.val≠0 → x.val≠6 → y.val≠0 → y.val≠6 → 8∈lens x y ∧ 16∈lens x y)

instance (x y : Place) : Decidable (Basic x y) := by
  unfold Basic
  infer_instance

set_option maxHeartbeats 3000000 in
set_option maxRecDepth 8000 in
theorem certificate : ∀ x y : Place, x≠y → Basic x y := by decide +kernel

variable {V A I : Type} {G : SimpleGraph V}

/-- The seven specified contacts of each copy may initially repeat.
    The copy need not be induced. -/
structure Family (G : SimpleGraph V) (A I : Type) where
  inside : I → Site ↪ V
  terminal : A ↪ V
  contact : I → Place → A
  rail : ∀ i x y, edge x y → G.Adj (inside i x) (inside i y)
  attach : ∀ i x, G.Adj (terminal (contact i x)) (inside i (site x))
  outside : ∀ i a, terminal a ∉ Set.range (inside i)
  separate : ∀ i j, i≠j → Disjoint (Set.range (inside i)) (Set.range (inside j))

theorem walk_of_chain {x y : V} {l : List V}
    (h : (x :: (l++[y])).IsChain G.Adj) :
    ∃ p : G.Walk x y, p.support=x::(l++[y]) := by
  induction l generalizing x with
  | nil =>
    have hx := (List.isChain_cons_cons.mp h).1
    exact ⟨.cons hx .nil,rfl⟩
  | cons a l ih =>
    rw [List.cons_append,List.isChain_cons_cons] at h
    obtain ⟨q,hq⟩ := ih h.2
    exact ⟨.cons h.1 q,by simp [hq]⟩

namespace Family

variable (F : Family G A I)

theorem physical (i : I) (x y : Place) (h : x≠y)
    (d : ℕ) (hd : d∈lens x y) :
    ∃ p : G.Walk (F.terminal (F.contact i x)) (F.terminal (F.contact i y)),
      p.length=d ∧ p.support.tail.Nodup ∧
      (∀ v ∈ p.support.tail, v=F.terminal (F.contact i y) ∨
        v∈Set.range (F.inside i)) := by
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hd
  obtain ⟨h₁,h₂,hn,hc⟩ := (certificate x y h).1 l hl
  have cn : (List.map (F.inside i) l).IsChain G.Adj := by
    rw [List.isChain_map]
    exact hc.imp (fun _ _ e => F.rail i _ _ e)
  have hhead : (l.map (F.inside i)).head? = some (F.inside i (site x)) := by
    rw [List.head?_map,h₁]; rfl
  have hlast : (l.map (F.inside i)).getLast? = some (F.inside i (site y)) := by
    rw [List.getLast?_map,h₂]; rfl
  have steps : (F.terminal (F.contact i x) ::
      (l.map (F.inside i) ++ [F.terminal (F.contact i y)])).IsChain G.Adj := by
    rw [List.isChain_cons]
    constructor
    · have nv : l.map (F.inside i) ≠ [] := by
        intro z
        simp [z] at hhead
      rw [List.head?_append_of_ne_nil _ nv, hhead]
      simpa using F.attach i x
    · rw [List.isChain_append]
      refine ⟨cn,by simp,?_⟩
      rw [hlast]
      simpa using (F.attach i y).symm
  obtain ⟨p,hp⟩ := walk_of_chain steps
  refine ⟨p,?_,?_,?_⟩
  · have e := p.length_support
    simp [hp] at e
    exact e.symm
  · rw [hp,List.tail_cons,List.nodup_append]
    refine ⟨hn.map (F.inside i).injective,by simp,?_⟩
    intro a ha b hb hab
    simp only [List.mem_singleton] at hb
    obtain ⟨j,_,hj⟩ := List.mem_map.mp ha
    exact F.outside i _ ⟨j,hj.trans (hab.trans hb)⟩
  · rw [hp,List.tail_cons]
    intro v hv
    rcases List.mem_append.mp hv with hv|hv
    · obtain ⟨j,_,hj⟩ := List.mem_map.mp hv
      exact .inr ⟨j,hj⟩
    · exact .inl (List.mem_singleton.mp hv)

theorem different (h : ¬Dyadic G) (i : I) : Function.Injective (F.contact i) := by
  intro x y same
  by_contra ne
  obtain ⟨j,hj,hd⟩ := universal_mixed [{n | n ∈ lens x y}] (by simp) (by
    intro M hM
    rw [List.mem_singleton] at hM
    subst M
    exact (certificate x y ne).2.1)
  obtain ⟨d,hd,w,hw,e⟩ := hd
  have ew : w=0 := hw
  subst w
  have de : d=2^j := by omega
  have w := F.physical i x y ne d hd
  rw [same] at w
  obtain ⟨p,pl,pn,_⟩ := w
  have size := Nat.pow_le_pow_right (by decide : 2>0) hj
  exact h ⟨j,hj,_,p,cycle_of_tail _ pn (by omega),pl.trans de⟩

theorem link (h : ¬Dyadic G) (i : I) (x y : Place) (ne : x≠y)
    (d : ℕ) (hd : d∈lens x y) :
    Link G d (Set.range (F.inside i)) (F.terminal (F.contact i x)) (F.terminal (F.contact i y)) := by
  obtain ⟨p,pl,pn,pm⟩ := F.physical i x y ne d hd
  refine ⟨p,?_,pl,?_⟩
  · rw [Walk.isPath_def,← p.cons_tail_support,List.nodup_cons]
    refine ⟨fun hx => ?_,pn⟩
    rcases pm _ hx with eq|inside
    · exact ne (F.different h i (F.terminal.injective eq))
    · exact F.outside _ _ inside
  · rw [← p.cons_tail_support]
    intro v hv
    rcases List.mem_cons.mp hv with e|e
    · exact .inl e
    · exact .inr (pm v e)

/-- Every one of the ten requested pairs. The first and last of the
    seven places are excluded, leaving exactly 3,4,7,8,15. -/
theorem five (h : ¬Dyadic G) (i : I) (x y : Place) (ne : x≠y)
    (hx : x.val≠0 ∧ x.val≠6) (hy : y.val≠0 ∧ y.val≠6) :
    ∀ d : ℕ, d=8 ∨ d=16 →
      Link G d (Set.range (F.inside i)) (F.terminal (F.contact i x)) (F.terminal (F.contact i y)) := by
  have pair := (certificate x y ne).2.2 hx.1 hx.2 hy.1 hy.2
  rintro d (rfl|rfl)
  · exact F.link h i x y ne _ pair.1
  · exact F.link h i x y ne _ pair.2

open scoped Classical

noncomputable def regions (h : ¬Dyadic G) : Regions G A I Mixed where
  embed := F.terminal
  region := fun i => Set.range (F.inside i)
  outside := F.outside
  privateRegion := F.separate
  ports := fun i => univ.image (F.contact i)
  choices := by
    intro i a b ha hb hn
    obtain ⟨x,_,rfl⟩ := mem_image.mp ha
    obtain ⟨y,_,rfl⟩ := mem_image.mp hb
    have ne : x≠y := fun e => hn (congrArg _ e)
    refine ⟨{n | n∈lens x y},(certificate x y ne).2.1,?_⟩
    exact F.link h i x y ne

theorem forest (h : ¬Dyadic G) : (F.regions h).graph.IsAcyclic :=
  (F.regions h).forest universal_mixed h

include F in
theorem seven [Fintype A] [Fintype I] [Nonempty I] (h : ¬Dyadic G) :
    6*Fintype.card I + 1 ≤ Fintype.card A := by
  have b := (F.regions h).budget universal_mixed h
  have size (i : I) : ((F.regions h).ports i).card=7 := by
    change (univ.image (F.contact i)).card = 7
    rw [card_image_of_injective _ (F.different h i)]
    simp [Place]
  simp only [size,Finset.sum_const,card_univ,smul_eq_mul] at b
  omega

end Family
end Eastern.Seventeen
