import Std.Tactic

set_option maxHeartbeats 400000

namespace Vivian272

def deficit (d : Nat) : Nat := 3-d
def paidDef (d : Nat) : Nat := if d=0 then 0 else 3-d

/-- An isolated or leaf site in an induced deficit-three region can
be pruned to give smaller deficit. The physical neighbor count
supplies the upper bound on new losses. -/
theorem prune_low (d total losses : Nat)
    (hd : d≤1) (ht : total≤3) (hl : losses≤d)
    (hp : deficit d≤total) :
    total-deficit d+losses≤2 := by
  unfold deficit at *
  omega

/-- Charged component with b<=1, at least 3-b touched gates;
two defect-free components already pay two incidences at every
one of the three separator sites. -/
theorem three_separator_subset (b missing charge : Nat)
    (hb : b≤1) (hm : missing≤b) (hc : charge≤missing) :
    b+charge≤2 := by omega

/-- Four defect-free components, each touching at least three of
four labels. Count multiplicities of distinct component contacts,
exclude all untouched labels, and charge only actual deficiency. -/
theorem four_free_charge (a b c d : Nat)
    (ha : a≤4) (hb : b≤4) (hc : c≤4) (hd : d≤4)
    (hs : 12≤a+b+c+d) :
    paidDef a+paidDef b+paidDef c+paidDef d≤2 := by
  unfold paidDef
  split <;> split <;> split <;> split <;> omega

/-- Triple of defect-free components on four labels. -/
theorem three_free_charge (a b c d : Nat)
    (ha : a≤3) (hb : b≤3) (hc : c≤3) (hd : d≤3)
    (hs : 9≤a+b+c+d) :
    paidDef a+paidDef b+paidDef c+paidDef d≤3 := by
  unfold paidDef
  split <;> split <;> split <;> split <;> omega

/-- If strict proper deficit is three on this triple, every gate
is present and the sum is exactly nine. -/
theorem three_free_exact (a b c d : Nat)
    (ha : a≤3) (hb : b≤3) (hc : c≤3) (hd : d≤3)
    (hs : 9≤a+b+c+d)
    (he : 3≤paidDef a+paidDef b+paidDef c+paidDef d) :
    1≤a∧1≤b∧1≤c∧1≤d∧a+b+c+d=9 := by
  unfold paidDef at he
  split at he <;> split at he <;> split at he <;> split at he <;> omega

