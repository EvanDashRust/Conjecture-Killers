import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Combinatorics.SimpleGraph.Walk.Decomp
import Mathlib.Data.Nat.ModEq
namespace Vivian264
open SimpleGraph
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} {G : SimpleGraph V}
variable {u v w x y z s t a b c : V}

def MeetAt {u v w x : V} (p : G.Walk u v) (q : G.Walk w x) (j : V) : Prop :=
  ∀i∈p.support,i∈q.support→i=j

def Apart {u v w x : V} (p : G.Walk u v) (q : G.Walk w x) : Prop :=
  ∀i∈p.support,i∈q.support→False

lemma MeetAt.symm {p : G.Walk u v} {q : G.Walk w x} {j : V}
    (h : MeetAt p q j) : MeetAt q p j := fun i hi hj=>h i hj hi

lemma MeetAt.rev_left {p : G.Walk u v} {q : G.Walk w x} {j : V}
    (h : MeetAt p q j) : MeetAt p.reverse q j := by
  intro i hi hj
  exact h i (by simpa [Walk.support_reverse] using hi) hj

lemma MeetAt.rev_right {p : G.Walk u v} {q : G.Walk w x} {j : V}
    (h : MeetAt p q j) : MeetAt p q.reverse j := h.symm.rev_left.symm

lemma Apart.symm {p : G.Walk u v} {q : G.Walk w x}
    (h : Apart p q) : Apart q p := fun i hi hj=>h i hj hi

lemma Apart.rev_left {p : G.Walk u v} {q : G.Walk w x}
    (h : Apart p q) : Apart p.reverse q := by
  intro i hi hj
  exact h i (by simpa [Walk.support_reverse] using hi) hj

lemma Apart.rev_right {p : G.Walk u v} {q : G.Walk w x}
    (h : Apart p q) : Apart p q.reverse := h.symm.rev_left.symm

lemma append_support_cases (p : G.Walk u v) (q : G.Walk v w) {i : V}
    (hi : i∈(p.append q).support) : i∈p.support∨i∈q.support := by
  rw [Walk.support_append,List.mem_append] at hi
  exact hi.imp id List.mem_of_mem_tail

lemma append_meet (p : G.Walk u v) (q : G.Walk v w) (r : G.Walk x y)
    (h₁ : MeetAt p r z) (h₂ : MeetAt q r z) : MeetAt (p.append q) r z := by
  intro i hi hr
  rcases append_support_cases p q hi with hp|hq
  · exact h₁ i hp hr
  · exact h₂ i hq hr

lemma apart_meet {p : G.Walk u v} {q : G.Walk w x} (h : Apart p q) (j : V) : MeetAt p q j :=
  fun i hi hj=>False.elim (h i hi hj)

lemma append_path (p : G.Walk u v) (q : G.Walk v w)
    (hp : p.IsPath) (hq : q.IsPath) (h : MeetAt p q v) : (p.append q).IsPath := by
  refine (Walk.isPath_append p q).mpr ⟨hp,hq.tail,?_⟩
  intro i hi hj
  have he := h i hi (List.mem_of_mem_tail hj)
  subst i
  have hn := hq.support_nodup
  rw [←q.cons_tail_support,List.nodup_cons] at hn
  exact hn.1 hj

lemma path3 (p : G.Walk u v) (q : G.Walk v w) (r : G.Walk w x)
    (hp : p.IsPath) (hq : q.IsPath) (hr : r.IsPath)
    (h₁ : MeetAt p q v) (h₂ : MeetAt q r w) (h₃ : Apart p r) :
    ((p.append q).append r).IsPath :=
  append_path _ _ (append_path p q hp hq h₁) hr (append_meet p q r (apart_meet h₃ _) h₂)

lemma path4 (p : G.Walk u v) (q : G.Walk v w) (r : G.Walk w x) (k : G.Walk x y)
    (hp : p.IsPath) (hq : q.IsPath) (hr : r.IsPath) (hk : k.IsPath)
    (hpq : MeetAt p q v) (hqr : MeetAt q r w) (hrk : MeetAt r k x)
    (hpr : Apart p r) (hpk : Apart p k) (hqk : Apart q k) :
    (((p.append q).append r).append k).IsPath :=
  append_path _ _ (path3 p q r hp hq hr hpq hqr hpr) hk
    (append_meet _ _ _ (append_meet p q k (apart_meet hpk _) (apart_meet hqk _)) hrk)

