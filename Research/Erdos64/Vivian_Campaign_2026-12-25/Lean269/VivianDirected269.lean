import VivianHall266
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Sum

namespace Vivian269
open Finset
open scoped Classical BigOperators
open Vivian266
set_option maxHeartbeats 4000000
set_option linter.unusedSectionVars false
variable {V : Type*} [Fintype V] [DecidableEq V]

abbrev Arcs (V : Type*) := Finset (V×V)

def box (E : Arcs V) (X Y : Finset V) : Arcs V :=
  E.filter (fun e=>e.1∈X∧e.2∈Y)

def outN (E : Arcs V) (v : V) := (box E {v} univ).card
def inN (E : Arcs V) (v : V) := (box E univ {v}).card

def outY (E : Arcs V) (v : V) : Finset V :=
  (univ : Finset V).filter (fun w=>(v,w)∈E)

def inY (E : Arcs V) (v : V) : Finset V :=
  (univ : Finset V).filter (fun w=>(w,v)∈E)

lemma mem_box {E : Arcs V} {X Y : Finset V} {e : V×V} :
    e∈box E X Y↔e∈E∧e.1∈X∧e.2∈Y := mem_filter

lemma outY_card (E : Arcs V) (v : V) : (outY E v).card=outN E v := by
  unfold outN outY
  have h : (univ.filter (fun w : V=>(v,w)∈E)).image (fun w=>(v,w))=box E {v} univ := by
    ext ⟨x,y⟩
    simp only [mem_image,mem_filter,mem_univ,true_and,mem_box,mem_singleton,and_true]
    constructor
    · rintro ⟨w,hw,he⟩
      cases he
      exact ⟨hw,rfl⟩
    · rintro ⟨he,rfl⟩
      exact ⟨y,he,rfl⟩
  rw [←h,card_image_of_injective _ (fun _ _ h=>congrArg Prod.snd h)]

lemma inY_card (E : Arcs V) (v : V) : (inY E v).card=inN E v := by
  unfold inN inY
  have h : (univ.filter (fun w : V=>(w,v)∈E)).image (fun w=>(w,v))=box E univ {v} := by
    ext ⟨x,y⟩
    simp only [mem_image,mem_filter,mem_univ,true_and,mem_box,mem_singleton,and_true]
    constructor
    · rintro ⟨w,hw,he⟩
      cases he
      exact ⟨hw,rfl⟩
    · rintro ⟨he,rfl⟩
      exact ⟨x,he,rfl⟩
  rw [←h,card_image_of_injective _ (fun _ _ h=>congrArg Prod.fst h)]

lemma box_partition_right (E : Arcs V) (X Y : Finset V) :
    (box E X Y).card+(box E X (univ\Y)).card=(box E X univ).card := by
  have h : Disjoint (box E X Y) (box E X (univ\Y)) := by
    rw [Finset.disjoint_left]
    intro x hx hy
    exact (mem_sdiff.mp (mem_box.mp hy).2.2).2 (mem_box.mp hx).2.2
  have he : box E X Y∪box E X (univ\Y)=box E X univ := by
    ext x
    simp only [mem_union,mem_box,mem_sdiff,mem_univ,true_and]
    tauto
  rw [←card_union_of_disjoint h,he]

lemma box_partition_left (E : Arcs V) (X Y : Finset V) :
    (box E X Y).card+(box E (univ\X) Y).card=(box E univ Y).card := by
  have h : Disjoint (box E X Y) (box E (univ\X) Y) := by
    rw [Finset.disjoint_left]
    intro x hx hy
    exact (mem_sdiff.mp (mem_box.mp hy).2.1).2 (mem_box.mp hx).2.1
  have he : box E X Y∪box E (univ\X) Y=box E univ Y := by
    ext x
    simp only [mem_union,mem_box,mem_sdiff,mem_univ,true_and]
    tauto
  rw [←card_union_of_disjoint h,he]