/-- Actual extra contacts cannot pay down any deficiency of a gate
when the sum of the four pointwise charges is already exactly three. -/
theorem saturation_point (a b c d A B C D : Nat)
    (ha : a≤A) (hb : b≤B) (hc : c≤C) (hd : d≤D)
    (he : deficit a+deficit b+deficit c+deficit d=3)
    (he' : 3≤deficit A+deficit B+deficit C+deficit D) :
    (a<3→A=a)∧(b<3→B=b)∧(c<3→C=c)∧(d<3→D=d) := by
  have ha1 : deficit A≤deficit a := by unfold deficit; omega
  have hb1 : deficit B≤deficit b := by unfold deficit; omega
  have hc1 : deficit C≤deficit c := by unfold deficit; omega
  have hd1 : deficit D≤deficit d := by unfold deficit; omega
  have ea : deficit A=deficit a := by omega
  have eb : deficit B=deficit b := by omega
  have ec : deficit C=deficit c := by omega
  have ed : deficit D=deficit d := by omega
  refine ⟨?_,?_,?_,?_⟩
  · intro h; unfold deficit at ea; omega
  · intro h; unfold deficit at eb; omega
  · intro h; unfold deficit at ec; omega
  · intro h; unfold deficit at ed; omega

theorem three_free_no_leaf_counts (a b c d A B C D : Nat)
    (ha : a≤3) (hb : b≤3) (hc : c≤3) (hd : d≤3)
    (hs : a+b+c+d=9)
    (haa : a≤A) (hbb : b≤B) (hcc : c≤C) (hdd : d≤D)
    (hA : 2≤A) (hB : 2≤B) (hC : 2≤C) (hD : 2≤D)
    (hex : 3≤deficit A+deficit B+deficit C+deficit D) :
    (a=3∧b=2∧c=2∧d=2)∨(a=2∧b=3∧c=2∧d=2)∨
      (a=2∧b=2∧c=3∧d=2)∨(a=2∧b=2∧c=2∧d=3) := by
  have he : deficit a+deficit b+deficit c+deficit d=3 := by
    unfold deficit
    omega
  obtain ⟨h1,h2,h3,h4⟩ := saturation_point a b c d A B C D haa hbb hcc hdd he hex
  have ha' : 2≤a := by
    by_cases h : 2≤a
    · exact h
    · have hh := h1 (by omega)
      omega
  have hb' : 2≤b := by
    by_cases h : 2≤b
    · exact h
    · have hh := h2 (by omega)
      omega
  have hc' : 2≤c := by
    by_cases h : 2≤c
    · exact h
    · have hh := h3 (by omega)
      omega
  have hd' : 2≤d := by
    by_cases h : 2≤d
    · exact h
    · have hh := h4 (by omega)
      omega
  omega

/-- Diminishing returns of adding two disjoint components to the
same separator vertex. -/
def gain (deg add : Nat) := deficit deg-deficit (deg+add)

theorem gain_subadditive (d p q : Nat) :
    gain d (p+q)≤gain d p+gain d q := by
  unfold gain deficit
  omega

theorem gain_identity (d p : Nat) :
    deficit (d+p)+gain d p=deficit d := by
  unfold gain deficit
  omega

/-- Four labels, old gate deficit three, two charged components
each contributing one old deficit: no two individually valid proper
subsets can repair all three units of old gate deficit. -/
theorem two_charged_union (a b c d p1 p2 p3 p4 q1 q2 q3 q4 : Nat)
    (h0 : deficit a+deficit b+deficit c+deficit d=3)
    (hp : 2≤deficit (a+p1)+deficit (b+p2)+deficit (c+p3)+deficit (d+p4))
    (hq : 2≤deficit (a+q1)+deficit (b+q2)+deficit (c+q3)+deficit (d+q4)) :
    3≤2+deficit (a+p1+q1)+deficit (b+p2+q2)+
      deficit (c+p3+q3)+deficit (d+p4+q4) := by
  have h1 := gain_subadditive a p1 q1
  have h2 := gain_subadditive b p2 q2
  have h3 := gain_subadditive c p3 q3
  have h4 := gain_subadditive d p4 q4
  have a1 := gain_identity a p1
  have a2 := gain_identity a q1
  have a3 := gain_identity a (p1+q1)
  have b1 := gain_identity b p2
  have b2 := gain_identity b q2
  have b3 := gain_identity b (p2+q2)
  have c1 := gain_identity c p3
  have c2 := gain_identity c q3
  have c3 := gain_identity c (p3+q3)
  have d1 := gain_identity d p4
  have d2 := gain_identity d q4
  have d3 := gain_identity d (p4+q4)
  simp only [Nat.add_assoc] at *
  omega

/-- A subcubic strict two-defect graph is 1-tough at every separator:
each component costs at least three, and the total is bounded by
the separator degree budget. -/
theorem subcubic_component_bound (k p oldD internal total : Nat)
    (h : 3*p≤total)
    (ht : total+2*oldD+2*internal=3*k+2) :
    p≤k := by omega

/-- Among four contact rows, if every triple includes a label at
least twice, that label is present at least three times. -/
theorem four_rows_gate (a b c d : Nat)
    (ha : a≤1) (hb : b≤1) (hc : c≤1) (hd : d≤1)
    (h1 : 2≤a+b+c) (h2 : 2≤a+b+d)
    (h3 : 2≤a+c+d) (h4 : 2≤b+c+d) :
    3≤a+b+c+d := by omega

/-- Triple-free union has exactly three gate deficits; the remaining
component of charge one repairs exactly two, or charge two repairs
all three, in a W of total deficit two. -/
theorem last_component_repair (b old new repaired : Nat)
    (hb : 1≤b) (ho : old=3) (h : old=new+repaired)
    (ht : b+new=2) :
    (b=1∧new=1∧repaired=2)∨(b=2∧new=0∧repaired=3) := by omega

/-- Shortening one of three paid connectors forces a hit incident
to that position. Two such hit families must share a physical pair. -/
theorem pair_hit_intersection (a b c x y z : Bool)
    (h1 : a=true∨b=true) (h2 : a=true∨c=true) (h3 : b=true∨c=true)
    (k1 : x=true∨y=true) (k2 : x=true∨z=true) (k3 : y=true∨z=true) :
    (a=true∧x=true)∨(b=true∧y=true)∨(c=true∧z=true) := by
  cases a <;> cases b <;> cases c <;> cases x <;> cases y <;> cases z <;> simp_all

end Vivian272

#print axioms Vivian272.four_free_charge
#print axioms Vivian272.three_free_no_leaf_counts
#print axioms Vivian272.two_charged_union
#print axioms Vivian272.subcubic_component_bound
#print axioms Vivian272.four_rows_gate

#print axioms Vivian272.pair_hit_intersection
