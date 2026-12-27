import VivianDirected269

namespace Vivian270
open Finset
open scoped Classical BigOperators
open Vivian269
set_option maxHeartbeats 4000000
set_option linter.unusedSectionVars false
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Arithmetic of the two ordinary incidence inequalities. -/
theorem bipartite_deficit_lower (a b e : Nat)
    (ha : 1≤a) (hb : 1≤b)
    (h1 : e≤b+2*(a-1)) (h2 : e≤a+2*(b-1)) : 2*e+4≤3*(a+b) := by omega

theorem bipartite_deficit_strict (a b e : Nat)
    (ha : 2≤a) (hb : 2≤b)
    (h1 : e+1≤b+2*(a-1)) (h2 : e+1≤a+2*(b-1)) :
    2*e+6≤3*(a+b) := by omega

/-- In a tight relation, reverse ordinary capacity bounds the possible
defects on the two sides to (2,2), (1,4), (0,6). -/
theorem tight_deficit_profiles (a b e x y : Nat)
    (ha : 2≤a) (hb : 2≤b)
    (he : e=b+2*(a-1)) (hr : e≤a+2*(b-1))
    (hx : e+x=3*a) (hy : e+y=3*b) :
    (x=2∧y=2)∨(x=1∧y=4)∨(x=0∧y=6) := by omega

/-- Across three colour deletions every old deficiency is counted
twice, including the lost contact at a bivalent branch. -/
theorem colour_defect_sum (x y y0 y1 y2 k0 k1 k2 d0 d1 d2 : Nat)
    (hy : y0+y1+y2=y) (hk : k0+k1+k2=2*x)
    (hd0 : d0+y0=y+k0) (hd1 : d1+y1=y+k1)
    (hd2 : d2+y2=y+k2) :
    d0+d1+d2=2*(x+y) := by omega

theorem colour_defect_exclusion (x y d0 d1 d2 : Nat)
    (hxy : (x=2∧y=2)∨(x=1∧y=4)∨(x=0∧y=6))
    (h0 : 4≤d0) (h1 : 4≤d1) (h2 : 4≤d2)
    (hs : d0+d1+d2=2*(x+y)) :
    x=0∧y=6∧d0=4∧d1=4∧d2=4 := by
  rcases hxy with h|h|h <;> omega

theorem three_edge_reductions_force_three_columns (n0 n1 n2 b : Nat)
    (ht : n0+n1+n2=b)
    (h0 : n1+n2=2) (h1 : n0+n2=2) (h2 : n0+n1=2) :
    b=3 := by omega

/-- A cubic graph cut with strict incidence capacity on both sides
must leave at least four edges inside its parts. -/
theorem cubic_bipartizing_four (a b e i j : Nat)
    (ha : 2≤a) (hb : 2≤b)
    (hA : e + 2*i=3*a) (hB : e + 2*j=3*b)
    (h1 : e+1≤b+2*(a-1)) (h2 : e+1≤a+2*(b-1)) :
    4 ≤ i + j := by
  have h := bipartite_deficit_strict a b e ha hb h1 h2
  by_contra hn
  have hh : i + j = 3 := by omega
  have hab : a=b := by omega
  omega

/-- Strict capacity for a chosen subcubic incidence relation, after
discarding zero-contact rows. The algebraic proof of strictness is
a separate written theorem; this is its explicit interface. -/
def StrictIncidenceCapacity (E : Arcs V) : Prop :=
  ∀ S T : Finset V,2≤S.card→Disjoint S T→
    (∑v∈T,min 2 (intoN E S v-1))+1≤2*(S.card-1)

lemma into_singleton_pos_iff (E : Arcs V) (v z : V) :
    0 < intoN E {z} v ↔ (v,z)∈E := by
  unfold intoN
  rw [card_pos]
  constructor
  · rintro ⟨⟨a,b⟩,h⟩
    obtain ⟨he,ha,hb⟩ := mem_box.mp h
    have h1 := mem_singleton.mp ha
    have h2 := mem_singleton.mp hb
    change a=v at h1
    change b=z at h2
    subst a
    subst b
    exact he
  · intro h
    exact ⟨(v,z),mem_box.mpr ⟨h,by simp,by simp⟩⟩

lemma into_singleton_one (E : Arcs V) (v z : V) (h : (v,z)∈E) :
    intoN E {z} v=1 := by
  have he : box E {v} {z} = {(v,z)} := by
    ext ⟨a,b⟩
    simp only [mem_box,mem_singleton,Prod.mk.injEq]
    constructor
    · rintro ⟨_,rfl,rfl⟩
      exact ⟨rfl,rfl⟩
    · rintro ⟨rfl,rfl⟩
      exact ⟨h,rfl,rfl⟩
  simp [intoN,he]