/-- All actual simple paths between a given terminal pair have one
residue modulo m. Defined even if no path exists. -/
def RigidAt (G : SimpleGraph V) (u v : V) (m : Nat) : Prop :=
  ∀p q : G.Walk u v,p.IsPath→q.IsPath→p.length≡q.length [MOD m]

/-- Arithmetic lemma, with powers of two excluded as divisors of an
odd modulus greater than one. -/
lemma coprime_two_no_dyadic (m k : Nat) (hm : 1<m) (hc : Nat.Coprime m 2) : ¬m∣2^k := by
  induction k with
  | zero => simp;omega
  | succ k ih =>
    rw [Nat.pow_succ]
    intro h
    exact ih (hc.dvd_of_dvd_mul_right h)

lemma modEq_two_gap {m A B K : Nat}
    (h : A≡B [MOD m]) (he : A=B+K∨B=A+K) : m∣K := by
  rcases he with he|he
  · have h' := h.symm.dvd'
    rw [he,Nat.add_sub_cancel_left] at h'
    exact h'
  · have h' := h.dvd'
    rw [he,Nat.add_sub_cancel_left] at h'
    exact h'

/-- Long-strand proof at fixed midpoint w (physical paths constructed
explicitly). The order of the four price sums is irrelevant. -/
theorem long_strand_forces_divisor
    (T : G.Walk s z) (P : G.Walk z x) (Q : G.Walk x y) (R : G.Walk y z)
    (A : G.Walk x w) (B : G.Walk y w)
    (hT : T.IsPath) (hP : P.IsPath) (hQ : Q.IsPath) (hR : R.IsPath)
    (hA : A.IsPath) (hB : B.IsPath)
    (hTP : MeetAt T P z) (hTR : MeetAt T R z)
    (hTQ : Apart T Q) (hTA : Apart T A) (hTB : Apart T B)
    (hPQ : MeetAt P Q x) (hRQ : MeetAt R Q y)
    (hPA : MeetAt P A x) (hQA : MeetAt Q A x)
    (hRB : MeetAt R B y) (hQB : MeetAt Q B y)
    (hRA : Apart R A) (hPB : Apart P B)
    (m : Nat) (hRigid : RigidAt G s w m) :
    m∣2*(A.length-B.length) ∧ m∣2*(B.length-A.length) := by
  let p₁ := (T.append P).append A
  let p₂ := ((T.append R.reverse).append Q.reverse).append A
  let p₃ := (T.append R.reverse).append B
  let p₄ := ((T.append P).append Q).append B
  have h₁ : p₁.IsPath := path3 T P A hT hP hA hTP hPA hTA
  have h₂ : p₂.IsPath := path4 T R.reverse Q.reverse A hT
    ((Walk.isPath_reverse_iff R).mpr hR) ((Walk.isPath_reverse_iff Q).mpr hQ) hA
    hTR.rev_right hRQ.rev_left.rev_right hQA.rev_left hTQ.rev_right hTA hRA.rev_left
  have h₃ : p₃.IsPath := path3 T R.reverse B hT ((Walk.isPath_reverse_iff R).mpr hR) hB
    hTR.rev_right hRB.rev_left hTB
  have h₄ : p₄.IsPath := path4 T P Q B hT hP hQ hB hTP hPQ hQB hTQ hTB hPB
  have he := (hRigid p₁ p₃ h₁ h₃).add (hRigid p₂ p₄ h₂ h₄)
  have hlen₁ : p₁.length+p₂.length=2*T.length+P.length+Q.length+R.length+2*A.length := by
    dsimp [p₁,p₂];simp only [Walk.length_append,Walk.length_reverse];omega
  have hlen₂ : p₃.length+p₄.length=2*T.length+P.length+Q.length+R.length+2*B.length := by
    dsimp [p₃,p₄];simp only [Walk.length_append,Walk.length_reverse];omega
  have hdiff : m∣2*(A.length-B.length) := by
    have h := he.symm.dvd'
    rw [hlen₁,hlen₂] at h
    convert h using 1
    omega
  have hdiff' : m∣2*(B.length-A.length) := by
    have h := he.dvd'
    rw [hlen₁,hlen₂] at h
    convert h using 1
    omega
  exact ⟨hdiff,hdiff'⟩

