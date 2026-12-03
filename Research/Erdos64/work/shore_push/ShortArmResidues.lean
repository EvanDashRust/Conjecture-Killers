import Std

namespace Erdos64.ShortArmResidues

set_option maxRecDepth 100000
set_option maxHeartbeats 0

abbrev Choices := List (List Nat)
abbrev Within (S : Nat → Prop) (w : List Nat) := ∀ x ∈ w, S x
abbrev Meets (S : Nat → Prop) (options : Choices) := ∃ w ∈ options, Within S w

def recurring (t : Nat) : Bool := t % 24 == 8 || t % 24 == 16
def unaryOK (two : Bool) (x d : Nat) : Bool := two || !(recurring (x+5+d))
def pairOK (two : Bool) (x y d : Nat) : Bool :=
  !(recurring (x+y+6+d)) && (!two || !(recurring (x+y+8+d)))

/-- All of the available arm sums avoid 8 and 16 modulo 24 after shifting by d.
The constant arm sum is 4. One hub adds S+5 and S+S+6, two hubs add S+S+6 and S+S+8. -/
def Safe (two : Bool) (S : Nat → Prop) (d : Nat) : Prop :=
  (!(recurring (4+d))) = true ∧ ∀ x, S x →
    unaryOK two x d = true ∧ ∀ y, S y → pairOK two x y d = true

def clean (two : Bool) (w : List Nat) (d : Nat) : Bool :=
  !(recurring (4+d)) && w.all (fun x =>
    unaryOK two x d && w.all (fun y => pairOK two x y d))

private theorem clean_iff {two w d} :
    clean two w d = true ↔ Safe two (· ∈ w) d := by
  simp only [clean, Safe, Bool.and_eq_true, List.all_eq_true]

private theorem clean_sub {two S d w} (safe : Safe two S d) (sub : Within S w) :
    clean two w d = true := by
  apply clean_iff.mpr
  refine ⟨safe.1, fun x hx => ⟨(safe.2 x (sub x hx)).1, fun y hy => ?_⟩⟩
  exact (safe.2 x (sub x hx)).2 y (sub y hy)

def single (off : Nat) : Choices :=
  (if off == 4 then [8,16] else [4,8,16]).map (fun p => [(p+24-off)%24])
def consecutive : Choices := (List.range 24).map fun x => [x,(x+1)%24]
def sumPlusOne : Choices :=
  (List.range 24).flatMap fun x => [8,16].map fun p => [x,(p+47-x)%24]

/-- S contains canonical residues witnessing S+0,+1,+2,+4, consecutive
members (cyclically), and a recurring residue in S+S+1. -/
structure Positive (S : Nat → Prop) : Prop where
  zero : Meets S (single 0)
  one : Meets S (single 1)
  two : Meets S (single 2)
  four : Meets S (single 4)
  consecutive : Meets S ShortArmResidues.consecutive
  sum : Meets S sumPlusOne

/-- Every possible addition either collides at shift zero or contains a listed
next witness. This only enumerates short compulsory witness lists. -/
private def stepOK (two : Bool) (old options next : Choices) : Bool :=
  old.all fun a => options.all fun b =>
    !(clean two (a++b) 0) || next.any fun w => w.all fun x => (a++b).contains x

private theorem advance {two S old options next} (check : stepOK two old options next = true)
    (safe : Safe two S 0) (prev : Meets S old) (req : Meets S options) : Meets S next := by
  obtain ⟨a,ha,sa⟩ := prev
  obtain ⟨b,hb,sb⟩ := req
  have sab : Within S (a++b) := fun x hx => (List.mem_append.mp hx).elim (sa x) (sb x)
  have ck := List.all_eq_true.mp (List.all_eq_true.mp check a ha) b hb
  rw [clean_sub safe sab] at ck
  obtain ⟨w,hw,hs⟩ := List.any_eq_true.mp ck
  exact ⟨w,hw,fun x hx => sab x (List.contains_iff_mem.mp (List.all_eq_true.mp hs x hx))⟩

private def init : Choices := [[]]
private theorem start (S : Nat → Prop) : Meets S init :=
  ⟨[],by decide,fun _ hx => False.elim (List.not_mem_nil hx)⟩