/-- At a strict-capacity two-defect carrier, a genuine tight cut
has a singleton source and every degree-two site touches it. -/
theorem tight_cut_singleton (E : Arcs V)
    (hdeg : ∀v,2≤outN E v) (hb : totalDef E≤2)
    (hcap : IncidenceCapacity E) (hst : StrictIncidenceCapacity E)
    (S T : Finset V) (hs : S.Nonempty) (hdis : Disjoint S T)
    (ht : 2*T.card=2*S.card+(box E T (univ\S)).card) :
    ∃ z, S={z} ∧ totalDef E=2 ∧
      ∀ v, outN E v=2 → v∈T ∧ (v,z)∈E := by
  obtain ⟨_,hdef,hc,houtside,hrows⟩ := tight_two_defect_cut E hdeg hb hcap S T hs hdis ht
  have hp := card_pos.mpr hs
  have hc1 : S.card=1 := by
    by_contra hn
    have h := hst S T (by omega) hdis
    omega
  obtain ⟨z,hz⟩ := card_eq_one.mp hc1
  refine ⟨z,hz,hdef,?_⟩
  intro v hv
  have hT : v∈T := by
    by_contra h
    have := houtside v h
    omega
  have hrow := hrows v hT
  have hpos : 0 < intoN E S v := by rcases hrow with h|h <;> omega
  rw [hz] at hpos
  exact ⟨hT,(into_singleton_pos_iff E v z).mp hpos⟩

/-- Conversely two distinct bivalent vertices sharing a neighbour
produce the exact disjoint tight cut: no assumed flow, just physical arcs. -/
theorem shared_bivalent_tight_cut (E : Arcs V) (x y z : V)
    (hxy : x≠y) (hxz : x≠z) (hyz : y≠z)
    (hx : outN E x=2) (hy : outN E y=2)
    (hxzE : (x,z)∈E) (hyzE : (y,z)∈E) :
    Disjoint ({z}:Finset V) {x,y} ∧
      2*({x,y}:Finset V).card=2*({z}:Finset V).card+
         (box E {x,y} (univ\{z})).card := by
  have hdis : Disjoint ({z}:Finset V) {x,y} := by
    simp [Finset.disjoint_left,hxz.symm,hyz.symm]
  refine ⟨hdis,?_⟩
  have h1 := into_singleton_one E x z hxzE
  have h2 := into_singleton_one E y z hyzE
  have p1 := box_partition_right E {x} {z}
  have p2 := box_partition_right E {y} {z}
  change intoN E {z} x + intoN E (univ\{z}) x=outN E x at p1
  change intoN E {z} y + intoN E (univ\{z}) y=outN E y at p2
  have hsum := box_sum_into E ({x,y}:Finset V) (univ\{z})
  rw [sum_insert (by simpa using hxy),sum_singleton] at hsum
  simp only [card_insert_of_notMem (show x∉({y}:Finset V) by simpa using hxy),card_singleton]
  omega

/-- The ordinary degree-two cut inequality, retaining the genuine
deficit term rather than importing any minimum-three assumption. -/
theorem two_defect_disjoint_cut (E : Arcs V)
    (hdeg : ∀v,2≤outN E v) (hb : totalDef E≤2)
    (hcap : IncidenceCapacity E)
    (S T : Finset V) (hs : S.Nonempty) (hdis : Disjoint S T) :
    2*T.card≤2*S.card+(box E T (univ\S)).card := by
  have hp : (∑v∈T,(2:Nat))≤
      ∑v∈T,(intoN E (univ\S) v+(3-outN E v)+min 2 (intoN E S v-1)) := by
    apply sum_le_sum
    intro v hv
    have he := box_partition_right E {v} S
    change intoN E S v+intoN E (univ\S) v=outN E v at he
    have hd := hdeg v
    omega
  rw [sum_add_distrib,sum_add_distrib,box_sum_into] at hp
  have hsum : (∑v∈T,(2:Nat))=2*T.card := by simp [Nat.mul_comm]
  rw [hsum] at hp
  have hd : (∑v∈T,(3-outN E v))≤totalDef E := sum_le_sum_of_subset (subset_univ _)
  have hc := hcap S T hs hdis
  have hpos := card_pos.mpr hs
  omega

