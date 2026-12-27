import Mathlib.Combinatorics.SimpleGraph.Paths
namespace Vivian268
open SimpleGraph
open scoped Classical
variable {V : Type*} {G : SimpleGraph V}

-- Each segment owns its support tail, so a zero-edge connector owns
-- no vertices. The following covers all connector lengths 0, 1, 2
-- without imposing distinct artificial endpoints.
theorem four_physical_cycle {a b c d : V}
    (P : G.Walk a b) (R : G.Walk b c) (Q : G.Walk c d) (L : G.Walk d a)
    (hP : P.IsPath) (hR : R.IsPath) (hQ : Q.IsPath) (hL : L.IsPath)
    (hPR : P.support.tail.Disjoint R.support.tail)
    (hPQ : P.support.tail.Disjoint Q.support.tail)
    (hPL : P.support.tail.Disjoint L.support.tail)
    (hRQ : R.support.tail.Disjoint Q.support.tail)
    (hRL : R.support.tail.Disjoint L.support.tail)
    (hQL : Q.support.tail.Disjoint L.support.tail)
    (ht : 3≤P.length+R.length+Q.length+L.length) :
    (((P.append R).append Q).append L).IsCycle := by
  let W := (((P.append R).append Q).append L)
  have hlen : W.length=P.length+R.length+Q.length+L.length := by simp [W,Walk.length_append]
  have hnn : ¬W.Nil := by
    rw [Walk.not_nil_iff_lt_length,hlen]
    omega
  have hn : W.support.tail.Nodup := by
    change (((P.append R).append Q).append L).support.tail.Nodup
    rw [Walk.tail_support_append,Walk.tail_support_append,Walk.tail_support_append]
    simp only [List.nodup_append',List.disjoint_append_left]
    exact ⟨⟨⟨hP.support_nodup.tail,hR.support_nodup.tail,hPR⟩,
      hQ.support_nodup.tail,⟨hPQ,hRQ⟩⟩,hL.support_nodup.tail,⟨⟨hPL,hRL⟩,hQL⟩⟩
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_,by rw [hlen];exact ht⟩
  apply Walk.IsPath.mk'
  rw [W.support_tail_of_not_nil hnn]
  exact hn

/-- The assembled cycle has the exact sum of the two path lengths and
two seam lengths, even when the connector at either seam is trivial. -/
theorem four_physical_cycle_length {a b c d : V}
    (P : G.Walk a b) (R : G.Walk b c) (Q : G.Walk c d) (L : G.Walk d a) :
    (((P.append R).append Q).append L).length=
      P.length+R.length+Q.length+L.length := by simp [Walk.length_append]

/-- Equal dyadic prices on the two physical caps close immediately if
the sum of connector lengths is two. -/
theorem equal_seam_prices_close {a b c d : V}
    (P : G.Walk a b) (R : G.Walk b c) (Q : G.Walk c d) (L : G.Walk d a)
    (hP : P.IsPath) (hR : R.IsPath) (hQ : Q.IsPath) (hL : L.IsPath)
    (hPR : P.support.tail.Disjoint R.support.tail)
    (hPQ : P.support.tail.Disjoint Q.support.tail)
    (hPL : P.support.tail.Disjoint L.support.tail)
    (hRQ : R.support.tail.Disjoint Q.support.tail)
    (hRL : R.support.tail.Disjoint L.support.tail)
    (hQL : Q.support.tail.Disjoint L.support.tail)
    (k : Nat) (hk : 1≤k)
    (hp : P.length+1=2^k) (hq : Q.length+1=2^k) (hs : R.length+L.length=2) :
    ∃ W : G.Walk a a,W.IsCycle∧W.length=2^(k+1) := by
  let W := (((P.append R).append Q).append L)
  have hpow : 2≤2^k := Nat.pow_le_pow_right (show 0<2 by decide) hk
  have htot : 3≤P.length+R.length+Q.length+L.length := by omega
  refine ⟨W,four_physical_cycle P R Q L hP hR hQ hL hPR hPQ hPL hRQ hRL hQL htot,?_⟩
  change (((P.append R).append Q).append L).length=_
  rw [four_physical_cycle_length,Nat.pow_succ]
  omega


/-- No power of two strictly between consecutive powers. -/
theorem no_power_between {k j : Nat} (hlo : 2^k<2^j) (hhi : 2^j<2^(k+1)) : False := by
  have hgt : k<j := by
    by_contra! hle
    have h := Nat.pow_le_pow_right (show 0<2 by decide) hle
    omega
  have hle : k+1≤j := by omega
  have h := Nat.pow_le_pow_right (show 0<2 by decide) hle
  omega

/-- With both offered prices at least four, and two connectors of total
length 0..4, the specific power-minus-one paths can close a dyadic
only at equal offered powers and connector sum two. This shows exactly
why the other parity/scale cases require a genuinely richer path menu. -/
theorem seam_offered_power_rigidity (i j k c : Nat) (hi : 2 ≤ i) (hj : 2 ≤ j)
    (hij : i ≤ j) (hc : c ≤ 4) (he : 2^i+2^j+c=2^k+2) :
    i=j∧c=2 := by
  have hpi : 4≤2^i := Nat.pow_le_pow_right (show 0<2 by decide) hi
  have hpj : 4≤2^j := Nat.pow_le_pow_right (show 0<2 by decide) hj
  by_cases hlt : i<j
  · have h1 : 2^(i+1)≤2^j := Nat.pow_le_pow_right (show 0<2 by decide) (by omega)
    rw [Nat.pow_succ] at h1
    have hlow : 2^j<2^k := by omega
    have hhigh : 2^k<2^(j+1) := by rw [Nat.pow_succ];omega
    exact (no_power_between hlow hhigh).elim
  · have hEq : i=j := by omega
    subst i
    have hlow : 2^j<2^k := by omega
    have hhigh : 2^k<2^(j+2) := by rw [show j+2=(j+1)+1 by omega,Nat.pow_succ,Nat.pow_succ];omega
    have hp : 2^k=2^(j+1) := by
      by_cases h : 2^k<2^(j+1)
      · exact (no_power_between hlow h).elim
      by_cases h' : 2^(j+1)<2^k
      · exact (no_power_between h' hhigh).elim
      omega
    rw [Nat.pow_succ] at hp
    exact ⟨rfl,by omega⟩

end Vivian268