private def o1 : Choices := [[4],[8],[16]]
private def o2 : Choices := [[4,7],[4,15],[7,8],[7,16],[8,15],[15,16]]
private def o3 : Choices := [[2,4,7],[2,4,15],[2,7,16],[2,15,16],[4,7,14],[4,14,15],
  [6,7,8],[6,7,16],[6,8,15],[6,15,16],[7,8,14],[7,14,16],[8,14,15],[14,15,16]]
private def o4 : Choices := [[2,4,7],[2,4,15],[2,7,12,16],[2,12,15,16],[4,7,14],
  [4,14,15],[6,7,8,12],[6,7,12,16],[6,8,12,15],[6,12,15,16]]
private def o5 : Choices := [[0,4,7,14,23],[0,6,8,12,15,23],[2,4,7,9,10],[2,4,7,20,21],
  [2,4,9,10,15],[2,4,15,16],[2,4,15,20,21],[2,7,12,16,20,21],[2,12,15,16],[4,7,8,14],
  [4,7,9,10,14],[4,14,15],[6,7,8,12],[6,7,12,16],[6,8,9,12,15],[6,12,15,16]]
private def o6 : Choices := [[0,4,7,14,23],[0,4,14,15],[0,6,7,12,16],[0,6,8,12,15,23],
  [2,4,7,9,10,21],[2,4,7,10,20,21],[2,4,7,16,20,21,23],[2,4,7,18,20,21],[2,4,9,10,15,21],
  [2,4,10,15,20,21],[2,4,15,16],[2,4,15,18,20,21],[2,7,12,16,20,21,23],[2,12,15,16],
  [4,7,8,14],[4,7,9,10,14,21],[4,8,14,15,23],[4,10,14,15,21],[4,14,15,16],[4,14,15,18,21],
  [6,7,8,12],[6,7,9,12,16],[6,7,12,16,23],[6,8,9,12,15],[6,12,15,16]]

private def t1 : Choices := [[8]]
private def t2 : Choices := [[3,8],[7,8],[8,15]]
private def t3 : Choices := [[3,6,8],[3,8,14],[6,7,8],[6,8,15],[7,8,14],[8,14,15]]

private theorem one_witness {S} (p : Positive S) (h : Safe false S 0) : Meets S o6 := by
  have a : Meets S o1 := advance (by decide) h (start S) p.zero
  have b : Meets S o2 := advance (by decide) h a p.one
  have c : Meets S o3 := advance (by decide) h b p.two
  have d : Meets S o4 := advance (by decide) h c p.four
  have e : Meets S o5 := advance (by decide) h d p.consecutive
  exact advance (by decide) h e p.sum

/-- Two hubs are already excluded at shift zero. -/
theorem two_hubs_impossible {S} (p : Positive S) (h : Safe true S 0) : False := by
  have a : Meets S t1 := advance (by decide) h (start S) p.zero
  have b : Meets S t2 := advance (by decide) h a p.one
  have c : Meets S t3 := advance (by decide) h b p.two
  have d : Meets S [] := advance (by decide) h c p.four
  obtain ⟨w,hw,_⟩ := d
  exact List.not_mem_nil hw

def profiles : Choices := [[0,1,9,10,17],[0,1,9,14,17],[0,3,10],
  [0,11],[0,5,10,13,21],[0,5,13,14,21]]

private theorem profile_cover : o6.all (fun w => profiles.any fun q =>
    (List.range 24).all fun d => !(clean false w d) || q.contains d) = true := by decide

/-- All safe extensions of a fixed abstract spectrum belong to one common list. -/
theorem one_hub_profile {S} (p : Positive S) (h : Safe false S 0) :
    ∃ q ∈ profiles, ∀ d : Fin 24, Safe false S d.val → d.val ∈ q := by
  obtain ⟨w,hw,ws⟩ := one_witness p h
  obtain ⟨q,hq,good⟩ := List.any_eq_true.mp (List.all_eq_true.mp profile_cover w hw)
  refine ⟨q,hq,fun d safe => ?_⟩
  have ck := List.all_eq_true.mp good d.val (List.mem_range.mpr d.isLt)
  rw [clean_sub safe ws] at ck
  exact List.contains_iff_mem.mp ck

def phaseShifts (a b : Fin 24) : List Nat :=
  let g := a.val+b.val+12
  [0,g%24,(g+2*a.val)%24,(g+2*b.val)%24]
