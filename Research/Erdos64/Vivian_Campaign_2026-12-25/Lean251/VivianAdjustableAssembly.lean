import TheoremC.Assembly

namespace Erdos64Vivian
open SimpleGraph
open TheoremC

variable {V : Type*}

/-- An actual family of simple paths with the same endpoints and a prescribed
two-step interval of lengths, carried by a fixed vertex set. -/
def AdjustableFamily (G : SimpleGraph V) (u v : V) (allowed : Set V)
    (base span : Nat) : Prop :=
  ∀ k ≤ span, ∃ p : G.Walk u v, p.IsPath ∧
    p.length = base + 2*k ∧ ∀ z ∈ p.support, z ∈ allowed

/-- Two physically compatible adjustable families concatenate to give the
sum interval of exact prices. This does not assume an interval from set
arithmetic alone: actual path validity and common contacts are retained. -/
theorem append_adjustable_families (G : SimpleGraph V) (u v w : V)
    (A B : Set V) (a b m n : Nat)
    (hA : AdjustableFamily G u v A a m)
    (hB : AdjustableFamily G v w B b n)
    (hd : ∀ z ∈ A, z ∈ B → z = v) :
    AdjustableFamily G u w (A ∪ B) (a+b) (m+n) := by
  intro k hk
  let i := min k m
  let j := k-i
  have hi : i≤m := Nat.min_le_right _ _
  have hik : i≤k := Nat.min_le_left _ _
  have hj : j≤n := by
    dsimp [i,j]
    rcases le_total k m with h | h
    · rw [min_eq_left h]
      omega
    · rw [min_eq_right h]
      omega
  have hij : i+j=k := Nat.add_sub_cancel' hik
  obtain ⟨p,hpp,hpl,hps⟩ := hA i hi
  obtain ⟨q,hqp,hql,hqs⟩ := hB j hj
  refine ⟨p.append q, ?_, ?_, ?_⟩
  · exact isPath_append_of_disj hpp hqp
      (fun z hzp hzq => hd z (hps z hzp) (hqs z hzq))
  · rw [SimpleGraph.Walk.length_append,hpl,hql]
    omega
  · intro z hz
    rcases walk_support_append_mem p q hz with hp | hq
    · exact Or.inl (hps z hp)
    · exact Or.inr (hqs z hq)

/-- Physical closure: if an already-built adjustable path has a fixed
internally disjoint return path of length c, any target length of the
right parity in the interval is the length of a simple cycle. -/
theorem adjustable_path_exact_cycle (G : SimpleGraph V) (u v : V)
    (A B : Set V) (base span target : Nat)
    (hA : AdjustableFamily G u v A base span)
    (q : G.Walk v u) (hq : q.IsPath) (hqs : ∀ z ∈ q.support, z ∈ B)
    (hd : ∀ z ∈ A, z ∈ B → z=u ∨ z=v)
    (hthree : 3 ≤ target)
    (hpar : (base+q.length)%2=target%2)
    (hlo : base+q.length ≤ target)
    (hhi : target ≤ base+q.length+2*span) :
    HasSimpleCycleOfLen G target := by
  let k := (target-(base+q.length))/2
  have hk : k ≤ span := by dsimp [k]; omega
  have he : base+q.length+2*k=target := by dsimp [k]; omega
  obtain ⟨p,hpp,hpl,hps⟩ := hA k hk
  have hlen : p.length+q.length = target := by omega
  refine ⟨u,p.append q,?_,?_⟩
  · exact isCycle_append_of_disj hpp hq (by omega)
      (fun z hzp hzq => hd z (hps z hzp) (hqs z hzq))
  · rw [SimpleGraph.Walk.length_append,hlen]

#print axioms append_adjustable_families
#print axioms adjustable_path_exact_cycle
end Erdos64Vivian