lemma box_sum_out (E : Arcs V) (X : Finset V) :
    (∑v∈X,outN E v)=(box E X univ).card := by
  classical
  have hdis : (↑X : Set V).PairwiseDisjoint (fun v=>box E {v} univ) := by
    intro a ha b hb hab
    change Disjoint (box E {a} univ) (box E {b} univ)
    rw [Finset.disjoint_left]
    intro e he he'
    exact hab ((mem_singleton.mp (mem_box.mp he).2.1).symm.trans (mem_singleton.mp (mem_box.mp he').2.1))
  have h : X.biUnion (fun v=>box E {v} univ)=box E X univ := by
    ext e
    simp only [mem_biUnion,mem_box,mem_singleton,mem_univ,and_true]
    constructor
    · rintro ⟨v,hv,he,he'⟩
      exact ⟨he,he'.symm ▸ hv⟩
    · rintro ⟨he,hx⟩
      exact ⟨e.1,hx,he,rfl⟩
  rw [←h,card_biUnion hdis]
  rfl

lemma box_sum_in (E : Arcs V) (Y : Finset V) :
    (∑v∈Y,inN E v)=(box E univ Y).card := by
  classical
  have hdis : (↑Y : Set V).PairwiseDisjoint (fun v=>box E univ {v}) := by
    intro a ha b hb hab
    change Disjoint (box E univ {a}) (box E univ {b})
    rw [Finset.disjoint_left]
    intro e he he'
    exact hab ((mem_singleton.mp (mem_box.mp he).2.2).symm.trans (mem_singleton.mp (mem_box.mp he').2.2))
  have h : Y.biUnion (fun v=>box E univ {v})=box E univ Y := by
    ext e
    simp only [mem_biUnion,mem_box,mem_singleton,mem_univ,true_and]
    constructor
    · rintro ⟨v,hv,he,he'⟩
      exact ⟨he,he'.symm ▸ hv⟩
    · rintro ⟨he,hy⟩
      exact ⟨e.2,hy,he,rfl⟩
  rw [←h,card_biUnion hdis]
  rfl

lemma box_univ (E : Arcs V) : box E univ univ=E := by
  ext e
  simp [box]

/-- General directed quota cut criterion, with *different* outgoing
and incoming requests. No symmetry of the allowed arc pool assumed. -/
def CutOK (E : Arcs V) (qout qin : V→Nat) : Prop :=
  ∀ X Y : Finset V,(∑v∈X,qout v)≤(∑v∈Y,qin v)+(box E X (univ\Y)).card

def qSlot (E : Arcs V) (qout qin : V→Nat) : V⊕V→Nat
  | .inl v => qout v
  | .inr v => inN E v-qin v

def options (E : Arcs V) : V⊕V→Arcs V
  | .inl v => box E {v} univ
  | .inr v => box E univ {v}

lemma options_union (E : Arcs V) (X Y : Finset V) :
    (X.disjSum Y).biUnion (options E)=box E X (univ\Y)∪box E univ Y := by
  ext ⟨a,b⟩
  simp only [mem_biUnion,mem_union,mem_box,mem_sdiff,mem_univ,true_and]
  constructor
  · rintro ⟨v,hv,he⟩
    cases v with
    | inl x =>
      change (a,b)∈box E {x} univ at he
      simp only [mem_box,mem_singleton,mem_univ,and_true] at he
      rw [inl_mem_disjSum] at hv
      by_cases hy : b∈Y
      · exact Or.inr ⟨he.1,hy⟩
      · exact Or.inl ⟨he.1,he.2.symm ▸ hv,hy⟩
    | inr y =>
      change (a,b)∈box E univ {y} at he
      simp only [mem_box,mem_singleton,mem_univ,true_and] at he
      rw [inr_mem_disjSum] at hv
      exact Or.inr ⟨he.1,he.2.symm ▸ hv⟩
  · rintro (⟨he,hx,hy⟩|⟨he,hy⟩)
    · exact ⟨Sum.inl a,inl_mem_disjSum.mpr hx,by simp [options,mem_box,he]⟩
    · exact ⟨Sum.inr b,inr_mem_disjSum.mpr hy,by simp [options,mem_box,he]⟩

theorem side_hall (E : Arcs V) (qout qin : V→Nat)
    (hi : ∀ v,qin v≤ inN E v) (cuts : CutOK E qout qin)
    (A : Finset (V⊕V)) :
    (∑v∈A,qSlot E qout qin v)≤(A.biUnion (options E)).card := by
  suffices h : ∀ X Y : Finset V,
      (∑v∈X.disjSum Y,qSlot E qout qin v)≤((X.disjSum Y).biUnion (options E)).card by
    simpa only [toLeft_disjSum_toRight] using h A.toLeft A.toRight
  intro X Y
  have hdis : Disjoint (box E X (univ\Y)) (box E univ Y) := by
    rw [Finset.disjoint_left]
    intro e he hf
    exact (mem_sdiff.mp (mem_box.mp he).2.2).2 (mem_box.mp hf).2.2
  rw [sum_disjSum,options_union,card_union_of_disjoint hdis,←box_sum_in]
  simp only [qSlot]
  have hsum : (∑v∈Y,qin v)+(∑v∈Y,(inN E v-qin v))=∑v∈Y,inN E v := by
    rw [←sum_add_distrib]
    apply sum_congr rfl
    intro v hv
    exact Nat.add_sub_of_le (hi v)
  have hc := cuts X Y
  omega

theorem claim_slots (E : Arcs V) (qout qin : V→Nat)
    (hi : ∀ v,qin v≤ inN E v) (cuts : CutOK E qout qin) :
    ∃ f : Slot (qSlot E qout qin)→V×V,Function.Injective f∧
      ∀ s,f s∈options E s.1 := by
  apply (Finset.all_card_le_biUnion_card_iff_existsInjective'
      (fun s : Slot (qSlot E qout qin)=>options E s.1)).mp
  intro A
  rw [slot_union (options E) A]
  exact (slot_card_le A).trans (side_hall E qout qin hi cuts _)

/-- Select and reject actual directed arcs, using the one slot assignment. -/
theorem directed_choices (E : Arcs V) (qout qin : V→Nat)
    (hi : ∀ v,qin v≤ inN E v) (cuts : CutOK E qout qin) :
    ∃ A B : V→Finset V,
      (∀ v,(A v).card=qout v)∧(∀ v,(B v).card=inN E v-qin v)∧
      (∀ v w,w∈A v→(v,w)∈E)∧(∀ v w,w∈B v→(w,v)∈E)∧
      ∀ v w,w∈A v→v∉B w := by
  obtain ⟨f,hf,hm⟩ := claim_slots E qout qin hi cuts
  let x (v : V) (i : Fin (qout v)) : Slot (qSlot E qout qin) := ⟨Sum.inl v,i⟩
  let y (v : V) (i : Fin (inN E v-qin v)) : Slot (qSlot E qout qin) := ⟨Sum.inr v,i⟩
  let a (v : V) (i : Fin (qout v)) := (f (x v i)).2
  let b (v : V) (i : Fin (inN E v-qin v)) := (f (y v i)).1
  have hx (v : V) (i : Fin (qout v)) : f (x v i)=(v,a v i)∧(v,a v i)∈E := by
    have h := hm (x v i)
    change f (x v i)∈box E {v} univ at h
    have hh := mem_box.mp h
    have he : f (x v i)=(v,a v i) := Prod.ext (mem_singleton.mp hh.2.1) rfl
    exact ⟨he,he ▸ hh.1⟩
  have hy (v : V) (i : Fin (inN E v-qin v)) : f (y v i)=(b v i,v)∧(b v i,v)∈E := by
    have h := hm (y v i)
    change f (y v i)∈box E univ {v} at h
    have hh := mem_box.mp h
    have he : f (y v i)=(b v i,v) := Prod.ext rfl (mem_singleton.mp hh.2.2)
    exact ⟨he,he ▸ hh.1⟩
  refine ⟨fun v=>univ.image (a v),fun v=>univ.image (b v),?_,?_,?_,?_,?_⟩
  · intro v
    have hinj : Function.Injective (a v) := by
      intro i j h
      have hs := hf (show f (x v i)=f (x v j) by rw [(hx v i).1,(hx v j).1,h])
      exact eq_of_heq (Sigma.mk.inj hs).2
    rw [card_image_of_injective _ hinj,card_univ,Fintype.card_fin]
  · intro v
    have hinj : Function.Injective (b v) := by
      intro i j h
      have hs := hf (show f (y v i)=f (y v j) by rw [(hy v i).1,(hy v j).1,h])
      exact eq_of_heq (Sigma.mk.inj hs).2
    rw [card_image_of_injective _ hinj,card_univ,Fintype.card_fin]
  · intro v w h
    obtain ⟨i,_,rfl⟩ := mem_image.mp h
    exact (hx v i).2
  · intro v w h
    obtain ⟨i,_,rfl⟩ := mem_image.mp h
    exact (hy v i).2
  · intro v w ha hb
    obtain ⟨i,_,hi⟩ := mem_image.mp ha
    obtain ⟨j,_,hj⟩ := mem_image.mp hb
    have hs := hf (show f (x v i)=f (y w j) by rw [(hx v i).1,(hy w j).1,hi,hj])
    have he : (Sum.inl v : V⊕V)=Sum.inr w := congrArg Sigma.fst hs
    contradiction

/-- Exact directed quotas on the selected actual arc set. -/
theorem directed_quota_general (E : Arcs V) (qout qin : V→Nat)
    (hi : ∀ v,qin v≤ inN E v) (hbal : (∑v,qout v)=∑v,qin v)
    (cuts : CutOK E qout qin) :
    ∃ S : Arcs V,S⊆E∧(∀ v,outN S v=qout v)∧(∀ v,inN S v=qin v) := by
  obtain ⟨A,B,hA,hB,ha,hb,hsep⟩ := directed_choices E qout qin hi cuts
  let C (v : V) := univ.filter (fun w=>v∈A w)
  have hup : ∀ v,(C v).card≤qin v := by
    intro v
    have hdis : Disjoint (C v) (B v) := Finset.disjoint_left.mpr fun w hw=>hsep w v (mem_filter.mp hw).2
    have hsub : C v∪B v⊆inY E v := by
      intro w hw
      apply mem_filter.mpr
      refine ⟨mem_univ _,?_⟩
      rcases mem_union.mp hw with hw|hw
      · exact ha w v (mem_filter.mp hw).2
      · exact hb v w hw
    have hc := card_le_card hsub
    rw [card_union_of_disjoint hdis,inY_card,hB] at hc
    have := hi v
    omega
  have htotal : (∑v,(C v).card)=∑v,qout v := by
    calc
      _=∑ v,∑ w,if v∈A w then 1 else (0:Nat) := by
        apply sum_congr rfl;intro v hv; exact card_filter _ _
      _=∑ w,∑ v,if v∈A w then 1 else (0:Nat) := sum_comm
      _=_ := by
        apply sum_congr rfl;intro w hw
        rw [←card_filter]
        have he : univ.filter (fun v=>v∈A w)=A w := by ext;simp
        rw [he,hA]
  have hC : ∀ v,(C v).card=qin v := by
    intro v
    apply (hup v).antisymm
    by_contra! ht
    have hlt := sum_lt_sum (fun w _=>hup w) ⟨v,mem_univ _,ht⟩
    omega
  let S := (univ : Finset (V×V)).filter (fun e=>e.2∈A e.1)
  have hS : S⊆E := fun e he=>ha e.1 e.2 (mem_filter.mp he).2
  refine ⟨S,hS,?_,?_⟩
  · intro v
    rw [←outY_card]
    have he : outY S v=A v := by
      ext w
      simp [outY,S]
    rw [he,hA]
  · intro v
    rw [←inY_card]
    have he : inY S v=C v := by
      ext w
      simp [inY,S,C]
    rw [he,hC]


/-- Subtract required and forbidden arcs from the physical pool. -/
def residual (E P F : Arcs V) : Arcs V := E\(P∪F)

lemma box_union_card {E F : Arcs V} (hd : Disjoint E F) (X Y : Finset V) :
    (box (E∪F) X Y).card=(box E X Y).card+(box F X Y).card := by
  have h : box (E∪F) X Y=box E X Y∪box F X Y := by
    ext e
    simp only [mem_box,mem_union]
    tauto
  rw [h,card_union_of_disjoint]
  exact hd.mono (filter_subset _ _) (filter_subset _ _)

lemma residual_box_count {E P F : Arcs V} (hp : P⊆E) (hf : F⊆E)
    (hdis : Disjoint P F) (X Y : Finset V) :
    (box E X Y).card=(box (residual E P F) X Y).card+(box P X Y).card+(box F X Y).card := by
  let R := residual E P F
  have hR : Disjoint R (P∪F) := Finset.disjoint_left.mpr fun e he hf=>(mem_sdiff.mp he).2 hf
  have he : R∪(P∪F)=E := sdiff_union_of_subset (union_subset hp hf)
  calc
    (box E X Y).card=(box (R∪(P∪F)) X Y).card := congrArg (fun S=>(box S X Y).card) he.symm
    _=(box R X Y).card+(box P X Y).card+(box F X Y).card := by
      rw [box_union_card hR,box_union_card hdis]
      omega

lemma quota_sub_add (q p : V→Nat) (h : ∀v,p v≤q v) (A : Finset V) :
    (∑v∈A,(q v-p v))+(∑v∈A,p v)=∑v∈A,q v := by
  rw [←sum_add_distrib]
  apply sum_congr rfl
  intro v hv
  exact Nat.sub_add_cancel (h v)

/-- The only cut cost of prescribed arcs is crossing backward into Y;
the only cost of forbidden arcs is crossing forward out of X.
This is the exact mixed-reserve bookkeeping. -/
def PrescribedCutOK (E P F : Arcs V) (qout qin : V→Nat) : Prop :=
  ∀ X Y : Finset V,
    (∑v∈X,qout v)+(box P (univ\X) Y).card+(box F X (univ\Y)).card≤
      (∑v∈Y,qin v)+(box E X (univ\Y)).card

theorem residual_cut_ok {E P F : Arcs V} (hp : P⊆E) (hf : F⊆E)
    (hdis : Disjoint P F) (qout qin : V→Nat)
    (hpo : ∀v,outN P v≤qout v) (hpi : ∀v,inN P v≤qin v)
    (hc : PrescribedCutOK E P F qout qin) :
    CutOK (residual E P F) (fun v=>qout v-outN P v) (fun v=>qin v-inN P v) := by
  intro X Y
  have hco := hc X Y
  have h1 := residual_box_count hp hf hdis X (univ\Y)
  have h2 := box_partition_left P X Y
  have h3 := box_partition_right P X Y
  have h4 := quota_sub_add qout (outN P) hpo X
  have h5 := quota_sub_add qin (inN P) hpi Y
  rw [box_sum_out] at h4
  rw [box_sum_in] at h5
  change (∑v∈X,(qout v-outN P v))≤(∑v∈Y,(qin v-inN P v))+(box (residual E P F) X (univ\Y)).card
  omega

/-- Exact directed quota with simultaneous required and forbidden
arc sets. The hypotheses refer to the actual directed pool. -/
theorem prescribed_quota_general {E P F : Arcs V} (hp : P⊆E) (hf : F⊆E)
    (hdis : Disjoint P F) (qout qin : V→Nat)
    (hpo : ∀v,outN P v≤qout v) (hpi : ∀v,inN P v≤qin v)
    (hiF : ∀v,qin v+inN F v≤ inN E v)
    (hbal : (∑v,qout v)=∑v,qin v)
    (hc : PrescribedCutOK E P F qout qin) :
    ∃ S : Arcs V,S⊆E∧P⊆S∧Disjoint S F∧
      (∀v,outN S v=qout v)∧(∀v,inN S v=qin v) := by
  let R := residual E P F
  have hRin : ∀v,qin v-inN P v≤ inN R v := by
    intro v
    have hcnt := residual_box_count hp hf hdis univ {v}
    change inN E v=inN R v+inN P v+inN F v at hcnt
    have h := hiF v
    omega
  have hRbal : (∑v,(qout v-outN P v))=∑v,(qin v-inN P v) := by
    have h1 := quota_sub_add qout (outN P) hpo (univ : Finset V)
    have h2 := quota_sub_add qin (inN P) hpi (univ : Finset V)
    rw [box_sum_out,box_univ] at h1
    rw [box_sum_in,box_univ] at h2
    omega
  obtain ⟨U,hU,hout,hin⟩ := directed_quota_general R _ _ hRin hRbal
    (residual_cut_ok hp hf hdis qout qin hpo hpi hc)
  have hUR : Disjoint U P := by
    rw [Finset.disjoint_left]
    intro e he hp'
    exact (mem_sdiff.mp (hU he)).2 (mem_union_left _ hp')
  have hUF : Disjoint U F := by
    rw [Finset.disjoint_left]
    intro e he hf'
    exact (mem_sdiff.mp (hU he)).2 (mem_union_right _ hf')
  refine ⟨U∪P,union_subset (fun e he=>(mem_sdiff.mp (hU he)).1) hp,
    subset_union_right,disjoint_union_left.mpr ⟨hUF,hdis⟩,?_,?_⟩
  · intro v
    unfold outN
    rw [box_union_card hUR]
    change outN U v+outN P v=qout v
    rw [hout]
    have := hpo v
    omega
  · intro v
    unfold inN
    rw [box_union_card hUR]
    change inN U v+inN P v=qin v
    rw [hin]
    have := hpi v
    omega


/-- Ordinary undirected edges represented by two distinct arcs. -/
def SymArc (E : Arcs V) : Prop := ∀ a b,(a,b)∈E↔(b,a)∈E

def NoLoops (E : Arcs V) : Prop := ∀ v,(v,v)∉E

lemma box_symmetric_card {E : Arcs V} (hs : SymArc E) (X Y : Finset V) :
    (box E X Y).card=(box E Y X).card := by
  have he : (box E X Y).image Prod.swap=box E Y X := by
    ext ⟨a,b⟩
    constructor
    · rintro h
      obtain ⟨⟨x,y⟩,hxy,he⟩ := mem_image.mp h
      have ha : y=a := congrArg Prod.fst he
      have hb : x=b := congrArg Prod.snd he
      subst y;subst x
      obtain ⟨hh,hb,ha⟩ := mem_box.mp hxy
      exact mem_box.mpr ⟨(hs b a).mp hh,ha,hb⟩
    · intro h
      obtain ⟨he,ha,hb⟩ := mem_box.mp h
      exact mem_image.mpr ⟨(b,a),mem_box.mpr ⟨(hs a b).mp he,hb,ha⟩,rfl⟩
  rw [←he,card_image_of_injective]
  exact fun _ _ h=>congrArg Prod.swap h

lemma box_union_left_card (E : Arcs V) {A B : Finset V}
    (hd : Disjoint A B) (Y : Finset V) :
    (box E (A∪B) Y).card=(box E A Y).card+(box E B Y).card := by
  have he : box E (A∪B) Y=box E A Y∪box E B Y := by
    ext e; simp only [mem_box,mem_union];tauto
  have hdis : Disjoint (box E A Y) (box E B Y) := Finset.disjoint_left.mpr
    fun e ha hb=>Finset.disjoint_left.mp hd (mem_box.mp ha).2.1 (mem_box.mp hb).2.1
  rw [he,card_union_of_disjoint hdis]

lemma box_union_right_card (E : Arcs V) (X : Finset V) {A B : Finset V}
    (hd : Disjoint A B) :
    (box E X (A∪B)).card=(box E X A).card+(box E X B).card := by
  have he : box E X (A∪B)=box E X A∪box E X B := by
    ext e;simp only [mem_box,mem_union];tauto
  have hdis : Disjoint (box E X A) (box E X B) := Finset.disjoint_left.mpr
    fun e ha hb=>Finset.disjoint_left.mp hd (mem_box.mp ha).2.2 (mem_box.mp hb).2.2
  rw [he,card_union_of_disjoint hdis]

lemma nested_cut_identity (E : Arcs V) (hs : SymArc E) (X Y : Finset V) (hy : Y⊆X) :
    (box E X (univ\Y)).card=(∑v∈X\Y,outN E v)+(box E Y (univ\X)).card := by
  let T := X\Y
  let Z := univ\X
  have hXT : Y∪T=X := union_sdiff_of_subset hy
  have hYZ : T∪Z=univ\Y := by
    ext v
    simp only [T,Z,mem_union,mem_sdiff,mem_univ,true_and]
    constructor
    · rintro (⟨hx,hny⟩|hnx)
      · exact hny
      · exact fun hy'=>hnx (hy hy')
    · intro hny
      by_cases hx : v∈X
      · exact Or.inl ⟨hx,hny⟩
      · exact Or.inr hx
  have hdisYT : Disjoint Y T := Finset.disjoint_left.mpr fun v hy' ht=>(mem_sdiff.mp ht).2 hy'
  have hdisTZ : Disjoint T Z := Finset.disjoint_left.mpr fun v ht hz=>(mem_sdiff.mp hz).2 (mem_sdiff.mp ht).1
  have he1 := box_union_left_card E hdisYT (univ\Y)
  rw [hXT] at he1
  have he2 := box_union_right_card E Y hdisTZ
  rw [hYZ] at he2
  have he3 := box_partition_right E T Y
  have he4 := box_symmetric_card hs Y T
  have he5 := box_sum_out E T
  change (box E X (univ\Y)).card=(∑v∈T,outN E v)+(box E Y Z).card
  omega

lemma box_card_le_total (E : Arcs V) (X Y : Finset V) : (box E X Y).card≤E.card :=
  card_le_card (filter_subset _ _)

lemma box_empty_left (E : Arcs V) (Y : Finset V) : box E ∅ Y=∅ := by ext e;simp [box]
lemma box_empty_right (E : Arcs V) (X : Finset V) : box E X ∅=∅ := by ext e;simp [box]

/-- The two singleton-direction capacity constraints suffice for the
potential exceptional nested cut at a cubic vertex. The only structural
input needed is that every proper nonempty physical cut has >=2 arcs. -/
theorem cubic_gate_no_two_sides {E : Arcs V} (hs : SymArc E) (hl : NoLoops E)
    (hcut : ∀ A : Finset V,A.Nonempty→A≠univ→2≤(box E A (univ\A)).card)
    (Y Z : Finset V) (v : V)
    (hvY : v∉Y) (hvZ : v∉Z) (hYZ : Disjoint Y Z)
    (hcover : Y∪{v}∪Z=univ) (hzero : (box E Y Z).card=0)
    (hdeg : outN E v=3) :
    Y=∅∨Z=∅ := by
  by_contra! hne
  have hYproper : Y≠univ := by intro e;exact hvY (e.symm ▸ mem_univ v)
  have hZproper : Z≠univ := by intro e;exact hvZ (e.symm ▸ mem_univ v)
  have hY := hcut Y hne.1 hYproper
  have hZ := hcut Z hne.2 hZproper
  have hyc : univ\Y={v}∪Z := by
    ext w
    simp only [mem_sdiff,mem_univ,true_and,mem_union,mem_singleton]
    constructor
    · intro h
      have hh : w∈Y∪{v}∪Z := hcover.symm ▸ mem_univ w
      rcases mem_union.mp hh with hh|hz
      · rcases mem_union.mp hh with hy|hv
        · exact (h hy).elim
        · exact Or.inl (mem_singleton.mp hv)
      · exact Or.inr hz
    · rintro (rfl|hz)
      · exact hvY
      · exact fun h=>Finset.disjoint_left.mp hYZ h hz
  have hzc : univ\Z=Y∪{v} := by
    ext w
    simp only [mem_sdiff,mem_univ,true_and,mem_union,mem_singleton]
    constructor
    · intro h
      have hh : w∈Y∪{v}∪Z := hcover.symm ▸ mem_univ w
      rcases mem_union.mp hh with hh|hz
      · exact mem_union.mp hh |>.imp id mem_singleton.mp
      · exact (h hz).elim
    · rintro (hy|rfl)
      · exact fun hz=>Finset.disjoint_left.mp hYZ hy hz
      · exact hvZ
  have hdvZ : Disjoint ({v}:Finset V) Z := by simpa using hvZ
  have hdYv : Disjoint Y ({v}:Finset V) := by simpa using hvY
  rw [hyc,box_union_right_card E Y hdvZ,hzero,add_zero] at hY
  have hzero' : (box E Z Y).card=0 := by rwa [←box_symmetric_card hs Y Z]
  rw [hzc,box_union_right_card E Z hdYv,hzero',zero_add] at hZ
  rw [box_symmetric_card hs Y {v}] at hY
  rw [box_symmetric_card hs Z {v}] at hZ
  unfold outN at hdeg
  have hdis : Disjoint (Y∪{v}) Z := disjoint_union_left.mpr ⟨hYZ,hdvZ⟩
  rw [←hcover,box_union_right_card E {v} hdis,box_union_right_card E {v} hdYv] at hdeg
  omega

/-- At a symmetric minimum-three arc pool with no bridge cuts and
two units of reserve on nonnested cuts, any combination of at most
two directed prescriptions is feasible subject to local degree capacity. -/
theorem two_prescription_cut {E P F : Arcs V} (hs : SymArc E) (hl : NoLoops E)
    (hdeg : ∀v,3≤ outN E v)
    (hcut : ∀ A : Finset V,A.Nonempty→A≠univ→2≤(box E A (univ\A)).card)
    (hstrong : ∀ X Y : Finset V,(Y\X).Nonempty→
      2*X.card+2≤2*Y.card+(box E X (univ\Y)).card)
    (hbudget : P.card+F.card≤2)
    (hfo : ∀v,2+outN F v≤ outN E v)
    (hfi : ∀v,2+inN F v≤ inN E v) :
    PrescribedCutOK E P F (fun _=>2) (fun _=>2) := by
  intro X Y
  have hp := box_card_le_total P (univ\X) Y
  have hf := box_card_le_total F X (univ\Y)
  have hbudget' : (box P (univ\X) Y).card+(box F X (univ\Y)).card≤2 := by omega
  have hsumX : (∑v∈X,(2:Nat))=2*X.card := by simp [Nat.mul_comm]
  have hsumY : (∑v∈Y,(2:Nat))=2*Y.card := by simp [Nat.mul_comm]
  change (∑v∈X,(2:Nat))+(box P (univ\X) Y).card+(box F X (univ\Y)).card≤
    (∑v∈Y,(2:Nat))+(box E X (univ\Y)).card
  rw [hsumX,hsumY]
  by_cases hS : (Y\X).Nonempty
  · have := hstrong X Y hS
    omega
  · have hy : Y⊆X := by
      intro v hv
      by_contra hnv
      exact hS ⟨v,mem_sdiff.mpr ⟨hv,hnv⟩⟩
    let T := X\Y
    let Z := univ\X
    have hsub : Y⊆X := hy
    have hcard : T.card+Y.card=X.card := card_sdiff_add_card_eq_card hy
    have hid := nested_cut_identity E hs X Y hy
    change (box E X (univ\Y)).card=(∑v∈T,outN E v)+(box E Y Z).card at hid
    have hlow : 3*T.card≤∑v∈T,outN E v := by
      calc
        _=∑v∈T,(3:Nat) := by simp [Nat.mul_comm]
        _≤_ := sum_le_sum (fun v _=>hdeg v)
    by_cases hbig : 2≤T.card
    · omega
    by_cases hzero : T.card=0
    · have hYX : X=Y := by
        exact (eq_of_subset_of_card_le hy (by omega)).symm
      subst X
      by_cases he : Y=∅
      · subst Y;simp [box]
      by_cases hall : Y=univ
      · subst Y;simp [box]
      have hcl := hcut Y (nonempty_iff_ne_empty.mpr he) hall
      omega
    · have hone : T.card=1 := by omega
      obtain ⟨v,hv⟩ := card_eq_one.mp hone
      have hsum : (∑w∈T,outN E w)=outN E v := by rw [hv,sum_singleton]
      rw [hsum] at hid
      have hdeg' := hdeg v
      by_cases hc : 4≤outN E v
      · omega
      by_cases hz : 1≤(box E Y Z).card
      · omega
      have hd3 : outN E v=3 := by omega
      have hz0 : (box E Y Z).card=0 := by omega
      have hvT : v∈T := by rw [hv];simp
      have hvX : v∈X := (mem_sdiff.mp hvT).1
      have hvY : v∉Y := (mem_sdiff.mp hvT).2
      have hvZ : v∉Z := fun h=>(mem_sdiff.mp h).2 hvX
      have hYZ : Disjoint Y Z := Finset.disjoint_left.mpr fun w hy' hz'=>(mem_sdiff.mp hz').2 (hy hy')
      have hXY : Y∪{v}=X := by rw [←hv];exact union_sdiff_of_subset hy
      have hcover : Y∪{v}∪Z=univ := by rw [hXY];exact union_sdiff_of_subset (subset_univ _)
      have he := cubic_gate_no_two_sides hs hl hcut Y Z v hvY hvZ hYZ hcover hz0 hd3
      rcases he with hYe|hZe
      · have hXs : X={v} := by rw [←hXY,hYe,empty_union]
        have hp0 : (box P (univ\X) Y).card=0 := by rw [hYe,box_empty_right];rfl
        have hf' : (box F X (univ\Y)).card=outN F v := by rw [hXs,hYe,sdiff_empty];rfl
        have hfo' := hfo v
        omega
      · have hXu : X=univ := by
          have hZ' : univ\X=∅ := hZe
          exact (eq_of_subset_of_card_le (subset_univ X) (by
            have := card_sdiff_add_card_eq_card (subset_univ X)
            rw [hZ',card_empty] at this
            omega))
        have hYc : univ\Y={v} := by
          change X\Y={v} at hv
          rwa [hXu] at hv
        have hp0 : (box P (univ\X) Y).card=0 := by simp [hXu,box]
        have hf' : (box F X (univ\Y)).card=inN F v := by rw [hXu,hYc];rfl
        have hsym : inN E v=outN E v := box_symmetric_card hs univ {v}
        have hfi' := hfi v
        omega

/-- Main new mixed prescription result. The two-unit nonnested-cut
reserve is exactly the finite incidence conclusion of the principal
minimum-order argument. The remaining hypotheses concern only
symmetric loopless adjacency, minimum degree and bridge cuts. -/
theorem mixed_two_arcs {E P F : Arcs V} (hs : SymArc E) (hl : NoLoops E)
    (hdeg : ∀v,3≤ outN E v)
    (hcut : ∀ A : Finset V,A.Nonempty→A≠univ→2≤(box E A (univ\A)).card)
    (hstrong : ∀ X Y : Finset V,(Y\X).Nonempty→
      2*X.card+2≤2*Y.card+(box E X (univ\Y)).card)
    (hp : P⊆E) (hf : F⊆E) (hdis : Disjoint P F) (hbudget : P.card+F.card≤2)
    (hfo : ∀v,2+outN F v≤ outN E v)
    (hfi : ∀v,2+inN F v≤ inN E v) :
    ∃ S : Arcs V,S⊆E∧P⊆S∧Disjoint S F∧(∀v,outN S v=2)∧(∀v,inN S v=2) := by
  have hpo : ∀v,outN P v≤2 := by
    intro v
    exact (box_card_le_total P {v} univ).trans (by omega)
  have hpi : ∀v,inN P v≤2 := by
    intro v
    exact (box_card_le_total P univ {v}).trans (by omega)
  exact prescribed_quota_general hp hf hdis (fun _=>2) (fun _=>2) hpo hpi hfi rfl
    (two_prescription_cut hs hl hdeg hcut hstrong hbudget hfo hfi)


def intoN (E : Arcs V) (Y : Finset V) (v : V) : Nat :=
  (box E {v} Y).card

lemma box_sum_into (E : Arcs V) (X Y : Finset V) :
    (∑v∈X,intoN E Y v)=(box E X Y).card := by
  classical
  have hdis : (↑X : Set V).PairwiseDisjoint (fun v=>box E {v} Y) := by
    intro a ha b hb hab
    change Disjoint (box E {a} Y) (box E {b} Y)
    rw [Finset.disjoint_left]
    intro e he he'
    exact hab ((mem_singleton.mp (mem_box.mp he).2.1).symm.trans (mem_singleton.mp (mem_box.mp he').2.1))
  have h : X.biUnion (fun v=>box E {v} Y)=box E X Y := by
    ext e
    simp only [mem_biUnion,mem_box,mem_singleton]
    constructor
    · rintro ⟨v,hv,he,hv',hy⟩
      exact ⟨he,hv'.symm ▸ hv,hy⟩
    · rintro ⟨he,hx,hy⟩
      exact ⟨e.1,hx,he,rfl,hy⟩
  rw [←h,card_biUnion hdis]
  rfl

/-- Physical truncated incidence weight from the CW-1 bound. -/
def IncidenceCapacity (E : Arcs V) : Prop :=
  ∀ S T : Finset V,S.Nonempty→Disjoint S T→
    (∑v∈T,min 2 (intoN E S v-1))≤2*(S.card-1)

/-- The principal degree/capacity argument, with its full two-unit
reserve retained on nonempty disjoint source cuts. -/
theorem capacity_disjoint_reserve (E : Arcs V)
    (hdeg : ∀v,3≤outN E v) (hcap : IncidenceCapacity E)
    (S T : Finset V) (hs : S.Nonempty) (hdis : Disjoint S T) :
    2*T.card+2≤2*S.card+(box E T (univ\S)).card := by
  have hpay : (∑v∈T,(2:Nat))≤∑v∈T,(intoN E (univ\S) v+min 2 (intoN E S v-1)) := by
    apply sum_le_sum
    intro v hv
    have he := box_partition_right E {v} S
    change intoN E S v+intoN E (univ\S) v=outN E v at he
    have h := hdeg v
    omega
  rw [sum_add_distrib,box_sum_into] at hpay
  have htwo : (∑v∈T,(2:Nat))=2*T.card := by simp [Nat.mul_comm]
  rw [htwo] at hpay
  have hc := hcap S T hs hdis
  have hpos := card_pos.mpr hs
  omega

lemma box_mono_right (E : Arcs V) (X : Finset V) {A B : Finset V} (h : A⊆B) :
    (box E X A).card≤(box E X B).card := by
  apply card_le_card
  intro e he
  obtain ⟨he,hx,ha⟩ := mem_box.mp he
  exact mem_box.mpr ⟨he,hx,h ha⟩

/-- General overlapping cuts contain the genuine disjoint cut
after cancellation of the common source/target sites. -/
theorem overlap_cut (E : Arcs V) (hs : SymArc E) (X Y : Finset V) :
    (box E (X\Y) (univ\(Y\X))).card≤(box E X (univ\Y)).card := by
  let T := X\Y
  let S := Y\X
  let I := X∩Y
  have hX : T∪I=X := by
    ext v
    simp only [T,I,mem_union,mem_sdiff,mem_inter]
    tauto
  have hSc : (univ\Y)∪I=univ\S := by
    ext v
    simp only [S,I,mem_union,mem_sdiff,mem_univ,true_and,mem_inter]
    tauto
  have hdis1 : Disjoint T I := Finset.disjoint_left.mpr fun v ht hi=>(mem_sdiff.mp ht).2 (mem_inter.mp hi).2
  have hdis2 : Disjoint (univ\Y) I := Finset.disjoint_left.mpr fun v hs hi=>(mem_sdiff.mp hs).2 (mem_inter.mp hi).2
  have he1 := box_union_left_card E hdis1 (univ\Y)
  rw [hX] at he1
  have he2 := box_union_right_card E T hdis2
  rw [hSc] at he2
  have he3 := box_symmetric_card hs T I
  have hsub : T⊆univ\Y := fun v hv=>mem_sdiff.mpr ⟨mem_univ _,(mem_sdiff.mp hv).2⟩
  have hc := box_mono_right E I hsub
  change (box E T (univ\S)).card≤_
  omega

/-- All nonnested two-unit reserve cuts follow from physical CW-1
incidence capacity, not from an extra graph expansion assumption. -/
theorem capacity_all_reserve (E : Arcs V) (hs : SymArc E)
    (hdeg : ∀v,3≤outN E v) (hcap : IncidenceCapacity E)
    (X Y : Finset V) (hS : (Y\X).Nonempty) :
    2*X.card+2≤2*Y.card+(box E X (univ\Y)).card := by
  have hd : Disjoint (Y\X) (X\Y) := Finset.disjoint_left.mpr
    fun v hv hw=>(mem_sdiff.mp hv).2 (mem_sdiff.mp hw).1
  have h := capacity_disjoint_reserve E hdeg hcap (Y\X) (X\Y) hS hd
  have hh := overlap_cut E hs X Y
  let I := X∩Y
  have hx : X\I=X\Y := by ext v;simp [I]
  have hy : Y\I=Y\X := by ext v;simp [I,and_comm]
  have hcX := card_sdiff_add_card_eq_card (show I⊆X from inter_subset_left)
  have hcY := card_sdiff_add_card_eq_card (show I⊆Y from inter_subset_right)
  rw [hx] at hcX
  rw [hy] at hcY
  omega

/-- The mixed-prescription conclusion at a symmetric, loopless,
minimum-degree-three arc carrier satisfying the physical incidence
capacity and the ordinary bridgeless-cut bound. -/
theorem capacity_two_prescriptions {E P F : Arcs V}
    (hs : SymArc E) (hl : NoLoops E) (hdeg : ∀v,3≤outN E v)
    (hcap : IncidenceCapacity E)
    (hcut : ∀ A : Finset V,A.Nonempty→A≠univ→2≤(box E A (univ\A)).card)
    (hp : P⊆E) (hf : F⊆E) (hdis : Disjoint P F) (hbudget : P.card+F.card≤2)
    (hfo : ∀v,2+outN F v≤ outN E v)
    (hfi : ∀v,2+inN F v≤ inN E v) :
    ∃ S : Arcs V,S⊆E∧P⊆S∧Disjoint S F∧(∀v,outN S v=2)∧(∀v,inN S v=2) :=
  mixed_two_arcs hs hl hdeg hcut (capacity_all_reserve E hs hdeg hcap) hp hf hdis hbudget hfo hfi


/-- Twice the undirected weight, obtained from the two directions. -/
def weight (S : Arcs V) (a b : V) : Nat :=
  (if (a,b)∈S then 1 else 0)+(if (b,a)∈S then 1 else 0)

def HalfFactor (E : Arcs V) (w : V→V→Nat) : Prop :=
  (∀a b,w a b=w b a) ∧ (∀a b,w a b≤2) ∧
    (∀a b,0<w a b→(a,b)∈E) ∧ ∀a,(∑b,w a b)=4

theorem half_of_directed {E S : Arcs V} (hs : SymArc E) (hS : S⊆E)
    (hout : ∀a,outN S a=2) (hin : ∀a,inN S a=2) :
    HalfFactor E (weight S) := by
  refine ⟨fun a b=>by unfold weight;omega,?_,?_,?_⟩
  · intro a b
    unfold weight
    split_ifs <;> omega
  · intro a b hw
    by_contra h
    have h1 : (a,b)∉S := fun he=>h (hS he)
    have h2 : (b,a)∉S := fun he=>h ((hs b a).mp (hS he))
    simp [weight,h1,h2] at hw
  · intro a
    unfold weight
    rw [sum_add_distrib,←card_filter,←card_filter]
    change (outY S a).card+(inY S a).card=4
    rw [outY_card,inY_card,hout,hin]

lemma orientation_pair_out_le_one {F : Arcs V} {a b : V} (hab : a≠b)
    (hF : F⊆{(a,b),(b,a)}) (v : V) : outN F v≤1 := by
  unfold outN
  rw [card_le_one]
  intro x hx y hy
  have hx' := mem_box.mp hx
  have hy' := mem_box.mp hy
  have hxm := hF hx'.1
  have hym := hF hy'.1
  simp only [mem_insert,mem_singleton] at hxm hym
  rcases hxm with rfl|rfl <;> rcases hym with rfl|rfl
  · rfl
  · exact (hab ((mem_singleton.mp hx'.2.1).trans (mem_singleton.mp hy'.2.1).symm)).elim
  · exact (hab ((mem_singleton.mp hy'.2.1).trans (mem_singleton.mp hx'.2.1).symm)).elim
  · rfl

lemma orientation_pair_in_le_one {F : Arcs V} {a b : V} (hab : a≠b)
    (hF : F⊆{(a,b),(b,a)}) (v : V) : inN F v≤1 := by
  unfold inN
  rw [card_le_one]
  intro x hx y hy
  have hx' := mem_box.mp hx
  have hy' := mem_box.mp hy
  have hxm := hF hx'.1
  have hym := hF hy'.1
  simp only [mem_insert,mem_singleton] at hxm hym
  rcases hxm with rfl|rfl <;> rcases hym with rfl|rfl
  · rfl
  · exact (hab ((mem_singleton.mp hy'.2.2).trans (mem_singleton.mp hx'.2.2).symm)).elim
  · exact (hab ((mem_singleton.mp hx'.2.2).trans (mem_singleton.mp hy'.2.2).symm)).elim
  · rfl

/-- Each actual physical edge can be fixed to any of the three
half-integral weights, while satisfying every vertex's degree-two
requirement. The middle choice is an actual half-integral solution,
not a convex average of 0 and 1 solutions. -/
theorem each_edge_all_three {E : Arcs V} (hs : SymArc E) (hl : NoLoops E)
    (hdeg : ∀v,3≤outN E v) (hcap : IncidenceCapacity E)
    (hcut : ∀ A : Finset V,A.Nonempty→A≠univ→2≤(box E A (univ\A)).card)
    {a b : V} (he : (a,b)∈E) (k : Nat) (hk : k≤2) :
    ∃ w,HalfFactor E w∧w a b=k := by
  classical
  have hab : a≠b := by intro h;subst b;exact hl a he
  have hr : (b,a)∈E := (hs a b).mp he
  let D : Arcs V := {(a,b),(b,a)}
  have hD : D⊆E := insert_subset he (singleton_subset_iff.mpr hr)
  have hDcard : D.card=2 := by
    have hn : (a,b)≠(b,a) := fun h=>hab (congrArg Prod.fst h)
    simp [D,hn]
  have hlocal : ∀ F : Arcs V,F⊆D→
      (∀v,2+outN F v≤ outN E v)∧(∀v,2+inN F v≤ inN E v) := by
    intro F hF
    constructor
    · intro v
      have h := orientation_pair_out_le_one hab hF v
      have h' := hdeg v
      omega
    · intro v
      have h := orientation_pair_in_le_one hab hF v
      have h' := hdeg v
      have heq : inN E v=outN E v := box_symmetric_card hs univ {v}
      omega
  have hcases : k=0∨k=1∨k=2 := by omega
  rcases hcases with rfl|rfl|rfl
  · obtain ⟨hfo,hfi⟩ := hlocal D Subset.rfl
    obtain ⟨S,hS,hP,hF,hO,hI⟩ := capacity_two_prescriptions hs hl hdeg hcap hcut
      (P:=∅) (F:=D) (empty_subset E) hD (by simp) (by simp [hDcard]) hfo hfi
    have ha : (a,b)∉S := fun h=>Finset.disjoint_left.mp hF h (by simp [D])
    have hb : (b,a)∉S := fun h=>Finset.disjoint_left.mp hF h (by simp [D])
    exact ⟨weight S,half_of_directed hs hS hO hI,by simp [weight,ha,hb]⟩
  · obtain ⟨hfo,hfi⟩ := hlocal ({(b,a)}:Arcs V) (by simp [D])
    have hp : ({(a,b)}:Arcs V)⊆E := singleton_subset_iff.mpr he
    have hf : ({(b,a)}:Arcs V)⊆E := singleton_subset_iff.mpr hr
    have hne : (a,b)≠(b,a) := fun h=>hab (congrArg Prod.fst h)
    have hd : Disjoint ({(a,b)}:Arcs V) {(b,a)} := by simpa using hne
    obtain ⟨S,hS,hP,hF,hO,hI⟩ := capacity_two_prescriptions hs hl hdeg hcap hcut
      hp hf hd (by simp) hfo hfi
    have ha : (a,b)∈S := hP (by simp)
    have hb : (b,a)∉S := fun h=>Finset.disjoint_left.mp hF h (by simp)
    exact ⟨weight S,half_of_directed hs hS hO hI,by simp [weight,ha,hb]⟩
  · obtain ⟨hfo,hfi⟩ := hlocal ∅ (empty_subset D)
    obtain ⟨S,hS,hP,hF,hO,hI⟩ := capacity_two_prescriptions hs hl hdeg hcap hcut
      (P:=D) (F:=∅) hD (empty_subset E) (by simp) (by simp [hDcard]) hfo hfi
    have ha : (a,b)∈S := hP (by simp [D])
    have hb : (b,a)∈S := hP (by simp [D])
    exact ⟨weight S,half_of_directed hs hS hO hI,by simp [weight,ha,hb]⟩


def rowPay (d r : Nat) : Nat := d-r+(3-d)+min 2 (r-1)

theorem row_pay_lower (d r : Nat) (hdeg : 2≤d) (hr : r≤d) : 2≤rowPay d r := by
  unfold rowPay
  omega

/-- Exact row equality: a low-degree site needs a real contact; a
high site must have every one of its neighbors in the source set. -/
theorem row_pay_tight (d r : Nat) (hdeg : 2≤d) (hr : r≤d) :
    rowPay d r=2 ↔ ((d=2∨d=3)∧1≤r)∨(4≤d∧r=d) := by
  unfold rowPay
  omega

def totalDef (E : Arcs V) : Nat := ∑v,(3-outN E v)

/-- At a physical two-defect carrier, a tight genuine disjoint cut consumes
all two units of deficit, has tight weighted incidence, and every retained
row realizes equality. This identifies the tight cut obstruction rather
than assuming the unrestricted two-unit reserve survives in that carrier. -/
theorem tight_two_defect_cut (E : Arcs V)
    (hdeg : ∀v,2≤outN E v) (hb : totalDef E≤2)
    (hcap : IncidenceCapacity E) (S T : Finset V) (hs : S.Nonempty)
    (hdis : Disjoint S T)
    (htight : 2*T.card=2*S.card+(box E T (univ\S)).card) :
    (∑v∈T,(3-outN E v))=2 ∧ totalDef E=2 ∧
    (∑v∈T,min 2 (intoN E S v-1))=2*(S.card-1) ∧
    (∀v∉T,3≤outN E v) ∧
    ∀v∈T, ((outN E v=2∨outN E v=3)∧1 ≤ intoN E S v)∨
          (4≤outN E v∧intoN E S v=outN E v) := by
  let d := fun v=>outN E v
  let r := fun v=>intoN E S v
  have part (v : V) : r v+intoN E (univ\S) v=d v := box_partition_right E {v} S
  have hrow : ∀v∈T,(2:Nat)≤rowPay (d v) (r v) := by
    intro v hv
    exact row_pay_lower _ _ (hdeg v) (by have := part v;omega)
  have sumRow := sum_le_sum hrow
  have rowEq : ∀v∈T,rowPay (d v) (r v)=
      intoN E (univ\S) v+(3-d v)+min 2 (r v-1) := by
    intro v hv
    unfold rowPay
    have := part v
    omega
  have hsumRow : (∑v∈T,rowPay (d v) (r v))=
      (box E T (univ\S)).card+(∑v∈T,(3-d v))+(∑v∈T,min 2 (r v-1)) := by
    rw [←box_sum_into,←sum_add_distrib,←sum_add_distrib]
    exact sum_congr rfl rowEq
  have h2 : (∑v∈T,(2:Nat))=2*T.card := by simp [Nat.mul_comm]
  have hdT : (∑v∈T,(3-d v))≤totalDef E := sum_le_sum_of_subset (subset_univ _)
  have hC := hcap S T hs hdis
  change (∑v∈T,min 2 (r v-1))≤2*(S.card-1) at hC
  have hpos := card_pos.mpr hs
  rw [h2,hsumRow] at sumRow
  have hdEq : (∑v∈T,(3-d v))=2 := by omega
  have hbEq : totalDef E=2 := by omega
  have hcEq : (∑v∈T,min 2 (r v-1))=2*(S.card-1) := by omega
  have hRowExact : (∑v∈T,(2:Nat))=∑v∈T,rowPay (d v) (r v) := by
    rw [h2,hsumRow,hdEq,hcEq]
    omega
  have hRowPt := (sum_eq_sum_iff_of_le hrow).mp hRowExact
  have hout : ∀v∉T,3≤d v := by
    intro v hv
    have hsum : (∑w∈univ\T,(3-d w))+(∑w∈T,(3-d w))=totalDef E := by
      exact sum_sdiff (subset_univ T)
    have hzero : (∑w∈univ\T,(3-d w))=0 := by omega
    have hle : 3-d v≤∑w∈univ\T,(3-d w) :=
      single_le_sum (f:=fun w=>3-d w) (fun _ _=>Nat.zero_le _) (mem_sdiff.mpr ⟨mem_univ _,hv⟩)
    omega
  refine ⟨hdEq,hbEq,hcEq,hout,?_⟩
  intro v hv
  have hp := part v
  have hr : r v ≤ d v := by omega
  exact (row_pay_tight (d v) (r v) (hdeg v) hr).mp (hRowPt v hv).symm

end Vivian269