def tailShifts (d : Fin 24) : List Nat := [0,d.val,(2*d.val)%24]

def phasePass (a b : Fin 24) : Prop := (a=0 ∧ b=12) ∨ (a=12 ∧ b=0)
def tailPass (d : Fin 24) : Prop := d=0 ∨ d=5 ∨ d=17

private instance (a b : Fin 24) : Decidable (phasePass a b) := by unfold phasePass; infer_instance
private instance (d : Fin 24) : Decidable (tailPass d) := by unfold tailPass; infer_instance

private theorem phase_table : ∀ a b : Fin 24,
    profiles.any (fun q => (phaseShifts a b).all q.contains) = true → phasePass a b := by decide
private theorem tail_table : ∀ d : Fin 24,
    profiles.any (fun q => (tailShifts d).all q.contains) = true → tailPass d := by decide

private theorem test_shifts {two S} {xs : List Nat} (p : Positive S) (z : 0 ∈ xs)
    (bound : ∀ x ∈ xs, x < 24) (h : ∀ x ∈ xs, Safe two S x) :
    two = false ∧ profiles.any (fun q => xs.all q.contains) = true := by
  cases two
  · obtain ⟨q,hq,all⟩ := one_hub_profile p (h 0 z)
    refine ⟨rfl,List.any_eq_true.mpr ⟨q,hq,List.all_eq_true.mpr fun x hx => ?_⟩⟩
    exact List.contains_iff_mem.mpr (all ⟨x,bound x hx⟩ (h x hx))
  · exact False.elim (two_hubs_impossible p (h 0 z))

/-- Covers both hub counts and all 576 ordered phases. Even the single-spare
subfamily with shifts 0, g, g+2a, g+2b suffices, where g=a+b−12 modulo 24. -/
theorem phase_exclusion {two S} (a b : Fin 24) (p : Positive S)
    (h : ∀ x ∈ phaseShifts a b, Safe two S x) : two = false ∧ phasePass a b := by
  have t := test_shifts p (xs := phaseShifts a b) (by simp [phaseShifts])
    (by intro x hx; simp only [phaseShifts, List.mem_cons, List.not_mem_nil, or_false] at hx
        rcases hx with rfl | rfl | rfl | rfl <;> omega) h
  exact ⟨t.1,phase_table a b t.2⟩

/-- Covers both hub counts and all 24 alternative shifts. -/
theorem tail_exclusion {two S} (d : Fin 24) (p : Positive S)
    (h : ∀ x ∈ tailShifts d, Safe two S x) : two = false ∧ tailPass d := by
  have t := test_shifts p (xs := tailShifts d) (by simp [tailShifts])
    (by intro x hx; simp only [tailShifts, List.mem_cons, List.not_mem_nil, or_false] at hx
        rcases hx with rfl | rfl | rfl <;> omega) h
  exact ⟨t.1,tail_table d t.2⟩

/-- All 24 multiples of the whole gain, translated by 0, 2a or 2b. -/
def allPhaseShifts (a b : Fin 24) : List Nat :=
  (List.range 24).flatMap fun k =>
    let x := k*(a.val+b.val+12)
    [x%24,(x+2*a.val)%24,(x+2*b.val)%24]