/-- A short chord joining the interiors of two physical u-v routes.
Left and right approaches are included, and all four concatenations
are actual simple paths. -/
theorem cross_strand_forces_divisor
    (T : G.Walk s u) (U : G.Walk v t)
    (P : G.Walk u x) (Q : G.Walk x v)
    (R : G.Walk u y) (S : G.Walk y v) (C : G.Walk x y)
    (hT : T.IsPath) (hU : U.IsPath) (hP : P.IsPath) (hQ : Q.IsPath)
    (hR : R.IsPath) (hS : S.IsPath) (hC : C.IsPath)
    (hPQ : MeetAt P Q x) (hRS : MeetAt R S y)
    (hPC : MeetAt P C x) (hCS : MeetAt C S y)
    (hRC : MeetAt R C y) (hCQ : MeetAt C Q x)
    (hPS : Apart P S) (hRQ : Apart R Q)
    (hTP : MeetAt T P u) (hTR : MeetAt T R u)
    (hTQ : Apart T Q) (hTS : Apart T S) (hTC : Apart T C)
    (hQU : MeetAt Q U v) (hSU : MeetAt S U v)
    (hPU : Apart P U) (hRU : Apart R U) (hCU : Apart C U) (hTU : Apart T U)
    (m : Nat) (hRigid : RigidAt G s t m) :
    m∣2*C.length := by
  let p₁ := ((T.append P).append Q).append U
  let p₂ := ((T.append R).append S).append U
  let p₃ := (((T.append P).append C).append S).append U
  let p₄ := (((T.append R).append C.reverse).append Q).append U
  have h₁ : p₁.IsPath := path4 T P Q U hT hP hQ hU hTP hPQ hQU hTQ hTU hPU
  have h₂ : p₂.IsPath := path4 T R S U hT hR hS hU hTR hRS hSU hTS hTU hRU
  have h₃ : p₃.IsPath := append_path _ U
    (path4 T P C S hT hP hC hS hTP hPC hCS hTC hTS hPS) hU
    (append_meet _ _ _ (append_meet _ _ _ (append_meet _ _ _ (apart_meet hTU _) (apart_meet hPU _))
      (apart_meet hCU _)) hSU)
  have h₄ : p₄.IsPath := append_path _ U
    (path4 T R C.reverse Q hT hR ((Walk.isPath_reverse_iff C).mpr hC) hQ
      hTR hRC.rev_right hCQ.rev_left hTC.rev_right hTQ hRQ) hU
    (append_meet _ _ _ (append_meet _ _ _ (append_meet _ _ _ (apart_meet hTU _) (apart_meet hRU _))
      (apart_meet hCU.rev_left _)) hQU)
  have he := (hRigid p₁ p₃ h₁ h₃).add (hRigid p₂ p₄ h₂ h₄)
  have hlen : p₃.length+p₄.length=p₁.length+p₂.length+2*C.length := by
    dsimp [p₁,p₂,p₃,p₄];simp only [Walk.length_append,Walk.length_reverse];omega
  exact modEq_two_gap he (Or.inr hlen)

/-- The two symmetric candidate midpoints of a strand of length ≥3
are distinct internal positions, one of which avoids any forbidden
position, and their segment-length gap is exactly 1 or 2. -/
theorem midpoint_positions (l : Nat) (hl : 3≤l) (forbidden : Nat) :
    ∃ i : Nat, 0 < i ∧ i < l ∧ i ≠ forbidden ∧
      ((l-i)-i=1 ∨ (l-i)-i=2 ∨ i-(l-i)=1 ∨ i-(l-i)=2) := by
  let a := (l-1)/2
  let b := l-a
  have h₁ : 0<a∧a<l∧0<b∧b<l∧a<b∧(b-a=1∨b-a=2) := by dsimp [a,b];omega
  have ha : l-a=b := rfl
  have hb : l-b=a := by dsimp [a,b];omega
  by_cases h:a=forbidden
  · refine ⟨b,h₁.2.2.1,h₁.2.2.2.1,by omega,?_⟩
    rw [hb]
    exact Or.inr (Or.inr h₁.2.2.2.2.2)
  · refine ⟨a,h₁.1,h₁.2.1,h,?_⟩
    rw [ha]
    exact h₁.2.2.2.2.2.elim Or.inl (fun h=>Or.inr (Or.inl h))

#print axioms long_strand_forces_divisor
#print axioms cross_strand_forces_divisor
#print axioms midpoint_positions
end Vivian264