/-- For two distinct bivalents without a common neighbour, every
nonnested cut has one unit of reserve. -/
theorem separated_bivalent_reserve (E : Arcs V) (hsym : SymArc E)
    (hdeg : ∀v,2≤outN E v) (hb : totalDef E≤2)
    (hcap : IncidenceCapacity E) (hst : StrictIncidenceCapacity E)
    (x y : V) (hx : outN E x=2) (hy : outN E y=2)
    (hsep : ∀z, ¬((x,z)∈E∧(y,z)∈E))
    (X Y : Finset V) (hne : (Y\X).Nonempty) :
    2*X.card+1≤2*Y.card+(box E X (univ\Y)).card := by
  let S := Y\X
  let T := X\Y
  have hdis : Disjoint S T := Finset.disjoint_left.mpr
    fun v hv hw=>(mem_sdiff.mp hv).2 (mem_sdiff.mp hw).1
  have h0 := two_defect_disjoint_cut E hdeg hb hcap S T hne hdis
  have hstrict : 2*T.card+1≤2*S.card+(box E T (univ\S)).card := by
    by_contra hn
    have ht : 2*T.card=2*S.card+(box E T (univ\S)).card := by omega
    obtain ⟨z,_,_,hz⟩ := tight_cut_singleton E hdeg hb hcap hst S T hne hdis ht
    exact hsep z ⟨(hz x hx).2,(hz y hy).2⟩
  have hh := overlap_cut E hsym X Y
  let I := X∩Y
  have hx' : X\I=T := by ext v;simp [I,T]
  have hy' : Y\I=S := by ext v;simp [I,S,and_comm]
  have hcX := card_sdiff_add_card_eq_card (show I⊆X from inter_subset_left)
  have hcY := card_sdiff_add_card_eq_card (show I⊆Y from inter_subset_right)
  rw [hx'] at hcX
  rw [hy'] at hcY
  change (box E T (univ\S)).card≤_ at hh
  omega

/-- A single required or forbidden arc can be independently
prescribed when the two bivalents are separated. A forbidden arc
must leave at least two available directions at each of its endpoints. -/
theorem separated_bivalent_prescription {E P F : Arcs V}
    (hsym : SymArc E) (hdeg : ∀v,2≤outN E v) (hb : totalDef E≤2)
    (hcap : IncidenceCapacity E) (hst : StrictIncidenceCapacity E)
    (x y : V) (hx : outN E x=2) (hy : outN E y=2)
    (hsep : ∀z, ¬((x,z)∈E∧(y,z)∈E))
    (hp : P⊆E) (hf : F⊆E) (hdis : Disjoint P F) (hb1 : P.card+F.card≤1)
    (hfo : ∀v,2+outN F v≤outN E v) (hfi : ∀v,2 + inN F v ≤ inN E v) :
    ∃ A : Arcs V,A⊆E∧P⊆A∧Disjoint A F∧
      (∀v,outN A v=2)∧(∀v,inN A v=2) := by
  have hpo : ∀v,outN P v≤2 := by
    intro v
    exact (box_card_le_total P {v} univ).trans (by omega)
  have hpi : ∀v,inN P v≤2 := by
    intro v
    exact (box_card_le_total P univ {v}).trans (by omega)
  apply prescribed_quota_general hp hf hdis (fun _=>2) (fun _=>2) hpo hpi hfi rfl
  intro X Y
  have hPX := box_card_le_total P (univ\X) Y
  have hFX := box_card_le_total F X (univ\Y)
  change (∑v∈X,(2:Nat))+(box P (univ\X) Y).card+
      (box F X (univ\Y)).card≤(∑v∈Y,(2:Nat))+(box E X (univ\Y)).card
  have hsumX : (∑v∈X,(2:Nat))=2*X.card := by simp [Nat.mul_comm]
  have hsumY : (∑v∈Y,(2:Nat))=2*Y.card := by simp [Nat.mul_comm]
  rw [hsumX,hsumY]
  by_cases hn : (Y\X).Nonempty
  · have h := separated_bivalent_reserve E hsym hdeg hb hcap hst x y hx hy hsep X Y hn
    omega
  · have hYX : Y⊆X := by
      intro v hv
      by_contra hh
      exact hn ⟨v,mem_sdiff.mpr ⟨hv,hh⟩⟩
    let T := X\Y
    let Z := univ\X
    have ht : T.card+Y.card=X.card := card_sdiff_add_card_eq_card hYX
    have hid := nested_cut_identity E hsym X Y hYX
    change (box E X (univ\Y)).card=(∑v∈T,outN E v)+(box E Y Z).card at hid
    have hsum : 2*T.card≤∑v∈T,outN E v := by
      calc
        _=∑v∈T,(2:Nat) := by simp [Nat.mul_comm]
        _≤_ := sum_le_sum (fun v _=>hdeg v)
    have hpc : (box P Z Y).card≤(box E Y Z).card := by
      rw [←box_symmetric_card hsym Z Y]
      apply card_le_card
      intro a ha
      obtain ⟨he,hz,hy⟩ := mem_box.mp ha
      exact mem_box.mpr ⟨hp he,hz,hy⟩
    change (box P (univ\X) Y).card≤(box E Y Z).card at hpc
    by_cases hF : F.card=0
    · omega
    · have hP : P.card=0 := by omega
      by_cases hcharge : (box F X (univ\Y)).card=0
      · omega
      · obtain ⟨⟨a,b⟩,hab⟩ := card_pos.mp (show 0<(box F X (univ\Y)).card by omega)
        obtain ⟨hfab,haX,hbY⟩ := mem_box.mp hab
        change a∈X at haX
        have hbnot : b∉Y := (mem_sdiff.mp hbY).2
        have hfa : 0 < outN F a := by
          apply card_pos.mpr
          exact ⟨(a,b),mem_box.mpr ⟨hfab,by simp,by simp⟩⟩
        have hfb : 0 < inN F b := by
          apply card_pos.mpr
          exact ⟨(a,b),mem_box.mpr ⟨hfab,by simp,by simp⟩⟩
        have hda : 3≤outN E a := by have := hfo a;omega
        have hsmb : inN E b=outN E b := box_symmetric_card hsym univ {b}
        have hdb : 3≤outN E b := by have := hfi b;omega
        have hbig : ∀v∈T,3≤outN E v→2*T.card+1≤∑w∈T,outN E w := by
          intro v hv hd
          have hh : (∑w∈T.erase v,(2:Nat))≤ ∑w∈T.erase v,outN E w :=
            sum_le_sum (fun w _=>hdeg w)
          have hp : (∑w∈T.erase v,outN E w)+outN E v=∑w∈T,outN E w :=
            sum_erase_add _ _ hv
          have hc := card_erase_add_one hv
          have he : (∑w∈T.erase v,(2:Nat))=2*(T.erase v).card := by simp [Nat.mul_comm]
          rw [he] at hh
          omega
        by_cases haT : a∈T
        · have := hbig a haT hda
          omega
        by_cases hbT : b∈T
        · have := hbig b hbT hdb
          omega
        have haY : a∈Y := by
          by_contra h
          exact haT (mem_sdiff.mpr ⟨haX,h⟩)
        have hbZ : b∈Z := by
          apply mem_sdiff.mpr
          refine ⟨mem_univ _,?_⟩
          intro h
          exact hbT (mem_sdiff.mpr ⟨h,hbnot⟩)
        have hc : 0<(box E Y Z).card := card_pos.mpr ⟨(a,b),mem_box.mpr ⟨hf hfab,haY,hbZ⟩⟩
        omega

/-- A rank-two binary projection misses none of the three nonzero
linear functionals. The local two-row and three-row colour facts
are small exact Boolean theorems. -/
abbrev Label := Bool × Bool
def bitX (u : Label) : Bool := u.1 != u.2
def rankTwo2 (u v : Label) : Prop :=
    (u.1 || v.1)=true ∧ (u.2 || v.2)=true ∧
    (bitX u || bitX v)=true
def rankTwo3 (u v w : Label) : Prop :=
    (u.1 || v.1 || w.1)=true ∧ (u.2 || v.2 || w.2)=true ∧
    (bitX u || bitX v || bitX w)=true
def xlab (u v : Label) : Label := (u.1 != v.1,u.2 != v.2)

theorem binary_pair_colours : ∀u v : Label,rankTwo2 u v→
    u≠(false,false)∧v≠(false,false)∧u≠v := by
  rintro ⟨a,b⟩ ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> simp [rankTwo2,bitX]

theorem binary_triple_colours : ∀u v w : Label,
    rankTwo3 u v w→xlab (xlab u v) w=(false,false)→
    u≠(false,false)∧v≠(false,false)∧w≠(false,false)∧
    u≠v∧u≠w∧v≠w := by
  rintro ⟨a,b⟩ ⟨c,d⟩ ⟨e,f⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> simp [rankTwo3,bitX,xlab]

/-- Strict capacity excludes the balanced six-defect cut unless
there are three defects on each side. -/
theorem balanced_six_defects (a b e x y : Nat)
    (ha : 2≤a) (hb : 2≤b)
    (h1 : e+1≤b+2*(a-1)) (h2 : e+1≤a+2*(b-1))
    (hx : e+x=3*a) (hy : e+y=3*b) (hxy : x+y=6) :
    a=b∧x=3∧y=3 := by omega

end Vivian270