private theorem selected_shifts (a b : Fin 24) {d : Nat} (hd : d ∈ phaseShifts a b) :
    d ∈ allPhaseShifts a b := by
  simp only [phaseShifts,List.mem_cons,List.not_mem_nil,or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl
  · exact List.mem_flatMap.mpr ⟨0,by decide,by simp⟩
  all_goals exact List.mem_flatMap.mpr ⟨1,by decide,by simp⟩

def Realizable (two : Bool) (ds : List Nat) : Prop :=
  ∃ S : Nat → Prop, Positive S ∧ ∀ d ∈ ds, Safe two S d

private def hits (w : List Nat) (cs : Choices) : Bool :=
  cs.any fun sub => sub.all w.contains

private theorem meets_of_hits {w cs} (h : hits w cs = true) : Meets (· ∈ w) cs := by
  obtain ⟨row,hr,hw⟩ := List.any_eq_true.mp h
  exact ⟨row,hr,fun x hx => List.contains_iff_mem.mp (List.all_eq_true.mp hw x hx)⟩

private def witnessCheck (w : List Nat) (two : Bool) (ds : List Nat) : Bool :=
  [single 0,single 1,single 2,single 4,consecutive,sumPlusOne].all (hits w) &&
  ds.all (clean two w)

private theorem witness (w : List Nat) {two ds} (h : witnessCheck w two ds = true) :
    Realizable two ds := by
  simp only [witnessCheck,Bool.and_eq_true] at h
  obtain ⟨hp,hs⟩ := h
  refine ⟨(· ∈ w),?_,fun d hd => clean_iff.mp (List.all_eq_true.mp hs d hd)⟩
  constructor <;> apply meets_of_hits <;> apply List.all_eq_true.mp hp <;> simp

/-- Exact classification for all 2×576 full phase tests, including realizability
on the two exceptional ordered pairs at the level of abstract residue sets. -/
theorem phase_exact (two : Bool) (a b : Fin 24) :
    Realizable two (allPhaseShifts a b) ↔ two = false ∧ phasePass a b := by
  constructor
  · rintro ⟨S,hp,hs⟩
    exact phase_exclusion a b hp fun d hd => hs d (selected_shifts a b hd)
  · rintro ⟨rfl,h⟩
    rcases h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> exact witness [4,7,8,9,14] (by decide)

/-- Exact classification for all 2×24 alternative-tail tests. -/
theorem tail_exact (two : Bool) (d : Fin 24) :
    Realizable two (tailShifts d) ↔ two = false ∧ tailPass d := by
  constructor
  · rintro ⟨S,hp,hs⟩
    exact tail_exclusion d hp hs
  · rintro ⟨rfl,h⟩
    rcases h with rfl | rfl | rfl
    · exact witness [4,7,8,9,14] (by decide)
    · exact witness [2,4,15,16] (by decide)
    · exact witness [4,14,15,16] (by decide)

def gain (w a b : Fin 24) : Fin 24 :=
  ⟨(a.val+b.val+24-w.val)%24, Nat.mod_lt _ (by decide)⟩

def weightedShifts (w a b : Fin 24) : List Nat :=
  (List.range 24).flatMap fun k =>
    let x := k*(gain w a b).val
    [x%24,(x+2*a.val)%24,(x+2*b.val)%24]

def inPair (a t : Nat) : Prop := (2*a)%24 = 0 ∨ (2*a)%24 = t
def doublePass (a b : Fin 24) : Prop :=
  (inPair a.val 10 ∧ inPair b.val 10) ∨ (inPair a.val 14 ∧ inPair b.val 14)
def weightedPass (w a b : Fin 24) : Prop := (a.val+b.val)%24 = w.val ∧ doublePass a b

private instance (a b : Fin 24) : Decidable (doublePass a b) := by
  unfold doublePass inPair
  infer_instance
private instance (w a b : Fin 24) : Decidable (weightedPass w a b) := by
  unfold weightedPass
  infer_instance

private theorem no_nonzero_group : ∀ g : Fin 24,
    profiles.any (fun q => (List.range 24).all fun k => q.contains ((k*g.val)%24)) = true →
    g = 0 := by decide

private theorem even_parts : ∀ a b : Fin 24,
    profiles.any (fun q => q.contains ((2*a.val)%24) && q.contains ((2*b.val)%24)) = true →
    doublePass a b := by decide

private theorem gain_zero_iff : ∀ w a b : Fin 24,
    gain w a b = 0 ↔ (a.val+b.val)%24 = w.val := by decide

private theorem weighted_forward {two S} (w a b : Fin 24) (p : Positive S)
    (h : ∀ d ∈ weightedShifts w a b, Safe two S d) : two = false ∧ weightedPass w a b := by
  have reach (k : Nat) (hk : k < 24) :
      ∀ d ∈ [(k*(gain w a b).val)%24,(k*(gain w a b).val+2*a.val)%24,
        (k*(gain w a b).val+2*b.val)%24], d ∈ weightedShifts w a b :=
    fun _ hd => List.mem_flatMap.mpr ⟨k,List.mem_range.mpr hk,hd⟩
  have base : Safe two S 0 := h 0 (reach 0 (by decide) 0 (by simp))
  cases two
  · obtain ⟨q,hq,hall⟩ := one_hub_profile p base
    have all (x : Nat) (hx : x < 24) (use : x ∈ weightedShifts w a b) : q.contains x = true :=
      List.contains_iff_mem.mpr (hall ⟨x,hx⟩ (h x use))
    have dead : gain w a b = 0 := no_nonzero_group _ (List.any_eq_true.mpr
      ⟨q,hq,List.all_eq_true.mpr (fun k hk => all _ (Nat.mod_lt _ (by decide))
        (reach k (List.mem_range.mp hk) _ (by simp)))⟩)
    refine ⟨rfl,(gain_zero_iff w a b).mp dead,even_parts a b (List.any_eq_true.mpr ⟨q,hq,?_⟩)⟩
    have ha := all _ (Nat.mod_lt (2*a.val) (by decide : 0 < 24))
      (reach 0 (by decide) _ (by simp))
    have hb := all _ (Nat.mod_lt (2*b.val) (by decide : 0 < 24))
      (reach 0 (by decide) _ (by simp))
    rw [ha,hb]
    decide
  · exact False.elim (two_hubs_impossible p base)

private theorem shrink {two large small} (h : Realizable two large)
    (sub : ∀ d ∈ small, d ∈ large) : Realizable two small := by
  obtain ⟨S,p,h⟩ := h
  exact ⟨S,p,fun d hd => h d (sub d hd)⟩

private theorem only_two {w a b : Fin 24} {t : Nat} (g : gain w a b = 0)
    (ha : inPair a.val t) (hb : inPair b.val t) :
    ∀ d ∈ weightedShifts w a b, d ∈ [0,t] := by
  intro d hd
  obtain ⟨k,_,hk⟩ := List.mem_flatMap.mp hd
  simp only [g,Fin.val_zero,Nat.mul_zero,Nat.zero_mod,Nat.zero_add,
    List.mem_cons,List.not_mem_nil,or_false] at hk ⊢
  rcases hk with rfl | rfl | rfl
  · exact Or.inl rfl
  · exact ha
  · exact hb

/-- Exact answer for all 24 weights. The subgroup generated by the gain must
be zero; the doubled arm lengths must both lie in {0,10}, or both in {0,14}. -/
theorem weighted_exact (two : Bool) (w a b : Fin 24) :
    Realizable two (weightedShifts w a b) ↔ two = false ∧ weightedPass w a b := by
  constructor
  · rintro ⟨S,p,h⟩
    exact weighted_forward w a b p h
  · rintro ⟨rfl,hg,ha⟩
    have zero := (gain_zero_iff w a b).mpr hg
    rcases ha with ⟨ha,hb⟩ | ⟨ha,hb⟩
    · apply shrink (large := [0,10]) (witness [4,14,15,16] (by decide))
      exact only_two zero ha hb
    · apply shrink (large := [0,14]) (witness [0,4,7,14,23] (by decide))
      exact only_two zero ha hb

def tripleWeight (i : Fin 8) : Fin 24 := ⟨3*i.val,by have := i.isLt; omega⟩
def triplePass (i : Fin 8) (a b : Fin 24) : Prop :=
  (i = 0 ∧ ((a=0 ∧ b=0) ∨ (a=12 ∧ b=12))) ∨ (i=4 ∧ phasePass a b)

private instance (i a b) : Decidable (triplePass i a b) := by unfold triplePass; infer_instance
private theorem triples_table : ∀ (i : Fin 8) (a b : Fin 24),
    weightedPass (tripleWeight i) a b ↔ triplePass i a b := by decide

/-- At w=0 the ordered pairs are (0,0) and (12,12), and at w=12 they are
(0,12) and (12,0). The other six multiples of three have no phase. -/
theorem weighted_multiples_of_three (two : Bool) (i : Fin 8) (a b : Fin 24) :
    Realizable two (weightedShifts (tripleWeight i) a b) ↔ two = false ∧ triplePass i a b := by
  rw [weighted_exact,triples_table]

#print axioms weighted_exact
#print axioms weighted_multiples_of_three
#print axioms phase_exact
#print axioms tail_exact
#print axioms phase_exclusion
#print axioms tail_exclusion
#print axioms one_hub_profile
#print axioms two_hubs_impossible

end Erdos64.ShortArmResidues
